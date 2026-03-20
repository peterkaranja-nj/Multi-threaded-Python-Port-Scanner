from datetime import datetime

COMMON_PORTS = {
    22: "SSH",
    80: "HTTP",
    443: "HTTPS"
}

def display_result(port, banner):
    service = COMMON_PORTS.get(port, "Unknown")

    if banner:
        message = f"[OPEN] {port} ({service}) → {banner}"
    else:
        message = f"[OPEN] {port} ({service}) → No banner"

    print(message)

    #UTF-8 encoding
    with open("results.txt", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} - {message}\n")