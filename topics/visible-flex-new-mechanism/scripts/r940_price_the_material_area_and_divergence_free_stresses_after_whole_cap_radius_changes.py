"""Measure the actual angular area, first moment, and stresses after changing radius.

The material metric is frozen to the true prepared middle position. Every
reported radius and sphere map is realized by the same smooth spherical
fields as a Cartesian cap and tested again on another material grid.
"""
from r940_solve_the_true_radial_and_angular_cap_positions_with_shared_analytic_fields_on_two_material_grids import *


def stress_tests(Q,degree):
    z=Q['z'];c=Q['c'];w=Q['weight'].ravel();mat=[]
    labels=[]
    for l,m,A,D1,D2,X,Y in harmonics(Q,degree):
        if l<2:continue
        lam=l*(l+1);v=(lam-1)*A*X;den=2*(lam-2)
        aa=(D2*X+v)/den;bb=-m*(D1+z*A/c)*Y/(c*den);dd=((-m*m*A/c**2-z*D1/c)*X+v)/den
        mat.append([p.ravel()*w for p in (aa,2*bb,dd)]);labels.append((l,m))
    return np.array(mat),labels


def source(Q,G,rad,coef,Z,derivatives=False):
    sr,st=Q['sr'].ravel(),Q['st'].ravel()
    f,df,dg=np.einsum('ink,k->in',rad,coef)
    p,q=sr+df,st+dg;h=np.exp(-2*f)
    P=h*G-np.array([p*p,p*q,q*q])
    root=np.sqrt(P[0]*P[2]-P[1]*P[1])
    # Rationalize the true determinant change and the anisotropy near one.
    delta=P.copy();delta[::2]-=1
    dens=(delta[0]+delta[2]+delta[0]*delta[2]-delta[1]**2)/(1+root)
    tr=(P[0]+P[2])/2
    excess=((P[0]-P[2])**2+4*P[1]**2)/(4*(tr+root))
    w=Q['weight'].ravel();z=Q['z'].ravel()
    stress=np.einsum('ain,in->a',Z,delta);vals=np.r_[w@dens,(w*z)@dens*np.sqrt(3.),stress]
    if not derivatives:return vals,float(w@excess),P
    C,A,B=rad
    js=[-2*((h*G[0])[:,None]*C+p[:,None]*A),
        -2*(h*G[1])[:,None]*C-q[:,None]*A-p[:,None]*B,
        -2*((h*G[2])[:,None]*C+q[:,None]*B)]
    dd=(P[2][:,None]*js[0]-2*P[1][:,None]*js[1]+P[0][:,None]*js[2])/(2*root[:,None])
    J=sum(Z[:,i]@js[i] for i in range(3))
    return vals,np.vstack([w@dd,np.sqrt(3.)*(w*z)@dd,J])


def angular(P,V,w):
    # Linear trace-free equations in the physical vector field and
    # a second solve with its actual normalized-map mismatch.
    mats=[V[2]-V[5],V[3]+V[4]];inv=np.sum([A.T@(w[:,None]*A) for A in mats],axis=0)
    scale=1/np.maximum(np.sqrt(inv.diagonal()),1.e-12)
    inv=inv*scale[:,None]*scale[None,:]+np.eye(len(scale))*2e-4
    target=normalized(P);ca=np.zeros(len(scale))
    for i in range(3):
        a,b,c,d,x,y=np.einsum('ink,k->in',V,ca)
        k=1+a*a+b*b;rt=a*c+b*d;it=a*x+b*y
        G=np.array([(a*a+(1+c)**2+d*d-rt*rt/k)/k,
                    (a*b+(1+c)*x+d*(1+y)-rt*it/k)/k,
                    (b*b+x*x+(1+y)**2-it*it/k)/k])
        err=target-normalized(G)
        ca+=scale*np.linalg.solve(inv,scale*sum(M.T@(w*e) for M,e in zip(mats,err)))
    return ca


def work(Y,D,H,Y1,D1,H1,m):
    Q,G,rad,V=arrays(Y,D,H,m);Q1,G1,r1,v1=arrays(Y1,D1,H1,m)
    Z,labels=stress_tests(Q,min(10,m));Z1,labels1=stress_tests(Q1,20)
    w=Q['weight'].ravel();cr=np.zeros(rad.shape[-1]);rows=[]
    for it in range(5):
        obs,act,P=source(Q,G,rad,cr,Z)
        far,ef,_=source(Q1,G1,r1,cr,Z1)
        ca=angular(P,V,w)
        true=jet_fields(Y,D,m,cr,ca);fine=jet_fields(Y1,D1,m,cr,ca)
        from_r=jet_fields(Y1,D1,m,cr,0*ca)
        matches=len(labels)
        report=dict(step=it,m=m,area_change_ppm=1e6*far[0],center_z_ppm=1e6*far[1],
                    low_stress_ppm=1e6*np.linalg.norm(far[2:2+matches]),tail20_ppm=1e6*np.linalg.norm(far[2+matches:]),
                    train_cost_ppm=1e6*np.linalg.norm(obs),angular_excess=ef,coarse=shape(true,Y,H,D),
                    other=shape(fine,Y1,H1,D1),fixed_angle=shape(from_r,Y1,H1,D1),
                    max_height=float(abs(rad[0]@cr).max()),mark=float(abs((fine-Y1)[0,:,0,[0,-1]]).max()))
        rows.append(report);print('MAT_STRESS',json.dumps(report,default=int),flush=True)
        if it==4:break
        residual,J=source(Q,G,rad,cr,Z,True)
        # Resolve the complete finite material response. Normalize the
        # true derivative and penalize the derivative of the radius field.
        norm=np.sqrt(w@((rad[0]**2+rad[1]**2+rad[2]**2)))
        penalty=np.maximum(norm,1.e-4)*(.007 if it<2 else .002)
        mat=J.T@J+np.diag(penalty**2)
        step=np.linalg.solve(mat,-J.T@residual)
        tests=(0.,.10,.30,.65,1.)
        scores=[]
        for h in tests:
            v,_,_=source(Q,G,rad,cr+h*step,Z)
            scores.append(1e6*np.linalg.norm(v))
        weights=np.exp(-(np.asarray(scores)-min(scores))/.03)
        h=float(weights@tests/weights.sum())
        # This guard uses the actual first and second jets of the radial
        # correction. The returned angularly developed cap is priced independently.
        for j in range(8):
            probe=jet_fields(Y,D,m,cr+h*step,0*ca)
            if shape(probe,Y,H,D)['focus']<=max(.99965,report['fixed_angle']['focus']+.00005):break
            h*=.4
        else:h=0.
        cr+=h*step
    return rows,cr,ca


def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for fn in sys.argv[3:6]:plan.extend(json.loads(Path(fn).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    xx=np.zeros((143,raw.shape[1]));xx[::2]=raw;xx[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[(a+b)//2 for a,b in zip(ids,ids[1:]) if b-a>2]))
    old=dict(knots=[setup.sites[i] for i in fine],angular=40);m=int(sys.argv[6])
    def restore(n,k):
        dd=Domain(setup,setup.sites,n,k);B=basis(dd,old,False);P={}
        for j,(_,_,Y,_) in enumerate(corrected(dd,B,plan,xx,2)):
            if j in (0,71,115,142):P[j]=Y.copy()
        mid=P[142].copy();_,sf=calibrated(mid,P[0],dd);mid*=sf['scale']
        Y0,_=calibrated(P[142],mid,dd)
        return dd,raw_model(Y0,dd),{j:calibrated(P[j],mid,dd)[0] for j in P}
    D,H,P=restore(120,3);E,K,T=restore(200,5);rows=[];archive={}
    for j in (0,71,115):
        print('TRUE_CAP_START',j,flush=True)
        group,cr,ca=work(P[j],D,H,T[j],E,K,m);rows.append(dict(node=j,data=group));archive['r'+str(j)]=cr;archive['a'+str(j)]=ca
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(rows,default=int))
    np.savez_compressed('cap-controls-'+str(m)+'.npz',**archive)
if __name__=='__main__':main()
