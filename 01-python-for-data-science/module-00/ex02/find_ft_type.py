def all_thing_is_obj(object: any) -> int:
    """Print a short description of the object's type and return 42."""

    if isinstance(object, (tuple, list, set, dict)):
        print(f"{type(object).__name__.capitalize()} : {type(object)}")
    elif isinstance(object, str):
        print(f"{object} is in the kitchen : {type(object)}")
    else:
        print("Type not found")

    return 42
