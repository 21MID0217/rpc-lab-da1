def validate_types(profile_dict):
    if not isinstance(profile_dict, dict):
        raise TypeError("profile must be a dictionary")

    required_keys = ["name", "id", "grades"]
    for key in required_keys:
        if key not in profile_dict:
            raise TypeError(f"missing required field: {key}")

    if not isinstance(profile_dict["name"], str):
        raise TypeError("name must be a string")

    if not isinstance(profile_dict["id"], int):
        raise TypeError("id must be an integer")

    if not isinstance(profile_dict["grades"], list):
        raise TypeError("grades must be a list")

    for grade in profile_dict["grades"]:
        if not isinstance(grade, int):
            raise TypeError("each grade must be an integer")
