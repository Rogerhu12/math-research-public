"""Independent signed endpoint integrals and true position differences.
No optimization is repeated. The two physical mothers and complete matrices
are the actual R1824 numerical inputs, distinct from the R1808 b=.004 pair.
"""
from pathlib import Path
import os,json,hashlib
import numpy as np
import jax
import jax.numpy as j
import material_arc_metric as arc
from material_arc_metric import b,cart,actual,Rows
WORD=int(os.environ["WORD"])
def dot(a,z):return np.sum(a*z,axis=-1)
def invariants(F):
    p,u,v,a,z,c=F
    cross=-np.cross(u,v)
    det=dot(cross,cross)
    E,f,G=dot(u,u),dot(u,v),dot(v,v)
    l,m,n=dot(cross,a),dot(cross,z),dot(cross,c)
    Harea=(G*l-2*f*m+E*n)/(2*det)
    area=np.sqrt(det)
    volume=dot(p,cross)/3
    return Harea,area,volume,(E,f,G)
def quadrature(degree,right=24.,left=0.):
    cuts=np.array([0.,.07,.17,.33,.55,.84,1.2,1.8,2.5,3.4,4.6,6.,8.,11.,15.,20.,24.])
    cuts=np.unique(np.r_[left,cuts[(cuts>left)&(cuts<right)],right])
    v,w=np.polynomial.legendre.leggauss(degree)
    x=((cuts[:-1,None]+cuts[1:,None])/2+(cuts[1:,None]-cuts[:-1,None])*v/2).ravel()
    ww=((cuts[1:,None]-cuts[:-1,None])*w/2).ravel()
    return np.r_[-x[::-1],x],np.r_[ww[::-1],ww]
def endpoint_integrals(geo,S,degree,nq,left=0.,right=24.):
    x,w=quadrature(degree,right,left)
    q=arc.TAU*(np.arange(nq)+.419)/nq
    ends=actual.jets(geo,x,q,S)
    F0,F1=map(invariants,ends)
    def integrate(a):return float(np.sum(w*np.mean(a,axis=1))*arc.TAU)
    vals=[[integrate(x) for x in F[:3]] for F in (F0,F1)]
    differences=[integrate(F1[i]-F0[i]) for i in range(3)]
    E,f,G=F0[3];En,fn,Gn=F1[3]
    gram=[float(np.max(abs(En/E-1))),float(np.max(abs(fn-f)/np.sqrt(E*G))),
          float(np.max(abs(Gn/G-1)))]
    return dict(degree=degree,nq=nq,range=[left,right],totals=vals,
        differences=differences,endpointGram=gram,points=len(x)*nq,
        scope="finite signed quadrature; the omitted tail is not certified by this numerical result")
def physical_position(raw,g,q,quad):
    C=arc.modes(raw[0]);CG=arc.modes(g[0])
    v=arc.field(C,quad,1)
    h=arc.norm(v[:,:2])
    sig=j.sqrt(j.maximum(arc.field(CG,quad)-v[:,2]**2,1e-13*arc.field(CG,quad)))
    hc,sc=arc.modes(h),arc.modes(sig)
    scale=sc[0].real/hc[0].real
    target=arc.primitive(sc,q)/scale
    def step(i,eta):
        return eta-j.clip((arc.primitive(hc,eta)-target)/arc.field(hc,eta),-.5,.5)
    eta=jax.lax.fori_loop(0,8,step,q)
    eta=eta+(target-arc.primitive(hc,eta))/arc.field(hc,eta)
    return j.column_stack((scale*arc.field(C[:,:2],eta),arc.field(C[:,2],q)))
def fd_metrics(P,h):
    # P axes are time, five x offsets, latitude, five q offsets, angle, xyz.
    a=np.array([1.,-8.,0.,8.,-1.])/(12*h)
    z=np.array([-1.,16.,-30.,16.,-1.])/(12*h*h)
    p=P[:,2,:,2]
    u=np.einsum("a,taqjc->tqjc",a,P[:,:,:,2],optimize=True)
    uu=np.einsum("a,taqjc->tqjc",z,P[:,:,:,2],optimize=True)
    v=np.einsum("b,tqbic->tqic",a,P[:,2],optimize=True)
    vv=np.einsum("b,tqbic->tqic",z,P[:,2],optimize=True)
    uv=np.einsum("a,b,taqbic->tqic",a,a,P,optimize=True)
    normal=np.cross(u,v);area=np.linalg.norm(normal,axis=-1)
    normal/=area[...,None]
    E,f,G=dot(u,u),dot(u,v),dot(v,v)
    l,m,n=dot(normal,uu),dot(normal,uv),dot(normal,vv)
    H=(G*l-2*f*m+E*n)/(2*area*area)
    K=(l*n-m*m)/(area*area)
    peak=np.abs(H)+np.sqrt(np.maximum(0,H*H-K))
    return (p,u,v,uu,uv,vv),(E,f,G),peak
def main():
    frozen=np.load("frozen/eliminated-center.npz")
    old=np.load("previous/angular-nullspace.npz")
    last=np.load("accepted/marked-schur.npz")
    cap=np.load("refined/true-metric-objective.npz")
    parent=np.load("normalized/material-arc-metric.npz")
    assert np.array_equal(parent["physicalMatrix"],cap["S"])
    N=int(parent["fixedAngularSamples"])
    spaces=(parent["timeEdges"],parent["spatialEdges"],int(parent["angularCount"]))
    c=parent["control"]
    result=dict(word=WORD,physicalMatrix=cap["S"].tolist(),
        eta=frozen["eta"].tolist(),ab=frozen["ab"].tolist(),mu=frozen["mu"].tolist(),
        parentSHA256=hashlib.sha256(Path("normalized/material-arc-metric.npz").read_bytes()).hexdigest())
    with b.parent.physical(frozen["eta"],frozen["ab"],frozen["mu"]):
        geo=b.base.Geometry(26.)
        o=b.Original(geo,WORD,frozen,old)
        st=b.Physical(o,cap["S"],list(last["stages"]))
        measures=[]
        for degree,nq in [(11,192),(17,256),(23,384)]:
            v=endpoint_integrals(geo,cap["S"],degree,nq)
            measures.append(v);print("ACTUAL_SIGNED_ENDPOINTS",WORD,json.dumps(v),flush=True)
        tails=[]
        for left,right in [(11.,15.),(15.,20.),(20.,24.)]:
            v=endpoint_integrals(geo,cap["S"],23,256,left,right)
            tails.append(v);print("ACTUAL_ENDPOINT_TAIL_SLAB",WORD,json.dumps(v),flush=True)
        ts=np.array([0.,.1464466094067262,.2643016315870011,.5,.8535533905932737,1.])
        xs=np.array([-5.4,-4.7,-2.7,-1.1,-.46,-.44,-.31,0.,.31,.44,.46,1.1,2.7,4.7,5.4])
        qs=arc.TAU*(np.arange(24)+.317)/24
        quad=arc.TAU*np.arange(3*N+2)/(3*N+2)
        center=Rows(st,cap,ts,xs,.317,N,3*N+2,24,spaces)
        raw=center.coordinates(c)
        def inspect(y,g):
            U,V,C,support,scale,slack,inverse=arc.circle(y,g,qs,quad,True)
            return U,V,C
        inspector=jax.jit(jax.vmap(inspect))
        ui=[];vi=[];ci=[]
        for off in range(0,len(raw),6):
            u,v,cv=inspector(j.asarray(raw[off:off+6]),j.asarray(center.g[off:off+6]))
            ui.append(np.array(u));vi.append(np.array(v));ci.append(np.array(cv))
        U=np.concatenate(ui).reshape(len(ts),len(xs),len(qs),3)
        V=np.concatenate(vi).reshape(U.shape)
        C=np.concatenate(ci).reshape(U.shape[:-1])
        E,f,G=dot(U,U),dot(U,V),dot(V,V)
        target=center.target.reshape(len(ts),len(xs),len(qs),3)
        audits=[];saved={}
        for h in [.0015,.00075,.000375]:
            offsets=np.arange(-2,3)*h
            xx=(offsets[:,None]+xs[None]).ravel()
            qq=(offsets[:,None]+qs[None]).ravel()
            R=Rows(st,cap,ts,xx,.317,N,3*N+2,24,spaces)
            rr=R.coordinates(c)
            fn=jax.jit(jax.vmap(lambda y,g:physical_position(y,g,qq,quad)))
            vals=[]
            for off in range(0,len(rr),6):
                vals.append(np.array(fn(j.asarray(rr[off:off+6]),j.asarray(R.g[off:off+6]))))
            P=np.concatenate(vals).reshape(len(ts),5,len(xs),5,len(qs),3)
            jets,gram,curvature=fd_metrics(P,h)
            p,ud,vd,uu,uv,vv=jets
            eu=np.linalg.norm(ud-U,axis=-1)/np.sqrt(E)
            ev=np.linalg.norm(vd-V,axis=-1)/np.sqrt(G)
            entry=np.stack([abs(gram[0]/E-1),abs(gram[1]-f)/np.sqrt(E*G),abs(gram[2]/G-1)],axis=-1)
            native=np.stack([abs(gram[0]/target[...,0]-1),
                abs(gram[1]-target[...,1])/np.sqrt(target[...,0]*target[...,2]),
                abs(gram[2]/target[...,2]-1)],axis=-1)
            row=dict(h=h,firstJetRelative=[float(eu.max()),float(ev.max())],
                metricProxyDifference=np.max(entry,axis=(0,1,2)).tolist(),
                actualPositionMetric=np.max(native,axis=(0,1,2)).tolist(),
                curvatureDifference=float(np.max(abs(curvature-C))),curvature=float(curvature.max()),
                byTime=[[float(t),np.max(entry[i],axis=(0,1)).tolist(),
                         np.max(native[i],axis=(0,1)).tolist(),float(max(curvature[i].ravel())),
                         float(np.max(abs(curvature[i]-C[i])))] for i,t in enumerate(ts)])
            audits.append(row);saved[str(h)]=dict(gram=np.stack(gram),curvature=curvature,position=p)
            print("ACTUAL_POSITION_SPATIAL_AUDIT",WORD,json.dumps(row),flush=True)
        result.update(endpointIntegrals=measures,tailSlabs=tails,spatialAudit=audits,
            originalBaseJetStep=.00031,angles=len(qs),times=ts.tolist(),latitudes=xs.tolist(),
            frozenAngularSamples=N,angularQuadrature=len(quad),
            interpretation="Finite-difference convergence is checked against the same position function. It is not an interval proof or a derivative error bound.")
        Path("actual-endpoint-space-audit.json").write_text(json.dumps(result))
        arrays=dict(times=ts,x=xs,q=qs,proxyU=U,proxyV=V,proxyCurvature=C)
        for k,(label,v) in enumerate(saved.items()):
            for name,a in v.items():arrays[f"level{k}_{name}"]=a
        np.savez_compressed("actual-endpoint-space-audit.npz",**arrays)
        for name in ["actual-endpoint-space-audit.json","actual-endpoint-space-audit.npz"]:
            p=Path(name);print("ACTUAL_AUDIT_DIGEST",WORD,name,len(p.read_bytes()),hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
if __name__=="__main__":main()
