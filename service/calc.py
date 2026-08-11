

cross_pattern = [
    [0, 1, 0],
    [1, 1, 1],
    [0, 1, 0],
]

cross_filter = [
    [0, 1, 0],
    [1, 1, 1],
    [0, 1, 0],
]

x_filter = [
    [1, 0, 1],
    [0, 1, 0],
    [1, 0, 1],
]

def calculate_mac(pattern, filter_):
    score = 0.0
    size = len(pattern)
    
    for row in range(size):
        for col in range(size):
            score += pattern[row][col] * filter_[row][col]

    return score

cross_score = calculate_mac(cross_pattern, cross_filter)
x_score = calculate_mac(cross_pattern, x_filter)

print(f"Cross filter score: {cross_score}")
print(f"X filter score: {x_score}")