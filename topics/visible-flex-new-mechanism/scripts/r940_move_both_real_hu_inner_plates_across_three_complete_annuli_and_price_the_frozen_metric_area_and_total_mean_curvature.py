"""Move both inner Hu plates and their annular continuations against the actual fixed initial metric."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,eye,hstack,vstack
from importlib.util import spec_from_file_location,module_from_spec

def module(path,name):
    spec=spec_from_file_location(name,path);m=module_from_spec(spec);spec.loader.exec_module(m);return m

def cut(r,lo,hi):
    if r<=lo:return np.array([1.,0.,0.])
    if r>=hi:return np.zeros(3)
    h=hi-lo;x=(r-lo)/h;t=1-x
    return np.array([t**3*(1+3*x+6*x*x),-30*x*x*t*t/h,-60*x*t*(1-2*x)/h**2])

SPANS=((.042,1.048),(.078,.641),(.46,1.045))
def pose(r,p):
    # Three radial controls for each translation and each Euler angle.
    B=np.stack([cut(r,*ab) for ab in SPANS],axis=1)
    jet=B@p.reshape(len(SPANS),6)
    R=np.eye(3,dtype=p.dtype);D=R*0;E=D.copy()
    for axis in (0,1,2):
        k=np.cross(np.eye(3)[axis],np.eye(3)).T;k2=k@k
        a,b,c=jet[:,axis];si,cs=np.sin(a),np.cos(a);i=np.eye(3)+si*k+(1-cs)*k2
        j=cs*k+si*k2;d=b*j;e=c*j+b*b*(-si*k+cs*k2)
        R,D,E=i@R,d@R+i@D,e@R+2*d@D+i@E
    return (R,D,E),jet[:,3:]

def act(z,rr,t,base):
    R,D,E=rr
    X,P,T,A,B,C=z
    V=X-base
    return np.stack((V@R.T+t[0],P@R.T+V@D.T+t[1],T@R.T,
      A@R.T+2*P@D.T+V@E.T+t[2],B@R.T+T@D.T,C@R.T))

class Circles:
    def __init__(self,old,states):
        self.old=old;self.states=list(states);self.num=1+6*len(SPANS)
        self.n=old.n;self.memo={};self.parts={}
        self.origin=np.zeros(3)
    def ring_base(self,r):return self.old.ring_base(r)
    def state(self,x):
        self.states.append(x);return len(self.states)-1
    def ring(self,r,c,der):
        label=int(c[0]);key=(label,r)
        if c[0]!=label or label<0 or label>=len(self.states):raise ValueError('unregistered physical time')
        if key not in self.memo:self.memo[key]=self.old.ring(r,self.states[label],False)
        w=self.memo[key];p=c[1:]
        parkey=(r,p.tobytes())
        if parkey not in self.parts:self.parts[parkey]=pose(r,p)
        RR,t=self.parts[parkey];y=act(w,RR,t,self.origin);y[0]+=self.origin
        if not der:return y
        G=np.zeros((*y.shape,len(c)));h=1e-23
        for j in range(len(p)):
            pp=p.astype(complex);pp[j]+=1j*h;Rj,tj=pose(r,pp)
            G[:,:,:,j+1]=act(w,[a.imag/h for a in Rj],tj.imag/h,self.origin)
        return y,G

def values(z):
    X,A,B,C,D,E=z
    N=np.cross(A,B);j2=np.einsum('ni,ni->n',N,N);j=np.sqrt(j2)
    dot=lambda x,y:np.einsum('ni,ni->n',x,y)
    h=(dot(B,B)*dot(N,C)-2*dot(A,B)*dot(N,D)+dot(A,A)*dot(N,E))/(2*j2)
    return np.array([j.mean(),h.mean(),(-X[:,2]*N[:,2]).mean()])*2*np.pi

def measures(W,c,nodes,weights,der):
    acc=np.zeros(3);grad=np.zeros((3,W.num));h=1e-22
    for r,w in zip(nodes,weights):
        v=W.ring(float(r),c,der);z,G=v if der else (v,None)
        acc+=w*values(z)
        if der:
            for k in range(1,W.num):
                grad[:,k]+=w*values(z+1j*h*G[:,:,:,k]).imag/h
    return (acc,grad) if der else acc

def quadrature(breaks,n):
    x,w=np.polynomial.legendre.leggauss(n)
    b=np.unique(np.r_[0.,1.06,breaks,np.array(SPANS).ravel(),np.arange(.06,1.06,.08)])
    b=b[(b>=0)&(b<=1.06)];half=np.diff(b)/2;center=(b[1:]+b[:-1])/2
    return (center[:,None]+half[:,None]*x).ravel(),(half[:,None]*w).ravel()


def pose_shear_floor(W,Med,r,c,nphi=2048):
    # Evaluate attributes on equally spaced true normalized arclength stations.
    z=W.ring(r,c,False);base,s,sr,*_=W.ring_base(r);ell=s.mean();n=len(s)
    xi=np.arange(n)*2*np.pi/n
    ar=ell*xi+Med.spec(s,-1)-Med.spec(s,-1)[0]
    arr=sr.mean()*xi+Med.spec(sr,-1)-Med.spec(sr,-1)[0]
    clock=s,ell,sr.mean()*ar/ell-arr
    s0,h0=Med.quantities(base,clock);_,h=Med.quantities(z,clock)
    material=Med.inverse_circle(s,xi)
    def to_arc(x):return Med.at_angle(x,material)
    h0=to_arc(h0);s0=to_arc(s0);h=to_arc(h)
    T=to_arc(z[2]/s[:,None]);X=to_arc(z[0])
    A=np.column_stack((T,np.cross(X,T),np.ones(n)))
    Q,_=np.linalg.qr(A,mode='reduced')
    modes=np.fft.fftfreq(n,1/n);coeff=np.fft.fft(h0)/n
    v=np.exp(1j*xi[:,None]*modes)*coeff
    v-=Q@(Q.T@v);b=h-Q@(Q.T@h)
    periods=2*np.pi*np.arange(nphi)/nphi
    errors=[]
    for t in np.array_split(periods,16):
        cancel=b[:,None]-(v@np.exp(-1j*modes[:,None]*t)).real
        errors.extend(np.linalg.norm(cancel,axis=0)/np.sqrt(n))
    # Parseval gives the uniform L2 phase speed, for this interpolant, on the
    # same n arclength nodes. Its Schur denominator has identical shifted mean.
    loss=np.pi/nphi*np.linalg.norm(modes*coeff);den=np.sqrt(s0.mean())
    R=to_arc(z[1]);N=np.eye(3)-T[:,:,None]*T[:,None,:]
    K=np.stack([np.tile(np.eye(3)[j],(n,1)) for j in range(3)]+[np.cross(np.eye(3)[j],X) for j in range(3)],axis=-1)
    normal=(N@K).reshape(3*n,6);radial=(N@R[:,:,None]).reshape(-1)
    coef,_,_,sv=np.linalg.lstsq(normal,-radial,rcond=None)
    normal2=np.linalg.norm(radial+normal@coef)**2/n
    return dict(radius=r,normal_mean_floor=float(max(0.,normal2/s0.mean()-1)),
      normal_rigid_singular_values=(sv/np.sqrt(n)).tolist(),minimum_sampled=float(min(errors)/den),angular_cover=float(loss/den),
      interpolated_floor=float(max(0.,min(errors)-loss)/den),
      best_phase=float(periods[np.argmin(errors)]),closure_error=float(np.max(abs(A-Q@(Q.T@A)))))

def main(args):
    fs,ps,cs,bs,ds,ms,chsrc,medsrc,tws,init,actual,radial,out=map(Path,args)
    F,P,C,B,D,M,Ch,Med,Tw=[module(p,n) for p,n in zip((fs,ps,cs,bs,ds,ms,chsrc,medsrc,tws),'FPCBDMAZT')]
    rad=D.reference(F,P,C,B,radial)
    initrec=next(init.rglob('attained-chiral-hu-caps-and-the-full-registered-mean-metric.json'))
    initial=np.load(initrec.parent/('complete-chiral-hu-cap-and-metric-%02d.npz'%len(json.loads(initrec.read_text())['records'])))['coefficient']
    rc=next(actual.rglob('joint-physical-latitude-and-material-twist-of-the-hu-sphere.json'))
    parent=json.loads(rc.read_text());na=len(parent['records']);phase=np.asarray(parent['phase'])
    a=np.load(rc.parent/('whole-hu-world-and-integrated-material-phase-%02d.npz'%na))
    hist=json.loads((rc.parent/'independent-material-and-physical-temporal-interpolants.json').read_text())
    oldt=a['times'];test=np.array([p[0] for p in hist]);off=np.array([i for i,t in enumerate(test) if np.min(abs(oldt-t))>1e-8])
    if not len(off):raise ValueError('missing previous independent time price')
    metric=np.array([max(row[1][0],row[2][0]) for row in hist]);focus=np.array([max(row[1][1],row[2][1]) for row in hist])
    times=np.unique(np.r_[oldt,test[off[metric[off].argmax()]],test[off[focus[off].argmax()]]])
    def interpolate(v,t):
        j=min(len(oldt)-2,np.searchsorted(oldt,t,side='right')-1);u=(t-oldt[j])/(oldt[j+1]-oldt[j]);return (1-u)*v[j]+u*v[j+1]
    original=np.stack([interpolate(a['co'],t) for t in times]);bt=np.stack([interpolate(a['beta'],t) for t in times])
    states=[np.zeros(original.shape[-1]),*list(original.reshape(-1,original.shape[-1]))]
    def mk(n):
        old=Med.Circles(Ch.instrument(F),F,rad,initial,n)
        old.tags=[(k,t,p,j) for k in range(1,8) for t in range(3) for p in range(2) for j in range(7)];old.angular=len(old.tags);old.num=old.angular+21
        world=Circles(old,states);return world,Tw.make_price(Med,F,world,rad)
    W,A=mk(83);U,AU=mk(161);N=W.num;nb=bt.shape[-1];dim=N+nb
    co=np.zeros((*bt.shape[:2],N));co[:,:,0]=np.arange(1,2*len(times)+1).reshape(-1,2)
    rr=np.unique(np.r_[np.linspace(.034,1.055,34),rad.breaks,np.array(SPANS).ravel(),.1229,.442,.7508,.9633])
    fine=np.unique(np.r_[rr,np.linspace(.0014,1.059,104),.068,.291,.615,.9634])
    qr,qw=quadrature(rad.breaks,2);fr,fw=quadrature(rad.breaks,4)
    zero=np.zeros(N);M0=2*measures(U,zero,fr,fw,False);W0=2*measures(W,zero,qr,qw,False)
    # Preserve the actual old position and all jets when the new plate fields are zero.
    w=co[-1,1].copy();r=.442;old=U.old.ring(r,original[-1,1],False)
    if np.max(abs(U.ring(r,w,False)-old))>1e-13:raise ArithmeticError('moving plate transfer')
    w[1:]=.035*np.sin(.391*np.arange(N-1));d=np.sin(.63*np.arange(N-1)+.51);d/=np.linalg.norm(d)
    dv=np.r_[0.,d];y,J=U.ring(r,w,True);ep=2.e-6
    fd=(U.ring(r,w+ep*dv,False)-U.ring(r,w-ep*dv,False))/(2*ep)
    err=np.max(abs(fd-J@dv))/(1+np.max(abs(fd)))
    gr=values(y+1j*1e-22*(J@dv)).imag/1e-22
    momfd=(values(U.ring(r,w+ep*dv,False))-values(U.ring(r,w-ep*dv,False)))/(2*ep)
    em=np.max(abs(gr-momfd))/(1+np.max(abs(momfd)))
    if max(err,em)>2e-7:raise ArithmeticError(('world six jets or geometric integrals',err,em))
    print('INNER PLATE RESTORE AND SIX-JET DERIVATIVES',na,err,em,flush=True)
    print('INITIAL BOTH CAPS NATIVE AREA SIGNED MEAN AND VOLUME TERM',W0.tolist(),M0.tolist(),flush=True)
    out.mkdir(parents=True,exist_ok=True);records=[]
    def save():
        np.savez_compressed(out/('physical-inner-plate-route-%02d.npz'%len(records)),times=times,co=original,pose=co[:,:,1:],beta=bt)
        (out/'two-independent-real-inner-hu-plates-over-the-frozen-initial-sphere.json').write_text(json.dumps(
          dict(parent=na,phase=phase.tolist(),records=records,derivative=[float(err),float(em)],fine_base=M0.tolist()),separators=(',',':')))
    save()
    for epoch in range(6):
        for j in range(len(times)-1,0,-1):
            ph=times[j]*phase;ini=[AU.true(c,b,p,fine) for c,b,p in zip(co[j],bt[j],ph)]
            before=max(v[0][0] for v in ini);oldf=max(v[0][1] for v in ini)
            mkend=j==len(times)-1;mark=AU.marks_full(co[j],bt[j],ph,M,False) if mkend else {}
            mr=[measures(W,c,qr,qw,True) for c in co[j]];dm=mr[0][0]+mr[1][0]-W0
            rrj=np.unique(np.r_[rr,*[v[1] for v in ini]])
            rows=[];rhs=[]
            def add(vals,side,slot,cap):
                for val,gr in vals:
                    h=np.zeros(2*dim+3);h[side*dim:(side+1)*dim]=gr;h[slot]=-1
                    rows.append(h);rhs.append(cap-val)
            for side in range(2):
                for r in rrj:
                    er,ff=A.rows(float(r),ph[side],co[j,side],bt[j,side])
                    add(er,side,-3,0.);add(ff,side,-2,.9968)
                for k,r0 in enumerate(ini[side][1]):
                    for r in np.unique(np.clip(r0+np.linspace(-.0015,.0015,7),.0005,1.0595)):
                        ee,ff=AU.rows(float(r),ph[side],co[j,side],bt[j,side]);add(ee if k==0 else ff,side,-3 if k==0 else -2,0. if k==0 else .9968)
            scale=np.maximum(1.,abs(W0[:2]))
            for i in range(2):
                gg=np.concatenate([np.r_[x[1][i],np.zeros(nb)] for x in mr])/scale[i]
                for sign in (1,-1):
                    rows.append(np.r_[sign*gg,0.,0.,-1.]);rhs.append(-sign*dm[i]/scale[i])
            mg=np.zeros(2*dim)
            if mkend:
                vv,mg=AU.marks_full(co[j],bt[j],ph,M,True);rows.append(np.r_[-mg,0.,0.,0.]);rhs.append(.00002)
            mat=hstack((csr_matrix(rows),csr_matrix((len(rows),2*dim))));I=eye(2*dim);z=csr_matrix((2*dim,3))
            mat=vstack((mat,hstack((I,z,-I)),hstack((-I,z,-I)))).tocsr()
            bounds=([(0,0)]+([(-.06,.06)]*3+[(-.03,.03)]*3)*len(SPANS)+[(-.045,.045)]*nb)*2
            weight=(1.5 if epoch%2==0 else .6) if mkend else 0.
            sol=linprog(np.r_[-weight*mg,1.,3.2,.42,np.full(2*dim,.002)],A_ub=mat,b_ub=np.r_[rhs,np.zeros(4*dim)],
              bounds=bounds+[(0,None),(0,max(.0033,oldf-.9968+.00001)),(0,None)]+[(0,None)]*(2*dim),method='highs')
            if not sol.success:continue
            dd=sol.x[:2*dim].reshape(2,dim);prior=before+3.2*max(0.,oldf-.9968)+.42*np.max(abs(dm[:2])/scale)-weight*(min(mark.values()) if mark else 0.)
            for e in range(10):
                h=2.**(-e);cc=co[j]+h*dd[:,:N];bb=bt[j]+h*dd[:,N:]
                vs=[AU.true(c,b,p,fine)[0] for c,b,p in zip(cc,bb,ph)];ef=max(v[0] for v in vs);fk=max(v[1] for v in vs)
                if fk>max(1.,oldf+1e-7) or (oldf>1.00003 and fk>oldf-min(1e-5*h,.25*(oldf-1))):continue
                if ef>before+.00020 or min(v[2] for v in vs)<.04 or min(v[3] for v in vs)<.278 or max(v[4] for v in vs)>1.0600001:continue
                vv=AU.marks_full(cc,bb,ph,M,False) if mark else {}
                if mark and min(vv.values())<min(mark.values())-.000006:continue
                mm=sum((measures(W,c,qr,qw,False) for c in cc),np.zeros(3))-W0
                score=ef+3.2*max(0.,fk-.9968)+.42*np.max(abs(mm[:2])/scale)-weight*(min(vv.values()) if vv else 0.)
                if score>=prior-1.e-6:continue
                co[j]=cc;bt[j]=bb;records.append(dict(t=float(times[j]),s=h,metric=float(ef),focus=float(fk),
                    marks=vv,area_mean_volume=mm.tolist(),pose=float(np.max(abs(cc[:,1:])))))
                save();print('RETAINED TWO REAL INNER PLATE POSES',len(records),records[-1],flush=True);break
    report=[]
    for t in np.unique(np.r_[times,(times[1:]+times[:-1])/2,.019,.113,.277,.391,.561,.878,.966]):
        j=min(len(times)-2,np.searchsorted(times,t,side='right')-1);h=(t-times[j])/(times[j+1]-times[j])
        cc=(1-h)*co[j]+h*co[j+1];bb=(1-h)*bt[j]+h*bt[j+1]
        for side in range(2):cc[side,0]=U.state((1-h)*original[j,side]+h*original[j+1,side])
        vs=[AU.true(c,b,t*p,fine)[0].tolist() for c,b,p in zip(cc,bb,phase)]
        totals=sum((measures(U,c,fr,fw,False) for c in cc),np.zeros(3))-M0
        report.append(dict(t=float(t),sides=vs,area_mean_volume=totals.tolist()))
    (out/'independent-whole-hu-plate-integrals-and-registered-gram.json').write_text(json.dumps(report))
    select=[]
    for j,t in enumerate(times[1:],1):
        for side in (0,1):
            vals,loc=AU.true(co[j,side],bt[j,side],t*phase[side],fine)
            select.append((vals[0],j,side,float(loc[0])))
    floors=[]
    for _,j,side,loc in sorted(select,reverse=True)[:5]:
        for r in np.unique(np.clip(np.r_[loc-.017,loc,loc+.017,.442,.751],.001,1.059)):
            v=pose_shear_floor(U,Med,float(r),co[j,side])
            floors.append(dict(t=float(times[j]),side=side,**v))
    (out/'all-latitude-rigid-velocities-and-all-circular-arclength-phases.json').write_text(json.dumps(floors))
    print('WORST SEVEN-COLUMN INTERPOLATED SHEAR FLOOR',max(floors,key=lambda q:q['interpolated_floor']),flush=True)
    v=AU.marks_full(co[-1],bt[-1],phase,M,False)
    print('ALL PHYSICAL KNOTS AND INTERPOLANTS',len(records),np.max([s[:2] for a in report for s in a['sides']],axis=0).tolist(),
      'abs integral differences',np.max(np.abs([a['area_mean_volume'] for a in report]),axis=0).tolist(),'actual end marks',v,flush=True)
if __name__=='__main__':main(sys.argv[1:])
