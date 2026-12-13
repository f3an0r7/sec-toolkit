def diff_responses(a:dict, b:dict) -> dict:
    diffs = {}
    only_a = [v for v in a["headers"] if v not in b.values()]
    only_b = [v for v in b["headers"] if v not in a.values()]
    
    if a["status"] != b["status"]:
        diffs["status"] = (a["status"],b["status"])
        
    if len(a["body"]) != b["body"]:
        diffs["length"] = (len(a["body"]),len(b["body"]))
        
    diffs["headers_added"] = only_b
    diffs["headers_removed"] = only_a
    return diffs