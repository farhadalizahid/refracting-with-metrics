"""
Refactored version of legacy_calculator.py

1. DiscountStrategy class hierarchy
2. Discount calculation extracted into methods
3. process_order simplified with early returns
4. Type hints and docstrings added
"""
from abc import ABC, abstractmethod
from typing import Dict, List, Optional

# NOTE: these rates are EXAMPLES. Replace them with the exact numbers
# from legacy_calculator.py so test_correctness.py passes.
ELECTRONICS_RATE = 0.10
CLOTHING_RATE = 0.15
DEFAULT_RATE = 0.05
PREMIUM_BONUS = 0.05
HOLIDAY_BONUS = 0.05

# Discount codes. EXAMPLE values: replace with the ones from legacy_calculator.py
DISCOUNT_CODES: Dict[str, float] = {
    "SUMMER": 0.10,
    "VIP20": 0.20,
}


class DiscountStrategy(ABC):
    """Abstract base class for discount strategies."""

    @abstractmethod
    def calculate_discount(
        self, price: float, customer_type: str, is_holiday: bool
    ) -> float:
        """Return the discounted price for one item."""


class ElectronicsDiscountStrategy(DiscountStrategy):
    """Discount rules for electronics."""

    def calculate_discount(
        self, price: float, customer_type: str, is_holiday: bool
    ) -> float:
        rate = ELECTRONICS_RATE
        if customer_type == "premium":
            rate += PREMIUM_BONUS
        if is_holiday:
            rate += HOLIDAY_BONUS
        return price * (1 - rate)


class ClothingDiscountStrategy(DiscountStrategy):
    """Discount rules for clothing."""

    def calculate_discount(
        self, price: float, customer_type: str, is_holiday: bool
    ) -> float:
        rate = CLOTHING_RATE
        if customer_type == "premium":
            rate += PREMIUM_BONUS
        if is_holiday:
            rate += HOLIDAY_BONUS
        return price * (1 - rate)


class DefaultDiscountStrategy(DiscountStrategy):
    """Discount rules for any other category."""

    def calculate_discount(
        self, price: float, customer_type: str, is_holiday: bool
    ) -> float:
        rate = DEFAULT_RATE
        if customer_type == "premium":
            rate += PREMIUM_BONUS
        if is_holiday:
            rate += HOLIDAY_BONUS
        return price * (1 - rate)


STRATEGIES: Dict[str, DiscountStrategy] = {
    "electronics": ElectronicsDiscountStrategy(),
    "clothing": ClothingDiscountStrategy(),
}


def get_strategy(category: Optional[str]) -> DiscountStrategy:
    """Pick the strategy for a category, falling back to the default."""
    return STRATEGIES.get(category or "", DefaultDiscountStrategy())


def process_order(
    items: List[Dict],
    discount: Optional[str],
    customer_type: str,
    is_holiday: bool,
) -> float:
    """Return the final total for an order.

    Each item is a dict with 'price' and 'category'.
    discount is an optional discount code such as 'SUMMER' or None.
    """
    if not items:
        return 0.0

    total = 0.0
    for item in items:
        strategy = get_strategy(item.get("category"))
        total += strategy.calculate_discount(
            item["price"], customer_type, is_holiday
        )

    code_rate = DISCOUNT_CODES.get(discount, 0.0)
    if code_rate == 0:
        return total
    return total * (1 - code_rate)


# Names used by the tests
calculate_total = process_order
refactored_calc = process_order 
