"""Send-to-Remarkable functionality."""

import subprocess
from pathlib import Path

REMARKABLE_SCRIPT = Path("/scripts/send-to-remarkable.sh")


class RemarkableError(Exception):
    """Error sending to Remarkable device."""

    pass


def send_to_remarkable(filepath: str) -> dict:
    """
    Send a PDF file to Remarkable using the configured script.

    Args:
        filepath: Path to the PDF file to send

    Returns:
        dict with status and message

    Raises:
        RemarkableError: If the script fails
    """
    if not REMARKABLE_SCRIPT.exists():
        raise RemarkableError(
            f"Remarkable script not found at {REMARKABLE_SCRIPT}. "
            "Please mount your script to /scripts/send-to-remarkable.sh"
        )

    if not Path(filepath).exists():
        raise RemarkableError(f"PDF file not found: {filepath}")

    result = subprocess.run(
        [str(REMARKABLE_SCRIPT), filepath],
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        raise RemarkableError(
            f"Failed to send to Remarkable: {result.stderr or result.stdout}"
        )

    return {
        "status": "sent",
        "message": result.stdout.strip() if result.stdout else "Successfully sent",
    }
