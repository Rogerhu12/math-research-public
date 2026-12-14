"""Free full cap positions in spherical radial and tangential fields.

All fields vanish to second order at the calibrated waist and are globally
regular at the pole. Freeze coefficients, the angular orders and the
material cutoff before evaluating true Cartesian jets on another grid.
"""
from r940_measure_the_true_energy_and_stresses_of_explicit_spherical_trial_maps_on_the_calibrated_physical_caps import *
from r940_solve_the_whole_physical_cap_in_a_smooth_normal_frame_at_each_actual_intermediate_time import prod,powj


def gate(Q,D):
    t=D.N.v[:,None];c,d,dd=smooth_cut(t,.003,.115)
    g=(1-c)+np.zeros_like(Q['z'])
    p,q,_,_=Q['i']
    return g,-d*p/D.N.L,-d*q/D.N.L


def arrays(Y,D,model,order):
    Q=physical_rule(round_data(Y,model,D),D);g,g1,g2=gate(Q,D)
    H=Q['delta'].copy();H[0]+=1;H[2]+=1
    u,v=Q['sr'],Q['st']
    H+=np.array([u*u,u*v,v*v])
    radial=[]
    for _,m,A,D1,_,X,Sn in harmonics(Q,min(order,13)):
        f=A*X;radial.append((g*f,g*D1*X+g1*f,-g*m*A/Q['c']*Sn+g2*f))
    tang=[]
    for _,_,M in modes(Q,order):
        a,b,p,q,x,y=M
        tang.append((g*a,g*b,g*p+g1*a,g*q+g1*b,g*x+g2*a,g*y+g2*b))
    pack=lambda a:np.moveaxis(np.array(a),0,-1).reshape(len(a[0]),-1,len(a))
    return Q,H.reshape(3,-1),pack(radial),pack(tang)


def true_model(u,v,H,R,V,cr,ca,deriv):
    f,p,q=np.einsum('ink,k->in',R,cr);p+=u;q+=v
    a,b,c,d,x,y=np.einsum('ink,k->in',V,ca)
    k=1+a*a+b*b;ca0=a*c+b*d;cb0=a*x+b*y
    h=np.array([a*a+(1+c)**2+d*d,a*b+(1+c)*x+d*(1+y),b*b+x*x+(1+y)**2])
    cof=np.array([ca0*ca0,ca0*cb0,cb0*cb0])
    P=h/k-cof/k**2
    exp=np.exp(2*f);G=exp*(P+np.array([p*p,p*q,q*q]))
    e,ff,gg=H;z=ff/e;l=gg-z*ff
    def comp(A):
        a,b,c=A
        return np.array([a/e,(b-z*a)/np.sqrt(e*l),(c-2*z*b+z*z*a)/l])
    des=comp(G-H)
    if not deriv:return des
    def expand(B,b):
        return B*b[:,None]
    ru,rv,rt=R
    jac_r=[2*expand(ru,G[0])+2*expand(rv,exp*p),
           2*expand(ru,G[1])+expand(rv,exp*q)+expand(rt,exp*p),
           2*expand(ru,G[2])+2*expand(rt,exp*q)]
    A,B,C,D,X,Y=V
    dk=2*(expand(A,a)+expand(B,b))
    dc=expand(A,c)+expand(C,a)+expand(B,d)+expand(D,b)
    dx=expand(A,x)+expand(X,a)+expand(B,y)+expand(Y,b)
    dh=[2*(expand(A,a)+expand(C,1+c)+expand(D,d)),expand(A,b)+expand(B,a)+expand(C,x)+expand(X,1+c)+expand(D,1+y)+expand(Y,d),
        2*(expand(B,b)+expand(X,x)+expand(Y,1+y))]
    dco=[2*expand(dc,ca0),expand(dx,ca0)+expand(dc,cb0),2*expand(dx,cb0)]
    jac_a=[expand(ha,exp/k)-expand(qa,exp/k**2)+expand(dk,exp*(-hh/k**2+2*cc/k**3)) for ha,qa,hh,cc in zip(dh,dco,h,cof)]
    J=[np.concatenate(cols,axis=1) for cols in zip(jac_r,jac_a)]
    return des,(expand(J[0],1/e),expand(J[1]-expand(J[0],z),1/np.sqrt(e*l)),expand(J[2]-2*expand(J[1],z)+expand(J[0],z*z),1/l))


def jet_fields(Y,D,m,cr,ca):
    X=Y.copy();X[0,2]-=.7
    r=powj(sum(prod(xx,xx) for xx in X.transpose(1,0,2,3)),.5)
    nr=[prod(X[:,j],powj(r,-1)) for j in range(3)]
    nx,ny,nz=nr;W=nx+1j*ny
    one=nz*0;one[0]=1.;zero=0.*one
    V=[zero.copy() for _ in range(3)];f=zero.copy()
    ir={};ia={};o=0
    for l in range(min(m,13)+1):
        for k in range(0,l+1,2):ir[l,k]=cr[o];o+=1
    o=0
    for l in range(2,m+1):
        for k in range(0,l+1,2):
            ia[l,k,0]=ca[o];o+=1
            if k:ia[l,k,1]=ca[o];o+=1
    wp=one+0j;prev=zero+0j;bound=1.
    for k in range(m+1):
        if k:
            prev,wp=wp,prod(wp,W);bound*=-(2*k-1)
        if k%2:continue
        b_2=db_2=zero;b_1=db_1=zero
        for l in range(k,m+1):
            if l==k:bb=bound*one;db=zero
            else:
                bb=((2*l-1)*prod(nz,b_1)-(l+k-1)*b_2)/(l-k)
                db=((2*l-1)*(b_1+prod(nz,db_1))-(l+k-1)*db_2)/(l-k)
            norm=np.sqrt((2*l+1)*(1 if not k else 2))*np.exp(.5*(gammaln(l-k+1)-gammaln(l+k+1)))
            if (l,k) in ir:f+=ir[l,k]*norm*prod(wp,bb).real
            if (l,k,0) in ia:
                ux=norm*k*prod(prev,bb);zz=norm*prod(wp,db)
                grad=[ux,1j*ux,zz];normal=sum(prod(ng,cg) for ng,cg in zip(nr,grad))
                grad=[cg-prod(ng,normal) for ng,cg in zip(nr,grad)]
                for i in range(3):V[i]+=ia[l,k,0]*grad[i].real
                if k:
                    for i in range(3):
                        j,t=(i+1)%3,(i+2)%3
                        V[i]+=ia[l,k,1]*(prod(grad[j].imag,nr[t])-prod(grad[t].imag,nr[j]))
            b_2,b_1=b_1,bb;db_2,db_1=db_1,db
    t=D.N.v[:,None];c,d,dd=smooth_cut(t,.003,.115);gate=zero.copy()
    gate[0]=1-c;gate[1]=-d/D.N.L;gate[3]=-dd/D.N.L**2
    f=prod(gate,f);V=[prod(gate,v) for v in V]
    n1=[v+n for v,n in zip(V,nr)];inv=powj(sum(prod(v,v) for v in n1),-.5)
    ef=np.exp(f[0])*np.array([np.ones_like(f[0]),f[1],f[2],f[3]+f[1]**2,f[4]+f[1]*f[2],f[5]+f[2]**2])
    scale=prod(r,prod(ef,inv));out=np.stack([prod(scale,n) for n in n1],axis=1);out[0,2]+=.7
    return out


def work(Y,D,H,order,testY,testD,testH):
    Q,target,rad,ang=arrays(Y,D,H,order)
    n=rad.shape[-1];cr=np.zeros(n);ca=np.zeros(ang.shape[-1]);u,v=Q['sr'].ravel(),Q['st'].ravel()
    area=Q['weight'].ravel();area=np.clip(area/area.mean(),.1,5);history=[]
    for step in range(4):
        cres,J=true_model(u,v,target,rad,ang,cr,ca,True)
        a,b,c=cres;t=(a+c)/2;dev=(a-c)/2;spread=np.hypot(dev,b);err=abs(t)+spread
        peak=float(err.max());rms=float(np.sqrt(np.mean(err**2)))
        physical=jet_fields(Y,D,order,cr,ca);measure=shape(physical,Y,H,D)
        fineY=jet_fields(testY,testD,order,cr,ca);measure2=shape(fineY,testY,testH,testD)
        row=dict(iteration=step,model_ppm=peak*1e6,coarse=measure,fine=measure2,model_check_ppm=abs(peak*1e6-measure['max_ppm']),
                 marked=float(abs((fineY-testY)[0,:,0,[0,-1]]).max()),rad=float(np.max(abs(rad[0]@cr))))
        if row['model_check_ppm']>.006:raise ArithmeticError(('first jet mismatch',row))
        history.append(row);print('SPHERE_FIELD',json.dumps(row,default=int),flush=True)
        if step==3:break
        dden=np.sqrt(dev**2+b*b+(1e-8)**2)
        tr=(J[0]+J[2])/2;sp=((J[0]-J[2])*(dev/dden)[:,None])/2+J[1]*(b/dden)[:,None]
        cov=np.zeros((tr.shape[1],tr.shape[1]));rhs=np.zeros(tr.shape[1])
        for s in (-1,1):
            p1=tr+s*sp;res=t+s*dden
            w=area*(.12+np.exp(np.maximum(-24.,(abs(res)-peak)/(max(.13*peak,5.e-6)))))
            cov+=p1.T@(p1*w[:,None]);rhs-=p1.T@(res*w)
        scale=1/np.maximum(np.sqrt(cov.diagonal()),.001)
        coeff=scale*np.linalg.solve(cov*scale[:,None]*scale[None,:]+np.eye(len(rhs))*(.0016 if step==0 else .0005),scale*rhs)
        rc,ac=coeff[:n],coeff[n:]
        choices=(0.,.025,.08,.18,.4,.7,1.);prices=[]
        for h in choices:
            x,y,z=true_model(u,v,target,rad,ang,cr+h*rc,ca+h*ac,False)
            ec=abs((x+z)/2)+np.hypot((x-z)/2,y)
            prices.append(1e6*(ec.max()+.035*np.sqrt(np.mean(ec**2))))
        weights=np.exp(-(np.array(prices)-min(prices))/.05);h=float(weights@choices/weights.sum())
        # Charge actual second jets, with a single deterministic scalar for
        # both grids. The independent grid is evaluated only after this step.
        for shrink in range(7):
            proposed=jet_fields(Y,D,order,cr+h*rc,ca+h*ac)
            s=shape(proposed,Y,H,D)
            if s['focus']<=max(.9996,measure['focus']+.00001):break
            h*=.42
        else:h=0.
        cr+=h*rc;ca+=h*ac
    return history,cr,ca


def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for fn in sys.argv[3:6]:plan.extend(json.loads(Path(fn).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    xx=np.zeros((143,raw.shape[1]));xx[::2]=raw;xx[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[(a+b)//2 for a,b in zip(ids,ids[1:]) if b-a>2]))
    old=dict(knots=[setup.sites[i] for i in fine],angular=40);order=int(sys.argv[6])
    def restore(n,k):
        dd=Domain(setup,setup.sites,n,k);B=basis(dd,old,False);positions={}
        for j,(_,_,Y,_) in enumerate(corrected(dd,B,plan,xx,2)):
            if j in (0,71,115,142):positions[j]=Y.copy()
        mid=positions[142].copy();_,sf=calibrated(mid,positions[0],dd);mid*=sf['scale']
        Y0,_=calibrated(positions[142],mid,dd)
        return dd,raw_model(Y0,dd),{j:calibrated(positions[j],mid,dd)[0] for j in positions}
    D,H,poses=restore(112,3);E,K,tests=restore(192,5);rows=[];archive={}
    for j in (0,71,115):
        print('TRUE_CAP_START',j,flush=True)
        out,cr,ca=work(poses[j],D,H,order,tests[j],E,K)
        rows.append(dict(node=j,prices=out));archive['radius'+str(j)]=cr;archive['angle'+str(j)]=ca
    Path('weak-cap-'+str(order)+'.json').write_text(json.dumps(rows,default=int))
    np.savez_compressed('cap-controls-'+str(order)+'.npz',**archive)
if __name__=='__main__':main()
