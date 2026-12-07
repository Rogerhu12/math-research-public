"""Exact dyadic screening of the finite locked diagonal with the full b interval."""
from math import isqrt
import json
D=1<<192
lo=(-(1114*D)+3*isqrt(3*D*D))//1693
hi=(-(1114*D)+3*(1+isqrt(3*D*D))+1692)//1693
blo=69717177049*D//10**11
bhi=(70254181488*D+10**11-1)//10**11

def screened(limits=(11700,65536,131072,262144,1048576),levels=(2,8,32,128,512)):
    ans={b:[] for b in levels};snap={};hp=D//2
    for j in range(8,max(limits)+1):
        # Fractions j*(j alpha + b/j - n-1/2) on the same dyadic scale.
        xl=j*j*lo+blo; xr=j*j*hi+bhi
        period=j*D
        x=xl-j*hp
        q=x//period
        d=max(0,min(x-q*period,(q+1)*period-(xr-j*hp)))
        for t in levels:
            if 4*d>t*D:continue
            # The cubic lower polynomial is increasing on d/j < .45.
            # Evaluate only when the enclosed minimum distance is within that range.
            if 20*d<9*j*D:
                # For the actual distance use a uniform monotone lower bound
                # by sin at the known lower distance (actual <= 1/2).
                den=j*j*D*D*3*10**18
                num=(2*3141592*d)*(den//10**6)-(3141593**3*d**3)
                if num>t*D*den:continue
            ans[t].append(j)
        if j in limits:
            snap[j]={t:len(ans[t]) for t in levels}
    return dict(alpha='(-1114+3sqrt(3))/1693',bInterval=['.69717177049','.70254181488'],firstIndex=8,upperIndex=max(limits),counts=snap,
                smallestThreshold2=ans[2],threshold8=ans[8],gapsAt262144={t:min([b-a for a,b in zip(z,z[1:]) if a>=262144] or [0]) for t,z in ans.items()})
if __name__=="__main__":print(json.dumps(screened(),indent=2))
