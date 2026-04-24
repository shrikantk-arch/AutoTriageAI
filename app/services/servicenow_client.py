import base64
import requests
from typing import Dict, List
from ..config import SN_INSTANCE, SN_USERNAME, SN_PASSWORD, SN_TABLE

class ServiceNowClient:
    def __init__(self):
        if not (SN_INSTANCE and SN_USERNAME and SN_PASSWORD):
            self.enabled = False
        else:
            self.enabled = True
        self.base = f"{SN_INSTANCE}/api/now/table/{SN_TABLE}" if SN_INSTANCE else None
        self.auth = (SN_USERNAME, SN_PASSWORD)

    def _headers(self):
        return {"Content-Type": "application/json", "Accept":"application/json"}

    def get_new_incidents(self, query: str = "state=1"):  # state=1 -> New
        if not self.enabled:
            return []
        params = {"sysparm_query": query, "sysparm_limit": 50}
        r = requests.get(self.base, headers=self._headers(), auth=self.auth, params=params, timeout=30)
        r.raise_for_status()
        return r.json().get('result', [])

    def update_incident(self, sys_id: str, payload: Dict):
        if not self.enabled:
            return {"status":"disabled"}
        r = requests.patch(f"{self.base}/{sys_id}", headers=self._headers(), auth=self.auth, json=payload, timeout=30)
        r.raise_for_status()
        return r.json()

    def add_work_note(self, sys_id: str, note: str):
        if not self.enabled:
            return {"status":"disabled"}
        payload = {"work_notes": note}
        return self.update_incident(sys_id, payload)
