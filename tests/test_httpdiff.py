from httpdiff import diff_responses

def test_status_difference():
    a = {"status": 200, "headers": {}, "body": ""}
    b = {"status": 403, "headers": {}, "body": ""}
    assert diff_responses(a, b)["status"] == (200, 403)

def test_length_difference():
    a = {"status": 200, "headers": {}, "body": "a"*26}
    b = {"status": 403, "headers": {}, "body": "b"*15}
    assert diff_responses(a,b)["length"] == (26,15)

def test_header_difference():
    a = {"status": 200, "headers": {"X-Cache"}, "body": ""}
    b = {"status": 403, "headers": {"Set-Cookie"}, "body": ""}
    assert "Set-Cookie" in diff_responses(a,b)["headers_added"]
    assert "X-Cache" in diff_responses(a,b)["headers_removed"]