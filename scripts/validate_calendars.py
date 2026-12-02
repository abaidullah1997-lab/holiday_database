import json, datetime, pathlib, sys

def unique(pairs):
    result = {}
    for k,v in pairs:
        if k in result: raise ValueError(f"Duplicate JSON key: {k}")
        result[k]=v
    return result

def validate(path, official):
    x=json.loads(pathlib.Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique)
    assert type(x["schema_version"]) is int and x["schema_version"]==1
    if official: assert type(x["revision"]) is int and x["revision"]>=0
    assert set(x["calendars"])=={"ES","PK","IN"}
    for country, years in x["calendars"].items():
        for year,row in years.items():
            y=int(year); assert 2025<=y<=2050 and str(y)==year
            assert row["status"] in {"confirmed","legacy_pending_review","unverified_fixed_date_preview"}
            if not official: assert row["status"]!="confirmed"
            if row["status"]=="confirmed":
                assert row["source"].startswith("https://")
                datetime.date.fromisoformat(row["verified_on"])
            seen=set()
            for h in row["holidays"]:
                assert all(type(h[k]) is int for k in ("month","day","type"))
                datetime.date(y,h["month"],h["day"])
                assert 0<=h["type"]<=(2 if country=="ES" else 0)
                assert isinstance(h["id"],str) and h["id"].strip()
                key=(h["month"],h["day"],h["type"],h["id"])
                assert key not in seen, f"Duplicate event {country} {year} {key}"
                seen.add(key)
    print(f"Validated {path}")
if __name__=="__main__":
    validate("holidays.json",True)
    validate("holiday_previews.json",False)
