"""Add a new full-length physical quintic group above one verified, frozen compact position."""
import hashlib
import inspect
import json
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace

import numpy as np


def digest(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()


def desc(m):
    return [(a,3*j) for j in range(m+1) for a in range(3) if j or a!=1]


def group(physical,background):
    with np.load(physical,allow_pickle=False) as x:
        tag=str(x["frozenSpatialCorrectionSHA"]) if "frozenSpatialCorrectionSHA" in x else None
        if tag is None and background is None:
            return None
        if tag is None or background is None or tag!=digest(background):
            raise ValueError("The actual fourth physical group or its frozen background is missing")
        deps=[str(x[k]) for k in ("seedSHA","frozenSHA","previousSHA","effectiveMouthSHA")]
        C=x["overlapC"]
        m=int(x["modes"])
        if (list(x["window"])!=[0.,1.] or not 0<=m<=80 or len(C) not in (95,191) or
            C.shape!=(len(C),len(desc(m))) or not np.isfinite(C).all()):
            raise ValueError("Expected a genuine full-length active position group")
    with np.load(background,allow_pickle=False) as b:
        if (list(b["window"])!=[0.,.72] or len(b["overlapC"])!=95 or
            "exactNestParentSHA" in b or "frozenSpatialCorrectionSHA" in b or
            deps!=[str(b[k]) for k in ("seedSHA","frozenSHA","previousSHA","effectiveMouthSHA")]):
            raise ValueError("The frozen correction does not belong to this physical ancestry")
        m=int(b["modes"])
        C=b["overlapC"].copy()
        if not 0<=m<=80 or C.shape!=(95,len(desc(m))) or not np.isfinite(C).all():
            raise ValueError("Invalid frozen physical position coefficient tensor")
        return tuple(b["window"]),m,C


def create(background,chart,out):
    with np.load(background,allow_pickle=False) as b:
        keys=("modes","seedSHA","frozenSHA","previousSHA","effectiveMouthSHA")
        info={k:b[k].copy() for k in keys}
        coefficient=np.zeros_like(b["overlapC"])
        with np.load(chart,allow_pickle=False) as c:
            if (str(c["frozenSHA"])!=str(b["frozenSHA"]) or
                (str(c["physicalSHA"])!=digest(background) and
                 ("fixedMaterialChartSHA" not in b or str(b["fixedMaterialChartSHA"])!=digest(chart)))):
                raise ValueError("Different material marking on the original physical background")
    info.update(overlapC=coefficient,window=np.array([0.,1.]),sourceSHA=digest(__file__),
                previousOverlaySHA=digest(background),fixedMaterialChartSHA=digest(chart),
                frozenSpatialCorrectionSHA=digest(background))
    with Path(out).open("xb") as f:
        np.savez_compressed(f,**info)
    group(out,background)


def save_child(field,out,C,parent,source,ancestor,nest):
    info=dict(overlapC=C,window=field.meta["window"],modes=field.M,
              seedSHA=field.ids[3],frozenSHA=field.ids[2],previousSHA=field.ids[4],
              effectiveMouthSHA=field.meta["effectiveMouthSHA"],sourceSHA=source,
              previousOverlaySHA=parent,fixedMaterialChartSHA=field.ids[-1],
              frozenSpatialCorrectionSHA=field.meta["frozenSpatialCorrectionSHA"])
    if ancestor is not None:
        info.update(exactNestParentSHA=digest(ancestor),exactNestRecipeSHA=digest(nest.__file__))
    with Path(out).open("xb") as f:
        np.savez_compressed(f,**info)


def paired(br,record,t,u,keys,L):
    (a,b),m,C=record
    active=(t>=a)&(t<=b)
    out=[]
    for r,q in keys:
        v=np.zeros((len(t),3))
        if np.any(active):
            temporal=br.radial((t[active]-a)/(b-a),len(C)+1,r)@C/(L*(b-a))**r
            v[active]=np.einsum("nk,nck->nc",temporal,br.angular(desc(m),u[active],q))
        out.append(v)
    return out


def augment_field(F,background,local):
    """Insert the immutable physical background into both original seed jet evaluators."""
    if background is None:
        return F
    record=group(F.o.physical,background)
    return with_record(F,record,local)


def with_record(F,record,local):
    original_replay=F.rp.Replay
    original_pair=F.chart.pair_jets
    class Replay(original_replay):
        def __init__(self,br,ends,angles):
            self.actual_angles=angles
            super().__init__(br,ends,angles)

        def jets(self,state,t,keys):
            old=super().jets(state,t,keys)
            if state is not F.seed:
                return old
            extra=local.extension(F.br,*record,t,self.actual_angles,keys,F.L)
            return [v+w for v,w in zip(old,extra,strict=True)]
    def pair(br,ends,state,t,u):
        old=original_pair(br,ends,state,t,u)
        if state is not F.seed:
            return old
        extra=paired(br,record,t,u,((1,0),(0,1)),F.L)
        return [v+w for v,w in zip(old,extra,strict=True)]
    F.rp=SimpleNamespace(**vars(F.rp))
    F.rp.Replay=Replay
    F.chart=SimpleNamespace(**vars(F.chart))
    F.chart.pair_jets=pair
    F.background_group=record
    return F


def extra_edges(record):
    if record is None:
        return set()
    (a,b),_,C=record
    a,b=Q(a),Q(b)
    return {a+(b-a)*Q(x) for x in np.linspace(0.,1.,len(C)+2)}


def build_actual(outer,field,cut):
    """One real exact-rational piecewise algebra with all four physical groups."""
    src=inspect.getsource(outer.build)
    marker="    knots={Q(0),Q(1),Q(.095)}"
    if src.count(marker)!=1:
        raise ArithmeticError("The defining physical spline assembly changed")
    before='''    for (left,right),mm,coeff in fourth_groups:
        groups.append((Q(left),Q(right)-Q(left),spline(len(coeff)+1,mm,coeff)))
    knots=set(fourth_cut)'''
    env=dict(outer.__dict__,fourth_groups=[field.background_group,(field.meta["window"],field.M,field.W)],fourth_cut=cut)
    exec(compile(src.replace(marker,before),__file__,"exec"),env)
    rg,m,C=field.core
    return env["build"](field.ends,field.seed,(C,*rg,m))


def install_gram(M):
    if getattr(M,"full_group_installed",False):
        return
    original_algebra=M.algebra
    original_edges=M.edges
    def edges(field):
        return set(original_edges(field))|extra_edges(getattr(field,"background_group",None))
    def algebra(field,cut,actual):
        if not actual or getattr(field,"background_group",None) is None:
            return original_algebra(field,cut,actual)
        return build_actual(M.outer,field,cut)
    M.edges,M.algebra=edges,algebra
    M.full_group_installed=True


def geometry_source(cg,padding=None):
    # This transform is applied to the registered already-composed global
    # geometry consumer. It affects its final exact-rational spline assembly.
    code=inspect.getsource(cg.whole_bridge)
    where="        s=once(s,marker,injected+marker)"
    old_order="    c,a,b,mm=OVERLAP\n"
    new_order=("    co,aa,bb,m2=BACKGROUND\n"
        "    groups.append((Q(aa),Q(bb)-Q(aa),spline(len(co)+1,m2,co)))\n"+old_order)
    patch="    s=once(s,"+repr(old_order)+","+repr(new_order)+")\n"
    if padding is not None:
        patch+="    s=once(s,'lo(x-2e-12),hi(y+2e-12)',"+repr(f"lo(x-{padding!r}),hi(y+{padding!r})")+")\n"
    point='    env["INLET"]=SimpleNamespace'
    loading=('    with np.load(o.background,allow_pickle=False) as bg:\n'
             '        low,high=bg["window"]\n'
             '        env["BACKGROUND"]=(bg["overlapC"].copy(),low,high,int(bg["modes"]))\n')
    repl="        injected+="+repr(patch)+"\n"+where+"\n        s=once(s,"+repr(point)+","+repr(loading+point)+")"
    return cg.once(code,where,repl)


def geometry(cg,options,background,nest,ancestor,bounds):
    group(options.overlap,background)
    options.background=background
    padding=nest.proof_padding(bounds) if bounds is not None else None
    env=dict(cg.__dict__)
    exec(compile(geometry_source(cg,padding),__file__,"exec"),env)
    out=env["whole_bridge"](options)
    out.update(frozenSpatialCorrectionSHA=digest(background),fullPhysicalGroupSHA=digest(options.overlap),
               fourthGroupConsumerSHA=digest(__file__),exact_nest_ancestor=digest(ancestor) if ancestor else None,
               rational_minus_rounded_jet_bounds=bounds,additional_coordinate_padding=padding)
    options.out.write_text(json.dumps(out,indent=2)+"\n")
    return out


def install_quadrature(step):
    """Include the compact frozen group's material knots in all signed numerical integrals."""
    if getattr(step,"full_group_quadrature_installed",False):
        return
    def knots(field):
        info=getattr(field,"background_group",None)
        return [] if info is None else np.linspace(*info[0],len(info[2])+2)
    def augmented(fn,original,replacement):
        source=inspect.getsource(fn)
        if source.count(original)!=1:
            raise ValueError("A physical quadrature partition changed")
        space=dict(fn.__globals__,fourth_knots=knots)
        exec(compile(source.replace(original,replacement),__file__,"exec"),space)
        return space[fn.__name__]
    moment=step.canon.Moment
    moment.__init__=augmented_method(moment.__init__,knots)
    prior_load=step.shape.load_reference
    def reference():
        ref=prior_load()
        ref.nodes=augmented(ref.nodes,"edges=np.unique(k);","k.extend(fourth_knots(F));edges=np.unique(k);")
        return ref
    step.shape.load_reference=reference
    step.marks.quadrature=augmented(step.marks.quadrature,"edges = np.unique(edges)","edges.extend(fourth_knots(field))\n    edges = np.unique(edges)")
    step.marks.diagnostic.__globals__["quadrature"]=step.marks.quadrature
    step.full_group_quadrature_installed=True


def augmented_method(fn,knots):
    import textwrap
    source=textwrap.dedent(inspect.getsource(fn))
    original="k=np.unique(kk);"
    if source.count(original)!=1:
        raise ValueError("The physical scalar quadrature partition changed")
    space=dict(fn.__globals__,fourth_knots=knots)
    exec(compile(source.replace(original,"kk.extend(fourth_knots(F));"+original),__file__,"exec"),space)
    return space[fn.__name__]
