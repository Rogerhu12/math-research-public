"""Two rigorously compared binary chord lengths and weighted material registration on a full finite labelling."""
from fractions import Fraction
import numpy as np
from r938_two_rigid_parities_for_the_labelled_material_amplitude import registered

def endpoint_comparisons(mesh,current):
    original=mesh.f[:,0]
    absolute=(-1.,0,0);shortening=(-1.,0,0)
    for i in range(0,len(original),96):
        old=np.linalg.norm(original[i:i+96,None]-original[None,:],axis=2)
        new=np.linalg.norm(current[i:i+96,None]-current[None,:],axis=2)
        difference=old-new
        for absolute_value in (True,False):
            score=abs(difference) if absolute_value else difference
            a,b=np.unravel_index(np.argmax(score),score.shape)
            candidate=(float(score[a,b]),i+int(a),int(b))
            if absolute_value:absolute=max(absolute,candidate)
            else:shortening=max(shortening,candidate)
    def record(selected,denominator):
        length,i,j=selected
        def squared(P):
            return sum((Fraction.from_float(float(x))-Fraction.from_float(float(y)))**2 for x,y in zip(P[i],P[j],strict=True))
        a,b=squared(original),squared(current)
        k=max(0,int(np.floor(length/denominator*1.e6))-1)
        required=Fraction(denominator*k,10**6)
        residual=a+b-required**2
        strictly_separated=residual>0 and residual**2>4*a*b
        signed=denominator==2 or a>b
        return dict(observed=length/denominator,indices=[i,j],labels=[mesh.label(i),mesh.label(j)],
              lower_millionths=k if strictly_separated and signed else 0)
    pair=record(absolute,2);shrink=record(shortening,1)
    result=registered(original,current,mesh.label,exact=True)
    result['all_labelled_chord_comparison']=pair
    result['all_labelled_chord_shortening']=shrink
    result['combined_binary_lower_millionths']=max(pair['lower_millionths'],result['binary_lower_millionths'])
    return result

