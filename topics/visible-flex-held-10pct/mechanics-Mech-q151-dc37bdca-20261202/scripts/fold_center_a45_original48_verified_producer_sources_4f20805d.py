"""Continue the 45-degree material fold using the eleven operators signed by the original parent."""
from types import SimpleNamespace

import fold_center_original48_measured_a45_material_4f20805d as previous


def main():
    bound = previous.border.bound
    originals = previous.inputs
    # The parent source state was produced by the native-angle continuation,
    # whose identity includes the inner relaxation and native-angle driver.
    parent_fold = SimpleNamespace(**vars(originals.fold))
    parent_fold.source_id = originals.branch.enhanced.source_id
    parent = bound(originals.parent, fold=parent_fold)
    inputs = SimpleNamespace(**vars(originals))
    inputs.prepare = bound(originals.prepare, parent=parent)
    run = bound(previous.run, inputs=inputs, __file__=__file__)
    bound(previous.branch.main, run=run, __file__=__file__)()


if __name__ == '__main__':
    main()
