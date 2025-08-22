import os, requests
SUPABASE_URL = os.getenv("SUPABASE_URL")  # e.g. https://xyz.supabase.co
SERVICE_KEY  = os.getenv("SUPABASE_SERVICE_KEY")

def _url(table: str) -> str: return f"{SUPABASE_URL}/rest/v1/{table}"
def _hdr():
    return {"apikey": SERVICE_KEY, "Authorization": f"Bearer {SERVICE_KEY}",
            "Content-Type": "application/json", "Prefer": "return=representation"}

def insert(table: str, json_body: dict):
    r = requests.post(_url(table), headers=_hdr(), json=json_body); r.raise_for_status(); return r.json()
def select(table: str, query: str):
    r = requests.get(_url(table)+query, headers=_hdr()); r.raise_for_status(); return r.json()