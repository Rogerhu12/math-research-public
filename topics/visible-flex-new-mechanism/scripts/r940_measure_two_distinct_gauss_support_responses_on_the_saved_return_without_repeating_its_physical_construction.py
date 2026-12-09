"""Evaluate a terminal curvature repair and a separate initial-width experiment."""
import sys
import odd_initial_width
import anchored_anisotropic_radius

def main():
    odd_initial_width.main()
    sys.stdout.flush()
    anchored_anisotropic_radius.main()

if __name__=='__main__':
    main()
