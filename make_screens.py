"""Скриншоты моделирования лабораторной работы №2 в SimulIDE (Xvfb).

Запуск: uv run --with python-xlib --with pillow python make_screens.py
"""
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
from shoot import CANVAS, Sim, burst, glow  # noqa: E402

x0, y0, x1, y1 = CANVAS
LEFT, RIGHT = (x0, y0, (x0 + x1) // 2, y1), ((x0 + x1) // 2, y0, x1, y1)


def run(task, picks, n=14, dt=0.12):
    """picks: {имя_файла: функция(список_кадров) -> кадр}."""
    d = ROOT / task
    out = d / "screenshots"
    out.mkdir(exist_ok=True)
    with Sim(d / f"{task.lower()}.sim1") as s, tempfile.TemporaryDirectory() as tmp:
        s.shot(out / "01_circuit.png")
        s.start()
        s.wait(0.5)
        frames = burst(s, tmp, n, dt)
        for name, pick in picks.items():
            shutil.copy(pick(frames), out / name)
            print(task, name)


on = lambda box=CANVAS: (lambda fr: max(fr, key=lambda p: glow(p, box)))   # noqa: E731
off = lambda box=CANVAS: (lambda fr: min(fr, key=lambda p: glow(p, box)))  # noqa: E731

run("Task1", {"02_led_on.png": on(), "03_led_off.png": off()})
run("Task2", {"02_pb0_on.png": lambda fr: max(fr, key=lambda p: glow(p, LEFT) - glow(p, RIGHT)),
              "03_pc0_on.png": lambda fr: max(fr, key=lambda p: glow(p, RIGHT) - glow(p, LEFT))})


def task3(fr):
    g = sorted(fr, key=glow)
    return {"02_part.png": g[len(g) // 2], "03_all_on.png": g[-1]}


d = ROOT / "Task3" / "screenshots"
d.mkdir(exist_ok=True)
with Sim(ROOT / "Task3" / "task3.sim1") as s, tempfile.TemporaryDirectory() as tmp:
    s.shot(d / "01_circuit.png")
    s.start()
    s.wait(0.3)
    fr = burst(s, tmp, 30, 0.1)
    for name, p in task3(fr).items():
        shutil.copy(p, d / name)
        print("Task3", name)
