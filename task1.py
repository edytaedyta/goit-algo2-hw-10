import random
import time
import matplotlib.pyplot as plt

def randomized_quick_sort(arr):
    if len(arr) <= 1:
        return arr
    # Kluczowy element - losowy wybór pivota (elementu dzielącego).
    pivot = random.choice(arr)
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return randomized_quick_sort(left) + middle + randomized_quick_sort(right)

def deterministic_quick_sort(arr):
    if len(arr) <= 1:
        return arr
    #  Wybór środkowego elementu jako pivota w wersji deterministycznej.
    pivot = arr[len(arr)//2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return deterministic_quick_sort(left) + middle + deterministic_quick_sort(right)

#  Funkcja pomocnicza do mierzenia czasu wykonania sortowania.
def measure_time(sort_func, arr):
    start_time = time.time()
    sort_func(arr.copy()) # Używamy kopii, aby nie modyfikować oryginalnej tablicy.
    end_time = time.time()
    return end_time - start_time

#  Główna pętla programu: testowanie algorytmów dla różnych rozmiarów tablic.
sizes = [10000, 50000, 100000, 500000]
results = {'randomized': [], 'deterministic': []}

for size in sizes:
    arr = [random.randint(0, 100000) for _ in range(size)]
    
    #  Obliczanie średniego czasu z 5 prób dla większej dokładności wyników.
    random_times = []
    for _ in range(5):
        random_times.append(measure_time(randomized_quick_sort, arr))
    avg_random = sum(random_times) / len(random_times)
    results['randomized'].append(avg_random)
    
    
    deterministic_times = []
    for _ in range(5):
        deterministic_times.append(measure_time(deterministic_quick_sort, arr))
    avg_deterministic = sum(deterministic_times) / len(deterministic_times)
    results['deterministic'].append(avg_deterministic)
    
    print(f"Array size: {size}")
    print(f"    Randomized QuickSort: {avg_random:.4f} seconds")
    print(f"    Deterministic QuickSort: {avg_deterministic:.4f} seconds")
    print()


plt.figure(figsize=(10, 6))
plt.plot(sizes, results['randomized'], marker='o', label='Randomized QuickSort')
plt.plot(sizes, results['deterministic'], marker='o', label='Deterministic QuickSort')
plt.xlabel('Array Size')
plt.ylabel('Average Execution Time (seconds)')
plt.title('Comparison of QuickSort Algorithms')
plt.legend()
plt.grid(True)
plt.savefig('quicksort_comparison.png')
plt.show()