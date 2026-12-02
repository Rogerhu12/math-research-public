"""Verify both embedded parallel ends and diameter of the modified inner-window surface."""
from finite_window_tube_interval import audit
from finite_tube_sections import section
from inner_window_control_bounds import check

if __name__=='__main__':
    audit(96,8,section,check())
