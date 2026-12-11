"""Release the physical inner pose on the eight attained Hu fields, preserving a verified diameter budget."""
from pathlib import Path
import sys,json
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction

def main(argv):
    fs,ps,cs,bs,ds,ks,ms,nest,interval,parent,radial,out=map(Path,argv)
    import importlib.util
    def module(p,n):
        sp=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
    F,P,C,B,D,K,M,N,J=[module(p,n) for p,n in zip((fs,ps,cs,bs,ds,ks,ms,nest,interval),'FPCBDKMNJ')]
    rad=D.reference(F,P,C,B,radial);pfile=next(parent.rglob('nested-full-circumference-worlds.json'))
    old=json.loads(pfile.read_text());st=len(old['records'])
    if st!=8:raise ValueError(('eight attained nested fields required',st))
    current=np.load(pfile.parent/('nested-finite-circumference-cap-%02d.npz'%st))['coefficient']
    c=current.copy();p,q=old['mark_phases'];out.mkdir(parents=True,exist_ok=True)
    actual_cap=J.certify(current,rad.a,rad.b,25,8)
    if actual_cap['angular_clock_unresolved_radial_cells'] or actual_cap['least_normalized_tangent_speed']<=0:
        raise ValueError('positive arclength chart not certified on the actual parent')
    cap_n=actual_cap['cap_radius_upper'];side_n=actual_cap['diameter_upper']//2
    if max(cap_n,side_n)*2000000>=2774474*J.S:raise ValueError('planned diameter budget does not enclose the actual nine input fields')
    # Fixed decimal budget; signed focal numerator from the stored kernel is at radius .29.
    rstar=.2774474;fmax=float(Fraction(29,100)/Fraction(2774474,10000000))
    def bound(z):
        # At fixed material point, every radial B-spline is a partition of unity, and
        # the polar rigid block rotates a vector of length < 1.26. Use 1.27 here.
        groups=z[:-3].reshape(-1,19);base=current[:-3].reshape(-1,19);j=0;v=[Fraction(0)]*3
        for k in range(9):
            for typ in range(3):
                if not k and typ==1:continue
                v[typ]+=max(abs(Fraction.from_float(float(a))-Fraction.from_float(float(b))) for a,b in zip(groups[j],base[j]))
                j+=1
        a,x,h=[abs(Fraction.from_float(float(z[i]))-Fraction.from_float(float(current[i]))) for i in (-3,-2,-1)]
        point=J.root(J.I(sum(q*q for q in v)))[1]+J.I(Fraction(127,100)*a+x+h)[1]
        return cap_n+point
    def scan(z,rs,na):
        class Space:
            @staticmethod
            def Fields(rad,rr,theta,n,k):return F.Fields(rad,rr,theta,25,8)
        rr=[K.one_ring(Space,rad,float(x),na,z) for x in rs]
        return dict(error=max(x['error'] for x in rr),raw_focal=max(x['focal'] for x in rr),
          physical_focal=max(x['focal'] for x in rr)/fmax,projection=min(x['projection'] for x in rr),
          height=min(x['bottom_height'] for x in rr),projected_radius=max(x['maximum_projected_radius'] for x in rr),
          error_r=float(rs[np.argmax([x['error'] for x in rr])]),focal_r=float(rs[np.argmax([x['focal'] for x in rr])]))
    class Space:
        @staticmethod
        def Fields(rad,rr,theta,n,k):return F.Fields(rad,rr,theta,25,8)
    rings=np.unique(np.r_[.003,.013,.035,.04,rad.breaks,np.linspace(rad.a,rad.b,56),rad.g[0][0]+.00047,rad.g[1][0]-.00052])
    fine=np.unique(np.r_[.0017,.021,.04,rad.breaks,np.linspace(rad.a,rad.b,103),rad.g[0][0]+.00036,rad.g[1][0]-.00049,1.057])
    par=scan(c,fine,131);marks,grad,weights=N.signed(F,K,M,rad,c,p,q,True)
    fdvec=np.zeros(len(c));fdvec[-3:]=np.array([.5,-.7,.37]);fdvec[:8]=np.linspace(-.1,.1,8)
    hh=1e-6
    m1=N.signed(F,K,M,rad,c+hh*fdvec,p,q,False,weights);m0=N.signed(F,K,M,rad,c-hh*fdvec,p,q,False,weights)
    err=abs((m1-m0)/(2*hh)-grad@fdvec)/(1+abs(grad@fdvec))
    if err>1e-6:raise ArithmeticError(('actual moving polar plate sensitivity',err))
    history=[];reject=[];left=min(marks.values());initial_metric=par['error']
    print('COMPLETE ATTAINED PARENT, FREE PLATE LOAD, SIGNED WITNESS',actual_cap,err,par,marks,flush=True)
    def save():
        np.savez_compressed(out/('whole-hu-world-with-free-inner-pose-%02d.npz'%len(history)),coefficient=c)
        (out/'actual-free-pose-third-hu-world-family.json').write_text(json.dumps(dict(parent_enclosure=actual_cap,
          registered_phases=[p,q],parent_witness=left,truth=par,marks=marks,records=history,rejected=reject,
          parent_metric=initial_metric,diameter_budget=2.774474,projection_and_curvature_sampled=True,
          coefficient_perturbation_radius_upper=bound(c)),indent=2))
    save()
    for st in range(14):
        rings=np.unique(np.r_[rings,par['error_r'],par['focal_r']])
        G=[];H=[]
        for rad0 in rings:
            _,ee=K.one_ring(Space,rad,float(rad0),73,c,True);G.extend(ee)
            H.extend(N.geometry(F,rad,float(rad0),73,c))
        es=np.array([x[0] for x in G]);ej=np.vstack([x[1] for x in G]);fs=np.array([x[0] for x in H]);fj=np.vstack([x[1] for x in H])
        marks,grad,weights=N.signed(F,K,M,rad,c,p,q,True);prev=min(marks.values());yes=False
        # Finite designs are compared on a common registered radial metric coming from
        # each actual candidate. The true .30 material threshold remains the endpoint goal.
        for price,tr in ((.025,.014),(.09,.006),(.35,.0025)):
            ub=min(initial_metric+.007,par['error']+.0015)
            A=np.vstack((np.c_[ej,-np.ones(len(G))],np.c_[fj,np.zeros(len(H))]))
            sol=linprog(np.r_[-grad,price],A_ub=A,b_ub=np.r_[-es,.998*fmax-fs],
               bounds=[(-tr,tr)]*(len(c)-3)+[(-2.5*tr,2.5*tr),(-1.9*tr,1.9*tr),(-1.9*tr,1.9*tr),(0,ub)],method='highs')
            if not sol.success:continue
            for k in range(9):
                gain=2.**-k;test=c+gain*sol.x[:-1]
                size=bound(test)
                if 2*max(side_n,size)*1000000>2774474*J.S:continue
                rough=scan(test,rings,73)
                if rough['error']>ub+.0002 or rough['physical_focal']>.999 or rough['projection']<.04:continue
                val=scan(test,fine,131)
                if val['error']>ub or val['physical_focal']>.999 or val['projection']<.04 or val['height']<.278 or val['projected_radius']>1.0600000001:
                    rings=np.unique(np.r_[rings,val['error_r'],val['focal_r']]);reject.append(val);continue
                w=N.signed(F,K,M,rad,test,p,q,False);lo=min(w.values())
                if lo<=prev+max(1e-6,.05*max(val['error']-par['error'],0)):continue
                c=test;par=val;marks=w;history.append(dict(gain=gain,physical_central_pose=c[-3:].tolist(),
                   marks=w,independent=val,cap_radius_numerator_bound=size));save();yes=True
                print('ACTUAL INCREASE OF BOTH-SIGN MARK WITH THE MOVING INNER PLATE',len(history),w,val,flush=True);break
            if yes:break
        if not yes:break
    final=J.certify(c,rad.a,rad.b,25,8)
    (out/'complete-phase-and-diameter-enclosure-of-the-new-free-inner-plate.json').write_text(json.dumps(final,indent=2))
    print('ALL-PHASE DIRECTED PHYSICAL CAP',final,flush=True)
if __name__=='__main__':main(sys.argv[1:])
