"""Matrix-free closed S4 Cartesian metric design with actual normal-chord exchange.

This is a design solver: the angular mean metric is free. Its sampled
geometry diagnostics and finite iterations do not certify a flex or reach.
All basis derivatives, Jacobian-vector products and adjoints are analytic.
"""
from __future__ import annotations
import argparse, gc, importlib.util, json, os, time
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import least_squares
from scipy.sparse.linalg import LinearOperator

def dot(a,b):
    return np.sum(a*b,axis=0)

def cross(a,b):
    return np.cross(a,b,axisa=0,axisb=0,axisc=0)

def turn(a):
    return np.stack([-a[1],a[0],np.zeros_like(a[0])])

class SpectralChord:
    Cbound=3.625
    ball=1.375
    offset=.275
    geometry_weight=30.

    def __init__(self,ns,nq,over=2,mark_s=.5):
        self.ns,self.nq,self.over=ns,nq,over
        self.s=2*np.pi*np.arange(over*(2*ns+1))/(over*(2*ns+1))
        self.q=2*np.pi*np.arange(over*4*nq)/(over*4*nq)
        self.shape=(len(self.s),len(self.q));self.size=int(np.prod(self.shape))
        self.mark_s=mark_s
        self.modes=[]
        for c in range(3):
            for j in range(nq):
                if c==1 and j==0:continue
                odd=(j%2==1) if c<2 else (j%2==0)
                for n in range(int(odd),ns+1):
                    self.modes.append((c,n,j))
        self.modes=np.array(self.modes,dtype=int)
        self.index={tuple(v):i for i,v in enumerate(self.modes)}
        self.ix=tuple(self.modes.T)
        self.count=len(self.modes)
        n=np.arange(ns+1)
        self.S={}
        for order in range(3):
            angle=self.s[:,None]*n+order*np.pi/2
            self.S[order,False]=np.cos(angle)*n**order
            self.S[order,True]=np.sin(angle)*n**order
        j=2*np.arange(nq)
        self.Q={}
        for order in range(3):
            angle=self.q[:,None]*j+order*np.pi/2
            self.Q[order,False]=np.cos(angle)*j**order
            self.Q[order,True]=np.sin(angle)*j**order
        self.groups=[]
        for c in range(3):
            for odd in (False,True):
                js=[j for j in range(nq) if not(c==1 and j==0)
                    and (((j%2==1) if c<2 else (j%2==0))==odd)]
                if js:self.groups.append((c,odd,np.array(js)))
        self.reg=(1+self.modes[:,1]**2+4*self.modes[:,2]**2)**.75
        self.pairs=np.empty((0,2),dtype=int)
        self.mark_floor=.01;self.gauge_target=1.;self.minimum_area=.05
        self.weights=[np.ones(self.shape) for _ in range(3)]
        self.last=None

    def unpack(self,x):
        a=np.zeros((3,self.ns+1,self.nq))
        a[self.ix]=x
        return a

    def raw(self,x):
        a=self.unpack(x);out={}
        for ds,dq in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            z=np.zeros((3,*self.shape))
            for c,odd,js in self.groups:
                z[c]+=self.S[ds,odd]@a[c][:,js]@self.Q[dq,c==1][:,js].T
            out[ds,dq]=z
        return out

    def raw_adjoint(self,rows):
        a=np.zeros((3,self.ns+1,self.nq))
        for (ds,dq),z in rows.items():
            for c,odd,js in self.groups:
                a[c][:,js]+=self.S[ds,odd].T@z[c]@self.Q[dq,c==1][:,js]
        return a[self.ix]

    def forward(self,x):
        z=self.raw(x)
        return (z[0,0],z[1,0],z[0,1]+turn(z[0,0]),z[2,0],
                z[1,1]+turn(z[1,0]),
                z[0,2]+2*turn(z[0,1])+turn(turn(z[0,0])))

    def pullback(self,parts):
        p,s,q,ss,sq,qq=parts
        return self.raw_adjoint({
            (0,0):p-turn(q)+turn(turn(qq)),
            (1,0):s-turn(sq),
            (0,1):q-2*turn(qq),
            (2,0):ss,(1,1):sq,(0,2):qq})

    def cartesian(self,a):
        co=np.cos(self.q)[None,:];si=np.sin(self.q)[None,:]
        return np.stack([co*a[0]-si*a[1],si*a[0]+co*a[1],a[2]])

    def cylindrical(self,a):
        co=np.cos(self.q)[None,:];si=np.sin(self.q)[None,:]
        return np.stack([co*a[0]+si*a[1],-si*a[0]+co*a[1],a[2]])

    def minus_mean(self,a):
        return a-a.mean(axis=1,keepdims=True)

    def markrows(self,at=None):
        at=self.mark_s if at is None else at
        rows=np.zeros((4,self.count))
        for i,(c,n,j) in enumerate(self.modes):
            odd=(j%2==1) if c<2 else (j%2==0)
            sf=np.sin(n*at) if odd else np.cos(n*at)
            if c==0:rows[0,i]=sf;rows[1,i]=sf*(-1)**j
            if c==2:rows[2,i]=sf;rows[3,i]=sf*(-1)**j
        return rows

    def choose_mark(self,x):
        ss=np.linspace(0,np.pi,4097)
        values=np.zeros((4,len(ss)))
        for value,(c,n,j) in zip(x,self.modes):
            odd=(j%2==1) if c<2 else (j%2==0)
            sf=np.sin(n*ss) if odd else np.cos(n*ss)
            if c==0:values[0]+=value*sf;values[1]+=value*sf*(-1)**j
            if c==2:values[2]+=value*sf;values[3]+=value*sf*(-1)**j
        a,b,c,d=values
        gain=(abs(a)-abs(b))**2+(abs(c)-abs(d))**2
        self.mark_s=float(ss[np.argmax(gain)])

    def build(self,x):
        if self.last is not None and np.array_equal(self.last["x"],x):
            return self.last
        P,S,Q,SS,SQ,QQ=self.forward(x)
        E,F,G=dot(S,S),dot(S,Q),dot(Q,Q)
        V=cross(S,Q);area=np.sqrt(dot(V,V))
        if np.min(area)<=1e-13:
            raise ArithmeticError("singular current immersion")
        nu=-V/area
        L,M,N=dot(nu,SS),dot(nu,SQ),dot(nu,QQ)
        vals=[];coef=[]
        for pm in (-1,1):
            A=(self.Cbound*E+pm*L)/self.weights[0]
            B=(self.Cbound*F+pm*M)/self.weights[1]
            C=(self.Cbound*G+pm*N)/self.weights[2]
            diff=(A-C)/2;hyp=np.sqrt(diff**2+B**2+1e-20)
            vals.append(-((A+C)/2-hyp)/self.Cbound)
            coef.append((-(.5-diff/(2*hyp))/self.Cbound,
                         B/(self.Cbound*hyp),
                         -(.5+diff/(2*hyp))/self.Cbound))
        vals.extend([(self.minimum_area-area)/self.minimum_area,
                     dot(P,P)/self.ball**2-1])
        rows=self.markrows();a,b,c,d=rows@x;delta=abs(a)-abs(b)
        grad_delta=np.sign(a)*rows[0]-np.sign(b)*rows[1]
        marks=[];markgrad=[]
        for sg in (-1,1):
            height=c+sg*d
            marks.append(1-(delta**2+height**2)/self.mark_floor**2)
            markgrad.append(-2*(delta*grad_delta+height*(rows[2]+sg*rows[3]))/self.mark_floor**2)
        PC=self.cartesian(P).reshape(3,-1).T
        NC=self.cartesian(nu).reshape(3,-1).T
        i,j=self.pairs.T
        D=PC[j]-PC[i];d2=np.einsum("pc,pc->p",D,D)
        nd=np.einsum("pc,pc->p",NC[i],D)
        if np.any(d2<=1e-20):raise ArithmeticError("coincident exchanged points")
        pairvals=2*self.offset*abs(nd)/d2-1
        z=dict(x=x.copy(),parts=(P,S,Q,SS,SQ,QQ),gram=(E,F,G),
               area=area,nu=nu,ii=(L,M,N),values=vals,coef=coef,
               marks=np.array(marks),markgrad=np.array(markgrad),
               PC=PC,NC=NC,D=D,d2=d2,nd=nd,pairvals=pairvals)
        self.last=z
        return z

    def targets(self,x):
        self.last=None
        z=self.build(x)
        E,F,G=z["gram"]
        em=E.mean(axis=1,keepdims=True);gm=G.mean(axis=1,keepdims=True)
        self.weights=[np.broadcast_to(em,self.shape),
                      np.broadcast_to(np.sqrt(em*gm),self.shape),
                      np.broadcast_to(gm,self.shape)]
        self.minimum_area=.35*float(np.min(z["area"]))
        self.gauge_target=float(x[self.index[(0,0,0)]])
        self.last=None

    def residual(self,x,anchor,lam):
        z=self.build(x)
        geo=[self.geometry_weight*np.maximum(v,0).ravel() for v in z["values"]]
        geo+=[self.geometry_weight*np.maximum(z["marks"],0),
              self.geometry_weight*np.maximum(z["pairvals"],0)]
        metric=[(self.minus_mean(f)/w).ravel() for f,w in zip(z["gram"],self.weights)]
        return np.concatenate(metric+[
            np.array([20*(x[self.index[(0,0,0)]]-self.gauge_target)]),
            lam*self.reg*(x-anchor),*geo])

    def operator(self,x,anchor,lam):
        z=self.build(x)
        P,S,Q,SS,SQ,QQ=z["parts"]
        E,F,G=z["gram"];nu=z["nu"];area=z["area"]
        i,j=self.pairs.T
        masks=[v>0 for v in z["values"]]
        mm=z["marks"]>0;pmask=z["pairvals"]>0
        nrow=7*self.size+self.count+3+len(i)
        gw=self.geometry_weight
        def jvp(v):
            v=np.asarray(v).reshape(-1)
            dP,dS,dQ,dSS,dSQ,dQQ=self.forward(np.asarray(v).reshape(-1))
            dE,dF,dG=2*dot(S,dS),dot(dS,Q)+dot(S,dQ),2*dot(Q,dQ)
            dV=cross(dS,Q)+cross(S,dQ)
            darea=-dot(nu,dV)
            dnu=-(dV-nu*dot(nu,dV))/area
            dL,dM,dN=(dot(dnu,SS)+dot(nu,dSS),
                       dot(dnu,SQ)+dot(nu,dSQ),
                       dot(dnu,QQ)+dot(nu,dQQ))
            geo=[]
            for k,sg in enumerate((-1,1)):
                ca,cb,cc=z["coef"][k]
                dv=(ca*(self.Cbound*dE+sg*dL)/self.weights[0]
                    +cb*(self.Cbound*dF+sg*dM)/self.weights[1]
                    +cc*(self.Cbound*dG+sg*dN)/self.weights[2])
                geo.append(gw*(masks[k]*dv).ravel())
            geo.append(gw*(masks[2]*(-darea/self.minimum_area)).ravel())
            geo.append(gw*(masks[3]*(2*dot(P,dP)/self.ball**2)).ravel())
            geo.append(gw*mm*(z["markgrad"]@v))
            dp=self.cartesian(dP).reshape(3,-1).T
            dn=self.cartesian(dnu).reshape(3,-1).T
            dd=dp[j]-dp[i]
            dz=np.einsum("pc,pc->p",dn[i],z["D"])+np.einsum("pc,pc->p",z["NC"][i],dd)
            dd2=2*np.einsum("pc,pc->p",z["D"],dd)
            pair=2*self.offset*(np.sign(z["nd"])*dz/z["d2"]-abs(z["nd"])*dd2/z["d2"]**2)
            geo.append(gw*pmask*pair)
            return np.concatenate([
                *((self.minus_mean(f)/w).ravel() for f,w in zip((dE,dF,dG),self.weights)),
                np.array([20*v[self.index[(0,0,0)]]]),lam*self.reg*v,*geo])
        def vjp(v):
            v=np.asarray(v).reshape(-1);at=0;adj=[]
            for w in self.weights:
                adj.append(self.minus_mean(v[at:at+self.size].reshape(self.shape)/w))
                at+=self.size
            aE,aF,aG=adj
            direct=np.zeros(self.count)
            direct[self.index[(0,0,0)]]=20*v[at];at+=1
            direct+=lam*self.reg*v[at:at+self.count];at+=self.count
            aL=np.zeros(self.shape);aM=aL.copy();aN=aL.copy()
            for k,sg in enumerate((-1,1)):
                g=gw*masks[k]*v[at:at+self.size].reshape(self.shape);at+=self.size
                ca,cb,cc=z["coef"][k]
                aa,bb,cc=g*ca/self.weights[0],g*cb/self.weights[1],g*cc/self.weights[2]
                aE+=self.Cbound*aa;aF+=self.Cbound*bb;aG+=self.Cbound*cc
                aL+=sg*aa;aM+=sg*bb;aN+=sg*cc
            aarea=-gw*masks[2]*v[at:at+self.size].reshape(self.shape)/self.minimum_area
            at+=self.size
            aP=2*P*gw*masks[3]*v[at:at+self.size].reshape(self.shape)/self.ball**2
            at+=self.size
            direct+=z["markgrad"].T@(gw*mm*v[at:at+2]);at+=2
            pair=gw*pmask*v[at:at+len(i)]
            ddot=2*self.offset*pair*np.sign(z["nd"])/z["d2"]
            dd2=-2*self.offset*pair*abs(z["nd"])/z["d2"]**2
            aD=ddot[:,None]*z["NC"][i]+2*dd2[:,None]*z["D"]
            aPC=np.zeros_like(z["PC"]);aNC=np.zeros_like(z["NC"])
            np.add.at(aPC,j,aD);np.add.at(aPC,i,-aD)
            np.add.at(aNC,i,ddot[:,None]*z["D"])
            aP+=self.cylindrical(aPC.T.reshape((3,*self.shape)))
            anu=self.cylindrical(aNC.T.reshape((3,*self.shape)))
            anu+=aL*SS+aM*SQ+aN*QQ
            aSS,aSQ,aQQ=aL*nu,aM*nu,aN*nu
            aV=-(anu-nu*dot(nu,anu))/area-aarea*nu
            aS=2*aE*S+aF*Q+cross(Q,aV)
            aQ=2*aG*Q+aF*S+cross(aV,S)
            return direct+self.pullback((aP,aS,aQ,aSS,aSQ,aQQ))
        return LinearOperator((nrow,self.count),matvec=jvp,rmatvec=vjp,dtype=float)

    def scales(self,op,probes=6):
        rng=np.random.default_rng(6801);norm=np.zeros(self.count)
        for _ in range(probes):
            v=2*rng.integers(0,2,size=op.shape[0])-1
            norm+=op.rmatvec(v)**2/probes
        floor=.03*np.sqrt(self.size)*(1+self.modes[:,1]+2*self.modes[:,2])
        return 1/np.maximum(np.sqrt(norm),floor)

    def exchange(self,x,limit=1600):
        z=self.build(x);P=z["PC"];N=z["NC"]
        norms=np.sum(P*P,axis=1);count=len(P)
        # The exact S4 and q-reflection identities reduce only the source orbit.
        qids=np.arange(len(self.q)//8+1)
        sources=(np.arange(len(self.s))[:,None]*len(self.q)+qids).ravel()
        candidates=[];scores=[];rowbest=[];maximum=-np.inf;maxd2=0.
        for start in range(0,len(sources),128):
            ids0=sources[start:start+128];Pc=P[ids0];nc=N[ids0]
            d2=norms[ids0,None]+norms[None,:]-2*Pc@P.T
            nd=nc@P.T-np.sum(nc*Pc,axis=1)[:,None]
            score=2*self.offset*abs(nd)/np.maximum(d2,1e-20)-1
            score[d2<1e-14]=1e20
            score[np.arange(len(ids0)),ids0]=-1e20
            maximum=max(maximum,float(score.max()));maxd2=max(maxd2,float(d2.max()))
            take=min(limit,score.size)
            ids=np.argpartition(score.ravel(),-take)[-take:]
            row,col=np.unravel_index(ids,score.shape)
            candidates.append(np.c_[ids0[row],col]);scores.append(score.ravel()[ids])
            rowbest.append(np.c_[ids0,np.argmax(score,axis=1)])
        cand=np.concatenate(candidates);val=np.concatenate(scores)
        keep=np.argpartition(val,-min(limit,len(val)))[-min(limit,len(val)):]
        self.pairs=np.unique(np.r_[cand[keep],np.concatenate(rowbest)],axis=0)
        self.last=None
        return dict(maxSampleChordViolation=maximum,pairCount=len(self.pairs),
                    sampledNormalChordRadius=float(self.offset/(1+maximum)),
                    sampledDiameter=float(np.sqrt(maxd2)),sourceOrbitCount=len(sources))

    def assess(self,x):
        z=self.build(x);E,F,G=z["gram"];L,M,N=z["ii"]
        em,fm,gm=[a.mean(axis=1,keepdims=True) for a in (E,F,G)]
        de,df,dg=E-em,F-fm,G-gm
        A=de/em;B=(df-fm/em*de)/np.sqrt(em*gm-fm*fm)
        C=(dg-2*fm/em*df+(fm/em)**2*de)/(gm-fm*fm/em)
        error=abs((A+C)/2)+np.sqrt(((A-C)/2)**2+B*B)
        determinant=E*G-F*F
        trace=(L*G-2*M*F+N*E)/determinant
        gauss=(L*N-M*M)/determinant
        curvature=(abs(trace)+np.sqrt(np.maximum(trace*trace-4*gauss,0)))/2
        D=2*np.sqrt(np.max(dot(z["parts"][0],z["parts"][0])))
        a,b,c,d=self.markrows()@x
        mark=np.hypot(abs(a)-abs(b),abs(c)-abs(d))
        return dict(relativeGram=float(error.max()),sampleC=float(curvature.max()),
                    centeredD=float(D),CD=float(D*curvature.max()),
                    minArea=float(z["area"].min()),
                    minRadius=float(np.hypot(z["PC"][:,0],z["PC"][:,1]).min()),
                    fourOrbitLower=float(mark),fourOrbitRatio=float(mark/D),
                    markCoordinates=[float(a),float(b),float(c),float(d)])

def project(model,m,mu):
    ns=max(1024,16*m.ns);nq=max(64,8*m.nq)
    s=2*np.pi*np.arange(ns)/ns;q=2*np.pi*np.arange(nq)/nq
    world=model.world(s[:,None],q[None,:],mu)
    radial=world[...,0]*np.cos(q)+world[...,1]*np.sin(q)
    angular=-world[...,0]*np.sin(q)+world[...,1]*np.cos(q)
    fields=[radial,angular,world[...,2]]
    scale=.99999*m.ball/np.max(np.linalg.norm(world,axis=-1))
    x=np.empty(m.count);angular_coeff={}
    for c,n,j in m.modes:
        key=(c,j)
        if key not in angular_coeff:
            qf=np.sin(2*j*q) if c==1 else np.cos(2*j*q)
            angular_coeff[key]=fields[c]@qf/np.sum(qf*qf)
    for i,(c,n,j) in enumerate(m.modes):
        odd=(j%2==1) if c<2 else (j%2==0)
        sf=np.sin(n*s) if odd else np.cos(n*s)
        x[i]=scale*np.dot(sf,angular_coeff[c,j])/np.dot(sf,sf)
    return x,dict(amplitude=mu,worldScale=float(scale),
                  fundamentalResidual=np.asarray(model.low.residual()).tolist()
                    if hasattr(model,"low") else None,
                  cubicMode2Residual=np.asarray(model.m2_residual).tolist()
                    if hasattr(model,"m2_residual") else None,
                  cubicMode6Residual=np.asarray(model.m6_residual).tolist()
                    if hasattr(model,"m6_residual") else None)

def validate(m,x,anchor,lam):
    rng=np.random.default_rng(1637)
    x=x+rng.normal(size=m.count)*1e-7
    op=m.operator(x,anchor,lam)
    v=rng.normal(size=m.count);v/=np.linalg.norm(v)
    w=rng.normal(size=op.shape[0]);w/=np.linalg.norm(w)
    h=1e-7
    fd=(m.residual(x+h*v,anchor,lam)-m.residual(x-h*v,anchor,lam))/(2*h)
    jv=op.matvec(v)
    adj=abs(np.dot(jv,w)-np.dot(v,op.rmatvec(w)))
    rel=np.linalg.norm(fd-jv)/max(np.linalg.norm(fd),1e-30)
    print(json.dumps(dict(jacobianRelativeError=float(rel),adjointError=float(adj))),flush=True)
    if rel>1e-5 or adj>1e-8:raise ArithmeticError("analytic operator validation failed")

def main():
    p=argparse.ArgumentParser()
    p.add_argument("input",help="Python source exposing model().world(s,q,mu)")
    p.add_argument("--ns",type=int,default=48);p.add_argument("--nq",type=int,default=5)
    p.add_argument("--amplitude",type=float,default=.01);p.add_argument("--mark-floor",type=float)
    p.add_argument("--passes",type=int,default=2);p.add_argument("--max",type=int,default=180)
    p.add_argument("--lsmr-max",type=int,default=200);p.add_argument("--out",required=True)
    p.add_argument("--load");p.add_argument("--regularization",type=float,default=0.)
    p.add_argument("--check-jac",action="store_true");p.add_argument("--screen",action="store_true")
    a=p.parse_args()
    spec=importlib.util.spec_from_file_location("torus_input",a.input)
    inp=importlib.util.module_from_spec(spec);spec.loader.exec_module(inp)
    model=inp.model();m=SpectralChord(a.ns,a.nq)
    x,identity=project(model,m,a.amplitude)
    if a.load:
        prior=np.load(a.load)
        for mode,value in zip(prior["modes"],prior["x"]):
            if tuple(mode) in m.index:x[m.index[tuple(mode)]]=value
        if "mark_s" in prior:m.mark_s=float(prior["mark_s"])
    else:m.choose_mark(x)
    m.targets(x)
    m.mark_floor=a.mark_floor or .98*m.assess(x)["fourOrbitLower"]
    m.last=None
    anchor=x.copy();pairs=m.exchange(x)
    print(json.dumps(dict(input=identity,mark_s=m.mark_s,mark_floor=m.mark_floor,
                          initial=m.assess(x),pairScreen=pairs)),flush=True)
    if a.check_jac:
        validate(m,x,anchor,a.regularization);return
    if not a.screen:
        for outer in range(a.passes):
            m.last=None;op=m.operator(x,anchor,a.regularization)
            scaling=m.scales(op);del op
            count=[0];began=time.monotonic()
            def callback(intermediate_result):
                count[0]+=1
                if count[0]%10==0:
                    np.savez_compressed(a.out,x=intermediate_result.x,modes=m.modes,mark_s=m.mark_s)
                    print(json.dumps(dict(passIndex=outer,iteration=count[0],
                        cost=float(intermediate_result.cost),elapsed=time.monotonic()-began)),flush=True)
            sol=least_squares(m.residual,x,jac=m.operator,args=(anchor,a.regularization),
                    tr_solver="lsmr",tr_options=dict(atol=1e-11,btol=1e-11,
                    maxiter=a.lsmr_max,regularize=True),x_scale=scaling,
                    max_nfev=a.max,ftol=2e-12,xtol=2e-12,gtol=1e-11,callback=callback)
            x=sol.x.copy();pairs=m.exchange(x)
            np.savez_compressed(a.out,x=x,modes=m.modes,mark_s=m.mark_s)
            print(json.dumps(dict(passIndex=outer,cost=float(sol.cost),optimality=float(sol.optimality),
                status=int(sol.status),evaluations=sol.nfev,grid=m.assess(x),pairScreen=pairs)),flush=True)
            del sol
    mark_s=m.mark_s;del m;gc.collect()
    fine=SpectralChord(a.ns,a.nq,3,mark_s=mark_s)
    print(json.dumps(dict(fine=fine.assess(x),finePairScreen=fine.exchange(x,800))),flush=True)
if __name__=="__main__":main()
