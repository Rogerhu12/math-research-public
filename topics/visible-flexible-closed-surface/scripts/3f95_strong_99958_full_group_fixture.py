"""Exercise the four literal spline groups, complete chart and both real continuous assemblies on small data."""
import argparse
import inspect
import json
import tempfile
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace as NS
import importlib.util
import numpy as np

ROOT=Path(__file__).resolve().parent
KEYS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def load(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/(name+".py"))
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def capture_geometry(cg,full,ends,opts):
    """Capture the final physical source immediately before its actual interval runner executes."""
    class Captured(Exception):
        pass
    def modules(name):
        m=cg.mod(name)
        if name=="3f95_strong_streamed_inlet":
            return NS(physical_ports=lambda *args:(None,None,ends))
        return m
    code=full.geometry_source(cg)
    marker='        ns=dict(__name__="actual_entire_bridge",__file__=str(path))'
    final='    env=dict(__name__="batched_geometry",__file__=str(p));exec(compile(s,str(p),"exec"),env)'
    transfer=('        if s.count(\'env["BACKGROUND"]=(bg["overlapC"].copy(),low,high,int(bg["modes"]))\')!=1:\n'
              '            raise ArithmeticError("Missing actual background archive loader")\n'
              '        s=once(s,'+repr(final)+',"    return s")\n')
    code=cg.once(code,marker,transfer+marker)
    code=cg.once(code,'        return ns["run"](options)','        raise Captured(ns["run"](options))')
    env=dict(cg.__dict__,mod=modules,Captured=Captured)
    exec(compile(code,__file__,"exec"),env)
    try:
        env["whole_bridge"](opts)
    except Captured as out:
        outer=cg.mod("3f95_strong_outer_bridge_geometry")
        actual=dict(__name__="captured_actual_geometry",__file__=str(outer.__file__))
        exec(compile(out.args[0],str(outer.__file__),"exec"),actual)
        for k,p in (("BACKGROUND",opts.background),("OVERLAP",opts.overlap)):
            with np.load(p,allow_pickle=False) as z:
                actual[k]=(z["overlapC"].copy(),*z["window"],int(z["modes"]))
        return actual["build"]
    raise AssertionError("The actual four-group geometry source was not reached")


def fixture(work):
    S=load("3f95_strong_99958_sobolev_continuation")
    G=load("3f95_strong_99958_correlated_gram")
    full=S.full
    full.install_gram(G.M)
    full.install_quadrature(S.prod.step)
    br=S.module("3f95_short_bridge")
    warp=S.module("3f95_strong_material_warp")
    loc=S.module("3f95_strong_local_bridge")
    d=full.desc(1)
    L=1.23
    n=len(d)
    def coef(rows,shift,amp):
        return amp*np.sin(np.arange(rows*n).reshape(rows,n)*.3512+shift)
    R=coef(3,0.,.002)
    R[0,:2]=[.75,1.2]
    R[1,:2]=[.95,.02]
    def right(u):
        return np.stack([np.stack([np.einsum("ucl,l->uc",br.angular(d,u,b),row) for b in range(3)]) for row in R])
    ends=NS(rm=d,rc=R,left=lambda u:np.zeros((3,3,len(u),3)),right=right,
            incoming_modes=lambda _: (d,np.zeros((3,n))),core=NS(spectrum=[np.zeros((3,3073,3),complex)]))
    b=work/"compact.npz"
    x0=work/"zero.npz"
    x=work/"actual.npz"
    c=work/"chart.npz"
    base=coef(95,.4,.000012)
    W=coef(95,1.73,.000031)
    deps=dict(seedSHA="seed",frozenSHA="metric",previousSHA="core",effectiveMouthSHA="port")
    np.savez_compressed(b,window=[0.,.72],overlapC=base,modes=1,**deps)
    C=np.array([[.0002,-.00013,.00027],[-.00014,.0003,.00019],[.00009,.00015,-.00022]])
    np.savez_compressed(c,C=C,cap=.72,spans=4,modes=1,L=L,physicalSHA=full.digest(b),frozenSHA="metric")
    full.create(b,c,x0)
    with np.load(x0,allow_pickle=False) as ck:
        assert np.all(ck["overlapC"]==0) and str(ck["frozenSpatialCorrectionSHA"])==full.digest(b)
        meta={k:ck[k].copy() for k in ck.files if k!="overlapC"}
    F=object.__new__(S.physical_class(True))
    F.L=L;F.M=1;F.W=W;F.meta=meta;F.desc=d;F.cap=1.;F.nw=96
    F.seed=(L,6,1,coef(5,.22,.002));F.frozen=(L,5,1,coef(4,1.2,.003))
    F.core=((0.,.36),1,coef(6,.82,.00083))
    F.ends=ends;F.br=br;F.chart=warp;F.rp=warp.rp
    F.ids=["collar","port","metric","seed","core","dummy",full.digest(c)]
    F.C=C;F.cc=.72;F.sp=4;F.mo=1
    full.save_child(F,x,W,full.digest(x0),"test-source",None,S.nest)
    F.ids[5]=full.digest(x)
    F.o=NS(physical=x)
    full.augment_field(F,b,loc)
    assert np.array_equal(F.background_group[2],base)
    F.ref=F.rp.Replay(br,ends,(2*np.arange(181)+1)*np.pi/(6*181))
    # A scalar first derivative, DtN radial integration and length integration
    # all consume the same four-term position on partitions containing frozen knots.
    rr0=S.prod.step.shape.load_reference()
    nt=2;nu=11
    st=S.prod.step.canon.Moment(F,nt,nu)
    tn=rr0.nodes(F,nt,nu)[0]
    mk=S.prod.step.marks.quadrature(F,nt)[0]
    if st.V.shape[:2]!=(len(tn),nu) or len(tn)<=2*96 or len(mk)<len(tn):
        raise ArithmeticError("Missing full-field integral groups")
    pp=G.check_map(F,c,x)
    assert pp["squaredFrobeniusUpper"]<1
    opts=NS(collar=b,port=c,seed=x0,local=b,overlap=x,background=b)
    geo=capture_geometry(S.prod.cg,full,ends,opts)
    Ccore=F.core[2]
    gg=list(geo(ends,F.seed,(Ccore,0.,.36,1)))
    cut={Q(0),Q(1),Q(.095)}
    gr=list(G.M.algebra(F,cut,True))
    if len(gg)!=len(gr) or any((a,b)!=(x,y) or not np.array_equal(np.asarray(v),np.asarray(w)) for (a,b,v),(x,y,w) in zip(gg,gr)):
        raise AssertionError("Separate geometry and correlated Gram consumers disagree on four complete exact spline groups")
    expected={v[0] for v in gg}|{Q(1)}
    for window,arr in (([0.,1.],W),([0.,.72],base),([0.,.36],Ccore)):
        assert full.extra_edges((window,1,arr))<=expected
    ref0=list(G.M.algebra(F,cut,False))
    oldW=F.W;F.W=-oldW
    ref1=list(G.M.algebra(F,cut,False));F.W=oldW
    assert all((a,b)==(x,y) and np.array_equal(v,w) for (a,b,v),(x,y,w) in zip(ref0,ref1,strict=True))
    raw=G.raw
    nphi=9
    angle=(2*np.arange(nphi)+1)*np.pi/(6*nphi)
    frame=raw.angular.AngularFrame(F,nphi,json.loads(G.framefile(work,nphi).read_text()))
    field=raw.Physical(F,frame,cut,True,rows=[(t,w,r[:3]) for t,w,r in gr])
    chart=raw.Chart(F,c,frame)
    refangles=(2*np.arange(181)+1)*np.pi/(6*181)
    reference=F.rp.Replay(br,ends,refangles)
    refframe=raw.angular.AngularFrame(F,181,json.loads(G.framefile(work,181).read_text()))
    target=raw.Target(raw.Physical(F,refframe,cut,False,rows=[(t,w,r[:3]) for t,w,r in ref0]))
    basegrid=F.rp.Replay(br,ends,angle)
    oldgrid=warp.rp.Replay(br,ends,angle)
    T=np.array([.247,.483,.617,.72,.82,.9821476091476091])
    totals=basegrid.jets(F.seed,T,KEYS)
    for region,modes,controls in (F.core,([0,1],1,W)):
        add=list(loc.extension(br,region,modes,controls,T,angle,KEYS,L))
        totals=[v+w for v,w in zip(totals,add)]
    frozen=basegrid.jets(F.frozen,T,KEYS)
    if any(not np.array_equal(v,w) for v,w in zip(frozen,oldgrid.jets(F.frozen,T,KEYS))):
        raise AssertionError("A fourth physical group contaminated the fixed reference")
    residual=0.;chart_residual=0.;nonzero_splits=[]
    for i,t in enumerate(T):
        ordered=field.jets(Q(t),Q(t),0.,KEYS)
        numeric={k:totals[j][i] for j,k in enumerate(KEYS)}
        for k in KEYS:
            for j,box in enumerate(ordered[k]):
                val=numeric[k][:,j]
                residual=max(residual,float(np.max(np.maximum(box[0]-val,val-box[1]))))
        ts=np.full(nphi,t)
        phase,ph,J=F.coords(ts,angle)
        V,U=F.original_jets(phase,ph)
        Vp=V*J[:,0,None]+U*J[:,1,None]
        Up=V*J[:,2,None]+U*J[:,3,None]
        e,g=warp.fixed_metric(reference,F.frozen,np.array([t]))[0]
        qi=S.legacy.components(Vp/np.sqrt(e),Up/np.sqrt(g))
        true=S.kernel.wall(qi)
        high,low,_,_=G.bounds(field,target,chart,Q(t),Q(t),0.)
        chart_residual=max(chart_residual,float(np.max(np.maximum(low-true,true-high))))
        if t>.72:
            dv,du=full.paired(br,([0.,1.],1,W),ts,angle,[(1,0),(0,1)],L)
            nonzero_splits.append(float(max(abs(dv).max(),abs(du).max())))
        else:
            assert t==.72 or np.max(abs(J[:,1:3]))>0
    if residual>0 or chart_residual>0 or min(nonzero_splits)<1e-7:
        raise AssertionError(("Four-group numeric jets or marked Gram differ from their directed enclosures",residual,chart_residual,nonzero_splits))
    ends_t=np.array([0.,1.]);zero=full.paired(br,([0.,1.],1,W),ends_t,np.array([.33,.81]),KEYS,L)
    assert all(np.count_nonzero(v)==0 for v in zero)
    rr=NS(t=np.repeat([.15,.37],3),bounds=np.array([0,6],dtype=np.int64))
    compact_log=S.ring.measure(rr,np.zeros((6,3)))
    json.dumps(compact_log,allow_nan=False)
    S.emit("full-group-fixture-real-JSON",angles=np.int64(9),jacobian=np.array([1.,0.,0.,1.]))
    return dict(groups=4,geometry_and_Gram_coefficient_pieces=len(gg),centers=len(T)*nphi,six_jets=True,
                reference_angles=181,true_numerical_jets_outside_enclosure=residual,
                true_charted_spectra_outside_enclosure=chart_residual,outer_physical_derivatives=nonzero_splits,
                global_chart_jacobian=pp,clamped_end_jets_exact=True,unchanged_reference=True)


if __name__=="__main__":
    with tempfile.TemporaryDirectory() as path:
        print(json.dumps(dict(stage="actual-four-group-consumer-fixture",**fixture(Path(path))),allow_nan=False),flush=True)
