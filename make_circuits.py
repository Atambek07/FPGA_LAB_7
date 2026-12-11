"""Схемы SimulIDE для лабораторной работы №2 (вариант 1)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
from simgen import Circuit  # noqa: E402

c = Circuit()
c.led_chain("PB1")
c.save(ROOT / "Task1" / "task1.sim1")

c = Circuit()
c.led_chain("PB0")
c.led_chain("PC0", color="Green")
c.save(ROOT / "Task2" / "task2.sim1")

c = Circuit()
for i in range(8):   # PD0 – крайний левый, чтобы провода не пересекались
    c.led_down(f"PD{i}", x=-264 + 32 * i)
c.save(ROOT / "Task3" / "task3.sim1")
print("circuits ok")
