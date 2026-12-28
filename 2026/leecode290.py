pull_ups = {
    "1/2": 6,
    "1/3": [7],
    "1/4": [5, 4, 3, 3, 3],
    "1/5": [[6, 6, 6, 4], [2, 2, 1]],
    "1/6": [[6, 6, 6, 4], [2, 2, 1], [3, 3, 4]],
    "1/7": [3, 3, 3]
}


def calculate_total(data):
    if isinstance(data, int):
        return data
    elif isinstance(data, list):
        return sum(calculate_total(item) for item in data)
    else:
        raise TypeError(f"Invalid data: {data}")


total_pull_ups = 0

for date, reps in pull_ups.items():
    total = calculate_total(reps)
    total_pull_ups += total

    print(f"{date}: {total}")

print("-" * 20)
print("Total pull-ups:", total_pull_ups)
print("Training days:", len(pull_ups))
print("Daily average:", round(total_pull_ups / len(pull_ups), 2))