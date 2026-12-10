"""Keep the actual elliptic Beta waist and change the negative curvature. Develop the complete periodic unit-asymptotic fields once per physical curvature."""
import sys,json,hashlib
from pathlib import Path
import numpy as np
from scipy.special import betainc
from scipy.integrate import cumulative_simpson
def dot(a,b):return np.einsum('ij,ij->i',a,b)
def unit(a):return a/np.linalg.norm(a,axis=1)[:,None]
def waist(n,d):
    a=np.linspace(0,2*np.pi,65537);s=np.sin(a);c=np.cos(a);x=np.arcsin(abs(c));q=np.clip((x-.205)/.04,0,1);sl=q**4*(35-84*q+70*q*q-20*q**3);f=1+(betainc(55,5,s*s)-1)*sl;ix=(len(a)-1)//4
    amp=.8845/cumulative_simpson(f[:ix+1]*(s[:ix+1]-c[:ix+1]),x=a[:ix+1],initial=0)[-1];rho=.315+amp*f;g=np.hypot(1,d*rho);xx=cumulative_simpson(g/(2*d),x=a,initial=0);Ax=cumulative_simpson(-rho*s,x=a,initial=0);By=cumulative_simpson(rho*c,x=a,initial=0);Ax-=Ax[ix]
    ca=d*rho/g;sa=1/g;A=np.stack([-ca*s,ca*c,sa],axis=1);X=np.stack([Ax,By,0*a],axis=1);xg=xx[-1]*np.arange(n)/n
    read=lambda v:np.stack([np.interp(xg,xx,v[:,j]) for j in range(3)],axis=1)
    A=read(A);B=A.copy();B[:,2]*=-1;return A,B,read(X),xx[-1],float(rho[ix]),float(xx[ix]-np.interp(np.pi/2-.205,a,xx))
def true_prices(row,rad,rc):
    X,N,k,m,kn,time=row['X'],row['N'],row['k'],row['m'],row['kn'],row['tm'];n=len(X);n2=n//4;L=np.linalg.norm(np.roll(X,-1,axis=0)-X,axis=1);P=L.sum();Y=X-rad*N
    # All angles, both true curvature signs, and an independent pair grid including near contacts.
    tr=k+kn;disc=np.sqrt(np.maximum(0,(k-kn)**2+4*m*m));cost=rad*np.max((abs(tr)+disc)/2)
    ii=np.round(np.linspace(0,n,512,endpoint=False)).astype(int);ys,ns=Y[ii],N[ii];vals=dot(ys,ns)[:,None]-ns@ys.T;D=np.linalg.norm(ys[:,None,:]-ys[None,:,:],axis=2)**2;np.fill_diagonal(D,np.inf);ratio=vals/D;np.fill_diagonal(ratio,np.inf)
    phi=np.unwrap(np.arctan2(N[:,1],N[:,0]));delta=np.diff(np.r_[phi,phi[0]+2*np.pi]);h=dot(Y,N);aL=[]
    for i,k0 in enumerate([0,n2]):
        b=np.arctan2(N[k0,2],N[k0,i]);a=b+(np.arange(768)+.5)*(np.pi/2-b)/768;nrm=np.zeros((len(a),3));nrm[:,i]=np.cos(a);nrm[:,2]=np.sin(a);sv=np.max(nrm@ys.T,axis=1);fixed=-X[k0,i]*np.sin(b)+X[k0,2]*np.cos(b)
        aL.append((nrm,sv,(np.pi/2-b)/len(a),fixed))
    dl=[]
    for top in [.65,.78,.90,1.,1.07,1.13,min(1.16,rc-.0005)]:
        for axis in [0,1]:
            zs=np.linspace(0,top,65);ds=[];Q=np.maximum(abs(ns[:,axis]),1e-12);plane=dot(ys,ns)
            for z in zs:
                opt=np.min((plane-.0025-z*ns[:,2])/Q);yy=min(opt,np.sqrt(max(0,(rc-.0001)**2-z*z)))-.0003
                if yy<0:continue
                for sg in [1,-1]:
                    pp=np.zeros(3);pp[axis]=sg*yy;pp[2]=z;ds.append(pp)
            if not ds:continue
            D=np.asarray(ds);lengths=[sz*(np.maximum(st,np.max(nn@D.T,axis=1))+rad).sum()-end for nn,st,sz,end in aL]
            dl.append([lengths[0]-lengths[1],axis,top,*lengths])
    azgap=float(np.max(N[:,2]));yy=np.arcsin(np.clip(N[[0,n2],2],-1,1))
    return dict(focal=cost,center_norm=np.linalg.norm(Y,axis=1).max(),flow=float(h.min()),normal_z_max=azgap,azimuth_der_min=float(delta.min()*n/(2*np.pi)),signed_exposure_ratio=float(ratio.min()),signed_exposure_min=float(np.min(vals[np.triu_indices(len(ii),1)])),axis_lat=yy.tolist(),diameter=2*np.linalg.norm(X,axis=1).max(),P=float(P),lowest=min(dl),highest=max(dl),weak_time=float(time[n2]))
def scan(n,d,levels,cfg):
    A,B,X,period,weak,firewall=waist(n,d);h=2*period/n;Y=np.zeros(n);P=A[:,2].copy();Q=-P.copy();out=[]
    for z in levels:out.append(dict(goal=np.sinh(d*z),level=z,seen=np.zeros(n,dtype=bool),X=np.zeros((n,3)),N=np.zeros((n,3)),k=np.zeros(n),m=np.zeros(n),kn=np.zeros(n),tm=np.zeros(n)))
    for it in range(int(np.ceil(cfg['Tcap']/h))):
        C=np.cross(A,B);ab=dot(A,B);am=np.roll(A-d*h*C,-1,axis=0);bm=np.roll(B+d*h*C,1,axis=0);cm=np.cross(am,bm);abm=dot(am,bm)
        yh=Y+.5*h*d*(P-Q);ph=np.roll(P-d*h*ab*Y,-1);qh=np.roll(Q+d*h*ab*Y,1)
        Y1=Y+h*d*(ph-qh);P1=np.roll(P,-2)-2*d*h*np.roll(abm*yh,-1);Q1=np.roll(Q,2)+2*d*h*np.roll(abm*yh,1)
        X1=X+h*(am-bm);A1=np.roll(A,-2,axis=0)-2*d*h*np.roll(cm,-1,axis=0);B1=np.roll(B,2,axis=0)+2*d*h*np.roll(cm,1,axis=0)
        for rec in out:
            hit=(~rec['seen'])&(Y<=rec['goal'])&(Y1>=rec['goal'])
            if not np.any(hit):continue
            w=(rec['goal']-Y[hit])/(Y1[hit]-Y[hit]);t=w[:,None];a=A[hit]*(1-t)+A1[hit]*t;b=B[hit]*(1-t)+B1[hit]*t
            cs=np.linalg.norm(a+b,axis=1)/2;sn=np.linalg.norm(a-b,axis=1)/2;g=((1-w)*(P[hit]+Q[hit])+w*(P1[hit]+Q1[hit]))/(2*cs*np.hypot(1,rec['goal']));v=((1-w)*(P[hit]-Q[hit])+w*(P1[hit]-Q1[hit]))/(2*sn*np.hypot(1,rec['goal']))
            kp=d*sn/cs;kn=-d*cs/sn;rec['k'][hit]=v*v*kp+g*g*kn;rec['m'][hit]=(kp-kn)*v*g;rec['kn'][hit]=kp*g*g+kn*v*v
            rec['X'][hit]=X[hit]*(1-t)+X1[hit]*t;rec['N'][hit]=-unit(np.cross(a,b));rec['tm'][hit]=(it+w)*h;rec['seen'][hit]=True
        A,B,X,Y,P,Q=A1,B1,X1,Y1,P1,Q1
        if all(np.all(y['seen']) for y in out):break
    rows=[];fields=[]
    for rec in out:
        if not rec['seen'].all():rows.append(dict(d=d,n=n,level=rec['level'],uncrossed=int(np.sum(~rec['seen']))));continue
        price=true_prices(rec,cfg['rolling'],cfg['ball']);row=dict(d=d,n=n,level=rec['level'],firewall=float(firewall),freed=price['weak_time']-firewall,**price)
        print(json.dumps(row),flush=True);rows.append(row);fields.append((row,rec))
    return rows,fields
def main():
    c=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True);rows=[];bank=[]
    for d in c['curvatures']:
        rr,ff=scan(c['N'],d,c['levels'],c);rows+=rr
        for r,rec in ff:
            penalty=100*max(0,r['focal']-.985)+50*max(0,r['diameter']-2.925)+40*max(0,-r['freed'])+40*max(0,-r['signed_exposure_ratio'])+50*max(0,-r['flow'])+50*max(0,r['normal_z_max'])
            # A real length sign change with reserve together with radius and flow is the declared objective.
            bank.append((penalty+max(r['lowest'][0]+.020,0)+max(.020-r['highest'][0],0)+.001*r['focal'],d,r['level']))
    assert bank;_,d,z=min(bank);rr,ff=scan(c['fine_N'],d,[z],c);r,rec=ff[0];dest=out/'true-unit-asymptotic-numerical-exit-on-the-new-stronger-beta-shoulder.npz'
    np.savez_compressed(dest,**{k:rec[k] for k in ['X','N','k','m','kn','tm']},d=d,constant_depth=z);print(json.dumps(dict(winner=r,member=hashlib.sha256(dest.read_bytes()).hexdigest())),flush=True);(out/'all-new-beta-negative-profile-geometries.json').write_text(json.dumps(dict(coarse=rows,fine=rr)))
if __name__=='__main__':main()
