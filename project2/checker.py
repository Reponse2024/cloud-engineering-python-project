import time
import requests


def check_server(url):
    retries = 2
    timeout_seconds = 3

    for attempt in range(retries + 1):
        try:
            start_time = time.time()
            response = requests.get(url, timeout=timeout_seconds)
            elapsed_ms = int((time.time() - start_time) * 1000)

            status_code = response.status_code

            if 200 <= status_code < 300:
                try:
                    json_data = response.json()
                    if "status" in json_data and json_data["status"] != "ok":
                        return {"url": url, "status": "UNHEALTHY_BODY", "code": status_code, "time": elapsed_ms}
                except ValueError:
                    pass

                return {"url": url, "status": "OK", "code": status_code, "time": elapsed_ms}
            
            else:
                return {"url": url, "status": "DOWN", "code": status_code, "time": elapsed_ms}

        except requests.exceptions.Timeout:
            if attempt == retries:
                return {"url": url, "status": "TIMEOUT", "code": None, "time": None}
        except requests.exceptions.RequestException:
            if attempt == retries:
                return {"url": url, "status": "DOWN", "code": None, "time": None}
        
        time.sleep(0.5)