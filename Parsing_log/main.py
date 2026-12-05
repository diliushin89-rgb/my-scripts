import re

def read_logs():
    ip_count = {}

    with open("auth.log", "r", encoding="utf-8") as file:
        for line in file:
            if "Failed password" in line:
                ips = re.findall(r"\d+\.\d+\.\d+\.\d+", line)

                for ip in ips:
                    if ip in ip_count:
                        ip_count[ip] += 1
                    else:
                        ip_count[ip] = 1
    print("Статистика неудачных авторизаций:")

    for ip, count in ip_count.items():
        print(f"{ip} - {count} раз(а)")

if __name__=="__main__":
    read_logs()