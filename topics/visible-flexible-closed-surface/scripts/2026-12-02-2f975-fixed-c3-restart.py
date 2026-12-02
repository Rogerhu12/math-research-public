"""Continue a genuine C3 state with the same physical field implementation, one fresh process per step."""
import importlib

C=importlib.import_module('2026-12-02-2f975-fixed-c3-two-angular-phases')

if __name__=='__main__':
    # The original first solve loads an even-only seed and pads its tensor.
    # A restart already contains both real angular phases.
    C.T.load=C.load
    C.promote=lambda tensor,channel_count:tensor.copy()
    C.main()
