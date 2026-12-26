from dataclasses import dataclass
from typing import Literal

import gspread
from gspread.auth import DEFAULT_SERVICE_ACCOUNT_FILENAME

from .reader import InventorySnapshot, read_inventory

SHEETS_READ = "https://www.googleapis.com/auth/spreadsheets.readonly"
DRIVE_METADATA_READ = "https://www.googleapis.com/auth/drive.metadata.readonly"


@dataclass(frozen=True)
class WorksheetConfig:
    spreadsheet: str
    worksheet_id: int | None = None
    legacy_index: int | None = None
    spreadsheet_kind: Literal["key", "title"] = "key"
    credentials_file: str = DEFAULT_SERVICE_ACCOUNT_FILENAME

    def __post_init__(self) -> None:
        if not self.spreadsheet.strip():
            raise ValueError("Specify a nonempty spreadsheet key or title.")
        if self.spreadsheet_kind not in ("key", "title"):
            raise ValueError("spreadsheet_kind must be 'key' or 'title'.")
        if (self.worksheet_id is None) == (self.legacy_index is None):
            raise ValueError("Choose either worksheet_id or legacy_index.")
        for value in (self.worksheet_id, self.legacy_index):
            if value is not None and (type(value) is not int or value < 0):
                raise ValueError("Expected a nonnegative ID or index.")


def _resolve_spreadsheet_key_by_title(
    client: gspread.Client, title: str
) -> str:
    # Client.open(title) silently chooses the first file with that name.
    matches = [
        item["id"]
        for item in client.list_spreadsheet_files(title=title)
        if item["name"] == title
    ]
    if not matches:
        raise gspread.SpreadsheetNotFound(title)
    if len(matches) != 1:
        raise ValueError(f"Multiple files named {title!r}; use a key.")
    return matches[0]


def read_worksheet(config: WorksheetConfig) -> list[list[str]]:
    """Read formatted cell strings, preserving the header and row positions."""
    by_title = config.spreadsheet_kind == "title"
    scopes = [SHEETS_READ, DRIVE_METADATA_READ] if by_title else [SHEETS_READ]
    client = gspread.service_account(
        filename=config.credentials_file, scopes=scopes
    )
    key = config.spreadsheet
    if by_title:
        key = _resolve_spreadsheet_key_by_title(client, config.spreadsheet)
    book = client.open_by_key(key)
    if config.worksheet_id is not None:
        sheet = book.get_worksheet_by_id(config.worksheet_id)
    else:
        sheet = book.get_worksheet(config.legacy_index)
    return sheet.get_values()


def load_snapshot(config: WorksheetConfig) -> InventorySnapshot:
    """Read and interpret one worksheet without updating it."""
    return read_inventory(read_worksheet(config))
