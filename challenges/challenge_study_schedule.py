def study_schedule(permanence_period, target_time):
    if target_time is None:
        return None

    if any(
        not isinstance(student[0], int) or not isinstance(
            student[1], int) for student in permanence_period
    ):
        return None

    return sum(
        1 for student in permanence_period
        if student[0] <= target_time <= student[1]
    )
