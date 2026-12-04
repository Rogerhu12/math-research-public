"""Read all thirty-five material directions at the signed 30-degree K81/M9 fold center."""
import fold_center_original48_material_work_4f20805d as measured
import fold_original48_K81_M9_material_work_inputs_4f20805d as originals
from fold_original48_M7_to_M9_deformed_border_4f20805d import bound


def main():
    restore = bound(measured.resume, inputs=originals, __file__=__file__)
    run = bound(measured.run, inputs=originals, resume=restore)
    bound(measured.main, run=run, __file__=__file__)()


if __name__ == '__main__':
    main()
