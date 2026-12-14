"""Separate the sum and difference of the two actual exchange-related positions.

Write Y=A+B and swap(Y)=A-B. The odd Gram part equals the symmetric
cross derivative of A and B. While either parity is frozen, its numerator
has no quadratic remainder, even for a finite physical position step.
"""
from r940_release_the_complete_waist_except_its_two_axial_marks_on_the_original_142_link_sphere import *

def even_model(Z,D):
    g=gram(Z);H=force_symmetry(g);e,f,h=H;det=e*h-f*f
    d=raw_model(Z,D)
    return e,f,h,det,[h/det,-f/det,e/det],d[5],d[6],d[7]*np.sqrt(det/d[3])

def project_fields(ops,gshape,sign):
    rev=np.arange(np.prod(gshape)).reshape(gshape)[:,::-1].ravel()
    J=[]
    for c,s in enumerate((1,0,2)):
        J.append([.5*(op+sign*(-1 if k in (2,4) else 1)*ops[s][k][rev])
                  for k,op in enumerate(ops[c])])
    return J

def solve_one(Y,D,lay,bd,sign,tax,band):
    V=swap(Y);H=even_model(Y,D)
    X=.5*(Y-sign*V)
    q0,b,h=H[0],H[1]/H[0],H[2]-H[1]**2/H[0]
    s,w=np.sqrt(q0),np.sqrt(h)
    Yv=Y[1]/s;Yt=(Y[2]-b*Y[1])/w
    aa=dot(Yv,Yv)-1;bb=dot(Yv,Yt);cc=dot(Yt,Yt)-1
    tr=(aa+cc)/2;dev=(aa-cc)/2;d=np.hypot(dev,bb)
    err=abs(tr)+d
    U=X[1]/s;V=(X[2]-b*X[1])/w
    packs=project_fields(augment(Y,D,lay,bd),aa.shape,sign)
    ii,jj=np.indices(aa.shape)
    mask=(((ii%2==0)&(jj%2==0))|(err>err.max()-12e-6))&(jj<=(len(D.N.phi)-1)//2)
    ix0=np.flatnonzero(mask.ravel());ix=lambda a:np.asarray(a).ravel()[ix0]
    raw=raw_model(Y,D);area=ix(raw[7]);area=np.clip(area/area.mean(),.15,5)
    N=np.cross(Y[2],Y[1],axis=0);N/=np.sqrt(dot(N,N))
    k1,k2,k3=[dot(N,p) for p in Y[3:]];inv=raw[4]
    M=(k1*inv[0]+2*k2*inv[1]+k3*inv[2])/2
    focus=.29867*(abs(M)+np.sqrt(np.maximum(0.,M*M-(k1*k3-k2*k2)/raw[3])))
    e0,e1,e2=raw[:3];z=e1/e0;dw=e2-z*e1
    mats=[[],[],[]];rough=[]
    for j,pp in enumerate(packs):
        _,A,B,AA,AB,BB=[P[ix0] for P in pp]
        C=mul(A,1/ix(s));T=mul(B-mul(A,ix(b)),1/ix(w))
        mats[0].append(mul(C,2*ix(U[j])))
        mats[1].append(mul(T,ix(U[j]))+mul(C,ix(V[j])))
        mats[2].append(mul(T,2*ix(V[j])))
        K=[P-mul(A,ix(ga[0]))-mul(B,ix(ga[1])) for P,ga in zip((AA,AB,BB),raw[5])]
        k=(mul(K[0],1/ix(e0)),mul(K[1]-mul(K[0],ix(z)),1/ix(np.sqrt(e0*dw))),
           mul(K[2]-mul(K[1],2*ix(z))+mul(K[0],ix(z*z)),1/ix(dw)))
        weight=tax*np.sqrt(area)*(1+2*np.clip((ix(focus)-.975)/.025,0,2)**2)
        rough.extend([mul(p,weight) for p in k])
    A,B,C=[sum(x) for x in mats];mt=(A+C)*.5;md=(A-C)*.5
    # Mollified eigenvalues, so the directional response remains regular
    # even if the two physical eigenvalues coincide.
    d=np.sqrt(dev**2+bb**2+(5e-8)**2)
    split=mul(md,ix(dev/d))+mul(B,ix(bb/d))
    cost=float(err.max());q=[];J=[]
    for signed,mat in ((tr+d,mt+split),(tr-d,mt-split)):
        a=ix(signed);weights=np.sqrt(area*(.10+np.exp(np.maximum(-20.,(abs(a)-cost)/(band*1.e-6)))))
        J.append(mul(mat,weights));q.append(-weights*a)
    L=vstack(J,format='csr');K=vstack(rough,format='csr')
    F=(L.T@L+K.T@K).tocsc();rhs=L.T@np.concatenate(q)
    scale=1/np.maximum(np.sqrt(F.diagonal()),1e-13);Dg=diags(scale,format='csc')
    pars=scale*splu((Dg@F@Dg).tocsc()+diags(np.full(len(scale),2e-8))).solve(scale*rhs)
    out=np.empty_like(Y)
    for i,ops in enumerate(packs):
        for k,p in enumerate(ops):out[k,i]=(p@pars).reshape(aa.shape)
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
    nodes=(0,18,44,71,97,115,142);shapes={}
    for j,(_,_,Y,_) in enumerate(corrected(D,V,plan,x,2)):
        if j in nodes:shapes[j]=Y.copy()
    m=int(sys.argv[6]);lay=construct(D,m);bd=waist_columns(D,m);out=[];ends=[]
    ref=shapes[142];mid=raw_model(ref,D)
    for j in nodes:
        Y=shapes[j].copy();begin=shape(Y,ref,even_model(Y,D),D)
        for k,sign in enumerate((-1,-1,1,-1,1,-1)):
            oldQ=.5*(gram(Y)-gram(swap(Y)))
            oldP=even_model(Y,D);d=solve_one(Y,D,lay,bd,sign,.00022 if k<3 else .00011,6. if k<3 else 3.)
            if j==142:d*=0.
            Q1=.5*(gram(Y+d)-gram(swap(Y+d)))
            best=[];tests=(0.,.025,.075,.18,.38,.69,1.)
            for h in tests:
                yy=Y+h*d;hh=even_model(yy,D);price=shape(yy,ref,hh,D)
                best.append(price['max_ppm']+.035*price['rms_ppm']+2e5*max(0.,price['focus']-.9997))
            wts=np.exp(-(np.array(best)-min(best))/.045);a=float(wts@tests/wts.sum())
            Y+=a*d;price=shape(Y,ref,even_model(Y,D),D);midpoint=shape(Y,ref,mid,D)
            QQ=.5*(gram(Y)-gram(swap(Y)))
            residual=float(np.max(abs(QQ-((1-a)*oldQ+a*Q1))))
            change=float(np.max(np.sqrt(dot(Y[0]-shapes[j][0],Y[0]-shapes[j][0]))))
            row=dict(node=j,step=k,parity=sign,alpha=a,begin=begin,actual=price,middle=midpoint,
                     identity_error=residual,move=change,mark=float(abs(Y[0,:,0,[0,-1]]-shapes[j][0,:,0,[0,-1]]).max()))
            print('EXCHANGE_REAL',json.dumps(row,default=int),flush=True);out.append(row)
        ends.append(Y)
    common=strong_center(mid,ends)
    for j,Y in zip(nodes,ends):
        row=dict(node=j,new_common=shape(Y,ref,common,D));print('EXCHANGE_JOIN',json.dumps(row,default=int),flush=True)
        out.append(row)
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(out,default=int))
if __name__=='__main__':main()
