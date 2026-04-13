import asyncio
import json
import unicodedata
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Literal
from urllib.parse import parse_qs, urlparse

import aiohttp
from readmeai.core.logger import get_logger
from readmeai.utils.file_handler import FileHandler

_logger = get_logger(__name__)

GITHUB_URLS = {
    "icons": "https://raw.githubusercontent.com/Aveek-Saha/GitHub-Profile-Badges/main/data/icons.json",
    "icons_backup": "https://raw.githubusercontent.com/Aveek-Saha/GitHub-Profile-Badges/master/data/icons.json",
}


def extract_logo_name(url: str) -> str:
    """Extract the logo name from the badge URL."""
    pass


def normalize_name(name: str) -> str:
    """Normalize badge key names to lowercase ASCII format."""
    pass


def normalize_unicode(
    text: str, normalization: Literal["NFC", "NFKC", "NFD", "NFKD"] = "NFKD"
) -> str:
    """Decompose unicode characters and remove non-ASCII characters."""
    pass


def transform_badge_data(data: Dict[str, Any]) -> Dict[str, list]:
    """Transform badge data from original format to new format."""
    pass


def merge_badge_data(
    existing_data: Dict[str, list], new_data: Dict[str, list]
) -> Dict[str, list]:
    """
    Merge existing and new badge data, ensuring:
    - All keys are lowercase
    - No duplicate keys exist
    - Preserving unique entries
    """
    pass


async def fetch_json(session: aiohttp.ClientSession, url: str) -> Dict[str, Any]:
    """Fetch JSON data from a URL, handling text/plain responses."""
    pass


async def update_external_data(
    output_path: Path, raw_output_path: Path | None = None
) -> None:
    """Update the shields data from external GitHub repository."""
    pass


if __name__ == "__main__":
    current_date = datetime.today().strftime("%Y%m%d")
    base_path = Path(__file__).parent.parent / "assets" / "badges"
    output_path = base_path / f"shields_{current_date}.json"
    raw_output_path = base_path / f"shields_raw_{current_date}.json"

    try:
        asyncio.run(
            update_external_data(
                output_path=output_path, raw_output_path=raw_output_path
            )
        )
    except KeyboardInterrupt:
        _logger.debug("\nOperation cancelled by user")
    except Exception as e:
        _logger.debug(f"Failed to update badge data: {e}")
        exit(1)
