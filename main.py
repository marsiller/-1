import os
import random as rd
import json as js
import time as tm
import matplotlib.pyplot as plt


DATA_FILE = "kmp_datasets_ready.json"


def prefix_function(pattern):

    prefix = [0] * len(pattern)
    iterations = 0
    j = 0

    for i in range(1, len(pattern)):

        while j > 0 and pattern[i] != pattern[j]:
            j = prefix[j - 1]
            iterations += 1

        if pattern[i] == pattern[j]:
            j += 1

        prefix[i] = j
        iterations += 1

    return prefix, iterations


def kmp_search(text, pattern):

    prefix, prefix_iterations = prefix_function(pattern)
    iterations = prefix_iterations
    positions = []
    j = 0

    for i in range(len(text)):

        while j > 0 and text[i] != pattern[j]:
            j = prefix[j - 1]
            iterations += 1

        if text[i] == pattern[j]:
            j += 1

        if j == len(pattern):
            positions.append(i - len(pattern) + 1)
            j = prefix[j - 1]

        iterations += 1

    return positions, iterations


def generate_datasets():

    sizes = [100 + i * 100 for i in range(100)]
    datasets = []

    for size in sizes:

        pattern_size = max(5, size // 10)
        text = "".join(rd.choice("abcd") for _ in range(size))
        pattern = "".join(rd.choice("abcd") for _ in range(pattern_size))

        datasets.append(
            {
                "text": text,
                "pattern": pattern
            }
        )

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        js.dump(datasets, file, ensure_ascii=False, indent=2)

    print("Файл с данными создан")


def load_datasets():

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        datasets = js.load(file)

    return datasets


def run_experiment(datasets):

    sizes = []
    times = []
    iterations_list = []

    for dataset in datasets:

        text = dataset["text"]
        pattern = dataset["pattern"]
        total_time = 0

        for _ in range(5):
            start = tm.perf_counter()
            _, iterations = kmp_search(text, pattern)
            end = tm.perf_counter()
            total_time += end - start

        avg_time = total_time / 5

        sizes.append(len(text))
        times.append(avg_time)
        iterations_list.append(iterations)

    return sizes, times, iterations_list


def plot_results(sizes, times, iterations):

    plt.figure()
    plt.plot(sizes, times)
    plt.xlabel("Размер текста")
    plt.ylabel("Время (сек)")
    plt.title("КМП: время работы")
    plt.grid()

    plt.figure()
    plt.plot(sizes, iterations)
    plt.xlabel("Размер текста")
    plt.ylabel("Количество итераций")
    plt.title("КМП: количество итераций")
    plt.grid()

    plt.show()


def main():

    if not os.path.exists(DATA_FILE):
        generate_datasets()

    datasets = load_datasets()

    sizes, times, iterations = run_experiment(datasets)

    plot_results(sizes, times, iterations)


if __name__ == "__main__":
    main()