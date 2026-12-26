import csv
from collections.abc import Iterator
from pathlib import Path
from unittest.mock import Mock, patch
from urllib.parse import unquote

import gspread
import pytest

from inventory.sheets import WorksheetConfig, read_worksheet


@pytest.fixture
def rows() -> list[list[str]]:
    path = Path(__file__).parent / "fixtures" / "inventory.csv"
    with path.open(encoding="utf-8", newline="") as source:
        return list(csv.reader(source))


@pytest.fixture
def offline_sheets(rows: list[list[str]]) -> Iterator[None]:
    # Use the real gspread client with a transport that only supports GET.
    def get(url, **kwargs):
        url = unquote(url)
        if url.endswith("/spreadsheets/test-key"):
            payload = {
                "properties": {"title": "TCG track"},
                "sheets": [
                    {"properties": {"sheetId": 1, "title": "Other"}},
                    {"properties": {"sheetId": 0, "title": "TCG Tracker"}},
                ],
            }
        elif url.endswith("/spreadsheets/test-key/values/'TCG Tracker'"):
            payload = {
                "range": "'TCG Tracker'!A1:L10",
                "majorDimension": "ROWS",
                "values": rows,
            }
        elif url.endswith("/drive/v3/files"):
            payload = {"files": [{"id": "test-key", "name": "TCG track"}]}
        else:
            pytest.fail(f"Unexpected read: {url}")
        response = Mock(ok=True)
        response.json.return_value = payload
        return response

    session = Mock(spec=["get"])
    session.get.side_effect = get
    client = gspread.Client(auth=None, session=session)
    with patch("gspread.service_account", return_value=client) as authorize:
        yield
        scopes = authorize.call_args.kwargs["scopes"]
        assert scopes and all(scope.endswith(".readonly") for scope in scopes)


@pytest.mark.usefixtures("offline_sheets")
def test_reads_raw_rows_by_gid_read_only(rows: list[list[str]]) -> None:
    config = WorksheetConfig("test-key", worksheet_id=0)

    assert read_worksheet(config) == rows


@pytest.mark.usefixtures("offline_sheets")
def test_legacy_index_is_a_position_not_a_gid(rows: list[list[str]]) -> None:
    config = WorksheetConfig(
        "TCG track", spreadsheet_kind="title", legacy_index=1
    )

    assert read_worksheet(config) == rows


@pytest.mark.usefixtures("offline_sheets")
def test_missing_gid_does_not_fall_back_to_another_tab() -> None:
    with pytest.raises(gspread.WorksheetNotFound):
        read_worksheet(WorksheetConfig("test-key", worksheet_id=42))


@pytest.mark.parametrize(
    "selectors",
    [{}, {"worksheet_id": 0, "legacy_index": 1}, {"legacy_index": -1}],
)
def test_rejects_unsafe_worksheet_selection(selectors: dict[str, int]) -> None:
    with pytest.raises(ValueError):
        WorksheetConfig("test-key", **selectors)
