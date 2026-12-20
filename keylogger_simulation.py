"""Write fabricated keyboard-event examples without reading the real keyboard."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent
LOG_PATH = ROOT / "logs" / "synthetic_events.txt"

SYNTHETIC_EVENTS = [
    "[SIMULATED] KEY_DOWN: H",
    "[SIMULATED] KEY_DOWN: e",
    "[SIMULATED] KEY_DOWN: l",
    "[SIMULATED] KEY_DOWN: l",
    "[SIMULATED] KEY_DOWN: o",
    "[SIMULATED] KEY_DOWN: ENTER",
    "[SIMULATED] Demo ended; no system input was captured.",
]


def main() -> None:
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    LOG_PATH.write_text("\n".join(SYNTHETIC_EVENTS) + "\n", encoding="utf-8")
    print(f"Wrote fabricated events to {LOG_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
