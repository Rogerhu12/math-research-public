"""Run an original script through the explicitly enabled canonical compiler."""
from pathlib import Path
import sys
from held10_portable_math import install


def main():
    install()
    script = Path(sys.argv[1]).resolve()
    sys.argv = [str(script), *sys.argv[2:]]
    sys.path[0] = str(script.parent)
    namespace = dict(__name__="__main__", __file__=str(script), __package__=None,
                     __spec__=None, __cached__=None)
    exec(compile(script.read_bytes(), str(script), "exec"), namespace)


if __name__ == "__main__":
    main()
