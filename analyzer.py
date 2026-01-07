def analyze_log(file_path):
    error_count = {}

    with open(file_path, "r") as file:
        for line in file:
            if "ERROR" in line:
                error_type = line.strip()
                error_count[error_type] = error_count.get(error_type, 0) + 1

    return error_count


if __name__ == "__main__":
    results = analyze_log("sample.log")
    for error, count in results.items():
        print(f"{error}: {count}")
