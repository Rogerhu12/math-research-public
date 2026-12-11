"""Install a spatial displacement through both caps of the recovered chiral Hu sphere."""
import json,math,sys
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import numpy as np
from scipy.spatial import cKDTree

def module(path,name):
    spec=spec_from_file_location(name,path); mod=module_from_spec(spec);spec.loader.exec_module(mod);return mod

def cutoff(r,lo,hi):
    if r<=lo:return np.array([1.,0.,0.])
    if r>=hi:return np.zeros(3)
    t=(r-lo)/(hi-lo);h=hi-lo
    return np.array([(1-t)**3*(1+3*t+6*t*t),-30*t*t*(1-t)**2/h,-60*t*(1-t)*(1-2*t)/h**2])

def orientation(phi):
    c,s=np.cos(phi),np.sin(phi)
    return np.array([[c,s,0.],[-s,c,0.],[0.,0.,-1.]])

def macro_test(x,y):
    # The closed hard equator and both antipodal material pairs are retained.
    # Translation cannot reduce the larger error of an antipodal pair. After
    # a possible horizontal reflection, a rigid matrix is a proper rotation.
    xn=np.linalg.norm(x);yn=np.linalg.norm(y)
    if xn*yn==0:return abs(xn-yn)
    def exceeds(b):
        ang=2*math.asin(min(1.,b/2.70))
        for sign in (1.,-1.):
            xp=x.copy();xp[2]*=sign
            beta=math.acos(np.clip(xp@y/(xn*yn),-1.,1.))
            least=xn*xn+yn*yn-2*xn*yn*math.cos(max(0.,beta-ang))
            if least<=b*b:return False
        return True
    lo,hi=0.,2.7
    for _ in range(46):
        mid=(lo+hi)/2
        if exceeds(mid):lo=mid
        else:hi=mid
    return lo

def fixed_support(mesh_file):
    cloud=np.load(mesh_file)['xyz']
    # The exact coordinates of each true vertex lie within 2e-6 of this input.
    # Snapping at 2^-25 adds <sqrt(3)/2^26. The earlier closest-projection
    # cover of every face moves a chordal point by at most .00116.
    grid=1<<25;v=np.rint(cloud*grid).astype(np.int64);ss=(v*v).sum(axis=1)
    raised=(math.isqrt(int(ss.max()))+1)/grid+0.0000021+0.00116
    return float(raised)

def curvature(z,tube):
    _,a,b,c,d,e=z;normal=np.cross(a,b);den=np.linalg.norm(normal,axis=1)
    if den.min()<1.e-13:return np.inf,np.zeros_like(a)
    normal/=den[:,None];E=(a*a).sum(1);F=(a*b).sum(1);G=(b*b).sum(1)
    L=(c*normal).sum(1);M=(d*normal).sum(1);N=(e*normal).sum(1)
    half=(G*L-2*F*M+E*N)/(2*den**2)
    prod=(L*N-M*M)/den**2
    return float(tube*np.max(abs(half)+np.sqrt(np.maximum(0.,half**2-prod)))),normal

def main(args):
    velocity_path,*args=args
    Actual=module(Path(velocity_path),"installed_velocity").Actual
    fs,ps,cs,bs,ds,ms,chsrc,medsrc,tws,pls,init,actual,radial,out=map(Path,args)
    F,P,C,B,D,M,Ch,Med,Tw,Plate=[module(p,n) for p,n in zip((fs,ps,cs,bs,ds,ms,chsrc,medsrc,tws,pls),'FPCBDMAZTL')]
    rad=D.reference(F,P,C,B,radial);ini=next(init.rglob('attained-chiral-hu-caps-and-the-full-registered-mean-metric.json'))
    initc=np.load(ini.parent/('complete-chiral-hu-cap-and-metric-%02d.npz'%len(json.loads(ini.read_text())['records'])))['coefficient']
    src=next(actual.rglob('two-independent-real-inner-hu-plates-over-the-frozen-initial-sphere.json'));jv=json.loads(src.read_text())
    if len(jv['records'])!=54:raise ValueError('wrong attained complete inner plates')
    a=np.load(src.parent/'physical-inner-plate-route-54.npz');ts=a['times'];raw=[a[k] for k in ('co','pose','beta')];phase=np.asarray(jv['phase'])
    out.mkdir(parents=True,exist_ok=True)
    def make(n):
        old=Med.Circles(Ch.instrument(F),F,rad,initc,n)
        old.tags=[(k,i,p,j) for k in range(1,8) for i in range(3) for p in range(2) for j in range(7)]
        old.angular=len(old.tags);old.num=old.angular+21
        W=Actual(old,Med,Plate,raw,ts);return W,Tw.make_price(Med,F,W,rad)
    archive=next(Path(init).parents[0].rglob('finite-real-latitude-velocity-installations-on-the-physical-hu-sphere.json'))
    attained=json.loads(archive.read_text());layers=attained['layers']
    if len(layers)!=25:raise ValueError(('the previous 25 attained changes are required',len(layers)))
    cloudfile=next(init.parent.rglob('initial-hu-cap-net-and-all-hard-rim-distance-bounds.npz'))
    capR=fixed_support(cloudfile);Dmax=2.774474
    tube=Dmax/10;goal=.3*Dmax
    def sample(n,rr,t,side=1):
        W,A=make(n);c=W.register(t,side,layers);beta=W.interp(t,side)[2];phi=t*phase[side];A.b=beta
        O=orientation(phi);rr=np.unique(np.r_[rr,.012]);row=[]
        for r in rr:
            r=float(r);z=W.ring(r,c,False);clock,H,wref=A.data(r,phi)
            base=W.ring_base(r);s=base[1];ang=Med.inverse_circle(s,np.array([phi+Tw.frame_basis(F,r)[0]@beta]))
            mark=Med.at_angle(z[0],ang)[0]@O.T+np.array([0.,0.,.315])
            zz=z@O.T;zz[0,:,2]+=.315
            row.append((r,zz,clock,H,wref,mark))
        return row
    def locate(data):
        return next(v[-1] for v in data if v[0]==.012)
    def price(rows,t,delta,lo,hi):
        peak=focus=0.;positions=[];normals=[];waist=[];minz=np.inf;peakr=focusr=0.
        # This H^2-smooth finite displacement changes only the latitude center.
        # Its r-derivative leaves the angular arclength and registered phase exact.
        sc=t*t*(3-2*t)
        for r,z,clock,H,wref,mark in rows:
            B=cutoff(r,lo,hi);Y=z.copy()
            for dep,j in ((0,0),(1,1),(3,2)):Y[dep]+=sc*B[j]*delta
            S,w=Med.quantities(Y,clock);d=w-wref
            a=(S+d*d)/H;off=d/np.sqrt(H)
            ep=float(np.max((abs(a-1)+np.sqrt((a-1)**2+4*off**2))/2))
            fp,normal=curvature(Y,tube)
            if ep>peak:peak,peakr=ep,r
            if fp>focus:focus,focusr=fp,r
            positions.append(Y[0]);normals.append(normal);minz=min(minz,float(Y[0,:,2].min()))
            if r>1.045:waist.append(Y[0])
        V=np.concatenate(positions);N=np.concatenate(normals);tree=cKDTree(V)
        # A finite separating sample from both antipodal caps, both foot orders
        # and three independent stations on the hard side. No continuum claim.
        nq=min(25,len(V));dd,ii=tree.query(-V,k=nq)
        dr=V[ii]+V[:,None,:];s2=(dr*dr).sum(2);cross=np.max(2*tube*abs((N[:,None,:]*dr).sum(2))/np.maximum(1e-26,s2))
        step=max(1,len(V)//3500);sub=V[::step];nn=N[::step]
        dloc,j=tree.query(sub,k=min(12,len(V)))
        dr=sub[:,None,:]-V[j];s2=(dr*dr).sum(2);rad=np.divide(2*tube*abs((nn[:,None,:]*dr).sum(2)),s2,out=np.zeros_like(s2),where=s2>1e-16)
        arg=np.unravel_index(dd.argmin(),dd.shape)
        ang=np.arange(97)*2*np.pi/97;co=np.cos(ang);si=np.sin(ang)
        hard=np.concatenate([np.stack((R*co,R*si,np.full(len(co),Z)),axis=-1) for R,Z in ((1.35,0.),(1.06,.315),(1.06,-.315))])
        dh,jh=tree.query(hard,k=15);v=hard[:,None,:]-V[jh];hs=np.maximum((v*v).sum(2),1e-18)
        hard_score=float(np.max(2*tube*abs((v*N[jh]).sum(2))/hs))
        return dict(gram=peak,focal=focus,gram_r=peakr,focal_r=focusr,minimum_z=minz,closest_antipodal=float(dd.min()),
                    antipodal_foot_ratio=float(cross),same_cap_neighbor_foot_ratio=float(rad.max()),sampled_hard_foot_ratio=hard_score,
                    antipodal_positions=[V[arg[0]].tolist(),(-V[ii[arg]]).tolist()])
    coarse=np.unique(np.r_[np.linspace(.002,1.059,39),rad.breaks,.012,.125,.442,.751,.96])
    begin=sample(65,coarse,0.);end=sample(65,coarse,1.);x=locate(begin);y=locate(end)
    axis=np.array([x[1],-x[0]]);axis=axis/np.linalg.norm(axis) if np.linalg.norm(axis)>1e-6 else np.array([1.,0.])
    report=dict(initial_soft_radius_bound=capR,used_initial_diameter_upper=Dmax,initial_mark=x.tolist(),old_terminal_mark=y.tolist(),trials=[])
    def save():
        tmp=out/'caps.partial';tmp.write_text(json.dumps(report,separators=(',',':')))
        tmp.replace(out/'crossing-both-antipodal-chiral-hu-caps-with-a-common-hard-exterior.json')
    save()
    baseline=price(end,1.,np.zeros(3),.035,1.04);report['old_terminal']=baseline
    print('ACTUAL CENTRAL PAIRING AND INITIAL VERTEX COVER',capR,Dmax,x,y,baseline,flush=True)
    for radius in (.275,.38,.58,.88):
        for sign in (-1.,1.):
            for height in (0.,.045,.095):
                target=np.r_[sign*radius*axis,height];macro=macro_test(x,target)
                for lo,hi in ((.042,1.048),(.11,1.045)):
                    d=target-y;m=price(end,1.,d,lo,hi)
                    row=dict(lo=lo,hi=hi,delta=d.tolist(),target=target.tolist(),two_sign_lower=macro,**m)
                    report['trials'].append(row)
    def score(v):
        return max(v['gram'],v['focal']-1,v['antipodal_foot_ratio']-1,
                   (2*tube-v['closest_antipodal'])/tube,v['sampled_hard_foot_ratio']-1)
    choices=sorted(report['trials'],key=lambda v:(v['two_sign_lower']<goal,score(v)))
    best=choices[0];report['selected']=best;save()
    print('ACTUAL SAMPLED TERMINAL CHOICE',len(choices),sum(q['two_sign_lower']>goal for q in choices),best,flush=True)
    grid=np.unique(np.r_[np.linspace(.0014,1.059,89),rad.breaks,.012,.031,.125,.442,.751,.9633,np.array(Plate.SPANS).ravel(),best['lo'],best['hi']])
    d=np.asarray(best['delta']);report['independent']=[]
    for t in (0.,.085,.21,.325,.449,.55,.661,.78,.87,.95,1.):
        data=sample(149,grid,t);res=price(data,t,d,best['lo'],best['hi'])
        report['independent'].append(dict(t=t,**res));save()
    print('INDEPENDENT INSTALLED PAIR',best['two_sign_lower'],{k:max(q[k] for q in report['independent']) for k in ('gram','focal','antipodal_foot_ratio','same_cap_neighbor_foot_ratio','sampled_hard_foot_ratio')}, min(q['closest_antipodal'] for q in report['independent']),flush=True)

if __name__=='__main__':main(sys.argv[1:])
