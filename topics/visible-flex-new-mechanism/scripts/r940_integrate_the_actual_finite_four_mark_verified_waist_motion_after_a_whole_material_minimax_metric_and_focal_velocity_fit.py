"""Fit retained realizable velocity maps in the full-label norm, then advance actual hard curves."""
import json,time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.signal import resample
import normal_velocity as adv
from zero import h,cap,surf,dot,norm,record,belt,adj,clock,L,D
import zero as z

R=.94635
def rows(S):
    return np.stack((S[:,0,0],S[:,0,1],S[:,1,1]),axis=1)
def eigs(S):
    mid=(S[:,0]+S[:,2])/2;delta=(S[:,0]-S[:,2])/2
    gap=np.hypot(delta,S[:,1]);high=mid+gap;low=mid-gap
    # Unit eigenvectors stored as their rank-one quadratic-form coefficients.
    co=np.divide(delta,gap,out=np.ones_like(gap),where=gap>0)
    si=np.divide(S[:,1],gap,out=np.zeros_like(gap),where=gap>0)
    vec=np.stack(((1+co)/2,si,(1-co)/2),axis=1)
    other=np.stack((1-vec[:,0],-vec[:,1],1-vec[:,2]),axis=1)
    return low,high,other,vec

def minimax(G,ds,S0,conv,weights,scale,geometry):
    count=G.shape[-1];n=len(G);x=np.zeros(count+2);x[0]=1
    A=[];B=[];hist=[];capidx=np.flatnonzero(conv)
    for isgn in (1,-1):
        # Bound physical, four-mark-compatible hard directional coefficients.
        for v in weights[1:]:
            row=np.zeros(count+2);row[:count]=isgn*v;A.append(row);B.append(50.00001)
    for k in range(54):
        g=np.einsum('njc,c->nj',G,x[:count],optimize=True)
        dv=np.einsum('njc,c->nj',ds,x[:count],optimize=True)
        cur=S0+scale*dv
        lo,hi,vl,vh=eigs(g);cl,ch,pl,ph=eigs(cur)
        vr=max(max(hi),max(-lo));kp=max(max(ch)-1/R,max(-cl)-1/R)
        cp=max(ch[conv])
        hist.append([float(vr),float(kp),float(cp)])
        def add(vals,dirs,arr,offset,target,scale1,indices,slack):
            num=min(10,len(indices))
            picked=indices[np.argpartition(vals[indices],-num)[-num:]]
            for j in picked:
                row=np.zeros(count+2)
                row[:count]=scale1*np.einsum('i,ic->c',dirs[j],arr[j])
                row[slack]=-1;A.append(row);B.append(target-np.dot(dirs[j],offset[j]))
        zero=np.zeros_like(S0)
        add(hi,vh,G,zero,0,1,np.arange(n),count)
        add(-lo,-vl,G,zero,0,1,np.arange(n),count)
        if geometry:
            add(ch,ph,ds,S0,1/R,scale,np.arange(n),count+1)
            add(-cl,-pl,ds,S0,1/R,scale,np.arange(n),count+1)
            add(ch,ph,ds,S0,0,scale,capidx,count+1)
        if k and vr-x[count]<2.e-7 and (not geometry or max(kp,cp)-x[count+1]<2.e-7):break
        obj=np.r_[np.zeros(count),1.,20.*geometry]
        sol=linprog(obj,A_ub=np.asarray(A),b_ub=np.asarray(B),A_eq=np.r_[np.ones(count),0.,0.][None],
               b_eq=[1.],bounds=[(-2.,3.)]*count+[(0,None),(0,None)],method='highs')
        if not sol.success:raise ArithmeticError(('finite minimax LP',sol.message))
        x=sol.x
    return x[:count],dict(iterations=len(hist),rows=len(A),all_actual_strain=hist[-1][0],
                all_linearized_focal_excess=hist[-1][1],positive_cap_linearized_peak=hist[-1][2],
                history=hist,linear_program_slacks=x[count:].tolist(),
                amplitudes=x[:count].tolist())

def dsfull(f,k=1):
    n=len(f);w=2j*np.pi*np.fft.fftfreq(n,L/n)
    if k%2:w[n//2]=0
    return np.fft.ifft(np.fft.fft(f,axis=0)*(w**k).reshape((-1,)+(1,)*(f.ndim-1)),axis=0).real

def march_actual(phase,coeff,ys,n,stepmax):
    belt.D=D;belt.WIDTH=.30
    s,theta,initial,ds=belt.prepare(phase,n);eta=.32*phase/.95
    # Scales are the exact ones used by the 2304-site zero-phase input.
    ref=np.load('models/new-2304-ruling-and-whole-receiving-cap-input.npz')
    nm=ref['hard_names'];diag0=json.loads(Path('models/whole-normal-velocity-separation.json').read_text())['input']
    aa=2*np.pi*(s-eta)/L;mask=np.sin(2*aa)**4;xi=np.zeros(n);ww=np.zeros(n)
    for name,a,scale in zip(nm[1:],coeff[1:],diag0['scales']):
        kind,fr,mode=name.split('-');g=mask*(np.cos(int(fr)*aa) if mode=='cos' else np.sin(int(fr)*aa))
        if kind=='planar':xi+=a*g/scale
        else:ww+=a*g/scale
    variation,_,_=adj.initial_variation(initial,xi,ww,ds)
    maker=adj.FourMarks(initial,s,eta,ds)
    new,details=maker.make(variation,phase);newwaist=new.copy()
    j=np.arange(384)*(n//384)
    def shifting(f):return adj.shift(f,eta)
    def evalf(v,y):
        P=y[:,2:5];V=y[:,8:11]
        Q2=belt.rhs(v,y,ds)[:,8:11]
        F=np.stack((P,V,dsfull(P),Q2,dsfull(V),dsfull(P,2)),axis=1)
        return shifting(F)
    y=new.copy();clockvals=np.array([clock(a) for a in ys]);v=0.
    targets=np.unique(np.r_[np.linspace(0,.30,19),np.round(clockvals[:,0],14)])
    measured=[];belts=[]
    for t in targets:
        cnt=max(0,int(np.ceil((t-v)/stepmax)));h=(t-v)/max(cnt,1)
        for _ in range(cnt):
            k1=belt.rhs(v,y,ds);k2=belt.rhs(v+h/2,y+h*k1/2,ds)
            k3=belt.rhs(v+h/2,y+h*k2/2,ds);k4=belt.rhs(v+h,y+h*k3,ds)
            y+=h*(k1+2*k2+2*k3+k4)/6;v+=h
        v=t
        if not np.isfinite(y).all():raise FloatingPointError(('true belt lost finite state',phase,t))
        F=evalf(v,y);measured.append(F[j])
        if t<=.30+1.e-13:belts.append((t,F[::max(1,n//384)]))
    idx=np.searchsorted(targets,np.round(clockvals[:,0],14));raw=np.stack(measured)[idx]
    u=clockvals[:,1,None,None];w=clockvals[:,2,None,None];dif=(ys-clockvals[:,0])[:,None,None]
    direct=shifting(newwaist[:,8:11])[j];dp=shifting(dsfull(newwaist[:,8:11]))[j]
    dpp=shifting(dsfull(newwaist[:,8:11],2))[j]
    F=np.stack((raw[:,:,0]+dif*direct,u*raw[:,:,1]+(1-u)*direct,raw[:,:,2]+dif*dp,
        u*u*raw[:,:,3]+w*(raw[:,:,1]-direct),u*raw[:,:,4]+(1-u)*dp,raw[:,:,5]+dif*dpp),axis=2)
    HK=[];HG=[];NN=[];XX=[]
    for v,jets in belts:
        a=jets[:,2]/np.cosh(D*v);b=jets[:,1]
        mat=np.stack((a,b),axis=1);g=mat@mat.transpose(0,2,1);HG.append(record(np.linalg.eigvalsh(g-np.eye(2))))
        a=jets[:,1:3];g=a@a.transpose(0,2,1);G=np.linalg.inv(np.linalg.cholesky(g))
        N=np.cross(jets[:,1],jets[:,2]);N/=norm(N)[:,None]
        b=dot(jets[:,[3,4,4,5]],N[:,None]).reshape(-1,2,2)
        HK.append(record(np.linalg.eigvalsh(G@b@G.transpose(0,2,1))));NN.append(N);XX.append(jets[:,0])
    details.update(max_true_negative_belt_gram=max(HG),max_sampled_hard_curvature=max(HK),
                   minimum_hard_oriented_support=float(min(dot(np.vstack(XX),np.vstack(NN)))))
    return F,details,np.vstack(XX),np.vstack(NN)

def complete(ref,orig,J,A,F,native):
    y=ref.y;near=F-ref.raw;a=np.clip((y-.30)/1.04,0,1)
    chi=(1-a**3*(10-15*a+6*a*a))[:,None,None]
    dc=(-30*a*a*(1-a)**2/1.04)[:,None,None];dd=(-60*a*(1-a)*(1-2*a)/1.04**2)[:,None,None]
    raw=np.stack((chi*near[:,:,0],chi*near[:,:,1]+dc*near[:,:,0],chi*near[:,:,2],
             chi*near[:,:,3]+2*dc*near[:,:,1]+dd*near[:,:,0],chi*near[:,:,4]+dc*near[:,:,2],
             chi*near[:,:,5]),axis=2).reshape(-1,6,3)
    P=orig+native
    for ids in np.array_split(np.arange(len(raw)),30):
        P[ids]+=adv.jets_of_columns(J[ids],A[ids],orig[ids,1:3],raw[ids,:,:,None])[:,:,:,0]
    return P

def geometry(F,ref,orig,hardx,hardn):
    T=F[:,1:3];G=T@T.transpose(0,2,1)
    G0=orig[:,1:3]@orig[:,1:3].transpose(0,2,1);W0=np.linalg.inv(np.linalg.cholesky(G0))
    gram=np.max(abs(np.linalg.eigvalsh(W0@(G-G0)@W0.transpose(0,2,1))),axis=1)
    n=np.cross(T[:,0],T[:,1]);area=norm(n);N=n/area[:,None]
    b=dot(F[:,[3,4,4,5]],N[:,None]).reshape(-1,2,2)
    W=np.linalg.inv(np.linalg.cholesky(G));k=np.linalg.eigvalsh(W@b@W.transpose(0,2,1))
    sup=dot(F[:,0],N);c=ref.labels>0
    subset=np.r_[np.flatnonzero(ref.labels==0)[::13],np.flatnonzero(ref.labels==1)[::5],
                 np.flatnonzero(ref.labels==2)[::2],np.flatnonzero(ref.labels==3)]
    X=np.r_[F[subset,0],hardx];Ns=np.r_[N[subset],hardn]
    balls=surf.pair_gates(X,Ns,R)
    pole=np.flatnonzero(ref.labels==3)[np.argmin(norm(orig[ref.labels==3,0][:,[0,2]]))]
    return dict(metric=float(max(gram)),metric_blocks=[float(max(gram[ref.labels==i])) for i in range(4)],
        curvature=record(k),curv_blocks=[record(k[ref.labels==i]) for i in range(4)],
        positive_cap=float(max(k[c,1])),support=float(min(sup)),area=float(min(area)),
        pole_radius=float(norm(F[pole,0])),balls=balls),N

def main():
    out=Path('out');out.mkdir(exist_ok=True);ref=surf.Reference(0.)
    orig,J,A,mask,diag=z.actual_reference(ref);n=len(orig);Q=orig[:,1:3];N=ref.table[:,9:12]
    b=dot(orig[:,[3,4,4,5]],N[:,None]).reshape(n,2,2)
    obj=np.load('models/new-2304-ruling-and-whole-receiving-cap-input.npz')
    forced=obj['true_full_velocities'];fields=[forced[:,:,:,0]];wa=[np.eye(forced.shape[-1])[0]]
    for stage in range(3):
        saved=np.load('models/actual-and-normal-relaxed-collar-velocity-'+str(stage)+'.npz')
        for tag in ('physical','normal-relaxation'):
            # Use the actual C2 map preceding a relaxation; its independent
            # pointwise normal correction cannot enter the physical span.
            fields.append(saved[tag+'_six']);wa.append(saved[tag+'_weights'])
    M=len(fields);wa=np.array(wa).T
    strain=[];ds=[]
    for v in fields:
        gi=z.strain(Q,v[:,1:3,:,None])[:,:,0]
        g=gi.copy();g[:,1]/=np.sqrt(2);strain.append(g)
        dg=g[:,[0,1,1,2]].reshape(n,2,2)
        db=dot(v[:,[3,4,4,5]],N[:,None]).reshape(n,2,2)
        ds.append(rows(db-(dg@b+b@dg)/2))
    G=np.stack(strain,axis=-1);dS=np.stack(ds,axis=-1)
    report=dict(inputs=M,initial_points=n,initial_K_bound=record(np.linalg.eigvalsh(b)),
          phase0_tangent_frame=diag,scope='Physical data on retained sites. Nonlinear curves and all jets are recomputed for every finite amplitude.')
    for name,curved in [('metric',False),('metric-focal',True)]:
        amps,mg=minimax(G,dS,rows(b),ref.labels>0,wa,.025,curved);a=wa@amps
        true=sum(v*amp for amp,v in zip(amps,fields));free=true-np.einsum('nkcm,m->nkc',forced,a,optimize=True)
        report[name]=dict(fit=mg,waist_coefficients=a.tolist(),states={})
        np.savez_compressed(out/(name+'-all-label-minimax-velocity.npz'),weights=amps,waist=a,
                       actual_full_six=true,free_six=free,labels=ref.labels)
        print('FULL_LABEL_PHYSICAL_MINIMAX',name,json.dumps(report[name]['fit']),flush=True)
        for t in (.005,.025,.10):
            try:
                raw,detail,hx,hn=march_actual(t,a,ref.y,2304,.00048)
            except (ArithmeticError,ValueError) as exc:
                record0=dict(admissible_physical_waist=False,reason=str(exc));report[name]['states'][str(t)]=record0
                print('NEW_WAIST_DOES_NOT_CONTINUE_IN_THIS_PARAMETER',name,t,str(exc),flush=True);continue
            F=complete(ref,orig,J,A,raw,t*free)
            row,normal=geometry(F,ref,orig,hx,hn);row['waist']=detail
            report[name]['states'][str(t)]=row
            np.savez_compressed(out/(name+'-finite-'+str(t)+'-whole-upper.npz'),six=F,N=normal,rim=raw[0],
                      counted_hard_positions=hx,counted_hard_normals=hn,actual_waist_weights=a)
            print('ACTUAL_FINITE_WAIST_AND_RECEIVER',name,t,json.dumps(row),flush=True)
            (out/'complete-genuine-first-steps.json').write_text(json.dumps(report,indent=2))
    (out/'complete-genuine-first-steps.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()
