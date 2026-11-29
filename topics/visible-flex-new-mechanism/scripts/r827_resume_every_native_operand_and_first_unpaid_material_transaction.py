"""Resume the original R827 material computation at its verified first unpaid operation."""
import r827_physical_fixed_speed_annulus_continuation as original
from r827_r850_r852_restore_verified_complete_operands import guard

if __name__=='__main__':
    guard('827',original.store,original.main)
