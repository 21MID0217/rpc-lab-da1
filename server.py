from marshalling import validate_types

def calculate_grade_average(profile_dict):
    # Validate incoming data
    validate_types(profile_dict)

    grades = profile_dict["grades"]
    return sum(grades) / len(grades)


# Simulated RPC handler
def handle_request(request):
    if request["method"] == "calculate_grade_average":
        return calculate_grade_average(request["params"])
