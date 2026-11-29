# Linear Programming 

import numpy as np
from scipy.optimize import linprog

def read_nums(prompt, count=None):
    """Keep asking until the user types valid numbers (and the right amount)."""
    while True:
        try:
            nums = [float(v) for v in input(prompt).replace(",", " ").split()]
        except ValueError:
            print("! Please type numbers only."); continue
        
        if not nums:
            print("! Nothing entered.")
        elif count is not None and len(nums) != count:
            print(f"! Enter exactly {count} numbers (use 0 for a missing variable).")
        else:
            return nums


# ---------------- INPUT ----------------
print("===================== Linear Programming ====================")

while True:
    goal = input("\n\t Objective (max/min): ").strip().lower()
    if goal in ("max", "maximize"):
        goal = "max"; break
    if goal in ("min", "minimize"):
        goal = "min"; break
    print("! Invalid input. Please type max or min.")

c = np.array(read_nums("Objective coefficients (e.g. 1 2 3): "), dtype=float)
n = len(c)

m = int(input("\n\t Number of constraints: "))
A, ops, b = [], [], []
for i in range(1, m + 1):
    row = read_nums(f"\nConstraint {i} coefficients ({n} numbers): ")
    while True:
        op = input(f"Constraint {i} sign (<=, >=, =): ").strip().replace(" ", "")
        op = {"=<": "<=", "=>": ">=", "==": "=", "≤": "<=", "≥": ">="}.get(op, op)
        if op in ("<=", ">=", "="):
            break
        print("! Invalid sign. Please type <=, >= or =.")
    rhs = float(input(f"Constraint {i} right-hand side: "))
    A.append(row); ops.append(op); b.append(rhs)

# ---------------- BUILD ----------------
A_ub, b_ub, A_eq, b_eq = [], [], [], []
for row, op, rhs in zip(A, ops, b):
    
    if op == "<=":
        A_ub.append(row);               b_ub.append(rhs)
    elif op == ">=":
        A_ub.append([-v for v in row]); b_ub.append(-rhs)
    else:
        A_eq.append(row);               b_eq.append(rhs)

factor = -1.0 if goal == "max" else 1.0     # <-- must be BEFORE linprog

res = linprog(c=factor * c,
              A_ub=np.array(A_ub, dtype=float) if A_ub else None,
              b_ub=np.array(b_ub, dtype=float) if b_ub else None,
              A_eq=np.array(A_eq, dtype=float) if A_eq else None,
              b_eq=np.array(b_eq, dtype=float) if b_eq else None,
              bounds=[(0, None)] * n, method="highs")

# ---------------- OUTPUT ----------------
print()
if res.success:
    print("\n ================= Solution ===============")
    print("\tOptimal solution:")
    for i, v in enumerate(res.x, 1):
        print(f" \t x{i} = {v:.4f}")
    print(f"\tOptimal Z ({goal}) = {factor * res.fun:.4f}")
else:
    print("\tNo optimal solution:", res.message)