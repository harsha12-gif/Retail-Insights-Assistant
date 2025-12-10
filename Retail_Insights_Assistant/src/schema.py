from dataclasses import dataclass, field
from typing import Dict

@dataclass
class RetailSchema:
    """
    Logical schema mapping between business terms and physical columns.
    Adjust this based on your CSV.
    """
    date_col: str = "Date"
    order_id_col: str = "Order ID"
    region_col: str = "ship-state"
    country_col: str = "ship-country"
    city_col: str = "ship-city"
    category_col: str = "Category"
    qty_col: str = "Qty"
    amount_col: str = "Amount"
    status_col: str = "Status"
    channel_col: str = "Sales Channel "
    b2b_col: str = "B2B"
    fulfillment_col: str = "fulfilled-by"

    # Mapping of user-facing terms to column names (for the Language Agent)
    semantic_mapping: Dict[str, str] = field(default_factory=lambda: {
        "date": "Date",
        "order_id": "Order ID",
        "region": "ship-state",
        "state": "ship-state",
        "country": "ship-country",
        "city": "ship-city",
        "category": "Category",
        "quantity": "Qty",
        "qty": "Qty",
        "sales": "Amount",
        "revenue": "Amount",
        "status": "Status",
        "channel": "Sales Channel ",
        "b2b": "B2B",
        "fulfillment": "fulfilled-by",
    })

schema = RetailSchema()
