from pathlib import Path
from collections import Counter


def read_input():
    input_path = Path(__file__).with_name("input.txt")
    with input_path.open("r", encoding="utf-8") as f:
        lines = f.read().splitlines()
    return lines


if __name__ == '__main__':
    input_txt = read_input()
    freq = Counter(input_txt)
    most_common = freq.most_common()[:-4:-1]
    ids = [int(x) for x,y in most_common]

    result = 1
    for id_ in ids:
        result *= id_

    print(result)
