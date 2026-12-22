"""Reverse String module."""
def reverse(text: str):
    """Return a reversed string."""
    # List of code_points from text
    list_code_points = list(text)
    length = len(list_code_points)

    # swap elements to reverse the order
    for index in range(length):
        destination_index = length - (index +1)
        if index < destination_index:
            temp = list_code_points[index]
            list_code_points[index] = list_code_points[destination_index]
            list_code_points[destination_index] = temp
        else:
            # We need to swap about half of the elements
            break

    return ''.join(list_code_points)
