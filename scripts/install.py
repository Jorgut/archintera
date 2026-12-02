"""Install the three ArchIntera skills without overwriting existing files."""
import argparse
from pathlib import Path
import shutil

SKILLS = ("archintera", "spatial-experience", "design-critique")
ROOT = Path(__file__).resolve().parents[1]

def install(destination):
    destination = Path(destination).expanduser()
    for name in SKILLS:
        if not (ROOT / "skills" / name / "SKILL.md").is_file():
            raise FileNotFoundError(name)
        target = destination / name
        if target.exists() or target.is_symlink():
            raise FileExistsError(f"Refusing to overwrite {target}")
    destination.mkdir(parents=True, exist_ok=True)
    for name in SKILLS:
        shutil.copytree(ROOT / "skills" / name, destination / name)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", choices=("codex", "claude"), required=True)
    parser.add_argument("--destination", type=Path)
    args = parser.parse_args()
    default = Path.home() / (".agents" if args.host == "codex" else ".claude") / "skills"
    install(args.destination or default)
    print("Installed ArchIntera skills; refresh your agent.")

if __name__ == "__main__":
    main()
