"""A full regular moving physical normal graph and two true material coordinates.

Use the original 79 ppm trajectory and its actual middle metric. The equality
tested is G(Y+uV)=psi*G_ref. The right side is evaluated at the new material
coordinates with the chain rule. Changing psi does not alter any physical
curvature. Three material mirrors and both marked axial values are held.
"""
from r940_release_the_complete_waist_except_its_two_axial_marks_on_the_original_142_link_sphere import *
from r940_a_single_actual_initial_metric_on_the_waist_calibrated_two_center_caps_and_their_full_radial_equation import sample_rect,physical_raw

def scalar_packs(D,m):
    v=D.N.v;ph=D.N.phi;radial,tr,unused,dim=layout(D,2)
    cut,dc,dd=smooth_cut(v,.08,.34)
    comb=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
    out=[]
    for field in range(3):
        az=angular(ph,m,(-1,-1) if field==2 else (1,1))
        pat= np.sin(2*ph)**2
        pat1=2*np.sin(4*ph);pat2=8*np.cos(4*ph)
        ax=[mul(az[0],pat),mul(az[1],pat)+mul(az[0],pat1),
            mul(az[2],pat)+mul(az[1],2*pat1)+mul(az[0],pat2)]
        packs=[]
        for a,b in comb:
            columns=[kron(csr_matrix(radial[a]),az[b],format='csr')]
            for power in ((0,2) if field!=1 else (1,)):
                V=v**power;V1=power*v**(power-1) if power else 0*v
                V2=power*(power-1)*v**(power-2) if power>1 else 0*v
                val=(V*cut,V1*cut+V*dc,V2*cut+2*V1*dc+V*dd)[a]
                coeff=ax[b] if field==0 and power==0 else az[b]
                columns.append(kron(csr_matrix(val[:,None]),coeff,format='csr'))
            if field==0:
                z=1-v;cd,dd1,dd2=smooth_cut(z,.035,.11)
                for pow0,freq in ((0,0),(2,0),(2,2)):
                    v0=z**pow0;v1=pow0*z**(pow0-1) if pow0 else 0*z
                    v2=pow0*(pow0-1)*z**(pow0-2) if pow0>=2 else 0*z
                    coef=(v0*cd,-v1*cd-v0*dd1,v2*cd+2*v1*dd1+v0*dd2)[a]
                    angle=(np.cos(freq*ph),-freq*np.sin(freq*ph),-freq**2*np.cos(freq*ph))[b]
                    columns.append(csr_matrix((coef[:,None]*angle).ravel()[:,None]))
            packs.append(mul(hstack(columns,format='csr'),np.repeat((1/(D.N.L**a*D.lam**b)).ravel(),len(ph))))
        out.append(packs)
    return out

def form_fields(base,scalar):
    return np.array([(M@scalar).reshape(base[1]) for M in base[0]])

def normal_generator(Y,D):
    n=frames(Y,D)[2]
    ca=cutoff(D,.015,.04);one=np.zeros_like(ca);one[0]=1
    return np.array([prod(v,one-ca)+prod(Y[:,j],ca) for j,v in enumerate(n)]).transpose(1,0,2,3)

def matrix_from(E,F,G):
    H=E*G-F*F
    return E,F,G,H,[G/H,-F/H,E/H]

def shifted(ref,R,D,a,b,count):
    v=D.N.v[:,None]+0*D.N.phi
    phi=0*v+D.N.phi
    L=D.N.L;W=D.lam
    x=v+a[0];t=phi+b[0]; bad=float(max(0.,-x.min(),x.max()-1.,-t.min(),t.max()-np.pi/2))
    if bad>1e-7:raise ValueError('material range '+str(bad))
    if np.max(abs(a[0]))+np.max(abs(b[0]))==0:Z=R
    else:Z=sample_rect(R,D.N.v,D.N.phi,x.ravel(),t.ravel(),count).reshape(R.shape)
    av=1/L+a[1];at=a[2];bv=b[1];bt=1/W+b[2]
    x1=Z[1]*av+Z[2]*bv;x2=Z[1]*at+Z[2]*bt
    det=(av*bt-bv*at)*L*W
    A,B,C=dot(x1,x1),dot(x1,x2),dot(x2,x2)
    return matrix_from(A,B,C),x1,x2,(av,at,bv,bt),Z,float(det.min())

def scores(Y,model,ref,D):
    H,*rest=model
    fixed=raw_model(ref,D);metric=(*H,fixed[5],fixed[6],fixed[7]*np.sqrt(H[3]/fixed[3]))
    val=shape(Y,ref,metric,D)
    det=rest[-1];val['map_jac']=det
    p=Y[1]/np.sqrt(H[0]);b=H[1]/H[0];q=(Y[2]-b*Y[1])/np.sqrt(H[2]-b*H[1])
    tr=(dot(p,p)+dot(q,q))/2-1;dev=np.hypot((dot(p,p)-dot(q,q))/2,dot(p,q))
    val['opposite_signed_peak_ppm']=float(np.max(dev-abs(tr))*1e6)
    val['deviatoric_peak_ppm']=float(dev.max()*1e6)
    val['trace_peak_ppm']=float(np.max(abs(tr))*1e6)
    return val

def correction(Y,D,P,V,ops,st,stage):
    H,xt,yt,(av,at,bv,bt),Z,jac=st
    E,F,G=H[:3];v=np.sqrt(E);g=F/E;w=np.sqrt(G-F*g)
    P0=Y[1]/v;Q0=(Y[2]-g*Y[1])/w;P1=xt/v;Q1=(yt-g*xt)/w
    aa=dot(P0,P0)-1;bb=dot(P0,Q0);cc=dot(Q0,Q0)-1
    cost=abs((aa+cc)/2)+np.hypot((aa-cc)/2,bb)
    ii,jj=np.indices(cost.shape);keep=np.flatnonzero((((ii+jj)%3==0)|(cost>cost.max()-12e-6)).ravel())
    ix=lambda x:np.asarray(x).ravel()[keep]
    a0,b0,c0=map(lambda op:[A[keep] for A in op],ops)
    strain=[[],[],[]]
    cols=[]
    for j,(pack,sign) in enumerate(((a0,1),(b0,-1),(c0,-1))):
        packs=[]
        for c in range(3):
            if j==0:
                A=mul(pack[1],ix(V[0,c]))+mul(pack[0],ix(V[1,c]))
                B=mul(pack[2],ix(V[0,c]))+mul(pack[0],ix(V[2,c]))
                PP,QQ=P0[c],Q0[c]
            else:
                f0=Z[j,c]
                f1,f2=(Z[3,c],Z[4,c]) if j==1 else (Z[4,c],Z[5,c])
                A=mul(pack[1],ix(f0))+mul(pack[0],ix(f1*av+f2*bv))
                B=mul(pack[2],ix(f0))+mul(pack[0],ix(f1*at+f2*bt))
                PP,QQ=P1[c],Q1[c]
            A1=mul(A,1/ix(v));B1=mul(B-mul(A,ix(g)),1/ix(w))
            packs.append((mul(A1,2*ix(PP)),mul(A1,ix(QQ))+mul(B1,ix(PP)),mul(B1,2*ix(QQ))))
        for l in range(3):strain[l].append(sign*sum(z[l] for z in packs))
    T,B,S=[hstack(s,format='csr') for s in strain]
    p=ix((aa+cc)/2);d=ix((aa-cc)/2);f=ix(bb)
    peak=float(cost.max());area=ix(raw_model(Y,D)[7]);area/=float(area.mean())
    weight=np.sqrt(np.clip(area,.15,5.)*(.2+np.exp(np.maximum(-10.,(ix(cost)-peak)/(8e-6)))))
    # Trace-free diagonal and off-diagonal are the global material
    # conformal registration equations. Keep them explicit in the solve.
    shear=1.6 if stage==0 else 1.
    A=vstack([mul((T+S)*.5,weight),mul((T-S)*.5,weight*shear),mul(B,weight*shear)],format='csr')
    rhs=-np.r_[weight*p,weight*shear*d,weight*shear*f]
    reg=[]
    GI=raw_model(Y,D)
    N=np.cross(Y[2],Y[1],axis=0);N/=np.sqrt(dot(N,N));eig=GI[4]
    k1,k2,k3=[dot(N,q) for q in Y[3:]];mean=(k1*eig[0]+2*k2*eig[1]+k3*eig[2])/2
    K=(k1*k3-k2*k2)/GI[3];tx=.29867*(abs(mean)+np.sqrt(np.maximum(0.,mean**2-K)))
    for j,pack in enumerate((a0,b0,c0)):
        # Material second derivatives pay a chart regularization only.
        # Only the physical graph needs a real curvature charge.
        h=[A-mul(pack[1],ix(F[0]))-mul(pack[2],ix(F[1])) for A,F in zip(pack[3:],GI[5])]
        scale=(.00052*np.clip(1+4*(ix(tx)-.985)/.015,1,7)) if j==0 else .000023
        reg.append(vstack([mul(s,scale*np.sqrt(np.clip(area,.15,5.))) for s in h],format='csr'))
    M=(A.T@A+block_diag([z.T@z for z in reg],format='csc')).tocsc();B=A.T@rhs
    scale=1/np.maximum(np.sqrt(M.diagonal()),1.e-13);U=diags(scale,format='csc')
    z=scale*splu((U@M@U).tocsc()+diags(np.full(len(scale),3e-9))).solve(scale*B)
    return np.split(z,np.cumsum([pack[0].shape[1] for pack in ops])[:-1])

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
    ref=shapes[142];R,mult=physical_raw(ref,D);fixed=raw_model(ref,D)
    m=int(sys.argv[6]);ops=scalar_packs(D,m);rows=[]
    for j in nodes:
        source=shapes[j];gen=normal_generator(source,D)
        coeff=[np.zeros(p[0].shape[1]) for p in ops]
        def get(coeff,count):
            u,a,b=[form_fields((o,source[0,0].shape),c) for o,c in zip(ops,coeff)]
            Y=source+np.stack([prod(u,gen[:,l]) for l in range(3)],axis=1)
            st=shifted(ref,R,D,a,b,count)
            return Y,st,scores(Y,st,ref,D),u,a,b
        Y,st,start,_,a,b=get(coeff,4)
        for it in range(3):
            ds=correction(Y,D,(a,b),gen,ops,st,it)
            if j==142: ds=[0*x for x in ds]
            tests=[]
            for h in (0.,.045,.15,.38,.72,1.):
                F,H,z,_,_,_=get([c+h*s for c,s in zip(coeff,ds)],4)
                score=z['max_ppm']+.07*z['rms_ppm']+2e5*max(0.,z['focus']-.9997)+1e6*max(0.,.93-z['map_jac'])
                tests.append((h,score))
            score=np.array([q for h,q in tests]);weights=np.exp(-(score-score.min())/.15)
            hh=float(weights@[h for h,q in tests]/sum(weights))
            coeff=[c+hh*s for c,s in zip(coeff,ds)]
            Y,st,metric,u,a,b=get(coeff,4);_,_,other,_,_,_=get(coeff,6)
            out=dict(node=j,iteration=it,start=start,actual=metric,independent=other,alpha=hh,
                 field=float(np.max(abs(u[0]))),v_shift=float(np.max(abs(a[0]))),theta_shift=float(np.max(abs(b[0]))),
                 mark=float(abs(Y[0,:,0,[0,-1]]-source[0,:,0,[0,-1]]).max()))
            print('TRUE_REGISTER',json.dumps(out,default=int),flush=True);rows.append(out)
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(rows,default=int))
if __name__=='__main__':main()
