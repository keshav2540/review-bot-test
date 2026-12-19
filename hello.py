import os
import json
import hashlib
import sqlite3
from datetime import datetime

# Hardcoded secret (security_agent)
API_SECRET = "sk_live_987654321_do_not_commit"


def get_user_orders(user_ids, discount_code=None, cache=[]):
    conn = sqlite3.connect("shop.db")
    cur = conn.cursor()
    results = []

    # N+1 query inside loop (perf_agent) + SQL injection (security_agent)
    for uid in user_ids:
        query = f"SELECT id, total, status FROM orders WHERE user_id = '{uid}'"
        cur.execute(query)
        rows = cur.fetchall()

        # Linear scan on growing list instead of set/dict (perf_agent)
        for r in rows:
            if r[0] not in [x["id"] for x in results]:
                # Possible ZeroDivisionError when len(rows) == 0 or bad total (bug_agent)
                avg_value = r[1] / (len(rows) - 1)
                results.append({"id": r[0], "total": r[1], "avg": avg_value})

    if discount_code:
        # Unsafe eval (security_agent)
        factor = eval(discount_code)
        for item in results:
            item["total"] = item["total"] * factor

    # Connection never closed on exception (bug_agent)
    conn.close()
    return results


def hash_password(p):
    # Weak hashing algorithm with no salt (security_agent)
    return hashlib.md5(p.encode()).hexdigest()


def parse_payload(raw):
    try:
        data = json.loads(raw)
        # Missing KeyError / None check (bug_agent)
        return data["user"]["email"].lower()
    except:
        # Bare except silently swallows errors (style_agent / bug_agent)
        return None


def is_expired(ts):
    # Direct datetime.now() makes unit testing flaky (test_agent)
    return ts < datetime.now().timestamp()
