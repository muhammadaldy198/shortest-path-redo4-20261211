import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "work"))
import main as solver
from checker import check


def run(text):
    return solver.solve_text(text)


def ok(text):
    good, msg = check(text, run(text))
    assert good, msg


def test_public():
    ok("3 3 2\n0 1 5\n1 2 5\n0 2 20\n0 2\n2 0\n")


def test_empty_graph():
    ok("5 0 3\n0 0\n1 4\n3 3\n")


def test_single():
    ok("1 0 1\n0 0\n")


def test_self_loop_and_parallel():
    ok("2 4 2\n0 0 7\n0 1 9\n0 1 1\n0 1 4\n0 0\n0 1\n")
    ok("2 3 1\n0 1 1\n0 1 9\n0 1 4\n0 1\n")
    ok("2 3 1\n0 1 9\n0 1 4\n0 1 1\n0 1\n")


def test_zero_and_huge():
    ok("4 4 2\n0 1 0\n1 0 0\n1 2 0\n2 3 5\n0 3\n0 0\n")
    ok("6 5 1\n0 1 1000000000000\n1 2 1000000000000\n2 3 1000000000000\n3 4 1000000000000\n4 5 1000000000000\n0 5\n")
    ok("3 2 1\n0 1 1000000001\n1 2 1\n0 2\n")


def test_disconnected_and_traps():
    ok("4 2 3\n0 1 1\n2 3 1\n0 3\n3 0\n1 2\n")
    ok("4 4 1\n0 1 1\n1 3 100\n0 2 2\n2 3 2\n0 3\n")
    ok("4 4 1\n0 1 10\n0 2 1\n2 1 1\n1 3 1\n0 3\n")


def test_random_oracle():
    rng = random.Random(42)
    for _ in range(300):
        n = rng.randint(1, 12)
        m = rng.randint(0, 30)
        q = rng.randint(1, 10)
        lines = [f"{n} {m} {q}"]
        for _ in range(m):
            lines.append(f"{rng.randrange(n)} {rng.randrange(n)} {rng.choice([0,1,2,5,100,10**12])}")
        for _ in range(q):
            lines.append(f"{rng.randrange(n)} {rng.randrange(n)}")
        ok("\n".join(lines) + "\n")


if __name__ == "__main__":
    test_public(); test_empty_graph(); test_single()
    test_self_loop_and_parallel(); test_zero_and_huge()
    test_disconnected_and_traps(); test_random_oracle()
    print("ALL PASS")
