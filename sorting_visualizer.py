import time
import random
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# ============================================================
# 1. SIRALAMA ALGORİTMALARI
# ============================================================

def bubble_sort(arr):
    a = arr.copy()
    n = len(a)
    for i in range(n):
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

def selection_sort(arr):
    a = arr.copy()
    n = len(a)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]
    return a

def insertion_sort(arr):
    a = arr.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def merge_sort(arr):
    a = arr.copy()
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left  = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def quick_sort(arr):
    a = arr.copy()
    _quick_sort(a, 0, len(a) - 1)
    return a

def _quick_sort(a, low, high):
    if low < high:
        pi = partition(a, low, high)
        _quick_sort(a, low, pi - 1)
        _quick_sort(a, pi + 1, high)

def partition(a, low, high):
    pivot = a[high]
    i = low - 1
    for j in range(low, high):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[high] = a[high], a[i + 1]
    return i + 1

def heap_sort(arr):
    a = arr.copy()
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        heapify(a, n, i)
    for i in range(n - 1, 0, -1):
        a[0], a[i] = a[i], a[0]
        heapify(a, i, 0)
    return a

def heapify(a, n, i):
    largest = i
    l, r = 2 * i + 1, 2 * i + 2
    if l < n and a[l] > a[largest]: largest = l
    if r < n and a[r] > a[largest]: largest = r
    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        heapify(a, n, largest)

# ============================================================
# 2. PERFORMANS ÖLÇÜMÜ
# ============================================================

algorithms = {
    "Bubble Sort":    bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort":     merge_sort,
    "Quick Sort":     quick_sort,
    "Heap Sort":      heap_sort,
}

sizes = [100, 250, 500, 750, 1000, 1500, 2000]
results = {name: [] for name in algorithms}

print("⏱️  Performans ölçümü başlıyor...\n")
print(f"{'Algoritma':<18}", end="")
for s in sizes:
    print(f"{s:>8}", end="")
print(" (ms)")
print("-" * 80)

for name, func in algorithms.items():
    print(f"{name:<18}", end="", flush=True)
    for size in sizes:
        arr = [random.randint(1, 10000) for _ in range(size)]
        start = time.perf_counter()
        func(arr)
        elapsed = (time.perf_counter() - start) * 1000
        results[name].append(round(elapsed, 2))
        print(f"{elapsed:>8.2f}", end="", flush=True)
    print()

# ============================================================
# 3. GÖRSELLEŞTİRME
# ============================================================

COLORS = {
    "Bubble Sort":    "#EF4444",
    "Selection Sort": "#F97316",
    "Insertion Sort": "#EAB308",
    "Merge Sort":     "#22C55E",
    "Quick Sort":     "#2563EB",
    "Heap Sort":      "#8B5CF6",
}

fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle("Sıralama Algoritmaları Performans Analizi — Fatih Barutcu",
             fontsize=14, fontweight="bold", y=1.02)

# --- Panel 1: Tüm algoritmalar ---
ax1 = axes[0]
for name, times in results.items():
    ax1.plot(sizes, times, marker="o", label=name, color=COLORS[name], linewidth=2)
ax1.set_title("Tüm Algoritmalar")
ax1.set_xlabel("Dizi Boyutu")
ax1.set_ylabel("Süre (ms)")
ax1.legend(fontsize=8)
ax1.grid(True, alpha=0.3)

# --- Panel 2: Hızlı algoritmalar (O(n log n)) ---
ax2 = axes[1]
fast = ["Merge Sort", "Quick Sort", "Heap Sort"]
for name in fast:
    ax2.plot(sizes, results[name], marker="o", label=name, color=COLORS[name], linewidth=2)
ax2.set_title("Hızlı Algoritmalar — O(n log n)")
ax2.set_xlabel("Dizi Boyutu")
ax2.set_ylabel("Süre (ms)")
ax2.legend()
ax2.grid(True, alpha=0.3)

# --- Panel 3: n=2000 için bar chart ---
ax3 = axes[2]
names  = list(algorithms.keys())
times  = [results[n][-1] for n in names]
colors = [COLORS[n] for n in names]
bars   = ax3.bar(range(len(names)), times, color=colors, edgecolor="white", linewidth=0.5)
ax3.set_xticks(range(len(names)))
ax3.set_xticklabels([n.replace(" ", "\n") for n in names], fontsize=8)
ax3.set_title("n=2000 Karşılaştırması")
ax3.set_ylabel("Süre (ms)")
ax3.grid(True, alpha=0.3, axis="y")
for bar, t in zip(bars, times):
    ax3.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
             f"{t:.1f}", ha="center", va="bottom", fontsize=8)

plt.tight_layout()
plt.savefig("sorting_results.png", dpi=150, bbox_inches="tight")
plt.show()

print("\n✅ Grafik kaydedildi: sorting_results.png")

# ============================================================
# 4. ÖZET RAPOR
# ============================================================
print("\n📊 ÖZET RAPOR (n=2000)")
print("-" * 40)
sorted_results = sorted(results.items(), key=lambda x: x[1][-1])
for i, (name, times) in enumerate(sorted_results, 1):
    print(f"{i}. {name:<18} {times[-1]:>8.2f} ms")
