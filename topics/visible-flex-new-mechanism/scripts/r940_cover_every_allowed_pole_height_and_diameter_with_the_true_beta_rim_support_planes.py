"""Cover every axisymmetric-compatible pole height and every allowed initial radius using the true rim planes and the inscribed-rolling-centre ball. Only the two physical reflection planes are assumed."""
import sys,json,hashlib
from pathlib import Path
import numpy as np
from r940_enclose_two_complete_convex_meridian_lengths_using_true_beta_terminal_support_and_strictly_separated_point_donors import E,mul,data_axis
def main():
    c=json.loads(Path(sys.argv[1]).read_text());d=Path(sys.argv[2]);d.mkdir(exist_ok=True,parents=True);f=next(Path(sys.argv[3]).rglob(c['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==c['sha256'];ff=np.load(f);lo,hi=ff['lower'],ff['upper'];N,H=lo[:,3:6],hi[:,3:6];Y,V=lo[:,:3],hi[:,:3]
    assert np.max(H[:,2])<0;support=np.zeros(len(lo))
    for j in range(3):support+=mul(N[:,j],H[:,j],Y[:,j],V[:,j])[1]
    def mask(i):return (N[:,1-i]<=0)&(H[:,1-i]>=0)&(N[:,i]>.5)
    pp=mask(0);lowx=np.min(Y[pp,0]+.296*N[pp,0])-E;lowz=np.min(Y[pp,2]+.296*N[pp,2])-E;Rmin=np.hypot(lowx,lowz)-E;res=[]
    for Rlim in c['outer_radius_caps']:
        assert Rmin<Rlim<1.48;rs=np.linspace(Rmin,Rlim,c['radius_boxes']+1)
        for rl,rh in zip(rs[:-1],rs[1:]):
            r1=.2*rl-E;r2=.2*rh+E;ball=.8*rh+E;dt0=.296-r2;dt1=.296-r1
            assert dt0>=0
            # All true exposed rolling centres at the new offset, on their original material bins.
            ll=lo.copy();hh=hi.copy()
            for j in range(3):
                v=mul(N[:,j],H[:,j],np.full(len(lo),dt0),np.full(len(lo),dt1));ll[:,j]+=v[0];hh[:,j]+=v[1]
            # data_axis gives -h'_rim at the new centre. It equals that for X since N is orthogonal to the beta tangent.
            A=data_axis(ll,hh,0,r1,c['angles']);B=data_axis(ll,hh,1,r1,c['angles'])
            floor=float(np.min(ll[mask(1),2]))-2*E; assert floor>0
            z=np.linspace(floor,ball,c['z_boxes']+1);za=z[:-1]-E;zb=z[1:]+E
            # By mirror symmetry, a centre at positive y in the y meridian lies in x=0. Every true rim plane supports the full convex rolling-centre body.
            live=N[:,1]>.01
            lines=(support[None,live]+dt1-zb[:,None]*N[None,live,2]+5*E)/N[None,live,1]
            yy=np.minimum(np.sqrt(np.maximum(0,ball*ball-za*za))+E,lines.min(axis=1)+3*E);valid=yy>=0
            pos=B['nz']>=0;h=yy[:,None]*B['nx'][None,:]+np.where(pos[None,:],zb[:,None],za[:,None])*B['nz'][None,:]+2*E
            h[~valid]=-20;h=np.maximum.accumulate(h,axis=0);ub=B['w']*(np.sum(h,axis=1)+len(pos)*r2)-B['dl']+B['extra']+2e-7
            # At the pole the centred rolling surface has horizontal coordinates zero, height Z, and every rim centre is also below each of its supporting planes.
            pole=np.where((A['nz']>=0)[None,:],za[:,None],zb[:,None])*A['nz'][None,:]-2*E
            hlow=np.maximum(A['low'][None,:],pole);lb=A['w']*(np.sum(hlow,axis=1)+len(A['nz'])*r1)-A['dh']-A['extra']-2e-7
            zfloor=max(floor,float(ll[:,2].max())-E)
            good=(zb>=zfloor)&valid
            lower=np.where(good,lb-ub-2*E,np.inf);which=int(lower.argmin());res.append(dict(Rlimit=Rlim,R=[rl,rh],r=[r1,r2],z=[float(za[which]),float(zb[which])],lower=float(lower[which]),Lx_lower=float(lb[which]),Ly_upper=float(ub[which]),valid_z=int(good.sum())))
            print(json.dumps(res[-1]),flush=True)
    for Rlim in c['outer_radius_caps']:
        print(json.dumps(dict(whole=True,Rlimit=Rlim,smallest=min(v['lower'] for v in res if v['Rlimit']==Rlim),Rmin=Rmin)),flush=True)
    (d/'all-admissible-radii-and-pole-heights.json').write_text(json.dumps(res))
if __name__=='__main__':main()
