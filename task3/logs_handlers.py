import re

log_patterns = {
    "date": r"\d{4}-\d{2}-\d{2}",
    "time": r"\d{2}:\d{2}:\d{2}",
    "level": r"[A-Z]+",
    "message": r"[A-Z][a-z]+.*$",
}

def build_log_pattern():
    return (
        rf"^(?P<date>{log_patterns['date']})\s+"
        rf"(?P<time>{log_patterns['time']})\s+"
        rf"(?P<level>{log_patterns['level']})\s+"
        rf"(?P<message>{log_patterns['message']})"
        )

def parse_log_line(line: str) -> dict:
    cleaned_line = line.strip()
    pattern = build_log_pattern()
    match = re.search(pattern, cleaned_line)

    if match:
        return {
            "date": match.group("date"),
            "time": match.group("time"),
            "level": match.group("level"),
            "message": match.group("message")
        }

    return {}

def load_logs(file_path: str) -> list:
    try:
         with open(file_path, "r", encoding="utf8") as file:
             logs = file.readlines()
             if not logs:
                print("logs file is empty!")
                return []
             
             parsed_logs = [parse_log_line(log) for log in logs]
             return parsed_logs
    except FileNotFoundError:
        print("File not found!")
        return []

def filter_logs_by_level(logs: list, level: str) -> list:
    return list(filter(lambda log: log["level"] == level, logs))

def count_logs_by_level(logs: list) -> dict:
    result = {}

    for log in logs:
        level = log["level"]

        if level in result:
            result[level] += 1
        else:
            result[level] = 1 
            
    return result

def create_log_counts_table_row(first_column_content: str, second_column_content: str) -> str:
    horizontal_separator = " | "
    return f"{first_column_content}{horizontal_separator}{second_column_content}\n"

def fill_content_with_spaces(sousce_str: str, target_length: int) -> str:
    diff = target_length - len(sousce_str)
    return f"{sousce_str}{diff * " "}"

def display_log_counts(counts: dict):
    level_text = "Рівень логування"
    level_quantity_text = "Кількість"
    first_column_length = len(level_text)
    second_column_length = len(level_quantity_text)

    header = create_log_counts_table_row(level_text, level_quantity_text)
    vertical_separator = create_log_counts_table_row(first_column_length * "-", second_column_length * "-")

    log_counts_table = header + vertical_separator

    for log_level, log_level_count in counts.items():
        first_column_content = fill_content_with_spaces(log_level, first_column_length)
        second_column_content = fill_content_with_spaces(str(log_level_count), first_column_length)
        new_row = create_log_counts_table_row(first_column_content, second_column_content)

        log_counts_table += new_row

    print(log_counts_table)

def display_level_logs(level: str, level_logs: list):
    details = f"Деталі логів для рівня {level}:"

    for log in level_logs:
        formated_log_string = f"\n{log["date"]} {log["time"]} - {log["message"]}"
        details += formated_log_string

    print(details)