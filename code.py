import sys

def main():
    input_lines = input_lines = [
    "2",
    "4",
    "3 -1 1 10",
    "5",
    "9 -5 -5 -10 10"
]

    results = []
    ptr = 0

    try:
        N = int(input_lines[ptr])
    except (ValueError, IndexError):
        print("-1")
        return

    ptr += 1

    for _ in range(N):
        if ptr >= len(input_lines):
            results.append("-1")
            break

        try:
            X = int(input_lines[ptr])
        except (ValueError, IndexError):
            results.append("-1")
            ptr += 1
            continue

        ptr += 1

        if ptr >= len(input_lines):
            results.append("-1")
            continue

        numbers_line = input_lines[ptr].strip()
        ptr += 1

        try:
            numbers = list(map(int, numbers_line.split()))
        except ValueError:
            results.append("-1")
            continue

        if len(numbers) != X:
            results.append("-1")
            continue

        total = 0
        for num in numbers:
            if num <= 0:
                total += num ** 4
        results.append(str(total))

    print('\n'.join(results))

if __name__ == "__main__":
    main()