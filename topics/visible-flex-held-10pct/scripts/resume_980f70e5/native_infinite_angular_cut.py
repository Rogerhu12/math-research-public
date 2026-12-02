"""Verify the untruncated infinite angular cut relation and all its output slope frequencies for the saved finite input directions."""
import argparse
import json
from fractions import Fraction
from pathlib import Path

import numpy as np

from native_interval_physical_slope import BITS,DEN,Box,Dual,derivative,number,sha
from native_continuous_angular_cut import phi,ball

b=Box.point
R=Fraction(5,4)


def nonnegative(q):
    hi=q.magnitude();return Box(hi,hi)


def trigonometry():
    c=b(0)
    for _ in range(7):c=((1+c)/2).sqrt()
    s=(1-c*c).sqrt();x=b(1);y=b(0);values=[]
    for _ in range(512):values.append((x,y));x,y=x*c-y*s,x*s+y*c
    rt=b(2).sqrt();C=np.empty((512,129),dtype=object);S=np.empty((512,32),dtype=object)
    for a in range(512):
        C[a,0]=b(1)
        for j in range(1,129):C[a,j]=rt*values[a*2*j%512][0]
        for j in range(1,33):S[a,j-1]=rt*values[a*2*j%512][1]
    return C,S


def major(l,p,t,W,E):
    # Elementwise complex modulus bound for the holomorphic branch of Phi on the declared annulus.
    k=l+t;V=2*k+k*k+E*p*p;u=W*V;assert u.h<b(Fraction(1,4)).l
    dmin=(1-u).sqrt();dmax=(1+u).sqrt();ssmin=1-W*p*p;ssmax=1+W*p*p;assert ssmin.l>0
    fc=u*(2+dmax)/(2*dmin);gc=W*(p*p+ssmax*V)/(ssmin*dmin)
    return (k*k+E*p*p)/2+k*t+V*fc+(1+k)*t*gc


def solve(data,stage,cert,C,S,galerkin):
    js=json.loads(data.read_text());doc=json.loads((cert/'return.json').read_text());m=32;n=512;freq=list(range(2,65,2))
    assert js['modes']==m and js['quadrature']==n and js['freq']==freq and js['orientation']==1
    assert doc['finite_certificate'] and sha(cert/'claim-graph.npy')==doc['claim'] and sha(stage/'root/verified-state.npz')==doc['source_root']
    with np.load(stage/'root/verified-state.npz') as so:
        y=so['states'][0];old=y.copy();old[m:]*=js['rho'];assert np.array_equal(old,js['state'][:2*m]);assert np.array_equal(so['graph'].ravel(),js['graph'])
    assert json.loads((stage/'jets/jets.json').read_text())['jets']==js['jets']
    pre=js['g'];r=b(pre['r']);w=b(pre['w']);mu=b(js['mu']);W=w*w;E=1+W;rt=b(2).sqrt();rho=b(2048).sqrt().sqrt()
    fac=b(12).sqrt()*mu/(rt*r*r*r*r*W);gam=fac*rho*w/(r*r*r*r);rad=b(float(.295));assert r.l==r.h==rad.l==rad.h
    coeff=np.array([-k*r*r*r*b(float(q))/(rt*w) for k,q in zip(freq,y[:m],strict=True)],dtype=object)
    tc=np.array([k*p for k,p in zip(freq,coeff,strict=True)],dtype=object);target=np.array([fac*rho*b(float(j)) for j in y[m:]],dtype=object)
    weight=[b(R**k+R**(-k))/rt for k in freq]
    amp=lambda arr:sum(nonnegative(q)*v for q,v in zip(arr,weight,strict=True))
    PM=amp(coeff);TM=amp(tc);targetM=amp(target);radius=b(Fraction(1,32));dc=b(Fraction(1,16))
    selfmap=targetM+major(radius,PM,TM,W,E);assert selfmap.h<radius.l
    eta=major(radius+dc,PM,TM,W,E)/dc;assert eta.h<b(Fraction(1,4)).l
    Pder=major(radius,PM+dc,TM,W,E)/dc;Tder=major(radius,PM,TM+dc,W,E)/dc
    G=np.load(cert/'claim-graph.npy');ivG=np.empty_like(G,dtype=object)
    for i in range(m):
        ee=b(doc['claim_row_sum_errors'][i]).h
        for j in range(m):ivG[i,j]=ball(b(float(G[i,j])),ee)
    cr=C[:,1:m+1];P=S@coeff;T=cr@tc;ta=cr@target
    gfield=cr@ivG;scale=[-k/(rt*r) for k in freq]
    z=np.empty((n,m),dtype=object);rooterr=0
    for a in range(n):
        # A posteriori radius for the true scalar root at this exact algebraic angle.
        x=b(js['angular_L_P_Pt_D_A'][a][0]);assert x.magnitude()<radius.l
        for _ in range(3):
            t=ta[a]-phi(x,P[a],T[a],W,E);x=Box((t.l+t.h)//2,(t.l+t.h)//2);assert x.magnitude()<radius.l
        res=(x-ta[a]+phi(x,P[a],T[a],W,E)).magnitude();err=-((-res*DEN)//(DEN-eta.h));rooterr=max(rooterr,err)
        l=ball(x,err);dl=phi(Dual(l,1),Dual(P[a]),Dual(T[a]),Dual(W),Dual(E)).p
        dp,dt=derivative(l,P[a],T[a],W,E)
        for j in range(m):z[a,j]=(gam*gfield[a,j]-scale[j]*(dp*S[a,j]+dt*freq[j]*cr[a,j]))/(1+dl)
    # The analytic bound applies to the entire angular derivative, independently for every original input column.
    Zmax=[]
    for j in range(m):
        q=(nonnegative(gam)*amp(ivG[:,j])+nonnegative(scale[j])*weight[j]*(Pder+freq[j]*Tder))/(1-eta)
        Zmax.append(q)
    raw=C.T@z/n;alias=b(Fraction(2,R**n-1));rows=np.empty_like(raw)
    for i in range(129):
        mode=2*i;cw=b(1) if not i else b(R**mode+R**(-mode))/rt
        for j in range(m):
            v=ball(raw[i,j],(alias*cw*Zmax[j]).h)
            rows[i,j]=rad*(v if not i else rt*v+(b(mode**2)/r if mode==freq[j] else 0))
    high=(2*rad*max(Zmax,key=lambda v:v.h)/b(R**258)).h
    gal=next(q for q in galerkin['sources'] if q['source_root']==doc['source_root'])
    assert gal['material']==sha(data) and gal['certificate']==sha(cert/'return.json')
    lg=b(gal['maximum_L_in_complex_annulus']);p33=b(gal['maximum_P_in_complex_annulus']);t33=b(gal['maximum_Ptheta_in_complex_annulus'])
    assert lg.h<radius.l
    # The Galerkin root cancels the mean and first 32 cosine coefficients in its pointwise residual.
    tail=2*major(lg,p33,t33,W,E)/b(R**66*(1-R**(-2)))
    galerkin_error=tail/(1-eta)
    return rows,high,dict(field=doc['field'],metric=doc['metric'],root=doc['source_root'],material=sha(data),certificate=sha(cert/'return.json'),
                          holomorphic_radius_num=5,holomorphic_radius_den=4,fixed_point_ball=number(radius.h,True),maps_into=number(selfmap.h,True),
                          contraction=number(eta.h,True),P_complex=number(PM.h,True),Ptheta_complex=number(TM.h,True),target_complex=number(targetM.h,True),
                          true_roots_at_512_angles_max_error=number(rooterr,True),all_columns_direction_annular_bound=number(max(q.h for q in Zmax),True),
                          physical_coefficients_m_ge_258_upper=number(high,True),true_finite_projection_residual_tail=number(tail.h,True),
                          finite_vs_infinite_angular_root_real_error=number(galerkin_error.h,True))


def run(a):
    C,S=trigonometry();allv=[];info=[];tail=[];gal=json.loads(a.galerkin.read_text())
    for f,s,c in zip(a.materials,a.stages,a.certificates,strict=True):
        v,t,d=solve(f,s,c,C,S,gal);allv.append(v);tail.append(t);info.append(d)
    rows=[]
    for (i,j),v in np.ndenumerate(allv[1]-allv[0]):rows.append((max(0,v.l,-v.h),v.magnitude(),i,j,v.l,v.h))
    peak=max(rows,key=lambda v:v[0]);i,j=peak[2:4];assert i>0
    other=max(sum(tail),max(q[1] for q in rows if q[2:4]!=(i,j)))
    result=dict(source=sha(Path(__file__)),interval_source=sha(Path(__file__).with_name('native_interval_physical_slope.py')),
                projection_source=sha(Path(__file__).with_name('native_continuous_angular_cut.py')),galerkin_receipt=sha(a.galerkin),sources=info,
                finite_input_columns=32,explicit_true_output_modes=[0,256,2],all_higher_even_modes_included=True,
                max_entry=[number(peak[0],False),number(max(peak[1],other),True)],unique=peak[0]>other,mode=[2*i,2*(j+1)],
                witness_signed=[number(peak[4],False),number(peak[5],True)],other_entries_upper=number(other,True),
                all_m_ge_258_difference_upper=number(sum(tail),True),integer_bits=BITS)
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('materials','stages','certificates'):p.add_argument('--'+k,nargs=2,type=Path,required=True)
    p.add_argument('--galerkin',type=Path,required=True);p.add_argument('--out',type=Path,required=True);run(p.parse_args())
