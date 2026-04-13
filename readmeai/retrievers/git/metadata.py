"""Retrieve metadata of a git repository via the host provider's API."""

from dataclasses import dataclass
from typing import Any

import aiohttp
from readmeai.core.logger import get_logger
from readmeai.retrievers.git.providers import GitURL

_logger = get_logger(__name__)


@dataclass
class RepositoryMetadata:
    """
    Dataclass to store GitHub repository metadata.
    """

    name: str
    full_name: str
    owner: str
    owner_url: str | None
    description: str | None

    # Repository statistics
    stars_count: int
    forks_count: int
    watchers_count: int
    open_issues_count: int

    # Repository details
    default_branch: str
    created_at: str
    updated_at: str
    pushed_at: str
    size_kb: int

    # Repository URLs
    clone_url_http: str
    clone_url_ssh: str
    contributors_url: str | None
    languages_url: str
    issues_url: str | None

    # Programming languages and topics
    language: str | None
    languages: list[str]
    topics: list[str]

    # Additional repository settings
    has_wiki: bool
    has_issues: bool
    has_projects: bool
    is_private: bool
    homepage_url: str | None

    # License information
    license_name: str | None
    license_url: str | None


def _parse_repository_metadata(repo_data: dict) -> RepositoryMetadata:
    """Converts raw repository data from GitHub API into dataclass."""
    pass


async def _load_data_metadata(
    session: aiohttp.ClientSession,
    url: str,
    **kwargs,
) -> dict[str, Any]:
    """Fetches repository metadata from the git host provider."""
    pass


async def fetch_git_repository_metadata(
    session: aiohttp.ClientSession,
    repository: str,
) -> RepositoryMetadata | None:
    """Retrieves GitHub repository metadata and returns a dataclass."""
    pass
