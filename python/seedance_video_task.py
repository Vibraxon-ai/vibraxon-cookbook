"""Asynchronous Seedance video generation task template.

Before running, verify your account has Seedance access enabled and confirm
the exact create/poll endpoint paths in:
https://vibraxon.ai/docs/seedance-guide

Install dependency:
    pip install requests
"""

import os
import time
import requests

API_KEY = os.environ["VIBRAXON_API_KEY"]
BASE_URL = os.environ.get("VIBRAXON_BASE_URL", "https://vibraxon.ai/v1").rstrip("/")
SEEDANCE_MODEL = os.environ.get("VIBRAXON_SEEDANCE_MODEL", "YOUR_SEEDANCE_MODEL_ID")
CREATE_PATH = os.environ.get("VIBRAXON_VIDEO_CREATE_PATH", "/videos/generations")
STATUS_PATH_TEMPLATE = os.environ.get("VIBRAXON_VIDEO_STATUS_PATH", "/videos/generations/{task_id}")

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}

def submit_and_poll(prompt: str, poll_interval: int = 5, timeout_seconds: int = 300) -> dict:
    create_resp = requests.post(
        f"{BASE_URL}{CREATE_PATH}",
        headers=headers,
        json={"model": SEEDANCE_MODEL, "prompt": prompt},
        timeout=30,
    )
    create_resp.raise_for_status()
    task = create_resp.json()
    task_id = task.get("id") or task.get("task_id")
    if not task_id:
        raise RuntimeError(f"Unexpected task response: {task}")

    deadline = time.time() + timeout_seconds
    while time.time() < deadline:
        status_resp = requests.get(
            f"{BASE_URL}{STATUS_PATH_TEMPLATE.format(task_id=task_id)}",
            headers=headers,
            timeout=30,
        )
        status_resp.raise_for_status()
        data = status_resp.json()
        status = str(data.get("status", "")).lower()

        if status in {"succeeded", "completed", "done"}:
            return data
        if status in {"failed", "error", "cancelled"}:
            raise RuntimeError(f"Video task failed: {data}")

        time.sleep(poll_interval)

    raise TimeoutError(f"Task {task_id} did not finish within {timeout_seconds}s")

if __name__ == "__main__":
    result = submit_and_poll("Slow aerial pan over a sunlit coastal highway at dawn, cinematic lighting.")
    print(result)
