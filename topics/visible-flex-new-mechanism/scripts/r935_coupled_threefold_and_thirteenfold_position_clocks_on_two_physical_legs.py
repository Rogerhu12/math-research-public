"""Choose linked physical amplitudes for a threefold bending and its nearly resonant thirteenfold companion."""
import numpy as np
from numpy.polynomial import polynomial as pol

from r935_the_bounded_high_order_response_of_the_two_actual_secondary_bodies import Piece


def block(nmode,field):
    return 1+3*nmode+9*field


def expand(old,last):
    return np.concatenate((old[:,:last],np.zeros((len(old),18)),old[:,last:]),axis=1)


def field(chart,nmode,j):
    i=nmode+3*j
    return chart.P[:,:,i:i+3]


def assemble(base,nmode,ksecondary,alpha,coef):
    """An update adds sZ + alpha*t*s*W11 + s^2*W02 to the already restored full trajectory."""
    v=np.r_[0.,coef]
    data=[v,alpha*np.r_[0.,v],pol.polymul(v,v)]
    result=base.copy()
    for j,amplitude in enumerate(data):
        for k,x in enumerate(amplitude):
            result[k,block(nmode,ksecondary+j):block(nmode,ksecondary+j)+9]+=x*np.eye(3).ravel()
    return result


def energy(charts,p,base,spec,nmode,sec,alpha,t):
    # The scalar s here is shared by both physical legs at this native load.
    coeff=np.zeros(9)
    for c in charts[:2]:
        Y=Piece(c,p,base,spec,t,None,None).X
        V=field(c,nmode,sec)+alpha*t*field(c,nmode,sec+1)
        U=field(c,nmode,sec+2)
        a=[c.L@F[:,1:3] for F in (Y,V,U)]
        gram=[sum((a[i]@a[j].swapaxes(1,2) for i in range(3) for j in range(3) if i+j==k))
              for k in range(5)]
        gram[0]=gram[0]-np.eye(2)
        wt=np.asarray(c.weights,dtype=float)
        wt=wt/wt.sum()
        for i,D in enumerate(gram):
            for j,G in enumerate(gram):
                coeff[i+j]+=np.einsum('n,nij,nij->',wt,D,G)/2.
    return coeff


def proposals(charts,p,base,spec,nmode,sec,alpha,settings):
    ts=np.asarray(settings['loads'])
    if ts[0]!=0 or ts[-1]!=1 or np.any(np.diff(ts)<=0):raise ValueError('ordered native loads from zero to one required')
    limit=settings['amplitude_bound']
    states=[np.array([0.])];costs=[np.array([0.])]
    records=[]
    for t in ts[1:]:
        c=energy(charts,p,base,spec,nmode,sec,alpha,t)
        der=pol.polyder(c)
        roots=pol.polyroots(der) if np.any(der[1:]!=0) else []
        nodes=[-limit,0.,limit]
        nodes.extend(float(v.real) for v in roots if abs(v.imag)<1.e-6 and -limit<=v.real<=limit)
        # The full path fit below is regular at the shared middle even if these finite proposals change order.
        nodes=np.array(sorted(set(nodes)))
        e=pol.polyval(nodes,c)
        states.append(nodes);costs.append(e)
        records.append(dict(load=float(t),s=nodes.tolist(),squared_gram=e.tolist(),derivative_power=der.tolist()))
    out=[]
    for reg in settings['roughness']:
        previous=np.zeros(1);back=[]
        for j in range(1,len(ts)):
            jump=(states[j][:,None]-states[j-1][None,:])**2/(ts[j]-ts[j-1])
            choices=previous[None,:]+reg*jump
            selected=np.argmin(choices,axis=1)
            back.append(selected)
            previous=choices[np.arange(len(selected)),selected]+(ts[j]-ts[j-1])*costs[j]
        ends={int(np.argmin(previous)),int(np.argmax(np.abs(states[-1]))),
              int(np.argmax(states[-1])),int(np.argmin(states[-1]))}
        for idx in sorted(ends):
            vals=[float(states[-1][idx])]
            for j in range(len(ts)-2,-1,-1):
                idx=int(back[j][idx]);vals.append(float(states[j][idx]))
            vals=np.array(vals[::-1])
            for first in (1,2):
                mat=ts[:,None]**np.arange(first,4)
                # Preserve the selected terminal amplitude exactly. One smooth polynomial supplies every load.
                sub=mat[:,:-1]-mat[:,-1,None]
                y=vals-mat[:,-1]*vals[-1]
                x=np.linalg.lstsq(sub,y,rcond=1.e-11)[0]
                scale=np.r_[np.zeros(first-1),x,vals[-1]-sum(x)]
                out.append(dict(clock=scale.tolist(),knots=vals.tolist(),roughness=reg,first_power=first))
    return out,records
