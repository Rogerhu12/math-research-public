"""Use uniform normal angle on a new analytic nonelliptic waist, then enforce mutual three-dimensional support on both true meridian rolling-center arcs and the whole terminal ring."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
from scipy.special import betaln,betainc
from r940_build_a_stronger_finite_saddle_and_two_whole_common_length_convex_elliptic_meridians import develop
from r940_close_the_two_actual_elliptic_exit_meridians_at_one_pole_height_and_one_intrinsic_length import axis_data
from r940_develop_noninfinitesimal_analytic_elliptic_waists_to_a_herglotz_admissible_positive_exit import dth

def init(a,b,c,macro,n):
    u=2*np.pi*np.arange(n)/n;cs=np.cos(u);ss=np.sin(u)
    ib=1-np.exp(betaln(a+.5,b)-betaln(a,b));ia=np.exp(betaln(a,b+.5)-betaln(a,b));d=macro/(ia-ib)
    rho=c+d*betainc(a,b,ss*ss)
    O=np.zeros(n);T=np.stack((-ss,cs,O),axis=1);N=np.stack((cs,ss,O),axis=1)
    V=np.zeros_like(T);V[:,2]=1
    def primitive(v):
        f=np.fft.rfft(v,axis=0);freq=np.arange(len(f));f[0]=0;f[-1]=0
        f[1:]/=(1j*freq[1:])[:,None];return np.fft.irfft(f,n=n,axis=0)
    X=primitive(rho[:,None]*T);z=primitive(rho[:,None])[:,0];ar=rho.mean()*u+z-z[0];period=rho.mean()*2*np.pi
    expected=[c+d*ia,c+d*ib]
    assert abs(X[0,0]-expected[0])+abs(X[n//4,1]-expected[1])<2e-10
    assert np.max(np.abs(dth(X)-rho[:,None]*T))<5e-10
    return X,T,V,N,1/rho,rho,ar,period

def build_planes(Y,ds,r,B,na=64):
    F=Y[:,2:5];v=Y[:,8:11];fu=dth(F)
    N=np.cross(fu,v);N/=np.linalg.norm(N,axis=1)[:,None]
    ii=np.arange(na)*len(F)//na if np.ndim(na)==0 else np.asarray(na,dtype=int);fc=F[ii];nc=N[ii];cen=fc-r*nc;h=(cen*nc).sum(axis=1)
    q=np.unique(np.r_[0,.00001,.0001,.001,.004,np.linspace(.014,1,37)]);nn=len(q);nv=2*nn+2
    gx,gw=leggauss(10);theta=2*np.pi*np.arange(64)/64;circle=np.stack((np.cos(theta),np.sin(theta)),axis=1)
    eq=[];rr=[];ub=[];ur=[];pack=[]
    for i,d in enumerate(ds):
        A,z,b=d['A'],d['z'],d['beta'];D=np.pi/2+b;start=np.pi/2-b;loc=slice(i*nn,(i+1)*nn)
        ext=np.zeros((3,nn));edges=[];norm=[];offset=[]
        for j,(q0,q1) in enumerate(zip(q,q[1:])):
            t=(gx+1)/2;s=t**3*(10-15*t+6*t*t);ang=start+D*(q0+t*(q1-q0));wt=gw*.5*D*(q1-q0)
            for k,y in enumerate([np.cos(ang),np.sin(ang),np.ones_like(ang)]):
                ext[k,j]+=(wt*y)@(1-s);ext[k,j+1]+=(wt*y)@s
            nvect=np.array([np.sin(start+D*q1),-np.cos(start+D*q1)])
            Zoff=np.array([A,z])-r*nvect
            # Inward rolling centers must fit all terminal supports and the ball B-r.
            u1=nc[:,[i,2]];cc=np.concatenate([u1,circle]);rhs=np.r_[h,np.full(len(circle),(B-r)*np.cos(np.pi/64))]
            block=np.zeros((len(cc),nv));block[:,loc]=cc@ext[:2];ub.extend(block);ur.extend(rhs-cc@Zoff)
            # The actual terminal centers must also fit the selected meridian's own support.
            rk=np.zeros(nv);rk[loc]=-nvect@ext[:2];ub.append(rk);ur.append(nvect@Zoff-np.max(cen[:,[i,2]]@nvect))
            edges.append(ext[:2].copy());norm.append(nvect);offset.append(Zoff)
        for j,tgt in enumerate([-A,-z,0.]):
            row=np.zeros(nv);row[loc]=ext[j]
            if j==1:row[-2]=-1
            if j==2:row[-1]=-1
            eq.append(row);rr.append(tgt)
        row=np.zeros(nv);row[i*nn]=1;eq.append(row);rr.append(d['Rend'])
        pack.append((np.array(edges),np.array(norm),np.array(offset)))
    # Minimize the actual pole height while preserving mutual supports, curvature and equal marked length.
    cc=np.zeros(nv);cc[-2]=1
    hi=max(d['z'] for d in ds);opt=linprog(cc,A_ub=ub,b_ub=ur,A_eq=eq,b_eq=rr,bounds=[(r,None)]*(2*nn)+[(hi,B),(.1,None)],method='highs')
    if not opt.success:
        return dict(ok=False,status=opt.message),{}
    co=opt.x;mem=dict(HL=co[-2:],q=q);stats=[]
    truecen=F-r*N;trueh=(truecen*N).sum(axis=1)
    for i,(edges,norm,offset) in enumerate(pack):
        Z=edges@co[i*nn:(i+1)*nn]+offset;X=Z+r*norm
        ov=(Z@N[:,[i,2]].T-trueh).max();back=(truecen[:,[i,2]]@norm.T-(Z*norm).sum(axis=1)).max()
        stats.append([float(ov),float(back),float(np.linalg.norm(Z,axis=1).max()+r)])
        mem['R'+str(i)]=co[i*nn:(i+1)*nn];mem['az'+str(i)]=X;mem['centers'+str(i)]=Z
    return dict(ok=True,height=co[-2],length=co[-1],actual_planes=stats),mem
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    rows=[];saved=[]
    for a,b,c,eps,mu,p in cfg['profiles']:
        for n in cfg['angles']:
            def waist(N):return init(a,b,c,cfg['macro'],N)
            L=(1+cfg['Kend']/mu)**(1/p)
            report,Y,J=develop(n,eps,mu,L,p,initial=waist)
            row=dict(profile=[a,b,c,eps,mu,p],angles=n,complete=report['complete'],world=report['last'])
            if report['complete'] and report['last']['gram']<2e-5:
                rim=[axis_data(Y,0,0,[eps,mu,np.sqrt(1+cfg['Kend']/mu)]),axis_data(Y,n//4,1,[eps,mu,np.sqrt(1+cfg['Kend']/mu)])]
                X,*_=waist(n);row['waist_axes']=[X[0,0],X[n//4,1]];row['rim']=rim;row['budgets']=[]
                for B in cfg['budgets']:
                    ans,mem=build_planes(Y,rim,B/5,B,64 if n==cfg['angles'][0] else 128)
                    row['budgets'].append(dict(B=B,**ans))
                    if mem and n==cfg['angles'][-1]:
                        f=out/f'mutually-exposed-meridians-on-a-broader-physical-waist-{a}-{b}-{eps}-{B}.npz'
                        np.savez_compressed(f,**mem,world=Y,J=J,parameters=[a,b,c,eps,mu,L,p,B]);saved.append([f.name,hashlib.sha256(f.read_bytes()).hexdigest()])
            print(json.dumps(row),flush=True);rows.append(row)
            if not report['complete'] or (n==cfg['angles'][0] and (report['last']['gram']>1e-4 or not any(r['ok'] for r in row.get('budgets',[])))):
                break
    (out/'true-beta-curvature-waists-and-mutual-rolling-circles.json').write_text(json.dumps(dict(rows=rows,members=saved)))
if __name__=='__main__':main()
