def is_valid_target(target):
    if target.strip() == "":
        return False
    if " " in target:
        return False
    return True