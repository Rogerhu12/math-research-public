"""Cover every axisymmetric-compatible pole height and every allowed initial radius using the true rim planes and the inscribed-rolling-centre ball. Only the two physical reflection planes are assumed."""
import sys,json,hashlib,math
from pathlib import Path
import numpy as np
from r940_enclose_two_complete_convex_meridian_lengths_using_true_beta_terminal_support_and_strictly_separated_point_donors import E,mul,ends
from flint import arb,ctx
ctx.prec=144
def data_axis(lo,hi,ix,rad,n,axis):
    iz=2;other=1-ix;part=(lo[:,3+other]<=0)&(hi[:,3+other]>=0)&(hi[:,3+ix]>.5);assert part.any()
    yl=lo[part];yh=hi[part];bl=ends(arb(float(yl[:,5].min())).asin())[0];bh=ends(arb(float(yh[:,5].max())).asin())[1]
    # At the fixed reflection meridian the unit direction of increasing latitude is (-Nz,Nh).
    dx=mul(yl[:,ix],yh[:,ix],-yh[:,5],-yl[:,5]);dz=mul(yl[:,2],yh[:,2],yl[:,3+ix],yh[:,3+ix])
    dl=float(np.min(dx[0]+dz[0]))-E;dh=float(np.max(dx[1]+dz[1]))+E
    bl=max(bl,axis['beta'][0]);bh=min(bh,axis['beta'][1]);dl=max(dl,axis['der'][0]);dh=min(dh,axis['der'][1]);assert bl<bh and dl<dh
    mid=(bl+bh)/2;pi=arb.pi();step=(pi/2-arb(mid))/n;angle=[arb(mid)+(i+arb(.5))*step for i in range(n)]
    nx=np.array([float(x.cos().mid()) for x in angle]);nz=np.array([float(x.sin().mid()) for x in angle]);w=float(step.mid())
    low=np.empty(n);up=np.empty(n)
    for i in range(0,n,120):
        c=nx[i:i+120,None];ss=nz[i:i+120,None];low[i:i+120]=np.max(np.minimum(c*lo[None,:,ix],c*hi[None,:,ix])+np.minimum(ss*lo[None,:,2],ss*hi[None,:,2]),axis=1)-E
        up[i:i+120]=np.max(np.maximum(c*lo[None,:,ix],c*hi[None,:,ix])+np.maximum(ss*lo[None,:,2],ss*hi[None,:,2]),axis=1)+E
    return dict(nx=nx,nz=nz,low=low,up=up,w=w,extra=(bh-bl)*1.48/2+1.18*(math.pi/2-mid)*w/4+1e-7,dl=dl,dh=dh,b=[bl,bh],nb=int(part.sum()))

def main():
    c=json.loads(Path(sys.argv[1]).read_text());d=Path(sys.argv[2]);d.mkdir(exist_ok=True,parents=True);f=next(Path(sys.argv[3]).rglob(c['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==c['sha256'];af=next(Path(sys.argv[3]).rglob(c['axis_member']));axes=json.loads(af.read_text());assert axes==c['axis_expected'];ff=np.load(f);lo,hi=ff['lower'],ff['upper'];N,H=lo[:,3:6],hi[:,3:6];Y,V=lo[:,:3],hi[:,:3]
    assert np.max(H[:,2])<0;support=np.zeros(len(lo))
    for j in range(3):support+=mul(N[:,j],H[:,j],Y[:,j],V[:,j])[1]
    def mask(i):return (N[:,1-i]<=0)&(H[:,1-i]>=0)&(N[:,i]>.5)
    pp=mask(0);lowx=np.min(Y[pp,0]+.296*N[pp,0])-E;lowz=np.min(Y[pp,2]+.296*N[pp,2])-E;Rmin=np.hypot(lowx,lowz)-E;res=[]
    for Rlim in c['outer_radius_caps']:
        assert Rmin<Rlim<1.48;rs=np.linspace(max(Rmin,c['old_closed']),Rlim,c['radius_boxes']+1)
        for rl,rh in zip(rs[:-1],rs[1:]):
            r1=.2*rl-E;r2=.2*rh+E;ball=.8*rh+E;dt0=.296-r2;dt1=.296-r1
            assert dt0>=0
            # All true exposed rolling centres at the new offset, on their original material bins.
            ll=lo.copy();hh=hi.copy()
            for j in range(3):
                v=mul(N[:,j],H[:,j],np.full(len(lo),dt0),np.full(len(lo),dt1));ll[:,j]+=v[0];hh[:,j]+=v[1]
            # data_axis gives -h'_rim at the new centre. It equals that for X since N is orthogonal to the beta tangent.
            A=data_axis(ll,hh,0,r1,c['angles'],axes[0]);B=data_axis(ll,hh,1,r1,c['angles'],axes[1])
            D=[]
            for ix,g in enumerate(axes):
                bl,bh=g['beta'];nl=np.array([math.cos(bl)-E,math.sin(bl)-E]);nu=np.array([math.cos(bh)+E,math.sin(bh)+E])
                ccl=np.array([g['rolling_horizontal'][0],g['rolling_vertical'][0]]);cch=np.array([g['rolling_horizontal'][1],g['rolling_vertical'][1]])
                dy=mul(nl,nu,np.full(2,dt0),np.full(2,dt1));zl=ccl+dy[0]-E;zh=cch+dy[1]+E;ds=mul(nl,nu,ccl,cch);hard=(ds[1]).sum()+dt1+2*E
                D.append((zl,zh,nl,nu,hard))
            floor=max(float(np.min(ll[mask(1),2])),D[1][0][1])-2*E; assert floor>0
            z=np.linspace(floor,ball,c['z_boxes']+1);za=z[:-1]-E;zb=z[1:]+E
            # By mirror symmetry, a centre at positive y in the y meridian lies in x=0. Every true rim plane supports the full convex rolling-centre body.
            live=N[:,1]>.01
            lines=(support[None,live]+dt1-zb[:,None]*N[None,live,2]+5*E)/N[None,live,1]
            tight=(D[1][4]-zb*D[1][2][1])/D[1][2][0]+3*E
            yy=np.minimum(tight,np.minimum(np.sqrt(np.maximum(0,ball*ball-za*za))+E,lines.min(axis=1)+3*E));valid=yy>=0
            pos=B['nz']>=0;h=yy[:,None]*B['nx'][None,:]+np.where(pos[None,:],zb[:,None],za[:,None])*B['nz'][None,:]+2*E
            h[~valid]=-20;h=np.maximum.accumulate(h,axis=0);ub=B['w']*(np.sum(h,axis=1)+len(pos)*r2)-B['dl']+B['extra']+2e-7
            # At the pole the centred rolling surface has horizontal coordinates zero, height Z, and every rim centre is also below each of its supporting planes.
            pole=np.where((A['nz']>=0)[None,:],za[:,None],zb[:,None])*A['nz'][None,:]-2*E
            sx=np.minimum(A['nx']*D[0][0][0],A['nx']*D[0][1][0])+np.minimum(A['nz']*D[0][0][1],A['nz']*D[0][1][1])-3*E
            hlow=np.maximum(np.maximum(A['low'],sx)[None,:],pole);lb=A['w']*(np.sum(hlow,axis=1)+len(A['nz'])*r1)-A['dh']-A['extra']-2e-7
            chord=np.hypot(D[0][0][0],np.maximum.reduce([za-D[0][1][1],D[0][0][1]-zb,0*za]))+r1*(math.pi/2-axes[0]['beta'][1])-3*E
            tangent=D[1][1][0]+np.maximum(0,zb-D[1][0][1])*math.tan(math.pi/4-axes[1]['beta'][0]/2)+r2*(math.pi/2-axes[1]['beta'][0])+3*E
            lb=np.maximum(lb,chord);ub=np.minimum(ub,tangent)
            zfloor=max(floor,float(ll[:,2].max())-E)
            good=(zb>=zfloor)&valid
            lower=np.where(good,lb-ub-2*E,np.inf);which=int(lower.argmin());res.append(dict(Rlimit=Rlim,R=[rl,rh],r=[r1,r2],z=[float(za[which]),float(zb[which])],lower=float(lower[which]),Lx_lower=float(lb[which]),Ly_upper=float(ub[which]),valid_z=int(good.sum())))
            print(json.dumps(res[-1]),flush=True)
    for Rlim in c['outer_radius_caps']:
        print(json.dumps(dict(whole=True,Rlimit=Rlim,smallest=min(v['lower'] for v in res if v['Rlimit']==Rlim),Rmin=Rmin)),flush=True)
    (d/'all-admissible-radii-and-pole-heights.json').write_text(json.dumps(res))
if __name__=='__main__':main()
