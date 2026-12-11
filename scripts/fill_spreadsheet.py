import json, sys, datetime, openpyxl
data = {r["county"]: r for r in json.load(open(sys.argv[1]))}
path = sys.argv[2]
wb = openpyxl.load_workbook(path)
ws = wb["Counties"]
hdr = {c.value: c.column for c in ws[1]}
def put(row, col, val):
    if val not in (None, ""):
        ws.cell(row=row, column=hdr[col], value=val)
n = 0
for row in range(2, ws.max_row + 1):
    r = data.get(ws.cell(row=row, column=1).value)
    if not r: continue
    put(row, "County seat", r.get("county_seat"))
    put(row, "Population (latest Census estimate)", r.get("population"))
    put(row, "Source URL: court info", r.get("court_info_source"))
    if r.get("judge") or r.get("phone"):
        n += 1
        put(row, "Status", "In progress")
        put(row, "Judge", r.get("judge"))
        put(row, "Phone", r.get("phone"))
        put(row, "Website", r.get("website"))
        put(row, "Last verified", datetime.date.fromisoformat(r.get("last_verified") or "2026-12-11"))
        put(row, "Verified by", "Claude (web research)")
        put(row, "Verification method", "Website only: " + ("Council of Probate Court Judges directory" if r.get("council_url") else r.get("court_info_source","")))
        notes = []
        if r.get("chief_clerk"): notes.append("Chief clerk: " + r["chief_clerk"])
        notes.append("Population and county seat: " + r["population_source"])
        put(row, "Notes", "; ".join(notes))
    else:
        put(row, "Notes", "Population and county seat: " + r["population_source"])
    for k, col in (("legal_organ", "Legal organ"), ("legal_organ_source", "Source URL: legal organ"),
                   ("efile", "E-file notes"), ("efile_source", "Source URL: e-filing"),
                   ("address", "Street address"), ("hours", "Hours")):
        put(row, col, r.get(k))
    c = ws.cell(row=row, column=hdr["Last verified"])
    if c.value: c.number_format = "yyyy-mm-dd"
wb.save(path)
print("rows with court contacts:", n)
wb = openpyxl.load_workbook(path)
pg = wb["Progress"]
stat = ["Not started", "In progress", "Desk research done", "Awaiting clerk", "Verified", "Needs re-check"]
for i, s in enumerate(stat, start=2):
    pg.cell(row=i, column=1, value=s); pg.cell(row=i, column=2, value=f"=COUNTIF(Counties!F2:F160,A{i})")
pg.cell(row=8, column=1, value="Total"); pg.cell(row=8, column=2, value="=SUM(B2:B7)")
pg.cell(row=9, column=1, value=None); pg.cell(row=9, column=2, value=None)
pg.cell(row=10, column=1, value="Overdue for refresh"); pg.cell(row=10, column=2, value='=COUNTIFS(Counties!AU2:AU160,"<"&TODAY(),Counties!AU2:AU160,"<>")')
dv = wb["Counties"].data_validations.dataValidation
for d in dv:
    if d.formula1 and "Not started" in d.formula1: d.formula1 = '"Not started,In progress,Desk research done,Awaiting clerk,Verified,Needs re-check"'
wb.save(path)
