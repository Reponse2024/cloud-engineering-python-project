from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse
import sys
from config import load_servers
from checker import check_server


def send_email_alert(failed_urls):
    print(f"\n[ALERT] Sending notification email... Critical failure detected on: {', '.join(failed_urls)}")


def format_result(result):
    parsed_url = urlparse(result["url"])
    display_name = parsed_url.netloc + parsed_url.path

    if result["status"] == "TIMEOUT":
        return f"{display_name:<30} — TIMEOUT"
    
    if result["status"] == "DOWN":
        return f"{display_name:<30} — DOWN ({result['code']})"
    
    if result["status"] == "UNHEALTHY_BODY":
        return f"{display_name:<30} — UNHEALTHY BODY ({result['code']})"

    slow_flag = " [slow]" if result["time"] > 500 else ""
    return f"{display_name:<30} — OK ({result['code']}) — {result['time']}ms{slow_flag}"


def check_all_servers():
    try:
        urls = load_servers()
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)

    failed_services = []
    
    print("\nStarting server health checks...\n" + "-" * 50)

    with ThreadPoolExecutor(max_workers=5) as executor:
        results = executor.map(check_server, urls)

    for result in results:
        print(format_result(result))
        
        if result["status"] in ["DOWN", "TIMEOUT", "UNHEALTHY_BODY"]:
            parsed_url = urlparse(result["url"])
            failed_services.append(parsed_url.netloc + parsed_url.path)

    print("-" * 50)
    
    if failed_services:
        print(f"Failed services: {', '.join(failed_services)}")
        send_email_alert(failed_services)
    else:
        print("All services are fully operational!")


if __name__ == "__main__":
    check_all_servers()