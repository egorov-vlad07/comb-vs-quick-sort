import time
import random
import statistics

def comb_sort(arr):
    n = len(arr)
    gap = n
    swapped = True
    shrink_factor = 1.3

    while gap > 1 or swapped:
        if gap > 1:
            gap = int(gap / shrink_factor)
            if gap < 1:
                gap = 1

        swapped = False
        for i in range(n - gap):
            if arr[i] > arr[i + gap]:
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
                swapped = True
    return arr


def quick_sort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1

    if low < high:
        k = random.randint(low, high)
        arr[k], arr[high] = arr[high], arr[k]

        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                if i != j:
                    arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        p = i + 1

        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)
    return arr


def py_sort(arr):
    arr.sort()
    return arr


def measure_time(sort_func, data, iterations=1000):
    times = []
    for _ in range(iterations):
        arr = data.copy()
        start = time.perf_counter()
        sort_func(arr)
        end = time.perf_counter()
        times.append((end - start) * 1000)
    return statistics.mean(times)


def verify_sort(sort_func, data):
    arr = data.copy()
    sort_func(arr)
    expected = sorted(data)
    return arr == expected


def generate_random_array(size):
    return [random.randint(0, 1_000_000) for _ in range(size)]


def generate_sorted_array(size):
    return list(range(size))


def generate_reverse_array(size):
    return list(range(size, 0, -1))


def run_experiment():
    sizes = [100, 300, 500, 700, 1000, 1500, 2000, 3000, 5000, 7000, 10000]
    iterations = 1000

    random.seed(42)
    print("=" * 90)
    print("ЭКСПЕРИМЕНТАЛЬНОЕ ИССЛЕДОВАНИЕ АЛГОРИТМОВ СОРТИРОВКИ")
    print("=" * 90)
    print(f"Количество прогонов на каждый размер: {iterations}")
    print(f"Размеры массивов: {sizes}")
    print("=" * 90)

    print("\nПРОВЕРКА КОРРЕКТНОСТИ АЛГОРИТМОВ")
    test_data = generate_random_array(100)
    print(f"Comb Sort корректен: {verify_sort(comb_sort, test_data)}")
    print(f"Quick Sort корректен: {verify_sort(quick_sort, test_data)}")

    data_types = {
        "Случайный массив": generate_random_array,
        "Отсортированный массив": generate_sorted_array,
        "Обратно отсортированный массив": generate_reverse_array,
    }

    results = {}

    for data_name, generator in data_types.items():
        print(f"\n{'=' * 90}")
        print(f"Тестирование: {data_name}")
        print(f"{'=' * 90}")
        print(f"{'Размер':>10} | {'Comb Sort, мс':>15} | {'Quick Sort, мс':>15} | {'PySort, мс':>15}")
        print("-" * 75)

        table = []
        for size in sizes:
            data = generator(size)

            t_comb = measure_time(comb_sort, data, iterations)
            t_quick = measure_time(quick_sort, data, iterations)
            t_py = measure_time(py_sort, data, iterations)

            print(f"{size:>10} | {t_comb:>15.4f} | {t_quick:>15.4f} | {t_py:>15.4f}")
            table.append((size, t_comb, t_quick, t_py))

        results[data_name] = table

if __name__ == "__main__":
    run_experiment()
