"""Contoh kode Python yang mematuhi aturan rules_pep8.dsl."""

__all__ = ["UserAccount", "calculate_total"]

MAX_RETRY = 3
DEFAULT_TIMEOUT = 30


class UserAccount:
    def __init__(self, user_name):
        self.user_name = user_name
        self._balance = 0

    def get_balance(self):
        return self._balance

    def add_items(self, item_count):
        for i in range(item_count):
            _ = i
            self._balance += 10


def calculate_total(price_list):
    total_amount = 0
    for item_price in price_list:
        total_amount += item_price
    return total_amount


def _internal_helper(raw_value):
    return raw_value * 2
