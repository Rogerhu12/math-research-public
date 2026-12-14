"""Repeat the frozen-center fit on the 285 actual quarter clocks.
The comparison, position basis, threshold and independent audits agree
with the 72-knot run. The corrections vary linearly between successive
quarter samples. All input and audit values are from the physical quartic.
"""
import sys
from r940_fix_the_log_determinant_center_of_the_quarter_clocks_on_the_eleven_region_quartic_motion import main
if __name__=='__main__':
    assert sys.argv[6:]==['480','4','4','68.','40']
    main()