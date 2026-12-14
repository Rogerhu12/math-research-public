"""Whole-disk physical positions against a common tensor from all 72 vertices.

Two extreme eigenvalues determine each local spectral residual. Each update
pays their exceedance above a moving bound and the covariant second-order
position cost on the real cap, with its mirror and marked-point conditions.
"""
from r940_release_the_complete_waist_except_its_two_axial_marks_on_the_original_142_link_sphere import *

def center_of_histories(ref,rows):
    e,f,g=ref[:3];b=f/e;w=g-b*f
    data=[]
    for V in rows:
        for H in (V,np.array([V[0,:,::-1],-V[1,:,::-1],V[2,:,::-1]])):
            a=H[0]/e-1;v=(H[1]-b*H[0])/np.sqrt(e*w);c=(H[2]-2*b*H[1]+b*b*H[0])/w-1
            data.append(np.array([(a+c)/2,(a-c)/2,v]).reshape(3,-1)*1e6)
    A=np.asarray(data);del data
    out=np.empty((3,A.shape[2]))
    for k in range(0,A.shape[2],480):
        R=A[:,:,k:k+480].transpose(2,0,1);T=R[:,:,0];Z=R[:,:,1:]
        v=Z.mean(axis=1);delta=.08
        def envelope(v,heat,derivative):
            d=v[:,None,:]-Z
            r=np.sqrt((d*d).sum(axis=2)+delta**2)
            u=r+T;l=r-T
            def smooth(z):
                h=z.max(axis=1)
                s=np.exp((z-h[:,None])/heat)
                return h+heat*np.log(s.sum(axis=1)),s/s.sum(axis=1)[:,None]
            a,p=smooth(u);b,q=smooth(l)
            if not derivative:return .5*(a+b),.5*(a-b)
            n=d/r[:,:,None];weights=(p+q)/2
            E=lambda z:np.einsum('bi,bij->bj',z,n)
            A1,A2=E(p),E(q)
            C=(np.eye(2)[None]*np.sum(weights/r,axis=1)[:,None,None]-
               np.einsum('bi,bij,bik->bjk',weights/r,n,n))
            C+=(np.einsum('bi,bij,bik->bjk',weights,n,n)-
                (A1[:,:,None]*A1[:,None,:]+A2[:,:,None]*A2[:,None,:])/2)/heat
            return .5*(a+b),.5*(a-b),(A1+A2)/2,C
        for heat in (12.,2.,.3,.06):
            for it in range(9):
                val,height,grad,C=envelope(v,heat,True)
                step=np.linalg.solve(C+.00002*np.eye(2),grad[:,:,None])[:,:,0]
                # The true objective restricted to this line is strictly
                # convex. Its unique clipped minimum has a continuous scale.
                lo=np.zeros(len(v));hi=np.ones(len(v))
                for _ in range(13):
                    h=(lo+hi)/2;d=(v-h[:,None]*step)[:,None,:]-Z
                    dist=np.sqrt((d*d).sum(axis=2)+delta**2)
                    projection=(d*step[:,None,:]).sum(axis=2)/dist
                    plus=dist+T;minus=dist-T
                    plus=np.exp((plus-plus.max(axis=1)[:,None])/heat)
                    minus=np.exp((minus-minus.max(axis=1)[:,None])/heat)
                    gradline=(projection*plus).sum(axis=1)/plus.sum(axis=1)+(projection*minus).sum(axis=1)/minus.sum(axis=1)
                    lo=np.where(gradline>0,h,lo);hi=np.where(gradline<=0,h,hi)
                v-=((lo+hi)/2)[:,None]*step
        val,height=envelope(v,.06,False)
        out[:,k:k+len(v)]=np.c_[height,v].T
    t,d,a=out.reshape(3,*e.shape)*1e-6
    h0=e*(1+t+d);h1=b*h0+np.sqrt(e*w)*a;h2=w*(1+t-d)+2*b*h1-b*b*h0
    h0,h1,h2=force_symmetry(np.array([h0,h1,h2]))
    det=h0*h2-h1*h1
    return h0,h1,h2,det,[h2/det,-h1/det,h0/det],ref[5],ref[6],ref[7]*np.sqrt(det/ref[3])

def spectral_direction(Y,H,D,ops,tax,band,drop):
    ee,ff,gg=H[:3];g=ff/ee;v=np.sqrt(ee);w=np.sqrt(gg-ff*g)
    P=Y[1]/v;Q=(Y[2]-g*Y[1])/w
    a=dot(P,P)-1;b=dot(P,Q);c=dot(Q,Q)-1
    t=(a+c)/2;d=np.hypot((a-c)/2,b);cost=abs(t)+d
    hi=float(cost.max());limit=max(15e-6,hi-drop*1e-6)
    ii,jj=np.indices(cost.shape)
    ind=np.flatnonzero((((ii%2==0)&(jj%2==0))|(cost>hi-14e-6)).ravel())
    ix=lambda x:np.asarray(x).ravel()[ind]
    theta=np.arctan2(2*b,a-c)/2
    ca=ix(np.cos(theta));sa=ix(np.sin(theta));area=ix(H[7]);area/=max(float(np.mean(area)),1e-14)
    # Include every peak independently of the area quadrature near the pole.
    area=np.clip(area,.30,4.)
    blocks=[];rhs=[];A=[];B=[];curved=[]
    true=raw_model(Y,D);rn=np.cross(Y[2],Y[1],axis=0);rn/=np.sqrt(dot(rn,rn))
    k0,k1,k2=[dot(rn,z) for z in Y[3:]];e,f,h=true[:3];u=f/e;z=h-u*f
    kx=k0/e;ky=(k1-u*k0)/np.sqrt(e*z);kz=(k2-2*u*k1+u*u*k0)/z
    tight=1+2.5*np.clip((.29867*(abs(kx+kz)/2+np.hypot((kx-kz)/2,ky))-.974)/.026,0,3)**2
    for j,op in enumerate(ops):
        _,X,S,XX,XS,SS=[k[ind] for k in op]
        A.append(mul(X,1/ix(v)));B.append(mul(S-mul(X,ix(g)),1/ix(w)))
        K=[U-mul(X,ix(C[0]))-mul(S,ix(C[1])) for U,C in zip((XX,XS,SS),true[5])]
        K0=mul(K[0],1/ix(e));K1=mul(K[1]-mul(K[0],ix(u)),1/ix(np.sqrt(e*z)))
        K2=mul(K[2]-mul(K[1],2*ix(u))+mul(K[0],ix(u*u)),1/ix(z))
        curvature=tax*np.sqrt(area)*ix(tight)
        curved.extend([mul(J,curvature) for J in (K0,K1,K2)])
    for C,S,error in ((ca,sa,ix(t+d)),(-sa,ca,ix(t-d))):
        weight=np.sqrt(area*(.012+np.exp(np.maximum(-18.,(abs(error)-hi)/(band*1e-6)))))
        M=sum(mul(mul(A[j],C)+mul(B[j],S),2*(C*ix(P[j])+S*ix(Q[j]))) for j in range(3))
        blocks.append(mul(M,weight))
        rhs.append(-weight*(error-np.clip(error,-limit,limit)))
    J=vstack(blocks,format='csr');K=vstack(curved,format='csr')
    M=(J.T@J+K.T@K).tocsc();g=J.T@np.concatenate(rhs)
    scale=1/np.maximum(np.sqrt(M.diagonal()),1e-14);U=diags(scale,format='csc')
    coeff=scale*splu((U@M@U).tocsc()+diags(np.full(len(scale),1e-8))).solve(scale*g)
    out=np.empty_like(Y)
    for c,sets in enumerate(ops):
        for l,Z in enumerate(sets):out[l,c]=(Z@coeff).reshape(e.shape)
    return out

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
    nodes=(0,12,18,36,44,61,71,86,97,106,115,128,142)
    ref=None;shapes={};grams=[]
    for j,(_,_,Y,_) in enumerate(corrected(D,V,plan,x,2)):
        if j%2==0:grams.append(gram(Y))
        if j in nodes:shapes[j]=Y.copy()
    ref=shapes[142];original=raw_model(ref,D)
    common=center_of_histories(original,grams);del grams
    m=int(sys.argv[6]);lay=construct(D,m);bd=waist_columns(D,m);rows=[]
    for j in nodes:
        Y=shapes[j].copy();start=shape(Y,ref,common,D)
        for it in range(5):
            ops=augment(Y,D,lay,bd)
            change=spectral_direction(Y,common,D,ops,.00016 if it<2 else .00009,5.5 if it<2 else 3.5,14 if it<2 else 8)
            del ops
            if j==142:change=.5*(change+swap(change))
            test=[]
            for h in (0.,.04,.12,.3,.55,.85,1.2):
                rr=shape(Y+h*change,ref,common,D)
                test.append((h,rr['max_ppm']+.012*rr['rms_ppm']+2e5*max(0.,rr['focus']-.9997)))
            score=np.array([b for a,b in test]);weight=np.exp(-(score-score.min())/.035)
            alpha=float(weight@[a for a,b in test]/sum(weight))
            Y+=alpha*change
            rr=shape(Y,ref,common,D)
            mark=float(abs(Y[0,:,0,[0,-1]]-shapes[j][0,:,0,[0,-1]]).max())
            row=dict(node=j,iteration=it,start=start,actual=rr,m=m,alpha=alpha,paid_mark=mark)
            print('SPECTRAL_CAP',json.dumps(row,default=int),flush=True);rows.append(row)
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(rows,default=int))
if __name__=='__main__':main()
