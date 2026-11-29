"""Resume the original full two-world schedule using its positive correlated clock."""
import r879_actual_registered_long_material_closed_shell as original
from r879_positive_common_weight_Bernstein_clock import Material
from r879_true_conformal_material_reference import reference


def certified_reference(book,law,knots,n):
    cert=book.unit('R879_common_positive_clock_and_five_complete_Bernstein_primitive_nets',
                   law.terminal['new_material'],lambda:law.speed.record)
    if cert!=law.speed.record:
        raise ValueError('different original material or positive clock')
    return reference(book,law,knots,n)


if __name__=='__main__':
    original.Material=Material
    original.reference=certified_reference
    original.main()
