import sys
from pathlib import Path
from logs_handlers import (
    load_logs,
    count_logs_by_level,
    filter_logs_by_level,
    display_log_counts,
    display_level_logs,
)

def main(path_str, log_level = ""):
    logs_path = Path(path_str)
  
    logs = load_logs(logs_path)
    logs_count = count_logs_by_level(logs)
    display_log_counts(logs_count)

    if log_level:
        normilized_level = log_level.upper()
        filtered_logs = filter_logs_by_level(logs, normilized_level)
        display_level_logs(normilized_level, filtered_logs)   

if __name__ == "__main__":
    # logs_path = "/Users/denyskostenko/Neoversity/Python/goit-pycore-hw-05/logs.txt"
    _ , *rest = sys.argv
    
    if len(rest) == 2:
        main(path_str=rest[0], log_level=rest[1])
    else:
        main(path_str=rest[0])