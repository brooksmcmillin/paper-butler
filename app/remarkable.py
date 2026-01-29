"""Send-to-Remarkable functionality."""

import os
from pathlib import Path

from pyrmapi import RMAPI


class RemarkableError(Exception):
    """Error sending to Remarkable device."""

    pass


def send_to_remarkable(filepath: str, title: str | None = None) -> dict[str, str]:
    """
    Send a PDF file to Remarkable using pyrmapi.

    Args:
        filepath: Path to the PDF file to send
        title: Optional title for the file on reMarkable (defaults to filename)

    Returns:
        dict with status and message

    Raises:
        RemarkableError: If upload fails
    """
    if not Path(filepath).exists():
        raise RemarkableError(f"PDF file not found: {filepath}")

    # Get config path from environment or use default
    config_path = os.environ.get("RMAPI_CONFIG", "/data/.rmapi")

    # Default remote directory for papers
    remote_directory = Path("/papers")

    try:
        # Initialize RMAPI client
        rm = RMAPI(config_path=config_path)

        # Upload the file
        success = rm.upload(
            file_path=Path(filepath),
            remote_directory=remote_directory,
            remote_file_name=title,
        )

        if not success:
            raise RemarkableError("Upload failed - check logs for details")

        return {
            "status": "sent",
            "message": f"Successfully sent to {remote_directory}",
        }

    except Exception as e:
        raise RemarkableError(f"Failed to send to Remarkable: {e}") from e
