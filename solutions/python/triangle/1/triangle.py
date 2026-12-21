"""Classify triangles from their side lengths."""

from collections.abc import Sequence

TRIANGLE_NUMBER_OF_SIDES = 3


def verify_triangle(sides: Sequence[int | float]) -> str | None:
    """Return an explanation for invalid sides, or None for a valid triangle."""
    if len(sides) != TRIANGLE_NUMBER_OF_SIDES:
        return f"Expected {TRIANGLE_NUMBER_OF_SIDES} sides, got {len(sides)}."

    for index, side in enumerate(sides):
        if not side > 0:
            return f"Side {index} must be positive, got {side}."

    side_a, side_b, side_c = sides
    if not (
        side_a + side_b >= side_c
        and side_b + side_c >= side_a
        and side_a + side_c >= side_b
    ):
        return "The sum of any two sides must be at least the third side."

    return None


def equilateral(sides: Sequence[int | float]) -> bool:
    """Determine if the triangle is equilateral."""
    if verify_triangle(sides) is not None:
        return False

    side_a, side_b, side_c = sides
    return side_a == side_b == side_c


def isosceles(sides: Sequence[int | float]) -> bool:
    """Determine if the triangle is isosceles."""
    if verify_triangle(sides) is not None:
        return False

    side_a, side_b, side_c = sides
    return side_a == side_b or side_b == side_c or side_a == side_c


def scalene(sides: Sequence[int | float]) -> bool:
    """Determine if the triangle is scalene."""
    match verify_triangle(sides):
        case str() as _warning:
            return False

    side_a, side_b, side_c = sides
    return side_a != side_b and side_b != side_c and side_a != side_c
