"""Use a single invertible spatial motion for both moving chiral Hu caps."""
import json,math,sys
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import numpy as np
from scipy.spatial import cKDTree

def module(path,name):
    spec=spec_from_file_location(name,path); mod=module_from_spec(spec);spec.loader.exec_module(mod);return mod

def scalar_cut(s,L,H):
    v=np.clip((s-L)/(H-L),0.,1.);q=1-v
    return q**3*(1+3*v+6*v*v),-30*v*v*q*q/(H-L),-60*v*q*(1-2*v)/(H-L)**2

def turn_rows(z,axis,angle,lo,hi):
    X,U,V,A,B,C=z
    s=(X*X).sum(1);h,h1,h2=scalar_cut(s,lo*lo,hi*hi)
    w=angle*h;h1=angle*h1;h2=angle*h2
    cs=np.cos(w)[:,None];sn=np.sin(w)[:,None]
    def J(x):return np.cross(axis,x)
    def rotate(x):return x+sn*J(x)+(1-cs)*J(J(x))
    Xu=2*(X*U).sum(1);Xv=2*(X*V).sum(1)
    wu=h1*Xu;wv=h1*Xv
    def second(P,Q,Z,s1,s2,v1,v2):
        d=h2*s1*s2+2*h1*((P*Q).sum(1)+(X*Z).sum(1))
        return rotate(Z+v1[:,None]*J(Q)+v2[:,None]*J(P)+(v1*v2)[:,None]*J(J(X))+d[:,None]*J(X))
    return np.stack((rotate(X),rotate(U+wu[:,None]*J(X)),rotate(V+wv[:,None]*J(X)),
                     second(U,U,A,Xu,Xu,wu,wu),second(U,V,B,Xu,Xv,wu,wv),second(V,V,C,Xv,Xv,wv,wv)))

def gram(z,a1,a2):
    P=z[1]+a1[:,None]*z[2];Q=a2[:,None]*z[2]
    return np.stack(((P*P).sum(1),(P*Q).sum(1),(Q*Q).sum(1)),axis=-1)

def discrepancy(A,G):
    E,F,H=A.T;x,y,z=G.T;d0=E*H-F*F
    if min(d0)<=0:raise ArithmeticError('hard target must be a positive registered metric')
    tr=(x*H-2*y*F+z*E)/d0;dt=(x*z-y*y)/d0
    dd=np.sqrt(np.maximum(0.,tr*tr-4*dt))
    return float(np.max((abs(tr-2)+dd)/2))

def main(args):
    crossing_path,velocity_path,*args=args
    Cx=module(Path(crossing_path),"previous_cap_geometry")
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
    capR=Cx.fixed_support(cloudfile);Dmax=2.774474
    tube=Dmax/10;goal=.3*Dmax
    crossing=next(init.parent.rglob('crossing-both-antipodal-chiral-hu-caps-with-a-common-hard-exterior.json'))
    prev=json.loads(crossing.read_text());chosen=prev['selected']
    if len(prev['trials'])!=48 or prev['independent'][-1]['t']!=1.:raise ValueError('previous true two-cap result missing')
    def data(n,rr,t):
        W,A=make(n);side=1;phi=t*phase[side];O=Cx.orientation(phi);b=W.interp(t,side)[2];cc=W.register(t,side,layers)
        u=np.arange(n)*2*np.pi/n;zz=[];a1=[];a2=[]
        for r in rr:
            r=float(r);_,Tr,Trp,*_=W.ring_base(r);ell=Tr.mean()
            raw=ell*u+Med.spec(Tr,-1)-Med.spec(Tr,-1)[0]
            rawp=Trp.mean()*u+Med.spec(Trp,-1)-Med.spec(Trp,-1)[0]
            drift=Trp.mean()*raw/ell-rawp
            E,E1,_=Tw.frame_basis(F,r);theta=Med.inverse_circle(Tr,u+phi+E@b)
            row=W.ring(r,cc,False)@O.T;row[0,:,2]+=.315
            row=np.moveaxis(Med.at_angle(np.moveaxis(row,0,1),theta),0,1)
            si,dr=Med.at_angle(np.stack((Tr,drift),axis=1),theta).T
            zz.append(row);a1.append((dr+ell*(E1@b))/si);a2.append(ell/si)
        return np.concatenate(zz,axis=1),np.concatenate(a1),np.concatenate(a2)
    def geo(z,base,cur,fast):
        Y=z[0];G=gram(z,*cur[1:])
        focal,N=Cx.curvature(z,tube)
        geo=dict(gram=discrepancy(base,G),focal=focal,min_height=float(Y[:,2].min()))
        tree=cKDTree(Y);step=max(1,len(Y)//(1250 if fast else 7800));p=Y[::step];nb=N[::step]
        dd,ii=tree.query(-p,k=12 if fast else 24);dp=Y[ii]+p[:,None,:];s2=np.maximum((dp*dp).sum(2),1e-26)
        dloc,j=tree.query(p,k=10 if fast else 20);dr=p[:,None,:]-Y[j];ss=(dr*dr).sum(2)
        same=np.divide(2*tube*abs((dr*nb[:,None,:]).sum(2)),ss,out=np.zeros_like(ss),where=ss>1e-19)
        geo.update(closest_antipodal=float(dd.min()),antipodal_foot=float(np.max(2*tube*abs((nb[:,None,:]*dp).sum(2))/s2)),sampled_same_cap=float(same.max()))
        return geo
    def world(q,cur,t,tag):
        axis=np.array([math.cos(q['axis']),math.sin(q['axis']),0.])
        shift=q['angle']*((0. if tag=='initial' else t*t*(3-2*t))-q['fraction'])
        return turn_rows(cur[0],axis,shift,q['lo'],q['hi'])
    def scan(q,init_data,now,t,tag,fast,ridx):
        initz=world(q,init_data,0.,'initial');zz=world(q,now,t,tag)
        base=gram(initz,*init_data[1:]);out=geo(zz,base,now,fast)
        out['two_sign_lower']=float(Cx.macro_test(initz[0,ridx],zz[0,ridx]))
        return out
    def mesh(n):return np.unique(np.r_[np.linspace(.0021,1.059,n),rad.breaks,.012,.3331,.3914,.442,.751,.89,.9633])
    def idx(rs,n):return int(np.where(rs==.012)[0][0])*n
    rr=mesh(39);n=63
    d0=data(n,rr,0.);dmid=data(n,rr,.55);d1=data(n,rr,1.);i=idx(rr,n)
    probe=d1[0][:,::149];dr=np.array([.37,.22])
    v=dr[0]*probe[1]+dr[1]*probe[2];w=dr[0]**2*probe[3]+2*dr.prod()*probe[4]+dr[1]**2*probe[5]
    axis=np.array([1.,0.,0.]);vout=turn_rows(probe,axis,.52,.74,1.059)
    zv=dr[0]*vout[1]+dr[1]*vout[2];zw=dr[0]**2*vout[3]+2*dr.prod()*vout[4]+dr[1]**2*vout[5]
    def p(z):
        a=np.stack((z,*([np.zeros_like(z)]*5)))
        return turn_rows(a,axis,.52,.74,1.059)[0]
    h=3e-5;yp=p(probe[0]+h*v+.5*h*h*w);ym=p(probe[0]-h*v+.5*h*h*w);y0=vout[0]
    e1=np.max(abs((yp-ym)/(2*h)-zv)/(1+abs(zv)))
    e2=np.max(abs((yp+ym-2*y0)/h**2-zw)/(1+abs(zw)))
    if max(e1,e2)>3.e-6:raise ArithmeticError(('ambient six-jet test',e1,e2))
    inv=turn_rows(vout,axis,-.52,.74,1.059)
    if np.max(abs(inv-probe)/(1+abs(probe)))>3e-11:raise ArithmeticError('inverse of ambient rotation')
    print('TRUE JET DIRECTION AND GLOBAL EXPLICIT INVERSE',e1,e2,np.max(abs(inv-probe)/(1+abs(probe))),flush=True)
    info=dict(parent_antipodal_failure=chosen['antipodal_foot_ratio'],initial_soft_radius_bound=capR,diameter_upper=Dmax,trials=[])
    def persist():
        target=out/'one-odd-spatial-map-at-both-ends-of-the-moving-hu-sphere.json';p=target.with_suffix('.partial');p.write_text(json.dumps(info,separators=(',',':')));p.replace(target)
    def loss(q):
        return max(q['gram'],q['focal']-1.,q['antipodal_foot']-1.,q['sampled_same_cap']-1.,(2*tube-q['closest_antipodal'])/tube)
    for axis in (0.,math.pi/4,math.pi/2):
        for lo in (.60,.84,.95,1.005):
            for a in (1.48,1.72,2.05,2.43):
                for fraction in (0.,.33,.50):
                    q=dict(axis=axis,lo=lo,hi=1.059,angle=a,fraction=fraction)
                    m=scan(q,d0,d1,1.,'end',True,i);q.update(end=m)
                    info['trials'].append(q)
    cand=sorted(info['trials'],key=lambda q:(q['end']['two_sign_lower']<goal,loss(q['end'])))[:12]
    for q in cand:
        q['middle']=scan(q,d0,dmid,.55,'middle',True,i);q['initial']=scan(q,d0,d0,0.,'initial',True,i)
    best=min(cand,key=lambda q:(q['end']['two_sign_lower']<goal,max(loss(q[k]) for k in ('initial','middle','end'))))
    info.update(selected=best,independent=[]);persist()
    print('TWO ENDS OF ONE ODD AMBIENT ROTATION',len(info['trials']),sum(q['end']['two_sign_lower']>goal for q in info['trials']),best,flush=True)
    rr=mesh(103);n=151;d0=data(n,rr,0.);i=idx(rr,n)
    for t in (0.,.08,.17,.285,.395,.50,.55,.635,.745,.835,.925,1.):
        now=d0 if t==0 else data(n,rr,t)
        z=scan(best,d0,now,t,'now',False,i);info['independent'].append(dict(t=t,**z));persist()
    vv=info['independent'];print('INDEPENDENT TWISTED INITIAL AND MOVING CAP',vv[-1]['two_sign_lower'],{k:max(p[k] for p in vv) for k in ('gram','focal','antipodal_foot','sampled_same_cap')},min(p['closest_antipodal'] for p in vv),flush=True)

if __name__=='__main__':main(sys.argv[1:])
