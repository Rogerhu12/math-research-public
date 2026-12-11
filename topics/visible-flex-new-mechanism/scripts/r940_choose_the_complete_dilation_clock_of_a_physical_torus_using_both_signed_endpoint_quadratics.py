"""Choose one physical dilation clock using both orientation witnesses and a whole-movie reach allowance."""
import numpy as np


def intersect(windows, allowed):
    return [(max(a,c),min(b,d)) for a,b in windows for c,d in allowed if max(a,c)<=min(b,d)]


def signed_windows(terms, relative, material_distance, minimum_ratio):
    """Floating proposals for endpoint ratios; the final moved landmarks require directed evaluation."""
    sl,su=relative
    windows=[(max(0.,minimum_ratio),np.inf)]
    for A,B,T in terms:
        constant=A-material_distance**2
        if B<0:raise ValueError("negative terminal variance")
        if B==0:
            if T>0:allowed=[(0.,constant/(2*T*su))]
            elif T<0:allowed=[(constant/(2*T*sl),np.inf)]
            elif constant<0:return []
            else:continue
        else:
            disc=T*T-B*constant
            if disc<=0:continue
            root=np.sqrt(disc)
            # Compute the smaller root through the product if their magnitudes are far apart.
            q=T+np.copysign(root,T if T else 1.)
            x,y=sorted((q/B,constant/q)) if q else (0.,0.)
            allowed=[(0.,x/su),(y/sl,np.inf)]
        windows=intersect(windows,allowed)
    return windows


def fit(times, limits, inverse_reach, windows, denominator=2**34):
    """Solve the measured scale problem. Ratios and constraints on the restored curve are repriced."""
    times=np.asarray(times);m,M=np.asarray(limits).T;c=np.broadcast_to(inverse_reach,m.shape)
    if (times[0]!=0 or times[-1]!=1 or not np.all(np.diff(times)>0)
            or not np.all((0<m)&(m<=M)&(c>0)) or c[0]>1):
        raise ValueError("invalid physical dilation input")
    local=np.max((M-m)/(M+m))
    results=[]
    for a,b in windows:
        a=max(a,c[-1])
        if a>b or b<=0:continue
        lo=max(1/m[0],1/(b*b*m[-1]))
        hi=max(M[0],np.max(c*c*M),a*a*M[-1])
        lower=max(local,(lo*hi-1)/(lo*hi+1))
        eps=min(1.-1.e-12,lower+5.e-8)
        L=(1-eps)/m;H=(1+eps)/M
        xlow=max(L[0],L[-1]/(b*b));xhigh=min(H[0],np.min(H/(c*c)),H[-1]/(a*a))
        if xlow>xhigh:continue
        x0=np.clip(1.,xlow,xhigh)
        end_low=max(L[-1],a*a*x0);end_high=min(H[-1],b*b*x0)
        if end_low>end_high:continue
        x1=np.clip(x0,end_low,end_high)
        clock=np.sqrt(np.clip((1-times)*x0+times*x1,np.maximum(L,c*c*x0),H))
        ticks=np.rint(denominator*clock).astype(np.int64)
        if min(ticks)<=0:continue
        required=np.ceil(c.astype(np.longdouble)*int(ticks[0])).astype(np.int64)
        ticks=np.maximum(ticks,required)
        ratio=ticks[-1]/ticks[0]
        if ratio<a or ratio>b:continue
        squares=(ticks/denominator)**2
        sides=[float(np.max(1-squares*m)),float(np.max(squares*M-1))]
        results.append(dict(infimum=float(lower),sides=sides,ratio=float(ratio),ticks=ticks,denominator=denominator))
    return min(results,key=lambda row:max(row['sides'])) if results else None
