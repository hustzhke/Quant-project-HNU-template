from importlib import import_module
import pathlib

# 动态查找一个示例解答（课堂中，教师可改为针对指定用户名批改）
def find_any_solution():
    base = pathlib.Path(__file__).resolve().parents[1] / "assignment01" / "submissions"
    for userdir in base.iterdir():
        if userdir.is_dir():
            sol = userdir / "solution.py"
            if sol.exists():
                return sol
    raise FileNotFoundError("未找到任意示例解答，请在 submissions/<username>/ 提交 solution.py")

def test_add():
    sol = find_any_solution()
    mod = import_module("assignment01.submissions.%s.solution" % sol.parent.name)
    assert hasattr(mod, "add")
    assert mod.add(1, 2) == 3
    assert mod.add(-5, 5) == 0
