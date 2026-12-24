"""Functions for organizing and calculating student exam scores."""

FAILING_GRADE = 40
PASSING_GRADE = FAILING_GRADE + 1
PERFECT_SCORE = 100

def round_scores(student_scores: list[float]):
    """Round all provided student scores.

    Parameters:
        student_scores (list[float]): Student exam scores.

    Returns:
        list[int]: Student scores *rounded* to the nearest integer value.
    """
    students_rounded_scores = []
    for score in student_scores:
        rounded_value = round(score)
        students_rounded_scores.append(rounded_value)
    return students_rounded_scores


def count_failed_students(student_scores: list[int]):
    """Count the number of failing students out of the group provided.

    Parameters:
        student_scores (list[int]): Student scores as ints.

    Returns:
        int: The count of student scores at or below 40.
    """
    failed_count = 0
    for score in student_scores:
        if score < PASSING_GRADE:
            failed_count += 1
    return failed_count


def above_threshold(student_scores: list[int], threshold: int):
    """Count how many of the provided student scores were 'the best' based on threshold.

    Parameters:
        student_scores (list[int]): Integer scores.
        threshold (int): The threshold to cross to be the "best" score.

    Returns:
        list[int]: Integer scores that are at or above the "best" threshold.
    """
    above_scores = []
    for score in student_scores:
        if score >= threshold:
            above_scores.append(score)
    return above_scores

def letter_grades(highest: int):
    """Create a list of grade thresholds based on the provided highest grade.

    Parameters:
        highest (int): The value of the highest exam score.

    Returns:
        list[int]: Lower threshold scores for each D-A letter grade interval.

        For example, where the highest score is 100, and failing is <= 40,
        The result would be [41, 56, 71, 86]:
            41 <= "D" <= 55
            56 <= "C" <= 70
            71 <= "B" <= 85
            86 <= "A" <= 100
    """
    # A B C D
    number_of_grades = 4
    distance = highest - PASSING_GRADE # 100 - 41 = 59
    if highest < PASSING_GRADE:
        # Problem: no students are passing
        # alternative schemes would be out of scope.
        raise ValueError("Highest grade is not passing.")

    threshold_scores = []

    # Each grade gets the same width, except for highest grade that can be wider
    # when distance is not evenly divisible by PASSING_GRADE.
    slots_width = round(distance / number_of_grades) # 59 / 4 = 14.75 rounded to 15
    last_grade_threshold = PASSING_GRADE
    for grade_index in range(number_of_grades):
        if (grade_index == 0):
            threshold_scores.append(PASSING_GRADE)
        else:
            current_threshold = last_grade_threshold + slots_width
            threshold_scores.append(current_threshold)
            last_grade_threshold = current_threshold
    return threshold_scores


def student_ranking(student_scores: list[float], student_names: list[str]):
    """Organize the student's rank, name, and grade information in descending order.

    Parameters:
        student_scores (list): Scores in descending order.
        student_names (list[str]): Student names by exam score in descending order.

    Returns:
        list[str]: Strings in format ["<rank>. <student name>: <score>"].
    """
    zipped = zip(student_scores, student_names)
    result = []
    for index, entry in enumerate(zipped):
        score, name = entry
        result.append(f'{index + 1}. {name}: {score}')
    return result


def perfect_score(student_info: list[list[str,int]]):
    """
    Return list with name and grade of first student to make a perfect score on exam.

    Parameters:
        student_info (list[list[str, int]]): List of [<student name>, <score>] lists.

    Returns:
        list: First `[<student name>, 100]` found OR `[]` if no student score of 100 is
        found.
    """
    for exam_info in student_info:
        student, score = exam_info
        if score == PERFECT_SCORE:
            return [student, PERFECT_SCORE]

    return []
