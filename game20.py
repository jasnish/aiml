
def minimax(total, ai, alpha, beta):
    if total >= 20:
        return -1 if ai else 1

    best = -float('inf') if ai else float('inf')

    for i in range(1, 4):
        score = minimax(total + i, not ai, alpha, beta)

        if ai:
            best = max(best, score)
            alpha = max(alpha, best)
        else:
            best = min(best, score)
            beta = min(beta, best)

        if beta <= alpha:
            break

    return best


total = 0

while total < 20:
    move = int(input("Enter 1, 2 or 3: "))

    if move not in [1, 2, 3]:
        continue

    total += move
    print("Your total:", total)

    if total >= 20:
        print("You win!")
        break

    best = -float('inf')

    for i in range(1, 4):
        score = minimax(total + i, False,
                        -float('inf'), float('inf'))

        if score >= best:
            best = score
            move = i

    total += move
    print("AI adds:", move, "Total:", total)

    if total >= 20:
        print("AI wins!")
        break
