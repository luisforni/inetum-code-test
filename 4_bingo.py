import random

def bingo(num_balls):
    available_balls = list(range(1, num_balls + 1))
    random.shuffle(available_balls)
    drawn_balls = []
    
    while available_balls:
        ball = available_balls.pop()
        drawn_balls.append(ball)
        remaining = len(available_balls)
        yield (ball, drawn_balls.copy(), remaining)

if __name__ == "__main__":
    bg = bingo(75)
    print(next(bg))
    print(next(bg))
    print(next(bg))
    print(next(bg))
