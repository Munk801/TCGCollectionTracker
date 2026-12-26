# Collectibles Inventory

The collection includes singles, graded cards, sealed products, and other collectibles. The household tracks what it owns, offers for sale, and sells.

## Language

### Inventory

**Product**:
The collectible being identified, independent of how many copies the household owns.
_Avoid_: Inventory entry, physical copy

**Inventory entry**:
A group of interchangeable units of one product. Differences in condition, grade, variant, acquisition cost, or storage location can warrant separate entries.
_Avoid_: Product, listing

**Inventory ID**:
A permanent identifier for one inventory entry, distinct from a marketplace's catalog identifier.
_Avoid_: Product ID, row number

**Unit**:
One countable instance of an inventory entry, such as a single card or a sealed booster box.
_Avoid_: Product

**Market price**:
An estimate of the current value of one unit, based on a relevant market reference or a manual valuation. A raw card and a graded copy can have different market prices.
_Avoid_: Sale price, asking price

**Manual valuation**:
A market price assigned by the owner in place of an unsuitable or missing market reference.
_Avoid_: Listing price

**Acquisition cost**:
The amount paid to acquire one unit. When unknown, use the manufacturer's suggested retail price (MSRP) as an estimate, or a provisional zero if MSRP is unavailable.
_Avoid_: Market price

### Selling

**Listing**:
An offer to sell one or more units on a marketplace.
_Avoid_: Sale

**Listing price**:
The amount a seller asks for the offered product, which may differ from its market price or eventual sale price.
_Avoid_: Market price, sale price

**Sale**:
A single purchase containing one or more sale line items. Marketplace fees and shipping expenses can apply to the sale as a whole.
_Avoid_: Listing, sold flag

**Sale line item**:
The quantity and price sold from one inventory entry within a sale.
_Avoid_: Sale

**Sale price**:
The agreed selling price before deducting marketplace fees and shipping expenses.
_Avoid_: Net proceeds, listing price

**On-hand quantity**:
The total unsold units of an inventory entry, including listed and reserved units.
_Avoid_: Available to list

**Reserved quantity**:
Unsold units intentionally kept out of listings and sales, such as copies held for a personal collection.
_Avoid_: Listed quantity

**Listed quantity**:
The number of unsold units currently offered for sale.
_Avoid_: Quantity sold

**Available to list**:
On-hand quantity minus listed quantity and reserved quantity.
_Avoid_: Total unsold quantity

**Sold quantity**:
The number of units sold, distinct from the number of sales.
_Avoid_: Order count
