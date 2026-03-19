import subprocess
import time

APP_LABEL = "app=log-app"

def get_pods():
    try:
        result = subprocess.check_output(
            ["kubectl", "get", "pods", "-l", APP_LABEL, "-o", "jsonpath={.items[*].metadata.name}"]
        )
        return result.decode().split()
    except:
        return []

def check_logs(pod):
    try:
        logs = subprocess.check_output(["kubectl", "logs", pod])
        return logs.decode()
    except:
        return ""

def delete_pod(pod):
    try:
        print(f"Deleting pod: {pod}")
        subprocess.run(["kubectl", "delete", "pod", pod])
    except:
        pass

while True:
    pods = get_pods()

    for pod in pods:
        logs = check_logs(pod)

        if "ERROR" in logs:
            print(f"Error found in {pod}")
            delete_pod(pod)

    time.sleep(10)