"""Exchange principal-radius contacts using supports on the actual Gauss sphere.

The added functions have zero support and zero tangential gradient at the
terminal landmark normals. Their shapes can therefore change the terminal
principal radii without changing those world points.
"""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import linprog
from shoot_actual_periods_and_project_contact import Bank,Base
from gauss_support_on_two_period_return import Section,physical
from constant_area_parallel_repair import report

def mark_mask(n,mark):
    count=len(n)
    f=np.ones(count);g=np.zeros((count,3));B=np.zeros((count,3,3))
    for d in mark:
        # n and d are unit vectors. The spherical gradient at d vanishes.
        delta=.12
        z=np.maximum(0.,1+(n@d-1)/delta)
        v=1-z**4
        e=(-4*z**3/delta)[:,None]*d
        E=(-12*z*z/delta**2)[:,None,None]*np.outer(d,d)
        B=v[:,None,None]*B+f[:,None,None]*E+g[:,:,None]*e[:,None,:]+e[:,:,None]*g[:,None,:]
        g=v[:,None]*g+f[:,None]*e
        f=f*v
    return f,g,B

def functions(n,dn,dirs,marks):
    mask,grad,hes=mark_mask(n,marks)
    Z=[];C=[]
    for row in dirs:
        axis,v,cut=row[:3],row[3:6],row[6]
        k=n@axis;x=np.maximum(0.,(k-cut)/(1-cut))
        phi=x**4;dphi=4*x**3/(1-cut);ddphi=12*x*x/(1-cut)**2
        l=n@v
        h=.5*l*l*phi
        A=l[:,None]*phi[:,None]*v+(.5*l*l*dphi)[:,None]*axis
        H=(phi[:,None,None]*np.outer(v,v)+(l*dphi)[:,None,None]*(np.outer(v,axis)+np.outer(axis,v))+
           (.5*l*l*ddphi)[:,None,None]*np.outer(axis,axis))
        H=mask[:,None,None]*H+h[:,None,None]*hes+A[:,:,None]*grad[:,None,:]+grad[:,:,None]*A[:,None,:]
        A=mask[:,None]*A+h[:,None]*grad
        h=h*mask
        b=h-(n*A).sum(axis=1)
        Z.append(A+b[:,None]*n)
        dh=dn@H
        C.append(b[:,None,None]*dn+dh-(dh*n[:,None,:]).sum(axis=2)[:,:,None]*n[:,None,:])
    return np.stack(Z,axis=1),np.stack(C,axis=1)

def old(st,y,w,axes):
    sec=Section(st,y,axes)
    c=sec.proj@w
    sec.x+=np.einsum('nkc,k->nc',sec.Z,c)
    sec.T+=np.einsum('nksc,k->nsc',sec.B,c)
    return sec

def make(st,y,w,axes,dirs,marks):
    s=old(st,y,w,axes)
    s.Z,s.B=functions(s.N,s.D,dirs,marks)
    n=s.n;G=s.T[:n]@s.T[:n].transpose(0,2,1);rho=np.sqrt(np.linalg.det(G))
    ell=np.einsum('n,nsc,nksc->k',rho,np.linalg.solve(G,s.T[:n]),s.B[:n],optimize=True)/n
    e=ell@ell
    s.proj=(e*np.eye(len(dirs))-ell[:,None]*ell[None,:])/(e+1.e-16)
    s.area=rho.mean()
    return s

def choose(bank,hot,clock,control,axes):
    found=[]
    for t in hot:
        sec=old(bank.at(t),clock(t),control(t),axes)
        T=sec.T;G=T@T.transpose(0,2,1);Q=np.linalg.inv(np.linalg.cholesky(G))
        ev,U=np.linalg.eigh(Q@(-T@sec.D.transpose(0,2,1))@Q.transpose(0,2,1))
        V=Q.transpose(0,2,1)@U
        for ij in np.argsort(-abs(ev).ravel())[:32]:
            i,j=divmod(int(ij),2)
            n=sec.N[i];v=V[i,:,j]@T[i];v/=np.linalg.norm(v)
            if any(n@k[:3]>.978 and abs(v@k[3:6])>.9 for k in found):continue
            found.append(np.r_[n,v,.82])
            if len(found)>=56:return np.array(found)
    return np.array(found)

def objective(value,h0):
    per,_,z=value[:3]
    return 6.*max(0.,max(z[1:])-.9955)+3*max(abs(per-h0))+.065*z[0]
def fit(sec,start,h0):
    w=start.copy()
    m=len(w);history=[]
    for j in range(7):
        z=sec.evaluate(w,True);h,P,_,y,J,kind=z[:6]
        P=np.vstack((P,-P));hr=np.r_[h-h0,h0-h]
        ext=np.c_[-(kind==0).astype(float),-(kind!=0).astype(float),np.zeros(len(y))]
        A=np.vstack((np.c_[J,ext],np.c_[P,np.zeros((4,2)),-np.ones(4)]))
        res=linprog(np.r_[np.full(m,0.),.065,6.,3.],A_ub=A,b_ub=-np.r_[y,hr],
                    bounds=[(max(-.003,-.011-c),min(.003,.011-c)) for c in w]+[(0,None),(.9955,None),(0,None)],method='highs')
        if not res.success:break
        cost=objective(z,h0)
        for alpha in (1.,.5,.25,.125,.0625):
            nw=w+alpha*res.x[:m]
            if objective(sec.evaluate(nw),h0)<cost-4e-7:
                w=nw;history.append(1);break
        else:break
    return w,len(history)

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);base=Base(p)
    a=np.load(p/'first_world_and_common_tensor_on_the_released_equal_area_torus.npz')
    sh=np.load(p/'period_shooting_and_geometry_on_the_released_torus.npz')
    prev=np.load(p/'exactly_area_neutral_gauss_supports_after_the_two_period_return.npz')
    y=PchipInterpolator(sh['times'],sh['controls'],axis=0)
    w=PchipInterpolator(prev['time'],prev['control'],axis=0);axes=prev['axes']
    score=prev['held_metrics'][:,1,3:5].max(axis=1)
    order=np.argsort(-score)
    take=order[::max(1,len(order)//44)]
    missing=order[:30]
    marks=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())['exact_material_labels']
    cr=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')['raw_chord_labels'].reshape(-1,2)
    marks=np.unique(np.vstack((np.array(marks),cr)),axis=0)
    extra=np.unique(prev['feet'][np.r_[take,missing],1].reshape(-1,2),axis=0)
    b=Bank(base,(27,33),.37,np.vstack((extra,marks)),float(a['common_scalar']),a['tensor'])
    terminal=b.at(1.);markN=physical(terminal,y(1.))[2][-len(marks):]
    dirs=choose(b,prev['held'][np.r_[missing,take]],y,w,axes)
    # Broader independent principal directions permit the period response
    # to move without forcing it through one isolated high-curvature spot.
    for j in range(14):
        z=(2*j+1)/14-1;ang=np.pi*(3-np.sqrt(5))*j
        n=np.r_[np.sqrt(1-z*z)*np.cos(ang),np.sqrt(1-z*z)*np.sin(ang),z]
        u=np.r_[-np.sin(ang),np.cos(ang),0.]
        dirs=np.vstack((dirs,np.r_[n,u,.27]))
    def section(bank,t):return make(bank.at(t),y(t),w(t),axes,dirs,markN)
    zero=np.zeros(len(dirs));h0=section(b,0.).evaluate(zero)[0]
    ts=np.unique(np.r_[prev['time'],prev['held'][missing],prev['held'][order[score[order]>1.002][::5]]]);out=[];counts=[];feet=[]
    for t in ts:
        sec=section(b,t);c0=zero.copy() if t<=1/16 or not out else out[-1].copy()
        if objective(sec.evaluate(c0),h0)>objective(sec.evaluate(zero),h0):c0=zero.copy()
        c,num=(zero.copy(),0) if t<=1/16 else fit(sec,c0,h0)
        c=np.rint(c*2**36)/2**36;out.append(c);counts.append(num);feet.append(sec.evaluate(c)[6])
    out=np.array(out);field=PchipInterpolator(ts,out,axis=0)
    bh=Bank(base,(43,53),.79631,np.unique(np.vstack((extra,*feet)),axis=0),float(a['common_scalar']),a['tensor'])
    hh=section(bh,0.).evaluate(zero)[0]
    ht=np.unique(np.r_[ts,(ts[:-1]+ts[1:])/2,prev['held'],(np.arange(151)+.392)/151])
    prices=[];active=[]
    for t in ht:
        sec=section(bh,t);r=[]
        for c in (zero,field(t)):
            v=sec.evaluate(c)
            r.append([*v[0]-hh,*v[2],v[9]]);active.append(v[6])
        prices.append(r)
    prices=np.array(prices)
    final=section(b,1.);Z=final.Z[-len(marks):]
    rr=dict(dirs=len(dirs),nodes=len(ts),independent_times=len(ht),sites=len(bh.q),accepted=int(sum(counts)),
            base_child_max=abs(prices).max(axis=0).tolist(),terminal_position_columns_max=float(abs(Z).max()),
            initial_controls_zero=bool(not np.any(out[0])))
    print('anchored anisotropic support response',rr,flush=True)
    np.savez_compressed(o/'anisotropic_radius_controls_with_exact_zero_terminal_marker_displacement.npz',axes=dirs,mark_normals=markN,
        time=ts,control=out,steps=counts,held=ht,price=prices,feet=np.array(active).reshape(len(ht),2,-1,2))
    report(o,'anisotropic_gauss_hessian_phase_i_with_terminal_anchor_and_area_constraints.json',rr)
if __name__=='__main__':main()
