"""Gate a changed compact preconditioner with same-state original-span evidence."""
import re

RULE=dict(angular_rule="cell_gauss",angular_cells=64,angular_order=4,radial_common_n=48,peak_n_angle=512)
HASH=re.compile(r"[0-9a-f]{64}")


def check_event(event,cfg):
    p=event.get("provenance",{})
    physical=event.get("fold_final_readback",{})
    quadrature=physical.get("native_quadrature_identity")
    if (event.get("native_quadrature")!=RULE or not HASH.fullmatch(quadrature or "") or
            p.get("control_signature")!="polar_caps/cap1024/ring1024" or not p.get("input_sha256")):
        return False,"missing common physical integration, body, source or control identity"
    reference=p.get("native_fixed_reference",{})
    if reference.get("native_quadrature_identity")!=quadrature or not reference.get("id"):
        return False,"missing original-span natural-A reference metric"
    rows=event.get("conditioned_evaluations",[])
    if not rows:
        return False,"missing original-span equilibrated fields"
    known=set()
    href=event.get("positive_scale_h_mm")
    if href is not None and (not 0<href<float("inf") or
            event.get("recovery_window",{}).get("parent",{}).get("h_mm")!=href):
        return False,"the positive thickness scale does not identify the recovered parent field"
    for row in rows:
        tol=cfg["stationarity_tolerance"]*(min(1.,(row["h_mm"]/href)**1.5) if href else 1.)
        if href and row.get("native_tolerance")!=tol:
            return False,"the reported section tolerance does not match its thickness"
        qa=row.get("native_reference_audit",{})
        inertia=row.get("section_inertia",{})
        hs=qa.get("state_sha256","")
        if (not HASH.fullmatch(hs) or row.get("native_tangent_state_sha256")!=hs
                or qa.get("native_quadrature_identity")!=quadrature or qa.get("metric_id")!=reference["id"]
                or row.get("native_quadrature_identity")!=quadrature or row.get("energy_and_tangent")!="original_span"
                or qa.get("h_mm")!=row.get("h_mm") or not row.get("native_stationarity_pass")
                or not (0<=qa.get("dual",float("inf"))<=tol)
                or not (0<=row.get("projected_residual",float("inf"))<=tol)
                or not inertia.get("full_inertia_checked") or inertia.get("negative")!=0 or inertia.get("near_zero")!=0):
            return False,"missing same-state positive original Hessian or either original-gradient dual residual"
        known.add(hs)
    final=[event.get("state",{})]+[p.get("state",{}) for p in event.get("verified_pair",[])]
    if len(final)!=3 or not all(v.get("sha256") in known for v in final):
        return False,"the native audits do not cover the fold and both opposite-stability roots"
    return True,"every equilibrium carries both dual norms and the same-state native tangent"


def comparable_native_events(a,b,cfg):
    x,y=a["mesh"],b["mesh"]
    if (len(x)<6 or len(y)<6 or min(x[:2])<1 or y[0]<x[0] or y[1]<x[1]
            or y[0]%x[0] or y[1]%x[1] or not y[5]==x[5]==24
            or not a.get("frame")==b.get("frame")=="polar_caps"):
        return False,"positive aligned resolution counters with common F24 enrichment and polar frame are required"
    if x[:2]!=y[:2]:
        # The polar first-harmonic radial basis changes support under refinement.
        # The interior periodic cubic angular basis cannot exactly reproduce
        # those trig fields after knot insertion. These level counters alone
        # do not establish equality of the three-dimensional fields. A separate
        # observational comparison needs actual six-jet transfer evidence.
        return False,"polar cubic spaces at different levels are not proven nested; independently audit field transfer and compare physical observations"
    if a.get("provenance",{}).get("input_sha256")!=b.get("provenance",{}).get("input_sha256"):
        return False,"original geometry input digests differ"
    for event in (a,b):
        ok,why=check_event(event,cfg)
        if not ok:
            return False,why
    if a["fold_final_readback"]["native_quadrature_identity"]!=b["fold_final_readback"]["native_quadrature_identity"]:
        return False,"positive-weight integration nodes or weights differ across levels"
    return True,"two certified original-span same-state events"
