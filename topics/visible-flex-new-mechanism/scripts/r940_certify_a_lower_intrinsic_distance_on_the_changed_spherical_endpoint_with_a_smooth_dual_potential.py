"""Optimize one smooth global potential, then enclose its physical Lipschitz constant on the entire reciprocal sphere."""
import sys,json
from pathlib import Path
import numpy as np
from numba import njit
from flint import arb,ctx
from scipy.optimize import linprog
import r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie as mass
import r940_change_the_true_terminal_sphere_to_lengthen_every_retained_shortcut_between_its_two_actual_macro_marks as first
A,S,M,Q,B=mass.add,mass.sub,mass.mul,mass.sq,mass.scale

@njit
def inv(v):
    assert v[0]>0
    return mass.outward(1/v[1],1/v[0])
@njit
def price(G,H,gb,hb,n,s,d,amp):
    # Geometry and the two covariant components of the potential derivative are in the same meridian frame.
    high=0.;lowdet=1e10;bad=0;address=(-1,-1);step=np.pi/n;one=(1.,1.)
    for i in range(n):
        for j in range(2*n):
            _,g,_,_=mass.cell(G,i,j,gb,step,False)
            _,h,_,_=mass.cell(H,i,j,hb,step,False)
            u,x,y,a,b,c=g
            ui=inv(u);ui2=Q(ui);w2=A(A(Q(u),Q(x)),Q(y));wi2=inv(w2)
            wi=mass.outward(np.sqrt(wi2[0]),np.sqrt(wi2[1]));aa=A(M(a,x),M(b,y));bb=A(M(b,x),M(c,y))
            p=B(h[1],amp);q=B(h[2],amp)
            # adj(g)[dpsi,dpsi] = g[(q,-p),(q,-p)].
            vx=q;vy=B(p,-1.);xv=A(M(x,vx),M(y,vy));av=A(M(a,vx),M(b,vy));bv=A(M(b,vx),M(c,vy))
            normv=A(Q(vx),Q(vy));va=A(M(av,vx),M(bv,vy));gav=A(M(x,av),M(y,bv))
            energy=A(B(M(ui2,A(normv,M(ui2,Q(xv)))),s*s),A(B(M(M(ui,wi),va),2*s*d),B(M(wi2,S(A(Q(av),Q(bv)),M(wi2,Q(gav)))),d*d)))
            # The parallel-area factor multiplies the oriented raw area. Its square yields det g.
            ua=M(u,wi);tr=M(ua,S(A(a,c),M(wi2,A(M(x,aa),M(y,bb)))))
            kk=M(Q(M(Q(u),wi2)),S(M(a,c),Q(b)))
            omega=A((s*s,s*s),A(B(tr,s*d),B(kk,d*d)))
            detg=M(M(w2,M(ui2,Q(ui2))),Q(omega))
            lowdet=min(lowdet,detg[0])
            if detg[0]<=0:bad+=1;continue
            bound=mass.outward(0.,energy[1]/detg[0])[1]
            if bound>high:high=bound;address=(i,j)
    return high,lowdet,bad,address

def calibrate(m,sc,marks,cfg):
    basis=m.tab(marks)[0][:,1:];objective=basis[0]-basis[5]
    n=first.joint.sphere(cfg['fine_level'])[0];P=sc.metric(n)[0];bg=m.tab(n)[1][:,1:];Gi=np.linalg.inv(P)
    work=first.joint.sphere(2)[0];E=sc.metric(work)[0];V=np.linalg.inv(np.linalg.cholesky(E)).transpose(0,2,1);g=m.tab(work)[1][:,1:]
    ang=2*np.pi*np.arange(12)/12;dirs=np.stack((np.cos(ang),np.sin(ang)))
    bank=np.einsum('nka,naj,jb->nbk',g,V,dirs).reshape(-1,len(objective));record=[];best=-1.
    for i in range(cfg['iterations']):
        ans=linprog(-objective,A_ub=bank,b_ub=np.ones(len(bank)),bounds=[(-10.,10.)]*len(objective),method='highs')
        assert ans.success,ans.message
        p=np.einsum('nka,k->na',bg,ans.x);v=np.einsum('nab,nb->na',Gi,p);ratio=np.sqrt(np.sum(p*v,axis=1))
        score=float(objective@ans.x/max(ratio));record.append([i,len(bank),-ans.fun,ratio.max(),score])
        if score>best:best=score;co=np.r_[0.,ans.x.copy()]
        if i%5==0:print('SAMPLED GLOBAL SMOOTH DISTANCE DUAL',record[-1],flush=True)
        if max(ratio)<1.0005:break
        ids=np.argpartition(ratio,-100)[-100:];ids=ids[ratio[ids]>1.0002]
        direction=v[ids]/ratio[ids,None];bank=np.vstack((bank,np.einsum('nka,na->nk',bg[ids],direction)))
    return co,np.asarray(record)

def exact_difference(axes,c,marks):
    vals=[]
    for i in (0,5):
        n=[mass.dy(x) for x in marks[i]];length=sum(z*z for z in n).sqrt();n=[z/length for z in n];value=arb(0);k=0
        for ell in range(7):
            for j in range(2*ell+1):
                z=sum(t*mass.dy(y) for t,y in zip(n,axes[k]));value+=mass.dy(c[k])*mass.legendre(ell,z)[0];k+=1
        vals.append(value)
    return vals[0]-vals[1]

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=160
    get=lambda name:np.load(next(root.rglob(name)))
    data=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    balance=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    ten=get('physical-shortcut-exchange-on-the-terminal-three-integral-sphere.npz')
    twenty=get('projected-terminal-physical-coefficients-and-independent-addresses.npz')
    ax=get('analytic-reciprocal-sphere-6-0.npz')['axes'];mod=first.joint.Model(6)
    mod.centers=list(np.split(ax,np.cumsum([2*j+1 for j in range(6)])))
    marks=ten['terminal_directions'][:6];ang,w=first.joint.quad(cfg['quad']);tab=mod.tab(ang)
    donor=data['donor'];raw=first.last.RawGeometry(ax,ang);z=raw.B@data['coeff'][0]
    _,_,ar,me,_=first.geo.moments(z,np.zeros_like(z),raw.B@donor,w,0.,0.,True);ref=np.array([me,me**2-4*np.pi*ar])
    def section(c):
        cc,_=first.prev.fit_mass(c,donor,tab,w,float(data['target']))
        return first.prev.Section(mod,cc,float(balance['offset']),tab,w,donor,ref)
    for name,c in [('raw-base',ten['coefficients'][0]),('after-twenty',twenty['coefficients'][-1])]:
        sc=section(c);co,rec=calibrate(mod,sc,marks,cfg);amp=64.;I=mass.build_samples(ax,np.vstack((sc.c,co/amp)))
        diff=exact_difference(ax,co,marks);best=0.;bounds=[]
        for n in cfg['grids']:
            ip=mass.WorldGrid.axes(None,2*n,False,False)
            G=mass.grid(I[:,:,0],ip);H=mass.grid(I[:,:,1],ip)
            high,det,bad,pos=price(G,H,mass.bounds(G,n),mass.bounds(H,n),n,float(sc.s),float(sc.d),amp)
            if bad==0:
                lower=diff/(mass.dy(high)+arb('1e-9')).sqrt()
                best=max(best,float(lower.lower())-2e-8)
            print('COMPLETE DUAL POTENTIAL OF THE LITERAL ENDPOINT',name,n,float(diff.mid()),high,det,bad,pos,best,flush=True)
            bounds.append([n,high,det,bad,*pos,best])
            np.savez_compressed(out/(name+'-true-dual-distance-calibration.npz'),coefficients=sc.c,scale=sc.s,offset=sc.d,axes=ax,marks=marks,potential=co,sampled=rec,directed=bounds)
if __name__=='__main__':main()
