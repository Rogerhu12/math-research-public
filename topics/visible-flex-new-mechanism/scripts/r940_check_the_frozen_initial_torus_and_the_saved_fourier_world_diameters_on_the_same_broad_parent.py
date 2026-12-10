"""Independent checks sharing the exact broad-field input artifact."""
from sharp_world_diameters import main as check_diameters
from initial_torus_regular import main as check_initial_registration


if __name__ == "__main__":
    check_diameters()
    check_initial_registration()
