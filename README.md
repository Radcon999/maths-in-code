# maths-in-code

Learning Python by solving maths problems in code: Project Euler, LeetCode, and hands-on linear algebra, calculus and probability.

## Layout

| Folder | What goes in it |
|---|---|
| `python-refresh/` | Weeks 1–3: loops, functions, lists/dicts, NumPy, matplotlib |
| `fft-rebuild/` | Week 4 checkpoint: the violin FFT project, rebuilt from scratch |
| `project-euler/` | One file per problem, e.g. `pe001.py` |
| `leetcode/` | Interview-style problems, e.g. `lc001_two_sum.py` |
| `linear-algebra/` | Gaussian elimination, power iteration, least squares (checked against NumPy) |
| `calculus/` | Numerical integration, Newton's method, ODE solvers (Euler, RK4) |
| `probability/` | Monte Carlo simulations, checked against answers worked on paper |

## Setup

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python python-refresh/check_setup.py
```
