"""Integer check of R206's changed physical weight on the noncompact GLW tail."""
from fractions import Fraction as F
from fourfold_codazzi_glw_low_physical_leak import SCALE,ceil_div,root_int

def main():
    strong=weak=F(0)
    for p in range(1,48):
        B=1+16*p*p
        upper=root_int(ceil_div(SCALE**3,B**2),3)
        strong+=2*F("1.01575")**p*F(upper,SCALE)
        if p<=8:
            lower=max(0,root_int(SCALE**3//B**5,3)-1)
            weak+=2*(1+F(p,64))*F(lower,SCALE)
    assert strong<F(".967616") and weak>F(".020970")
    assert F(".0262")**2*strong<F(".178")**2*weak
    fee=F("34.1896886074491")*(F("4.028426")+F(".178")*F(".080612"))/F("80.58")
    assert fee<F("1.715329067")
    assert fee+F(".617242262")+F(".015")<F("2.347571329")
    print("R206_PROJECTED_STRONG_LOW_TAIL",fee,"whole high and infinite <2.347571329")

if __name__=="__main__":
    main()
