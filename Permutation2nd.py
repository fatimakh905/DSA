import itertools

def permute(s):
    # Use itertools.permutations to generate all permutations
    permutations = list(itertools.permutations(s))
    
    # Convert each permutation tuple to a string
    permutations = [''.join(p) for p in permutations]

    return permutations

# Example usage
input_string = "abc"
result = permute(input_string)
print(result)
