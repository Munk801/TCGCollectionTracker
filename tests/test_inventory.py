from decimal import Decimal

import pytest

from inventory import InventorySchemaError, read_inventory


@pytest.mark.parametrize(
    ("headers", "field"),
    [
        (["Number", "Product Name"], "Status"),
        (["Product Name", "Number", "Status", " Number "], "Number"),
        (["Product Name", "Number", "Status", "Game", "Game"], "Game"),
    ],
)
def test_bad_headers_are_not_an_empty_collection(
    headers: list[str], field: str
) -> None:
    with pytest.raises(InventorySchemaError, match=field):
        read_inventory([headers])


def test_valid_headers_without_entries_are_an_empty_collection() -> None:
    snapshot = read_inventory([["Status", "Product Name", "Number"]])
    assert snapshot.entries == ()


def test_reordered_legacy_rows_keep_identity_and_source_values() -> None:
    snapshot = read_inventory(
        [
            [
                "Status",
                "TCG Product ID",
                "Number",
                "Product Name",
                "Print Run",
            ],
            ["eBay", "00123", "5", "Sample", "First"],
            [],
            [" HOLD ", "00123", "0", "Sample"],
        ]
    )

    first, second = snapshot.entries
    assert (first.snapshot_key, second.snapshot_key) == ("row-2", "row-4")
    assert first.inventory_id is second.inventory_id is None
    assert first.tcg_product_id == second.tcg_product_id == "00123"
    assert (first.status, first.quantity, first.print_run) == (
        "eBay",
        5,
        "First",
    )
    assert (second.status, second.quantity) == (" HOLD ", 0)
    assert not snapshot.warnings


def test_duplicate_inventory_ids_warn_without_merging_entries() -> None:
    snapshot = read_inventory(
        [
            ["Product Name", "Number", "Status", "Inventory ID"],
            ["Sample", "1", "Listed", "inv-7"],
            ["Other", "2", "HOLD", "inv-7"],
        ]
    )

    assert [row.inventory_id for row in snapshot.entries] == ["inv-7", "inv-7"]
    assert any("inv-7" in warning for warning in snapshot.warnings)


def test_incomplete_row_keeps_catalog_id_and_field_warnings() -> None:
    snapshot = read_inventory(
        [
            ["Number", "TCG Product ID", "Product Name", "Status"],
            ["abc", "123"],
        ]
    )

    (entry,) = snapshot.entries
    assert entry.tcg_product_id == "123"
    assert entry.product_name is entry.status is entry.quantity is None
    assert entry.number_raw == "abc"
    for field in ("Product Name", "Number", "Status"):
        assert any(field in warning for warning in entry.warnings)


def test_prices_keep_missing_zero_and_sheet_total_distinct() -> None:
    snapshot = read_inventory(
        [
            [
                "Product Name",
                "Number",
                "Status",
                "Current Price (per unit)",
                "Total Value",
            ],
            ["Box", "1", "Listed", "-", "$0.00"],
            ["Pack", "1", "SOLD", "$0.00", ""],
            ["Card", "2", "HOLD", "$1,234.50", "$1,000.00"],
            ["Case", "1", "HOLD", "$1,23", "#REF!"],
        ]
    )

    box, pack, card, case = snapshot.entries
    assert box.unit_price is None and box.total_value == Decimal("0")
    assert pack.unit_price == Decimal("0") and pack.total_value is None
    assert card.unit_price == Decimal("1234.50")
    assert card.total_value == Decimal("1000.00")
    assert case.unit_price is case.total_value is None
    assert any("Current Price" in warning for warning in case.warnings)
    assert any("Total Value" in warning for warning in case.warnings)


def test_only_unused_template_rows_are_skipped() -> None:
    snapshot = read_inventory(
        [
            [
                "Product Name",
                "Number",
                "Status",
                "Game",
                "Bin Number",
                "Sold total price ",
                "Notes",
            ],
            ["", "", "N/A", "N/A", "N/A", "$0.00"],
            ["", "", "N/A", "N/A", "N/A", "0", "Needs identification"],
            ["Card", "1", "N/A", "N/A", "N/A", "0"],
        ]
    )

    incomplete, card = snapshot.entries
    assert incomplete.snapshot_key == "row-3"
    assert any("Number" in warning for warning in incomplete.warnings)
    assert (card.product_name, card.status) == ("Card", "N/A")
