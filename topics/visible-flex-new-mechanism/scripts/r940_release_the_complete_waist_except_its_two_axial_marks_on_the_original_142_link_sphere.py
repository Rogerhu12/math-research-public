"""Solve for complete physical positions without prescribing the waist curves.

Only the two axial marked radii and the three material mirrors are held.
Reflection-compatible free boundary coefficients act on the original
whole moving upper disk. The comparison is fixed before timewise solves.
"""
from r940_solve_the_whole_physical_cap_in_a_smooth_normal_frame_at_each_actual_intermediate_time import *

def waist_columns(D,m):
    vv=D.N.v[:,None];W=D.lam;L=D.N.L;ph=D.N.phi;nc=len(ph)
    c,dc,dd=smooth_cut(vv,.075,.30);N=len(vv)*len(ph)
    comb=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2));result=[]
    for comp,signs in enumerate(((1,-1),(-1,1),(1,1))):
        angles=angular(ph,m,signs)
        # Horizontal boundary values vanish at the two true axial marks.
        # A normal first derivative on the plane of reflection is vertical.
        if comp==0:q,dq,ddq=np.sin(ph)**2,np.sin(2*ph),2*np.cos(2*ph)
        else:q,dq,ddq=np.cos(ph)**2,-np.sin(2*ph),-2*np.cos(2*ph)
        E,F,H=angles
        b0=[mul(E,q),mul(F,q)+mul(E,dq),mul(H,q)+mul(F,2*dq)+mul(E,ddq)]
        fields=[]
        for p in ((0,2) if comp<2 else (1,)):
            v0=vv**p/.3**p
            v1=p*vv**(p-1)/.3**p if p else 0.*vv
            v2=p*(p-1)*vv**(p-2)/.3**p if p>1 else 0.*vv
            R=[v0*c,v1*c+v0*dc,v2*c+2*v1*dc+v0*dd]
            az=b0 if p==0 else angles
            fields.append([mul(kron(csr_matrix(R[a]),az[b],format='csr'),
                     np.repeat((1/(L**a*W**b)).ravel(),nc))
                 for a,b in comb])
        result.append([hstack([s[i] for s in fields],format='csr') for i in range(6)])
    return result

def augment(Y,D,lay,bcols):
    full=framed_ops(Y,D,lay);ext=[v[0].shape[1] for v in bcols];n=full[0][0].shape[0]
    for j in range(3):
        for k in range(6):
            mats=[full[j][k]]+[bcols[i][k] if i==j else csr_matrix((n,z)) for i,z in enumerate(ext)]
            full[j][k]=hstack(mats,format='csr')
    return full

def strong_center(original,surfaces):
    # Minimize a smooth approximation to max(|trace difference|+|deviator|).
    # Three coordinates, exact objective gradient and positive Hessian.
    # The clocks and mirror exchange are included before fitting. The same
    # field is then used for every intermediate position.
    e,f,g=original[:3];b=f/e;w=g-f*b
    rr=[]
    for Y in surfaces:
        h=gram(Y)
        for v in (h,np.array([h[0,:,::-1],-h[1,:,::-1],h[2,:,::-1]])):
            aa=v[0]/e-1;ab=(v[1]-b*v[0])/np.sqrt(e*w)
            cc=(v[2]-2*b*v[1]+b*b*v[0])/w-1
            rr.append(np.stack([(aa+cc)*.5,(aa-cc)*.5,ab])*1e6)
    A=np.asarray(rr).reshape(len(rr),3,-1)
    out=np.empty((3,A.shape[2]));tau=.3
    for k in range(0,A.shape[2],800):
        V=A[:,:,k:k+800].transpose(2,0,1)
        c=V.mean(axis=1); eye=np.eye(3)
        for T in (12.,3.,.8,.3):
            for _ in range(12):
                dif=c[:,None,:]-V
                t=np.sqrt(dif[:,:,0]**2+tau*tau);r=np.sqrt(np.sum(dif[:,:,1:]**2,axis=2)+tau*tau)
                cost=t+r
                weight=np.exp((cost-cost.max(axis=1)[:,None])/T)
                weight/=weight.sum(axis=1)[:,None]
                grad=dif.copy();grad[:,:,0]/=t;grad[:,:,1:]/=r[:,:,None]
                mean=np.einsum('bi,bij->bj',weight,grad)
                gd=grad-mean[:,None,:]
                H=np.einsum('bi,bij,bik->bjk',weight,gd,gd)/T
                H[:,0,0]+=(weight*tau**2/t**3).sum(axis=1)
                H[:,1:,1:]+=np.einsum('bi,jk->bjk',weight/r,np.eye(2))
                H[:,1:,1:]-=np.einsum('bi,bij,bik->bjk',weight/r,grad[:,:,1:],grad[:,:,1:])
                H+=eye[None]*.0001
                step=np.linalg.solve(H,mean[:,:,None])[:,:,0]
                old=T*np.log(np.exp((cost-cost.max(axis=1)[:,None])/T).sum(axis=1))+cost.max(axis=1)
                best=old.copy();sc=np.zeros(len(c))
                for h in (.125,.35,.7,1.):
                    dif1=dif-h*step[:,None,:]
                    y=np.sqrt(dif1[:,:,0]**2+tau*tau)+np.sqrt(np.sum(dif1[:,:,1:]**2,axis=2)+tau*tau)
                    f1=T*np.log(np.exp((y-y.max(axis=1)[:,None])/T).sum(axis=1))+y.max(axis=1)
                    take=f1<best;best[take]=f1[take];sc[take]=h
                c-=sc[:,None]*step
        out[:,k:k+len(c)]=c.T
    t,d,a=out.reshape(3,*e.shape)*1e-6
    g0=e*(1+t+d);g1=b*g0+np.sqrt(e*w)*a;g2=w*(1+t-d)+2*b*g1-b*b*g0
    g0,g1,g2=force_symmetry(np.asarray([g0,g1,g2]));det=g0*g2-g1*g1
    return g0,g1,g2,det,[g2/det,-g1/det,g0/det],original[5],original[6],original[7]*np.sqrt(det/original[3])

def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in fine],angular=40)
    D=Domain(setup,setup.sites,160,4);V=basis(D,old,False)
    coarse=np.array([0,18,36,53,71,89,106,124,142])
    clock=np.sort(np.r_[coarse,(coarse[:-1]+coarse[1:])//2])
    shapes={}
    for j,(_,_,Y,_) in enumerate(corrected(D,V,plan,x,2)):
        if j in clock:shapes[j]=Y.copy()
    m=int(sys.argv[6]);lay=construct(D,m);bd=waist_columns(D,m)
    ref=shapes[142];old=raw_model(ref,D)
    common=strong_center(old,[shapes[j] for j in clock]);rows=[]
    for j in (0,18,44,71,97,115,142):
        Y=shapes[j].copy()
        initial=shape(Y,ref,common,D)
        for it in range(4):
            operators=augment(Y,D,lay,bd)
            d,v=optimize_frame(Y,common,D,operators,.00033,2 if it<2 else 4)
            del operators
            if j==142:d=.5*(d+swap(d))
            h_safe=tube_step(Y,d,D)
            tests=[(h,shape(Y+h*d,ref,common,D)) for h in
                   (0.,min(.85,.99*h_safe),.08,.25,.5,.85)]
            cost=np.asarray([p['max_ppm']+.17*p['rms_ppm']+8.e4*max(0.,p['focus']-.9997) for h,p in tests])
            weight=np.exp(-(cost-cost.min())/1.2);weight/=weight.sum()
            h=sum(w*pair[0] for w,pair in zip(weight,tests))
            Y+=h*d
            p=shape(Y,ref,common,D)
            gain=float(np.sqrt(dot(Y[0]-shapes[j][0],Y[0]-shapes[j][0])).max())
            rec=dict(node=int(j),m=m,step=it,start=initial,actual=p,safe=h_safe,move=gain,
                 paid_mark=float(abs(Y[0,:,0,[0,-1]]-shapes[j][0,:,0,[0,-1]]).max()))
            rows.append(rec);print('FREE_MIRROR',json.dumps(rec,default=int),flush=True)
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(rows,default=int))
if __name__=='__main__':main()
