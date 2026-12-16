"""0/1 Sırt Çantası (Knapsack) problemi için veri modelleri ve çözüm algoritmaları."""

import random
import sys


MAX_BRUTE_FORCE_N = 25
MAX_BACKTRACKING_N = 50


class Item:
    def __init__(self, item_id, weight, value, name=""):
        self.item_id = item_id
        self.weight = weight
        self.value = value
        self.name = name

    def ratio(self):
        return self.value / self.weight

    def __repr__(self):
        return f"Item(id={self.item_id}, w={self.weight}, v={self.value})"


def generate_items(n, input_type="uncorrelated", seed=None):
    """İlişkisiz veya güçlü ilişkili (v = w + 10) rastgele nesne listesi üretir."""
    rng = random.Random(seed)
    items = []
    for i in range(n):
        weight = rng.randint(1, 100)
        if input_type == "uncorrelated":
            value = rng.randint(1, 1000)
        elif input_type == "strongly_correlated":
            value = weight + 10
        else:
            raise ValueError(f"Geçersiz girdi türü: {input_type}")
        items.append(Item(i, weight, value, f"Nesne-{i + 1}"))
    return items


def brute_force(items, capacity):
    """Tüm 2^n alt kümeyi deneyerek kesin en iyi çözümü bulur."""
    n = len(items)
    if n > MAX_BRUTE_FORCE_N:
        raise ValueError(f"Kaba kuvvet üst sınırı n <= {MAX_BRUTE_FORCE_N}")

    weights = [item.weight for item in items]
    values = [item.value for item in items]

    current_choice = [False] * n
    best_choice = [False] * n
    best_value = 0

    def try_all(index, current_weight, current_value):
        nonlocal best_value, best_choice

        if index == n:
            if current_weight <= capacity and current_value > best_value:
                best_value = current_value
                best_choice = current_choice.copy()
            return

        current_choice[index] = False
        try_all(index + 1, current_weight, current_value)

        current_choice[index] = True
        try_all(index + 1, current_weight + weights[index], current_value + values[index])
        current_choice[index] = False

    try_all(0, 0, 0)
    selected_ids = [items[i].item_id for i in range(n) if best_choice[i]]
    return best_value, selected_ids


def greedy(items, capacity):
    """Değer/ağırlık oranına göre azalan sırayla açgözlü seçim yapar."""
    sorted_items = sorted(items, key=lambda item: (item.ratio(), item.value), reverse=True)

    total_weight = 0
    total_value = 0
    selected_ids = []

    for item in sorted_items:
        if total_weight + item.weight <= capacity:
            total_weight += item.weight
            total_value += item.value
            selected_ids.append(item.item_id)

    selected_ids.sort()
    return total_value, selected_ids


def backtracking(items, capacity):
    """Kesirli sırt çantası üst sınırı ile budama yaparak en iyi çözümü bulur."""
    n = len(items)
    if n > MAX_BACKTRACKING_N:
        raise ValueError(f"Geri izleme üst sınırı n <= {MAX_BACKTRACKING_N}")

    sorted_items = sorted(items, key=lambda item: (item.ratio(), item.value), reverse=True)
    weights = [item.weight for item in sorted_items]
    values = [item.value for item in sorted_items]

    current_choice = [False] * n
    best_choice = [False] * n
    best_value = 0

    def upper_bound(start_index, current_weight, current_value):
        remaining = capacity - current_weight
        bound = current_value
        j = start_index

        while j < n and weights[j] <= remaining:
            remaining -= weights[j]
            bound += values[j]
            j += 1

        # Tamsayı değerler için aşağı yuvarlanmış kesirli üst sınır
        if j < n and remaining > 0:
            bound += (values[j] * remaining) // weights[j]

        return bound

    def search(index, current_weight, current_value):
        nonlocal best_value, best_choice

        if current_value > best_value:
            best_value = current_value
            best_choice = current_choice.copy()

        if index == n or upper_bound(index, current_weight, current_value) <= best_value:
            return

        if current_weight + weights[index] <= capacity:
            current_choice[index] = True
            search(index + 1, current_weight + weights[index], current_value + values[index])
            current_choice[index] = False

        if upper_bound(index + 1, current_weight, current_value) > best_value:
            search(index + 1, current_weight, current_value)

    search(0, 0, 0)
    selected_ids = sorted(sorted_items[i].item_id for i in range(n) if best_choice[i])
    return best_value, selected_ids


def dp_memoization(items, capacity):
    """Yukarıdan aşağı belleklemeli (memoization) dinamik programlama çözümü."""
    n = len(items)
    if n == 0 or capacity == 0:
        return 0, []

    if sys.getrecursionlimit() < n + 500:
        sys.setrecursionlimit(n + 500)

    weights = [item.weight for item in items]
    values = [item.value for item in items]
    memo = [[-1] * (capacity + 1) for _ in range(n)]

    def solve(index, remaining):
        if index == n or remaining == 0:
            return 0
        if memo[index][remaining] != -1:
            return memo[index][remaining]

        best = solve(index + 1, remaining)
        if weights[index] <= remaining:
            take = values[index] + solve(index + 1, remaining - weights[index])
            if take > best:
                best = take

        memo[index][remaining] = best
        return best

    max_value = solve(0, capacity)

    selected_ids = []
    remaining = capacity
    for i in range(n):
        if remaining == 0:
            break
        skip_value = 0 if i + 1 == n else memo[i + 1][remaining]
        if memo[i][remaining] != skip_value:
            selected_ids.append(items[i].item_id)
            remaining -= weights[i]

    return max_value, selected_ids


def dp_tabulation(items, capacity):
    """Aşağıdan yukarı tablolu (tabulation) dinamik programlama çözümü."""
    n = len(items)
    if n == 0 or capacity == 0:
        return 0, []

    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        w_i = items[i - 1].weight
        v_i = items[i - 1].value
        prev_row = dp[i - 1]
        curr_row = dp[i]

        if w_i > capacity:
            curr_row[:] = prev_row
            continue

        curr_row[:w_i] = prev_row[:w_i]
        for w in range(w_i, capacity + 1):
            skip_value = prev_row[w]
            take_value = v_i + prev_row[w - w_i]
            curr_row[w] = take_value if take_value > skip_value else skip_value

    max_value = dp[n][capacity]

    selected_ids = []
    remaining = capacity
    for i in range(n, 0, -1):
        if dp[i][remaining] != dp[i - 1][remaining]:
            selected_ids.append(items[i - 1].item_id)
            remaining -= items[i - 1].weight

    selected_ids.reverse()
    return max_value, selected_ids
