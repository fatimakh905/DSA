def permute(s):
    # Base case: if the string is empty, return an empty list
    if len(s) == 0:
        return []

    # Base case: if the string has only one character, return the list containing that character
    if len(s) == 1:
        return [s]

    # List to store all permutations
    permutations = []

    # Loop through each character in the string
    for i in range(len(s)):
        # Take the current character
        current_char = s[i]

        # Find the remaining characters after removing the current character
        remaining_chars = s[:i] + s[i+1:]

        # Recursively find the permutations of the remaining characters
        for p in permute(remaining_chars):
            # Add the current character to the beginning of each permutation of the remaining characters
            permutations.append(current_char + p)

    return permutations

# Example usage
input_string = "abc"
result = permute(input_string)
print(result)
