from unittest.mock import MagicMock, patch

from app.recovery.executor import (
    _is_target_process,
    restart_test_service,
)


def test_recovery_requires_operator_approval():
    result = restart_test_service(False)

    assert result["executed"] is False
    assert result["status"] == "approval_required"


@patch("app.recovery.executor.psutil.process_iter", return_value=[])
def test_recovery_target_not_found(mock_process_iter):
    result = restart_test_service(True)

    assert result["executed"] is False
    assert result["status"] == "target_not_found"


def test_target_process_identification():
    process = MagicMock()
    process.cmdline.return_value = [
        "python", "-m", "uvicorn",
        "app.recovery.test_service.app:app",
        "--host", "127.0.0.1",
        "--port", "8010",
    ]

    assert _is_target_process(process) is True


def test_unrelated_process_is_rejected():
    process = MagicMock()
    process.cmdline.return_value = ["python", "other_app.py"]

    assert _is_target_process(process) is False
