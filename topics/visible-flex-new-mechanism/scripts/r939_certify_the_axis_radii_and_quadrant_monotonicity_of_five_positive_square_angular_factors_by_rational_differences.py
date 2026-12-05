"""Exact algebra for the five retained positive square angular factors.
No geometry, inverses, fitted fields or PDEs are evaluated.
"""
from fractions import Fraction as Q
import json

CANDIDATES=((1,1,1,1,1,1,1),(1,2,3,4,3,2,1),
            (2,4,6,7,6,4,2),(3,6,8,9,8,6,3),(2,3,4,4,4,3,2))

def coefficients(a):
    norm=sum(x*x for x in a)
    corr=[sum(a[j]*a[j+m] for j in range(len(a)-m)) for m in range(len(a))]
    b=[Q(m*corr[m],norm*(4*m*m-1)) for m in range(1,len(a))]
    padded=b+[Q(0),Q(0)]
    differences=[v-2*padded[i+1]+padded[i+2] for i,v in enumerate(b)]
    assert all(v>0 for v in differences)
    c0=-2*sum((Q(corr[m],norm*(4*m*m-1)) for m in range(1,len(a))),Q(0))
    c1=-2*sum((Q((-1)**m*corr[m],norm*(4*m*m-1)) for m in range(1,len(a))),Q(0))
    assert c0>-1
    return dict(factor=list(a),norm_square=norm,autocorrelation=corr,
        maximum_density=Q(sum(a)**2,norm),first_correlation=Q(corr[1],norm),
        sine_coefficients=b,positive_second_differences=differences,
        axis_zero_amplitude=c0,exact_maximum_radius_amplitude=c1)

if __name__=="__main__":
    print(json.dumps([coefficients(a) for a in CANDIDATES],default=str,indent=2))
