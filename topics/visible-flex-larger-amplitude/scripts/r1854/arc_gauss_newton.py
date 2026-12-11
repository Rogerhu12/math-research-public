"""Continue both completed exact-angular-metric movies with full Gauss--Newton steps.
The metric, physical endpoint pair, periodic position definition, and original
accepted states are frozen. No earlier optimization is repeated.
"""
from pathlib import Path
import hashlib,json,os,time,subprocess
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
import jax
import jax.numpy as j
import material_arc_metric as arc
from material_arc_metric import Rows,cart,b,actual
WORD=int(os.environ["WORD"])
PARENT={0:(16496404260,"ff9d8e2dc44e3e7fe52afeea900699a3847a233624e38fb3aa037893754bae70",38),
        2:(16496762166,"c55796ed3dff24201450b0fbbfb32d303432b14f612d325d284ab93b1ef7a0f5",48)}
def residual_observation(raw,g,tar,q,quad):
    r=arc.obs(raw,g,tar,q,quad)[:,:2]
    a=(r/.0025)**2
    return r*j.sqrt(1+4*a/(4+a))
class LinearizedRows:
    def __init__(self,rows):
        self.rows=rows
        self.t=np.asarray(rows.t.toarray() if hasattr(rows.t,"toarray") else rows.t)
        self.xx=[np.asarray(x.toarray() if hasattr(x,"toarray") else x) for x in rows.xx[:2]]
        self.shape=rows.shape
        self.lineCount=len(rows.g)
        self.resCount=rows.ev*2
        self.scale=(self.lineCount*self.resCount)**-.5
        self.pointShape=(2,self.shape[2],3)
        qq=j.asarray(rows.qq.toarray() if hasattr(rows.qq,'toarray') else rows.qq)
        zero=j.zeros(self.pointShape)
        def one(z,raw,g,tar):
            change=j.einsum("qk,akc->aqc",qq,z)
            new=raw.at[:2].add(change)
            return residual_observation(new,g,tar,rows.q,rows.quad)
        self.values=jax.jit(jax.vmap(lambda raw,g,tar:one(zero,raw,g,tar)))
        self.jets=jax.jit(jax.vmap(jax.jacrev(one,argnums=0),in_axes=(None,0,0,0)))
        self.zero=zero
    def delta(self,v):
        # Coordinates in the angular spline basis, before the fixed angular map.
        c=v.reshape(self.shape)
        timed=cart.multiply(self.t,c,0)
        return np.stack([cart.multiply(x,timed,1) for x in self.xx],axis=2).reshape(
            self.lineCount,*self.pointShape)
    def adjoint(self,z):
        z=z.reshape(len(self.rows.ts),len(self.rows.x),*self.pointShape)
        out=np.zeros(self.shape)
        for a in range(2):
            q=cart.multiply(self.xx[a].T,z[:,:,a],1)
            out+=cart.multiply(self.t.T,q,0)
        return out.ravel()
    def evaluate(self,c,linear=False):
        raw=self.rows.coordinates(c);values=[];jac=[]
        for off in range(0,len(raw),self.rows.chunk):
            ids=np.minimum(np.arange(off,off+self.rows.chunk),len(raw)-1)
            end=min(self.rows.chunk,len(raw)-off)
            batch=(j.asarray(raw[ids]),j.asarray(self.rows.g[ids]),j.asarray(self.rows.target[ids]))
            values.append(np.asarray(self.values(*batch))[:end].reshape(end,-1))
            if linear:
                block=np.asarray(self.jets(self.zero,*batch))[:end]
                jac.append(block.reshape(end,self.resCount,*self.pointShape))
        res=np.concatenate(values)*self.scale
        if not np.all(np.isfinite(res)):raise ArithmeticError("nonfinite true residual")
        if not linear:return res.ravel()
        K=np.concatenate(jac)*self.scale
        if not np.all(np.isfinite(K)):raise ArithmeticError("nonfinite true Jacobian")
        self.K=K
        return res.ravel()
    def multiply(self,v):
        z=self.delta(v)
        return np.einsum("lrajc,lajc->lr",self.K,z,optimize=True).ravel()
    def transpose(self,r):
        z=np.einsum("lrajc,lr->lajc",self.K,r.reshape(self.lineCount,-1),optimize=True)
        return self.adjoint(z)
    def diagonal(self):
        ntime,nx=len(self.rows.ts),len(self.rows.x)
        g00=np.sum(self.K[:,:,0]**2,axis=1).reshape(ntime,nx,self.shape[2],3)
        g01=np.sum(self.K[:,:,0]*self.K[:,:,1],axis=1).reshape(g00.shape)
        g11=np.sum(self.K[:,:,1]**2,axis=1).reshape(g00.shape)
        def contract(x,g):
            return np.einsum("ta,xb,txkc->abkc",self.t*self.t,x,g,optimize=True)
        x0,x1=self.xx
        d=contract(x0*x0,g00)+2*contract(x0*x1,g01)+contract(x1*x1,g11)
        low=max(float(np.max(d))*1e-10,1e-20)
        return np.maximum(d,low).ravel()
def physical_trust(rows,c,dc):
    raw=rows.coordinates(c)
    delta=rows.coordinates(dc)-rows.coordinates(np.zeros_like(c))
    pos=float(np.max(np.linalg.norm(delta[:,0],axis=-1)))
    mer=float(np.max(np.linalg.norm(delta[:,1],axis=-1)/
                     np.maximum(np.linalg.norm(raw[:,1],axis=-1),1e-10)))
    freq=np.fft.fftfreq(rows.N)*rows.N
    def angle(a):
        return np.fft.ifft(np.fft.fft(a,axis=1)*(1j*freq)[None,:,None],axis=1).real
    dq=angle(delta[:,0]);rq=angle(raw[:,0])
    angular=float(np.max(np.linalg.norm(dq,axis=-1)/
                         np.maximum(np.linalg.norm(rq,axis=-1),1e-10)))
    ratio=max(1.,pos/.04,mer/.12,angular/.12)
    return ratio,[pos,mer,angular]
def digest(path):
    p=Path(path);v=p.read_bytes()
    return dict(file=str(path),bytes=len(v),sha256=hashlib.sha256(v).hexdigest())

def main():
    parent=np.load("normalized/material-arc-metric.npz")
    previous=json.loads(Path("normalized/material-arc-metric.json").read_text())
    assert int(previous["steps"])==PARENT[WORD][2]
    assert len(parent["history"])==PARENT[WORD][2]
    print("GN_PARENT",WORD,PARENT[WORD],digest("normalized/material-arc-metric.npz"),flush=True)
    frozen=np.load("frozen/eliminated-center.npz")
    raw=np.load("previous/angular-nullspace.npz")
    last=np.load("accepted/marked-schur.npz")
    cap=np.load("refined/true-metric-objective.npz")
    assert np.array_equal(parent["physicalMatrix"],cap["S"])
    N=int(parent["fixedAngularSamples"])
    te=parent["timeEdges"].copy();xe=parent["spatialEdges"].copy()
    count=int(parent["angularCount"])
    spaces=(te,xe,count)
    tt=np.unique(np.r_[np.linspace(.036,.964,13),.5])
    tx=np.unique(np.r_[np.linspace(-5.56,5.56,31),-.31,0.,.31])
    vt=np.unique(np.r_[0.,.5,1.,(1-np.cos(np.arange(33)*np.pi/32))/2,(np.arange(20)+.367)/20])
    vx=np.unique(np.r_[np.linspace(-5.7,5.7,67),-14.,-8.,-.31,0.,.31,8.,14.])
    with b.parent.physical(frozen["eta"],frozen["ab"],frozen["mu"]):
        geo=b.base.Geometry(26.)
        o=b.Original(geo,WORD,frozen,raw)
        st=b.Physical(o,cap["S"],list(last["stages"]))
        train=Rows(st,cap,tt,tx,.327,N,2*N+1,53 if WORD==0 else 67,spaces)
        val=Rows(st,cap,vt,vx,.517,N,3*N+2,103 if WORD==0 else 127,spaces)
        c=parent["control"].copy()
        assert c.shape==train.shape
        op=LinearizedRows(train)
        started=time.monotonic();lastPull=started
        r=op.evaluate(c,True)
        rng=np.random.default_rng(1854+WORD)
        direction=rng.normal(size=c.shape)
        direction/=max(1.,np.max(np.abs(op.delta(direction))))
        q=rng.normal(size=len(r));q/=np.linalg.norm(q)
        jdir=op.multiply(direction.ravel())
        lhs=float(q@jdir);rhs=float(op.transpose(q)@direction.ravel())
        transposeError=abs(lhs-rhs)/max(abs(lhs),abs(rhs),1e-15)
        assert transposeError<2e-8,(lhs,rhs,transposeError)
        fdchecks=[]
        for eps in [1e-5,1e-6,1e-7]:
            fp=op.evaluate(c+eps*direction)
            fm=op.evaluate(c-eps*direction)
            fd=(fp-fm)/(2*eps)
            err=float(np.linalg.norm(fd-jdir)/max(np.linalg.norm(jdir),1e-15))
            fdchecks.append([eps,err,float(np.max(np.abs(fd-jdir)))])
            print("GN_DIFFERENTIAL",WORD,*fdchecks[-1],flush=True)
        assert min(x[1] for x in fdchecks)<2e-5,fdchecks
        diag=op.diagonal()
        indices=rng.choice(c.size,8,replace=False)
        diagonalChecks=[]
        for index in indices:
            e=np.zeros(c.size);e[index]=1.
            exact=float(np.sum(op.multiply(e)**2))
            diagonalChecks.append([int(index),exact,float(diag[index])])
            assert abs(exact-diag[index])<1e-9*max(1.,float(diag.max()))
        print("GN_TRANSPOSE",WORD,lhs,rhs,transposeError,diagonalChecks,flush=True)
        startTrain=train.compute(c)
        startVal=val.compute(c)
        print("GN_INITIAL",WORD,json.dumps(startVal),flush=True)
        assert startTrain["positiveAngularSlack"]>1e-6
        assert startTrain["inverseError"]<1e-7
        history=[];checks=[];lam=.003
        def checkpoint():
            np.savez_compressed("arc-gn-checkpoint.npz",word=WORD,control=c,completed=len(history),
                history=np.asarray(history),timeEdges=te,spatialEdges=xe,angularCount=count,
                physicalMatrix=cap["S"],fixedAngularSamples=N,damping=lam,parentSteps=PARENT[WORD][2])
            Path("arc-gn-progress.json").write_text(json.dumps(dict(word=WORD,completed=len(history),
                parentArtifact=PARENT[WORD][0],history=history,checks=checks,
                derivative=fdchecks,transpose=[lhs,rhs,transposeError],diagonal=diagonalChecks)))
        checkpoint()
        for step in range(24):
            if time.monotonic()-lastPull>3300:
                subprocess.run(["python","read_rules.py"],check=True);lastPull=time.monotonic()
            tick=time.monotonic()
            if step:r=op.evaluate(c,True)
            loss=float(r@r);d=op.diagonal();scale=1/np.sqrt(d)
            matrix=LinearOperator((len(r),c.size),
                matvec=lambda x:op.multiply(x*scale),
                rmatvec=lambda x:scale*op.transpose(x),dtype=float)
            accepted=False
            for trial in range(18):
                sol=lsmr(matrix,-r,damp=np.sqrt(lam),atol=1e-7,btol=1e-7,maxiter=220)
                dc=(sol[0]*scale).reshape(c.shape)
                fraction,physical=physical_trust(train,c,dc)
                dc/=fraction
                candidate=c+dc
                newr=op.evaluate(candidate)
                new=float(newr@newr)
                jd=op.multiply(dc.ravel())
                prediction=float(-2*r@jd-jd@jd)
                rate=(loss-new)/max(1e-30,prediction)
                geometry=train.compute(candidate) if np.isfinite(new) and rate>1e-4 else None
                feasible=(geometry is not None and geometry["positiveAngularSlack"]>1e-6
                    and geometry["inverseError"]<1e-7
                    and geometry["peakC"]<max(3.015,startTrain["peakC"]*1.001)
                    and geometry["support"]>.33134)
                row=[step,trial,loss,new,lam,int(sol[1]),int(sol[2]),float(sol[3]),
                     float(sol[4]),float(sol[6]),rate,fraction,*physical]
                print("GN_TRIAL",WORD,*row,
                      None if geometry is None else [geometry["peakC"],geometry["support"],geometry["maxGram"]],flush=True)
                if feasible:
                    c=candidate;history.append(row)
                    lam=max(1e-12,lam*(.28 if rate>.72 else 2.3 if rate<.27 else .98))
                    checkpoint();accepted=True
                    print("GN_ACCEPTED",WORD,step+1,time.monotonic()-tick,flush=True)
                    break
                lam*=4
            if not accepted:
                checkpoint()
                raise ArithmeticError(("unpaid accepted steps",WORD,len(history),24,lam))
            if (step+1)%6==0:
                audit=val.compute(c)
                checks.append(dict(completed=step+1,actual=audit))
                checkpoint()
                print("GN_INDEPENDENT",WORD,step+1,json.dumps(audit),flush=True)
        final=val.compute(c)
        result=dict(word=WORD,sourcePair="R1824 completed exact-angular material movie",
            parentArtifact=PARENT[WORD][0],parentSteps=PARENT[WORD][2],acceptedSteps=len(history),
            start=startVal,final=final,train=[len(tt),len(tx),train.ev,train.M],
            validation=[len(vt),len(vx),val.ev,val.M],physicalMatrix=cap["S"].tolist(),
            fixedAngularSamples=N,history=history,checks=checks,
            derivative=fdchecks,transpose=[lhs,rhs,transposeError],diagonal=diagonalChecks,
            chosenGeometryGuards=dict(curvature=max(3.015,startTrain["peakC"]*1.001),support=.33134),
            elapsed=time.monotonic()-started,parentFile=digest("normalized/material-arc-metric.npz"))
        Path("arc-gn-metric.json").write_text(json.dumps(result))
        np.savez_compressed("arc-gn-metric.npz",word=WORD,control=c,completed=len(history),
            history=np.asarray(history),timeEdges=te,spatialEdges=xe,angularCount=count,
            physicalMatrix=cap["S"],fixedAngularSamples=N,damping=lam,parentSteps=PARENT[WORD][2])
        print("GN_FINAL",json.dumps(result),flush=True)
        print("GN_DIGEST",WORD,digest("arc-gn-metric.npz"),flush=True)
if __name__=="__main__":
    main()
