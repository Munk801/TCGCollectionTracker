import re
from collections import defaultdict
from collections.abc import Sequence
from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class InventoryEntry:
    snapshot_key: str
    inventory_id: str | None
    game: str | None
    series: str | None
    product_name: str | None
    tcg_product_id: str | None
    tcg_link: str | None
    print_run: str | None
    number_raw: str
    quantity: int | None
    bin_number: str | None
    status: str | None
    unit_price: Decimal | None
    total_value: Decimal | None
    warnings: tuple[str, ...]


@dataclass(frozen=True)
class InventorySnapshot:
    entries: tuple[InventoryEntry, ...]
    warnings: tuple[str, ...]


class InventorySchemaError(ValueError):
    """The sheet cannot be mapped unambiguously to inventory entries."""


_REQUIRED_HEADERS = {"Number", "Product Name", "Status"}
_UNIT_PRICE_HEADER = "Current Price (per unit)"
_RECOGNIZED_HEADERS = _REQUIRED_HEADERS | {
    "Inventory ID",
    "Game",
    "Series",
    "TCG Product ID",
    "TCG Link",
    "Print Run",
    "Bin Number",
    _UNIT_PRICE_HEADER,
    "Total Value",
    "Sold total price",
}
_USD_AMOUNT_PATTERN = re.compile(
    r"-?\$?(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\.[0-9]+)?"
)


def _resolve_inventory_columns(headers: Sequence[str]) -> dict[str, int]:
    columns = {}
    for index, header in enumerate(headers):
        name = header.strip()
        if name not in _RECOGNIZED_HEADERS:
            continue
        if name in columns:
            raise InventorySchemaError(f"Duplicate header: {name}")
        columns[name] = index
    missing = _REQUIRED_HEADERS - columns.keys()
    if missing:
        names = ", ".join(sorted(missing))
        raise InventorySchemaError(f"Missing required headers: {names}")
    return columns


def _is_unused_template_row(cells: dict[str, str], nonblank: int) -> bool:
    # Unused TCG Tracker rows have three defaults and a zero sale formula.
    # Count even unmapped columns so a note or other data keeps the row.
    sold = cells.get("Sold total price", "").strip()
    return (
        nonblank == 4
        and cells.get("Game") == "N/A"
        and cells.get("Bin Number") == "N/A"
        and cells.get("Status") == "N/A"
        and re.fullmatch(r"\$?0(?:\.0+)?", sold) is not None
    )


def _parse_usd_amount(
    cells: dict[str, str], field: str, warnings: list[str]
) -> Decimal | None:
    value = cells.get(field, "").strip()
    if value in ("", "-"):
        return None
    if not _USD_AMOUNT_PATTERN.fullmatch(value):
        warnings.append(f"Invalid {field}: {value!r}")
        return None
    return Decimal(value.replace("$", "").replace(",", ""))


def _parse_quantity(number: str, warnings: list[str]) -> int | None:
    if not number.strip():
        return None
    if number.strip().isdecimal():
        try:
            return int(number)
        except ValueError:
            # Python limits the number of digits accepted by int().
            warnings.append("Number exceeds the integer conversion limit")
            return None
    warnings.append(f"Invalid Number: {number!r}")
    return None


def _build_inventory_entry(key: str, cells: dict[str, str]) -> InventoryEntry:
    warnings = []
    for field in sorted(_REQUIRED_HEADERS):
        if not cells.get(field, "").strip():
            warnings.append(f"Missing {field}")

    number = cells.get("Number", "")
    quantity = _parse_quantity(number, warnings)
    unit_price = _parse_usd_amount(cells, _UNIT_PRICE_HEADER, warnings)
    total_value = _parse_usd_amount(cells, "Total Value", warnings)
    return InventoryEntry(
        snapshot_key=key,
        inventory_id=cells.get("Inventory ID"),
        game=cells.get("Game"),
        series=cells.get("Series"),
        product_name=cells.get("Product Name"),
        tcg_product_id=cells.get("TCG Product ID"),
        tcg_link=cells.get("TCG Link"),
        print_run=cells.get("Print Run"),
        number_raw=number,
        quantity=quantity,
        bin_number=cells.get("Bin Number"),
        status=cells.get("Status"),
        unit_price=unit_price,
        total_value=total_value,
        warnings=tuple(warnings),
    )


def read_inventory(rows: Sequence[Sequence[str]]) -> InventorySnapshot:
    """Interpret a worksheet including its header, without performing I/O."""
    columns = _resolve_inventory_columns(rows[0] if rows else ())
    entries = []
    by_id: dict[str, list[str]] = defaultdict(list)
    for row_number, row in enumerate(rows[1:], start=2):
        nonblank = sum(bool(value.strip()) for value in row)
        if not nonblank:
            continue
        cells = {
            name: row[i]
            for name, i in columns.items()
            if i < len(row) and (name == "Number" or row[i].strip())
        }
        if _is_unused_template_row(cells, nonblank):
            continue
        entry = _build_inventory_entry(f"row-{row_number}", cells)
        entries.append(entry)
        if entry.inventory_id:
            by_id[entry.inventory_id].append(entry.snapshot_key)

    warnings = tuple(
        f"Duplicate Inventory ID {identifier!r}: {', '.join(keys)}"
        for identifier, keys in by_id.items()
        if len(keys) > 1
    )
    return InventorySnapshot(entries=tuple(entries), warnings=warnings)
