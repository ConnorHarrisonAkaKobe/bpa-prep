def average_of_three(a, b, c):
    return (a + b + c) / 3
    
score1 = int(input("Score 1: "))
score2 = int(input("Score 2: "))
score3 = int(input("Score 3: "))

average_score = average_of_three(score1, score2, score3)

print(f"Average: {average_score:.1f}")
