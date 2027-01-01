def get_center(box):
    x1, y1, x2, y2 = box

    return (x1 + x2) / 2, (y1 + y2) / 2


def is_inside(point, box):
    x, y = point
    x1, y1, x2, y2 = box

    return x1 <= x <= x2 and y1 <= y <= y2


def get_head_region(person_box):
    x1, y1, x2, y2 = person_box

    height = y2 - y1

    return (
        x1,
        y1,
        x2,
        y1 + height * 0.30
    )


def get_torso_region(person_box):
    x1, y1, x2, y2 = person_box

    height = y2 - y1

    return (
        x1,
        y1 + height * 0.20,
        x2,
        y1 + height * 0.75
    )


def is_helmet_associated(person_box, helmet_box):
    return is_inside(
        get_center(helmet_box),
        get_head_region(person_box)
    )


def is_vest_associated(person_box, vest_box):
    return is_inside(
        get_center(vest_box),
        get_torso_region(person_box)
    )


def get_ppe_status(detections, present, missing):

    if present in detections and missing in detections:
        return "UNKNOWN"

    if missing in detections:
        return "MISSING"

    if present in detections:
        return "DETECTED"

    return "UNKNOWN"