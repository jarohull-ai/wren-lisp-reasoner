"""Opt-in read-only client for the canonical Wren Reasoner v1 worker."""

from __future__ import annotations

import os
import shutil
import subprocess
import uuid
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DEFAULT_PLUGIN = BASE.parent.parent / "lisp-reasoner" / "target" / "debug" / "reasoner_worker"
DEFAULT_SNAPSHOT = BASE / "self" / "reasoner" / "knowledge.snapshot"
PROTOCOL = "wren-reasoner/1"
DEFAULT_TIMEOUT = 5.0
MAX_OUTPUT_BYTES = 100 * 1024
KNOWN_HEADERS = {"PROTOCOL", "MSG_ID", "STATUS", "MESSAGE_BODY"}


class ReasonerV1Client:
    """Read-only, one-request-per-process client for ``reasoner_worker``."""

    def __init__(
        self,
        plugin: str | os.PathLike[str] | None = None,
        snapshot: str | os.PathLike[str] = DEFAULT_SNAPSHOT,
        timeout: float = DEFAULT_TIMEOUT,
        max_output_bytes: int = MAX_OUTPUT_BYTES,
    ) -> None:
        configured = os.environ.get("WREN_REASONER_V1_PLUGIN")
        self.plugin = str(plugin or configured or DEFAULT_PLUGIN)
        self.snapshot = Path(snapshot)
        self.timeout = timeout
        self.max_output_bytes = max_output_bytes

    def query(self, atom: str) -> dict:
        return self.execute("QUERY", atom)

    def prove(self, atom: str) -> dict:
        return self.execute("PROVE", atom)

    def advisory(self, atom: str) -> dict:
        return self.execute("ADVISORY", atom)

    def execute(self, command: str, body: str) -> dict:
        if command not in {"QUERY", "PROVE", "ADVISORY"}:
            return self._error("unsupported command")
        if not self.snapshot.is_file():
            return self._error(f"snapshot not found: {self.snapshot}")

        msg_id = uuid.uuid4().hex
        frame = (
            f"PROTOCOL: {PROTOCOL}\n"
            f"MSG_ID: {msg_id}\n"
            f"COMMAND: {command}\n"
            f"MESSAGE_BODY: {body}\n\n"
        ).encode("utf-8")
        executable = self._resolve_plugin()
        if executable is None:
            return self._error(f"reasoner v1 worker not found: {self.plugin}")

        try:
            completed = subprocess.run(
                [executable, "--snapshot", str(self.snapshot)],
                input=frame,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                cwd=str(BASE),
                timeout=self.timeout,
                check=False,
            )
        except subprocess.TimeoutExpired:
            return self._error("reasoner v1 timeout")
        except OSError as exc:
            return self._error(f"reasoner v1 process failed: {exc}")

        if len(completed.stdout) > self.max_output_bytes:
            return self._error("reasoner v1 output exceeded 100 KiB")
        if completed.returncode != 0:
            detail = completed.stderr.decode("utf-8", errors="replace").strip()
            return self._error(
                f"reasoner v1 exited with code {completed.returncode}"
                + (f": {detail}" if detail else "")
            )

        try:
            response = self._parse_frame(completed.stdout)
        except ValueError as exc:
            return self._error(f"invalid reasoner v1 response: {exc}")
        if response["protocol"] != PROTOCOL:
            return self._error("reasoner v1 protocol mismatch")
        if response["msg_id"] != msg_id:
            return self._error("reasoner v1 MSG_ID mismatch")
        response["ok"] = response["status"] == "OK"
        return response

    def _resolve_plugin(self) -> str | None:
        path = Path(self.plugin)
        if path.is_file() and os.access(path, os.X_OK):
            return str(path)
        return shutil.which(self.plugin)

    @staticmethod
    def _parse_frame(raw: bytes) -> dict:
        text = raw.decode("utf-8")
        fields: dict[str, str] = {}
        for line in text.splitlines():
            if not line:
                break
            key, separator, value = line.partition(": ")
            if not separator:
                raise ValueError(f"invalid header: {line}")
            if key not in KNOWN_HEADERS:
                raise ValueError(f"unknown header: {key}")
            if key in fields:
                raise ValueError(f"duplicate header: {key}")
            fields[key] = value
        missing = [key for key in ("PROTOCOL", "MSG_ID", "STATUS", "MESSAGE_BODY") if key not in fields]
        if missing:
            raise ValueError(f"missing {', '.join(missing)}")
        if fields["STATUS"] not in {"OK", "ERROR"}:
            raise ValueError(f"invalid status: {fields['STATUS']}")
        return {
            "protocol": fields["PROTOCOL"],
            "msg_id": fields["MSG_ID"],
            "status": fields["STATUS"],
            "body": fields["MESSAGE_BODY"],
        }

    @staticmethod
    def _error(message: str) -> dict:
        return {"ok": False, "status": "ERROR", "body": "", "error": message}
