"""Install ARXINTERA and optionally a reviewed local architecture skill checkout."""
import argparse
from pathlib import Path
import shutil

SKILLS = ("arxintera", "spatial-experience", "design-critique", "archintera")
ARCHITECTURE = ("architectural-design-workflow", "space-program", "arch-prompt")
ROOT = Path(__file__).resolve().parents[1]

def install(destination, architecture_source=None):
    destination = Path(destination).expanduser()
    sources = {name: ROOT / "skills" / name for name in SKILLS}
    if architecture_source is not None:
        sources.update({name: Path(architecture_source).expanduser() / "skills" / name
                        for name in ARCHITECTURE})
    for name, source in sources.items():
        if not (source / "SKILL.md").is_file():
            raise FileNotFoundError(source / "SKILL.md")
        if source.is_symlink() or any(p.is_symlink() for p in source.rglob("*")):
            raise ValueError(f"Symlink in skill source: {source}")
        target = destination / name
        if target.exists() or target.is_symlink():
            raise FileExistsError(f"Refusing to overwrite {target}")
    destination.mkdir(parents=True, exist_ok=True)
    created = []
    try:
        for name, source in sources.items():
            target = destination / name
            target.mkdir()
            created.append(target)
            shutil.copytree(source, target, dirs_exist_ok=True)
    except Exception:
        for target in reversed(created):
            shutil.rmtree(target)
        raise

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", choices=("codex", "claude"), required=True)
    parser.add_argument("--destination", type=Path)
    parser.add_argument("--architecture-source", type=Path,
                        help="Local reviewed architecture-design-skills checkout; installs three additional skills.")
    args = parser.parse_args()
    default = Path.home() / (".agents" if args.host == "codex" else ".claude") / "skills"
    install(args.destination or default, args.architecture_source)
    print("Installed ARXINTERA skills; refresh your agent.")

if __name__ == "__main__":
    main()
