"""Simultaneous physical normal and material harmonic correction on both complete caps."""
from r940_two_independent_harmonic_coordinates_on_the_complete_certified_motion import *


def whiten_form(A,B,C,e,b,d):
    xx=A/e**2
    xy=(B/e-b*xx)/d
    yy=(C-2.*(b/e)*B+b*b*xx)/d**2
    return np.stack((.5*(xx+yy),.5*(xx-yy),xy))


def metric(U,V,e,b,d):
    return whiten_form((U*U).sum(-1),(U*V).sum(-1),(V*V).sum(-1),e,b,d)


class SmoothPosition:
    def __init__(self,D,rad,skip,modes_count,apply_cutoff):
        self.D=D
        v=D.N.v;theta=D.N.phi
        interior=v[::(skip*rad)][1:]
        bound=np.r_[[0.]*4,interior[interior<.95],[1.]*4]
        basis=BSpline(bound,np.eye(len(bound)-4),3,extrapolate=False)
        self.r=[];self.vinv=[];self.a=[];self.ainv=[]
        dv=np.sqrt(np.gradient(v));weights=np.ones_like(theta);weights[[0,-1]]=np.sqrt(.5)
        for axis in range(3):
            mat=np.eye(len(bound)-4)[:,1:]
            if axis!=2:
                mat[0,0]=1.
            else:
                # A smooth odd extension at the waist has zero value and second derivative.
                dd=basis(0.,nu=2);mat[2,0]=-dd[1]/dd[2];mat=np.delete(mat,1,axis=1)
            ri=np.stack([basis(v,nu=j)@mat for j in range(3)])
            z=np.clip((v-.88)/.065,0.,1.)
            c=(1.-10*z**3+15*z**4-6*z**5)[:,None]
            cp=(-30.*z**2*(1-z)**2/.065)[:,None]
            cpp=((-60.*z+180.*z*z-120.*z**3)/.065**2)[:,None]
            if not apply_cutoff:
                c[:]=1.;cp[:]=0.;cpp[:]=0.
            ri=np.stack((c*ri[0],cp*ri[0]+c*ri[1],cpp*ri[0]+2*cp*ri[1]+c*ri[2]))
            ri=ri[:,:,np.max(abs(ri[0]),axis=0)>1.e-5]
            self.r.append(ri)
            self.vinv.append(np.linalg.pinv(dv[:,None]*ri[0],rcond=1e-6)*dv)
            modes=2*np.arange(modes_count)+(axis!=2)
            arg=theta[:,None]*modes[None,:]+(-np.pi/2 if axis==1 else 0.)
            ang=np.stack((np.cos(arg),-modes*np.sin(arg),-modes**2*np.cos(arg)))
            self.a.append(ang)
            self.ainv.append(np.linalg.pinv(weights[:,None]*ang[0])*weights)

    def fit(self,desired,normal):
        D=self.D;lam=D.N.C*(1.-D.N.v[:,None]);L=D.N.L
        out=np.empty((6,3,*desired.shape))
        for axis in range(3):
            coeff=self.vinv[axis]@(desired*normal[axis])@self.ainv[axis].T
            for k,(i,j) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                out[k,axis]=(self.r[axis][i]@coeff@self.a[axis][j].T)/(L**i*lam**j)
        return out


class SeparatedNormal:
    def __init__(self,D,rad):
        self.D=D
        self.normal=SmoothPosition(D,rad,2,64,False)
        self.height=SmoothPosition(D,rad,8,19,True)

    def set_normal(self,N):
        ones=np.ones_like(N[0])
        self.field=self.normal.fit(ones,N)
        # These are true derivatives of one smooth Cartesian vector field.
        # Its polar values are irrelevant where the scalar is identically zero.

    def fit(self,wish):
        D=self.D;axis=0
        vr=self.height.r[axis]
        # A scalar is even about both meridian mirrors and the equatorial mirror.
        A=self.height.a[2]
        coeff=self.height.vinv[axis]@wish@self.height.ainv[2].T
        lam=D.N.C*(1.-D.N.v[:,None])
        h=[(vr[i]@coeff@A[j].T)/(D.N.L**i*lam**j)
           for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        R,Rs,Rt,Rss,Rst,Rtt=self.field
        return np.stack((h[0]*R,h[1]*R+h[0]*Rs,h[2]*R+h[0]*Rt,
                h[3]*R+2*h[1]*Rs+h[0]*Rss,h[4]*R+h[1]*Rt+h[2]*Rs+h[0]*Rst,
                h[5]*R+2*h[2]*Rt+h[0]*Rtt))


def main():
    cfg,af=[json.loads(Path(a).read_text()) for a in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for f in sys.argv[3:6]:plan.extend(json.loads(Path(f).read_text()))
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    ids=sorted(set(ids+[(i+j)//2 for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in ids],angular=40)
    x=np.load('belt-quartic.npz',allow_pickle=False)['x']
    assert hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
    records=restore()
    assert len(records)==11 and sum(map(len,records.values()))==68
    az=int(sys.argv[6]);rad=2 if az<120 else 3
    D=Domain(setup,setup.sites,az,rad);V=basis(D,old,False)
    for _,_,mid,_ in position_stream(D,V,plan,x,records,1):pass
    grid=HarmonicGrid(D.N.v,D.N.phi,conductivity(D,mid))
    e=np.linalg.norm(mid[1],axis=0);b=(mid[1]*mid[2]).sum(0)/e;d=np.sqrt((mid[2]**2).sum(0)-b*b)
    n=len(D.N.phi)//2+1
    amounts=[0.,.03,.12,.35]
    lo=np.full((len(amounts),3,*e.shape),np.inf);hi=-lo.copy()
    for _,_,Y,_ in position_stream(D,V,plan,x,records,2):
        q=grid.displacement(conductivity(D,Y))[0]
        for k,amount in enumerate(amounts):
            U,Z,_,_=moved(D,Y,q,amount)
            A=metric(U,Z,e,b,d);mirror=A[:,:,::-1].copy();mirror[2]*=-1.
            lo[k]=np.minimum(lo[k],np.minimum(A,mirror));hi[k]=np.maximum(hi[k],np.maximum(A,mirror))
    target=.5*(lo+hi)
    smooth=SeparatedNormal(D,rad)
    trials=[(k,amp) for k in range(len(amounts)) for amp in (0.,.02,.08,.25,.6)]
    banks=[np.lib.format.open_memmap('both-'+str(k)+'.npy',mode='w+',dtype='float32',
           shape=(286,3,len(D.N.v),n)) for k in range(len(trials))]
    focus=np.zeros(len(trials));motion=focus.copy();second=focus.copy()
    for j,(_,_,Y,_) in enumerate(position_stream(D,V,plan,x,records,2)):
        q=grid.displacement(conductivity(D,Y))[0];N=np.cross(Y[1],Y[2],axisa=0,axisb=0,axisc=0)
        N/=np.linalg.norm(N,axis=0)
        smooth.set_normal(N)
        form=whiten_form(*[(N*Y[k]).sum(0) for k in (3,4,5)],e,b,d)
        den=2.*(np.sum(form**2,axis=0)+.2**2);edits=[]
        for k,amount in enumerate(amounts):
            U,Z,_,_=moved(D,Y,q,amount)
            # II=N.F_ij gives the first-order metric change -2 u II.
            wish=np.sum((metric(U,Z,e,b,d)-target[k])*form,axis=0)/den
            edits.append(smooth.fit(np.clip(wish,-80e-6,80e-6)) if j!=142 else np.zeros_like(Y))
        for k,(i,amp) in enumerate(trials):
            inc=amp*edits[i];Ynew=Y+inc
            U,Z,_,_=moved(D,Ynew,q,amounts[i])
            for side in (0,1):
                banks[k][2*j+side]=whitened(U,Z,e[:,:n],b[:,:n],d[:,:n],side,n)
            focus[k]=max(focus[k],.29866*curvature(Ynew))
            motion[k]=max(motion[k],np.linalg.norm(inc[0],axis=0).max())
            second[k]=max(second[k],np.linalg.norm(inc[3:],axis=1).max())
    angles,W=stress_matrix(16);data=[]
    for k,(i,amp) in enumerate(trials):
        banks[k].flush();val=all_tangent_price(banks[k],angles,W,.004)
        record=dict(gauge=amounts[i],normal=amp,ppm=val['minimax_ppm'],point=val['point'],
                    sampled_focal=float(focus[k]),maxmove=float(motion[k]),max_second=float(second[k]))
        print('SEPARATELY_FITTED_NORMAL_AND_HEIGHT',record,flush=True);data.append(record)
    Path('normal-harmonic-update.json').write_text(json.dumps(data))

if __name__=='__main__':main()
