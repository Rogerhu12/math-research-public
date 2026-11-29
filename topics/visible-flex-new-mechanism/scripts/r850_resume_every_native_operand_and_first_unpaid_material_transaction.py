"""Resume the original R850 material computation at its verified first unpaid operation."""
import r850_actual_preserved_axial_coordinate_annulus_solver as original
from r827_r850_r852_restore_verified_complete_operands import guard

if __name__=='__main__':
    guard('850',original.store,original.main)
