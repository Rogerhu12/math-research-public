"""All-intermediate-order prices for the three actual convective densities.
Work first in the common-curvature coordinates launched at the right of each strip.
"""
import sys,json,math
from pathlib import Path
import numpy as np
def op(a):
    return math.sqrt(np.max(np.sum(a,axis=0))*np.max(np.sum(a,axis=1)))
def price(source,metric,l,r):
    pair=[(s,m) for s,m in zip(source,metric) if s['l']>=l and s['r']<=r]
    if not pair or pair[0][0]['l']!=l or pair[-1][0]['r']!=r:raise ValueError('wrong core endpoints')
    a=[x for x,_ in pair]; m=[y for _,y in pair];n=len(a)
    if any(x['l']!=y['l'] or x['r']!=y['r'] for x,y in pair):raise ValueError('inconsistent source and metric')
    dt=np.array([x['r']-x['l'] for x in a]);z=np.sqrt([x['q'][1] for x in m]);v=2*np.array([x['radMax'] for x in m])*z
    # Launch the three independent labels at the right rim with derivative Q.
    # Its period equals the physical circumference times the mean Q there.
    # Use the common Q at the rim without normalizing its period to 2pi/3.
    # R505 bounds every complete suffix integral of the common h, hence every
    # subinterval by .401 (also by direct integration of absolute values).
    habs=np.array([x['h'] for x in a]);H=np.sum(dt*habs)*(1+1.e-10)+1.e-14
    rmin=math.exp(-H);rmax=math.exp(H)
    angle=np.array([x['hAngle'] for x in a])*dt
    beta=rmax/rmin*np.cumsum(angle[::-1])[::-1]
    mask=np.zeros((3,3));mask[0,2]=mask[2,0]=1
    s=np.array([x['s'] for x in a]);dl=np.array([x['dl'] for x in a]);dr=np.array([x['dr'] for x in a]);sp=np.array([x['sp'] for x in a])
    sm=np.array([x['radMax'] for x in m]);sv=np.array([x['radVar'] for x in m])
    S=s+sm[:,None,None]*mask
    dl=dt[:,None,None]*(dl+(sm*habs)[:,None,None]*mask)+sv[:,None,None]*mask
    dr=dt[:,None,None]*(dr+(sm*habs)[:,None,None]*mask+
        beta[:,None,None]*(sp+(2*z*sm)[:,None,None]*mask))+sv[:,None,None]*mask
    first=s[0]+m[0]['radLeft']*mask;last=s[-1]+m[-1]['radRight']*mask
    pref=(first+S+np.cumsum(dl,axis=0))/rmin
    suff=(last+S+np.cumsum(dr[::-1],axis=0)[::-1])*math.sqrt(rmax)/(rmin**1.5)
    # Only the two propagating wave densities enter the selected transfer block.
    L=np.array([op(x[:,[0,2]]) for x in pref]);R=np.array([op(x[[0,2],:]) for x in suff])
    K=np.array([op(np.array(x['b'])) for x in a])*math.sqrt(rmax/rmin)
    gain=np.array([x['rate'] for x in a])*dt
    # Retain the genuine intermediate material gain between the two insertions.
    G=np.cumsum(gain);Lsum=np.cumsum(dt*K*L*np.exp(-(G-gain)))
    p3=np.sum(dt*K*R*L)
    p4=math.sqrt(rmax/rmin)*np.sum(dt*K*R*np.exp(G)*Lsum)
    # The second insertion at its upper endpoint has the exact signed
    # material phase on the diagonal. Non-diagonal external branches
    # have only the intermediate zero-speed channel.
    second_faces=R[0]*op(first[:,[0,2]])/rmin
    second_body=sum(R[k]*op(dl[k][:,[0,2]]) for k in range(n))/rmin
    second_cross=[]
    for i in [0,2]:
        cur=s[:,i,1]
        reg=np.array([2*u['dr'][i][1]+u['dl'][i][1] for u in a])
        variation=np.sum(dt*(reg+cur*(habs+2*z*beta)))
        second_cross.append(.5*2.74*math.sqrt(rmax)/(rmin**2.5)*
                            (cur[0]+cur[-1]+variation))
    second=second_faces+second_body+max(second_cross)
    inflation=1.0000002
    return {'from':l,'to':r,'cells':n,'absH':float(np.sum(dt*habs)*inflation+1.e-12),
        'etaAngle':float(sum(angle)*inflation+1.e-12),'absoluteMixing':float(np.sum(K*dt)*inflation),
        'logPhysicalGain':float(sum(gain)*inflation+1.e-12),'frontPrimitive':float(max(L)*inflation),
        'rearPrimitive':float(max(R)*inflation),'secondBeyondLocalDiagonal':float(second*inflation),'third':float(p3*inflation),
        'fourAndHigher':float(p4*inflation),'entireThreeAndHigher':float((p3+p4)*inflation)}
if __name__=='__main__':
    s,m=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    print(json.dumps([price(s,m,l,r) for l,r in [(4.692,6.210),(4.7115,6.1909),(4.752,6.15),(4.8,6.1),(4.9,6.)]],indent=2))
