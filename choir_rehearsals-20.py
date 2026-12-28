# === Stage 20: Скользящее среднее ===
# Project: ChoirRehearsals
import statistics
from collections import defaultdict


def sliding_average(values, window):
    if window <= 0:
        raise ValueError("Размер окна должен быть положительным")
    return [
        statistics.mean(values[i:i + window])
        for i in range(len(values) - window + 1)
    ]


def mean_by_singer(singer_values, window):
    groups = defaultdict(list)
    for singer, value in singer_values:
        groups[singer].append(value)
    results = {}
    for singer, values in groups.items():
        results[singer] = sliding_average(values, window)
    return results


def peak_singers(singer_values, window):
    averages = mean_by_singer(singer_values, window)
    return [
        (singer, average)
        for singer, average in averages.items()
        if average == max(averages.values())
    ]
