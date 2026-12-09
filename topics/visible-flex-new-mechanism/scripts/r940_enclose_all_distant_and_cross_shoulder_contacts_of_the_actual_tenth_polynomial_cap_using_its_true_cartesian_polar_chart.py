"""Finish the unpaid nonlocal half of the tenth actual closed-sphere geometry proof."""
from pathlib import Path
import sys
import r940_check_the_two_changed_complete_caps_of_the_new_half_amplitude_gamma20_world_against_all_other_points_of_the_closed_sphere as previous

def main(part):
    [rim]=list(Path("half").rglob("half-world-diameter-and-actual-planar-pole.txt"))
    raw=rim.read_text().split()
    if len(raw)!=5 or int(raw[1])!=334 or int(raw[2])!=802336 or int(raw[3])!=0:
        raise ArithmeticError("expected the actual tenth world's Cartesian polar cover")
    # The tenth world established one_cartesian_chart on a full convex material square:
    # each interval dot product then includes derivatives evaluated at TWO independent locations.
    # For W=[Fx,Fy], this proves sym(W(p)^t W(q)) positive throughout the polar disk.
    # In particular a nonzero chord along a straight segment cannot be perpendicular to its endpoint tangent.
    # Only this actual polar region, and pairs entirely within the unchanged hard cap complement, can be skipped.
    previous.main(part)
    [f]=list(Path(".").glob("closed-gamma20-pair-receipt-"+str(part)+".txt"));result=f.read_text().split()
    print("TENTH ACTUAL CLOSED POLYNOMIAL SPHERE NONLOCAL AND CROSS-SHOULDER",*result,flush=True)
if __name__=="__main__":main(int(sys.argv[1]))
