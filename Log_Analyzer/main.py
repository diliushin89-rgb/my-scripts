def read_logs():
    with open("logs.txt", "r", encoding="utf-8") as file:
        errors_count = 0
        warning_count = 0
        critical_count = 0
        info_count = 0

        for line in file:
            if "ERROR" in line:
                errors_count += 1
            elif "WARNING" in line:
                warning_count += 1
            elif "CRITICAL" in line:
                critical_count += 1
            elif "INFO" in line:
                info_count += 1

        info = {
            "INFO": info_count,
            "ERROR": errors_count,
            "WARNING": warning_count,
            "CRITICAL": critical_count,
        }

        total_summary = sum(info.values())

        print(f"*****LOG ANALYZER — SUMMARY*****")

        for i, k in info.items():
            print(f"{i}: {k}")

        print(f"Всего событий: {total_summary}")

        print("*" * 32)

    with open("report.txt", "w", encoding="utf-8") as report:
        report.write(f"*****LOG ANALYZER — SUMMARY*****\n")

        for name, count in info.items():
            report.write(f"{name}: {count}\n")

        report.write(f"Всего событий: {total_summary}\n")
        report.write("*" * 32 + "\n")

if __name__=="__main__":
    read_logs()