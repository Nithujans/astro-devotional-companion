"""Provider boundary only. Licence, independent validation and node choice remain open."""

from datetime import datetime
from decimal import Decimal
from typing import Literal, Protocol


class EphemerisProvider(Protocol):
    version: str

    def sidereal_longitude(
        self,
        body: str,
        instant_utc: datetime,
        *,
        ayanamsha: str,
        node: Literal["mean", "true"],
    ) -> Decimal:
        """Return degrees for a timezone-aware UTC instant and explicit conventions."""
        ...
