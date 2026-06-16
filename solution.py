
with open("input.txt") as f:
    reports = [[int(x) for x in line.split()] for line in f]

# Part 1
def is_safe(r: list[int]) -> bool:
    n = len(r)
    diff = []
    
    for i in range(1, n):
        diff.append(r[i]-r[i-1])
    
    # 1. all increasing
    all_increasing = all(1<= d <= 3 for d in diff)
    # 2. all deceasing
    all_decreasing = all(-3<=d<=-1 for d in diff)

    return all_decreasing or all_increasing

# Prat 2
def is_safe_w_damper(r: list[int]) -> bool:
    if is_safe(r):
        return True
    else:
        for i in range(len(r)):
            new = r[:i] + r[i+1:]
            if is_safe(new):
                return True
        return False

safe_cnt = sum(is_safe(r) for r in reports)
damper_safe_cnt = sum(is_safe_w_damper(r) for r in reports)
print(f"safe_cnt: {safe_cnt}")
print(f"damper_safe_cnt: {damper_safe_cnt}")