from pathlib import Path
import sys
from collections import Counter

def parse_cli_args():
    if len(sys.argv) < 2:
        print("Використання: python main.py <шлях_до_логу> [level]")
        return None

    file_path = Path(sys.argv[1])
    arg = None
    if len(sys.argv) >= 3:
        arg = sys.argv[2].lower()

    if not file_path.exists():
        print(f"Файл {file_path} не існує.")
        return None

    return file_path, arg


def parse_log_line(line: str):
    line = line.strip()
    if not line:
        return None
    parts = line.split(" ", 3)
    if len(parts) < 4:
        return None
    date, time, level, message = parts[0], parts[1], parts[2], parts[3]
    return date, time, level, message


def load_logs(file_path: Path):
    with file_path.open("r", encoding="utf-8") as file:
        for line in file:
            parsed = parse_log_line(line)
            if parsed is not None:
                yield parsed

def filter_logs_by_level(logs: list, level: str) -> list:
    level = level.lower()
    return [log for log in logs if log[2].lower() == level]

def count_logs_by_level(logs: list) -> dict:
    return Counter(log[2].upper() for log in logs)

def main():
    parsed = parse_cli_args()
    if not parsed:
        return

    file_path, arg = parsed
    logs = list(load_logs(file_path))

    if arg:
        filtered = filter_logs_by_level(logs, arg)
        if not filtered:
            print(f"Нічого не знайдено для рівня '{arg}'.")
            return
        for date, time, level, message in filtered:
            print(f"{date} {time} {level} {message}")
    else:
        counts = count_logs_by_level(logs)
        if not counts:
            print("Лог порожній або не вдалося розпарсити жодного рядка.")
            return
        for level, count in counts.items():
            print(f"{level}: {count}")


if __name__ == "__main__":
    main()