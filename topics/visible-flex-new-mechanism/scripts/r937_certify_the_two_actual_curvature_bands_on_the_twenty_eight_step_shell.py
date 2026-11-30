"""Price short-path and curvature consequences of true ordered-pair violations on the two certified failing bands after twenty-eight physical steps."""
import argparse,json
import numpy as np
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace

from r894_certified_mass_energy_on_registered_tangent_boxes import PI
from r937_restore_the_true_limiting_radius_descent_return import restore
from r937_first_derivative_boxes_for_the_actual_twenty_cartesian_steps import FirstBoxes
from r937_seek_and_certify_curvature_and_ordered_pairs_of_the_six_step_shape import replay_pair,replay_curvature,TAU2
from r937_transfer_the_swept_geometric_margins_to_seven_accepted_steps import checked,member
from r937_repair_the_actual_bvp_contact_and_curvature import put


def cover(model,start,end,p,r2):
    lo,hi=sorted((start,end));edges=sorted({lo,hi}|{z for z in model.edges if lo<z<hi})
    # A successful U²<r² is stronger than U<=pi*r/2. No rounded value of pi is needed.
    pieces=[(a,b,0) for a,b in zip(edges[:-1],edges[1:],strict=True)]
    checked_count=0
    for level in range(8):
        upper=Q(0);err=[];records=[];children=[]
        for a,b,d in pieces:
            try:
                du,_=model.field(a,b,p,p);bound=(b-a)*sum(x.sq() for x in du).sqrt().hi
                upper+=bound;records.append([str(a),str(b),str(bound)])
            except ArithmeticError as exc:err.append([str(a),str(b),str(exc)])
            checked_count+=1;m=(a+b)/2;children.extend(((a,m,d+1),(m,b,d+1)))
        if not err and upper**2<r2:break
        if level<7:pieces=children
    return dict(start=str(lo),end=str(hi),turn=str(p),total_length_upper=None if err else str(upper),
        ordered_cover=records,unbounded=err,evaluations=checked_count,
        length_strictly_less_than_hard_radius=not err and upper**2<r2)


class ExactStage:
    def __init__(self,W,n):self.base=W.parent;self.additions=W.direct[:n]
    def directed(self,t,p):
        y=[list(v) for v in self.base.directed(t,p)]
        for inc in self.additions:inc.add(y,t,p)
        return y


def search_at_real_points(W,n,witnesses):
    surface=W.parent.registered if n==0 else W.extra[n-1]
    field=ExactStage(W,n);source=witnesses[0]
    ta,tb=sorted(map(Q,(source['source'][0],source['target'][0])))
    angles=sorted({Q(v['source'][1])+Q(j,1024) for v in witnesses for j in range(-6,7)})
    radial=[ta+(tb-ta)*Q(j,96) for j in range(-48,145)]
    candidates=[]
    for p in angles:
        ts=np.array(radial,float);y=surface.field(ts,np.full(len(ts),2*np.pi*float(p)))
        T=y[:,1:3];g=T@T.swapaxes(1,2);normal=np.cross(T[:,0],T[:,1])
        normal/=np.linalg.norm(normal,axis=1)[:,None]
        II=np.einsum('nijk,nk->nij',y[:,[3,4,4,5]].reshape(-1,2,2,3),normal)
        L=np.linalg.cholesky(g);b=np.linalg.solve(L,II);b=np.linalg.solve(L,b.swapaxes(1,2)).swapaxes(1,2)
        vals,V=np.linalg.eigh((b+b.swapaxes(1,2))/2);v=np.linalg.solve(L.swapaxes(1,2),V)
        i,j=np.unravel_index(np.argmax(abs(vals)),vals.shape)
        candidates.append((float(abs(vals[i,j])),radial[i],p,v[i,:,j]))
    accepted=[];fail=[];near=[]
    for val,t,p,d in sorted(candidates,key=lambda row:-row[0]):
        if any(abs(t-u)<(tb-ta)/16 and abs(p-q)<Q(1,1024) for u,q in near):continue
        near.append((t,p))
        try:
            row=replay_curvature(field,(t,p),d);row['numerical_abs_kappa']=val;accepted.append(row)
        except ArithmeticError as exc:fail.append(dict(label=[str(t),str(p)],unresolved=str(exc)))
        if len(near)>=10:break
    return dict(radial_count=len(radial),angular_count=len(angles),
        fixed_point_certificate=accepted,unresolved=fail,strict_point_obstruction=any(v['reject'] for v in accepted))


def main():
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four','radius_run','radius_sha','out'):
        ap.add_argument(k,type=str if k=='radius_sha' else Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    out=dict(complete=False,radial_bands=[])
    try:
        W=restore(a,a.radius_sha);model=FirstBoxes(W)
        by_band={}
        for v in W.radius_already_tested:
            if not v['reject']:continue
            (s,p),(t,q)=(tuple(map(Q,v[key])) for key in ('source','target'))
            if v['reflected']!=1 or q!=p:continue
            by_band.setdefault(tuple(sorted((s,t))),[]).append(v)
        out.update(source_steps=W.number,source_artifact_sha256=a.radius_sha,positive_source_pairs=sum(map(len,by_band.values())),
                   hard_radius_squared=str(TAU2),strict_principal_curvature_obstruction=False)
        for key,wits in sorted(by_band.items()):
            row=dict(radial_interval=list(map(str,key)),pairs=[])
            out['radial_bands'].append(row)
            row['localized_real_kappa']=search_at_real_points(W,len(W.direct),wits)
            out['strict_principal_curvature_obstruction']|=row['localized_real_kappa']['strict_point_obstruction']
            put(a.out/'summary.json',out)
            for v in wits:
                (s,p),(t,q)=(tuple(map(Q,v[key])) for key in ('source','target'))
                cert=cover(model,s,t,p,TAU2)
                row['pairs'].append(dict(witness=v,path=cert))
                out['strict_principal_curvature_obstruction']|=cert['length_strictly_less_than_hard_radius']
                put(a.out/'summary.json',out)
        out['complete']=True
    except Exception as ex:
        out['error']=type(ex).__name__+': '+str(ex);raise
    finally:
        put(a.out/'summary.json',out)
        print(json.dumps(dict(complete=out['complete'],source_steps=out.get('source_steps'),error=out.get('error'),
              radial_bands=[[b['radial_interval'],[(p['path']['turn'],p['path']['total_length_upper']) for p in b['pairs']],
                  max(b.get('localized_real_kappa',{}).get('fixed_point_certificate',[]),
                      key=lambda k:Q(k['tau2_kappa2'][0]),default=None)] for b in out['radial_bands']],
              strict_principal_curvature_obstruction=out.get('strict_principal_curvature_obstruction')),separators=(',',':')),flush=True)

if __name__=='__main__':main()
