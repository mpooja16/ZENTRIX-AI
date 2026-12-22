
"""Approval-gated executor for the isolated ZENTRIX test service."""

import subprocess
import sys
import time
from pathlib import Path

import psutil
import requests

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SERVICE_MODULE = "app.recovery.test_service.app:app"
SERVICE_URL = "http://127.0.0.1:8010/health"
SERVICE_PORT = "8010"


def _is_target_process(process):
    try:
        command = " ".join(process.cmdline() or []).lower()
        return (
            "uvicorn" in command
            and SERVICE_MODULE.lower() in command
            and "--port 8010" in command
        )
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        return False


def restart_test_service(operator_confirmed: bool) -> dict:
    if operator_confirmed is not True:
        return {
            "executed": False,
            "status": "approval_required",
            "message": "Explicit operator approval is required.",
        }

    # Stop only verified ZENTRIX test-service processes.
    targets = [
        p for p in psutil.process_iter(["pid", "cmdline"])
        if _is_target_process(p)
    ]

    if not targets:
        return {
            "executed": False,
            "status": "target_not_found",
            "message": "The approved test service process was not found.",
        }

    for process in targets:
        try:
            process.terminate()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    if targets:
        psutil.wait_procs(targets, timeout=5)

    log_path = PROJECT_ROOT / "test-service.log"
    error_path = PROJECT_ROOT / "test-service-error.log"

    creation_flags = (
        subprocess.CREATE_NO_WINDOW if sys.platform == "win32" else 0
    )

    with open(log_path, "a", encoding="utf-8") as stdout, \
         open(error_path, "a", encoding="utf-8") as stderr:

        child = subprocess.Popen(
            [
                sys.executable,
                "-m",
                "uvicorn",
                SERVICE_MODULE,
                "--host", "127.0.0.1",
                "--port", SERVICE_PORT,
            ],
            cwd=str(PROJECT_ROOT),
            stdout=stdout,
            stderr=stderr,
            creationflags=creation_flags,
        )

    # Confirm the newly launched process remains alive and healthy.
    for _ in range(20):
        time.sleep(1)

        if child.poll() is not None:
            return {
                "executed": False,
                "status": "process_exited",
                "message": "Test service process exited during startup. Check test-service-error.log.",
            }

        try:
            response = requests.get(SERVICE_URL, timeout=2)
            if (
                response.ok
                and response.json().get("service") == "zentrix-test-service"
            ):
                return {
                    "executed": True,
                    "status": "restarted_and_verified",
                    "message": "Test service restarted and health verified.",
                }
        except requests.RequestException:
            continue

    return {
        "executed": False,
        "status": "verification_failed",
        "message": "Test service did not become healthy. Check test-service-error.log.",
    }
