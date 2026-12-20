"""Reversible, local-only encryption demo using synthetic sample files."""

from __future__ import annotations

import argparse
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken


ROOT = Path(__file__).resolve().parent
PLAIN_DIR = ROOT / "sandbox_files" / "plain"
ENCRYPTED_DIR = ROOT / "sandbox_files" / "encrypted"
RESTORED_DIR = ROOT / "sandbox_files" / "restored"
KEY_PATH = ROOT / ".local" / "demo.key"

SAMPLES = {
    "sample_one.txt": "Synthetic training text: sample one.\n",
    "sample_two.txt": "Synthetic training text: sample two.\n",
    "sample_three.txt": "Synthetic training text: sample three.\n",
}


def seed_samples() -> None:
    PLAIN_DIR.mkdir(parents=True, exist_ok=True)
    for name, contents in SAMPLES.items():
        destination = PLAIN_DIR / name
        if destination.exists():
            print(f"Kept existing sample: {destination.name}")
            continue
        destination.write_text(contents, encoding="utf-8")
        print(f"Created sample: {destination.name}")


def generate_key() -> None:
    KEY_PATH.parent.mkdir(parents=True, exist_ok=True)
    with KEY_PATH.open("xb") as key_file:
        key_file.write(Fernet.generate_key())
    print(f"Created local demo key: {KEY_PATH.relative_to(ROOT)}")


def load_cipher() -> Fernet:
    if not KEY_PATH.is_file():
        raise SystemExit("No demo key found. Run: python ransomware_sim.py keygen")
    return Fernet(KEY_PATH.read_bytes())


def encrypt_samples() -> None:
    if not PLAIN_DIR.is_dir():
        raise SystemExit("No sample folder found. Run: python ransomware_sim.py seed")
    cipher = load_cipher()
    files = sorted(path for path in PLAIN_DIR.iterdir() if path.is_file() and path.suffix == ".txt")
    if not files:
        raise SystemExit("No .txt samples found in sandbox_files/plain/")

    ENCRYPTED_DIR.mkdir(parents=True, exist_ok=True)
    for source in files:
        destination = ENCRYPTED_DIR / f"{source.name}.fernet"
        if destination.exists():
            print(f"Skipped existing output: {destination.name}")
            continue
        destination.write_bytes(cipher.encrypt(source.read_bytes()))
        print(f"Wrote encrypted copy: {destination.relative_to(ROOT)}")


def decrypt_samples() -> None:
    if not ENCRYPTED_DIR.is_dir():
        raise SystemExit("No encrypted samples found. Run: python ransomware_sim.py encrypt")
    cipher = load_cipher()
    files = sorted(path for path in ENCRYPTED_DIR.iterdir() if path.is_file() and path.suffix == ".fernet")
    if not files:
        raise SystemExit("No .fernet samples found in sandbox_files/encrypted/")

    RESTORED_DIR.mkdir(parents=True, exist_ok=True)
    for source in files:
        destination = RESTORED_DIR / source.name.removesuffix(".fernet")
        if destination.exists():
            print(f"Skipped existing output: {destination.name}")
            continue
        try:
            destination.write_bytes(cipher.decrypt(source.read_bytes()))
        except InvalidToken as exc:
            raise SystemExit(f"Could not decrypt {source.name}: key mismatch or damaged file") from exc
        print(f"Wrote restored copy: {destination.relative_to(ROOT)}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("seed", "keygen", "encrypt", "decrypt"))
    action = parser.parse_args().action

    actions = {
        "seed": seed_samples,
        "keygen": generate_key,
        "encrypt": encrypt_samples,
        "decrypt": decrypt_samples,
    }
    actions[action]()


if __name__ == "__main__":
    main()
