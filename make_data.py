"""Simulated A/B test: A = old checkout button, B = new button."""
import csv, random
random.seed(5)
with open("ab_test.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["user_id", "group", "converted"])
    for i in range(1, 10001):
        g = "A" if i % 2 else "B"
        w.writerow([i, g, int(random.random() < (0.10 if g == "A" else 0.118))])
