from server import handle_request

# Valid request
request = {
    "method": "calculate_grade_average",
    "params": {
        "name": "Alice",
        "id": 101,
        "grades": [85, 90, 88]
    }
}

response = handle_request(request)
print("Average Grade:", response)


# Invalid request (string instead of int)
bad_request = {
    "method": "calculate_grade_average",
    "params": {
        "name": "Bob",
        "id": "ABC",  # ❌ WRONG TYPE
        "grades": [80, 70]
    }
}

handle_request(bad_request)
