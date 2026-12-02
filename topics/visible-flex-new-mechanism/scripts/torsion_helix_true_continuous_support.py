"""Directed continuum diameter and all auxiliary contact caps on a verified closed Frenet ribbon."""
import argparse
import base64
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import time
import numpy as np
from flint import arb,ctx
from torsion_helix_certified_closed_frenet_ribbon import Data,Integrator,TrueCurve,fold,exact,ball,ONE,cubic
from torsion_helix_true_band_minimax import ScientificCheckpoint,json_safe


def restore(spec,summary):
    if sha256(Path(spec).read_bytes()).hexdigest()!=summary['spec_NPZ_sha256']:
        raise ArithmeticError('The certified parameter box does not address the supplied Hermite specification')
    data=Data.__new__(Data)
    with np.load(spec,allow_pickle=False) as d:
        data.values=d['values'];data.slopes=d['slopes']
        data.N=int(d['knots_denominator']);data.h=Q.from_float(float(d['quarter_length']))
    if Q(summary['quarter_length'])!=data.h:raise ArithmeticError('Mismatched physical quarter length')
    vals=[[Q.from_float(float(x)) for x in row] for row in data.values]
    der=[[Q.from_float(float(x)) for x in row] for row in data.slopes]
    data.pieces=[tuple(tuple(cubic(vals[i][k],vals[i+1][k],der[i][k],der[i+1][k],Q(1,data.N)))
                    for k in range(4)) for i in range(data.N)]
    root=summary['root'];ids=summary['corrector_columns'];eps=arb(root['box_radius'])
    box=[exact(Q.from_float(float(x)))+ONE*eps for x in root['centers']]
    if not summary['true_band_embedding']['embedded_ribbon_proved']:
        raise ArithmeticError('The supplied root return did not establish band embedding')
    return data,ids,box


def curve_bounds(data,ids,box,r,w):
    K=arb(0);Kp=arb(0)
    for p in set(data.pieces):
        c=[exact(p[0][j])+sum(v*exact(p[k+1][j]) for k,v in zip(ids,box)) for j in range(4)]
        # Cubic polynomial and derivative Bernstein hulls on the unit interval.
        bez=[c[0],c[0]+c[1]/3,c[0]+2*c[1]/3+c[2]/3,sum(c)]
        K=K.max(max(b.abs_upper() for b in bez))
        bder=[c[1],c[1]+c[2],c[1]+2*c[2]+3*c[3]]
        Kp=Kp.max(max(v.abs_upper() for v in bder)*data.N/exact(data.h))
    d=(1+w*w).sqrt()
    Ns=(1+K*K).sqrt();Nss=Kp+K*K+1+w*K;Nuu=1+3*w+2*w*w
    return dict(K=K,Kp=Kp,Ns=Ns,Nss=Nss,Nuu=Nuu,Cs=d+r*Ns,Cu=1+r,
                Css=K*d+w+r*Nss,Cuu=r*Nuu)


def maxcorners(a,b):
    delta=np.maximum(abs(a[0]-b[1]),abs(a[1]-b[0]))
    return int(delta@delta)


class Boxes:
    def __init__(self,points,indices,leaf):
        self.pts=points;self.ids=indices
        cloud=points[indices];self.box=(cloud.min(axis=0),cloud.max(axis=0))
        self.width=int(np.max(self.box[1]-self.box[0]));self.kids=None
        if len(indices)>leaf:
            ax=int(np.argmax(self.box[1]-self.box[0]));k=len(indices)//2
            num=np.argpartition(cloud[:,ax],k)
            self.kids=[Boxes(points,indices[num[:k]],leaf),Boxes(points,indices[num[k:]],leaf)]


def diameter(p):
    S=Boxes(p,np.arange(len(p)),36);best=0;pair=None;leaves=0;prune=0
    for i in range(3):
        u,v=int(np.argmin(p[:,i])),int(np.argmax(p[:,i]));d=p[u]-p[v]
        if d@d>best:best=int(d@d);pair=(u,v)
    def visit(A,B,hi):
        nonlocal best,pair,leaves,prune
        if hi<=best:prune+=1;return
        if A.kids is None and B.kids is None:
            a=A.ids;b=B.ids;d=p[a,None]-p[b][None]
            ds=np.sum(d*d,axis=2);i,j=np.unravel_index(ds.argmax(),ds.shape);leaves+=1
            if ds[i,j]>best:best=int(ds[i,j]);pair=(int(a[i]),int(b[j]))
            return
        if A is B:
            c,d=A.kids;cases=[(c,c),(c,d),(d,d)]
        elif A.kids is not None and (B.kids is None or A.width>=B.width):
            cases=[(v,B) for v in A.kids]
        else:cases=[(A,v) for v in B.kids]
        cases=[(maxcorners(v.box,w.box),v,w) for v,w in cases]
        for k,v,w in sorted(cases,key=lambda z:z[0],reverse=True):visit(v,w,k)
    visit(S,S,maxcorners(S.box,S.box))
    return best,pair,dict(evaluated_leaf_pairs=leaves,pruned_box_pairs=prune)


def integer_cloud(curve,ns,nu,w,r,S):
    pts=[];norm=[];e1=arb(0);en=arb(0)
    scale=arb(S)
    us=[exact(-w+2*w*j/(nu-1)) for j in range(nu)]
    inv=[1/(1+u*u).sqrt() for u in us]
    for i in range(ns):
        p,T,N,B=curve.frame(Q(4*i,ns))
        for u,R in zip(us,inv):
            n=[(N[k]+u*T[k])*R for k in range(3)]
            c=[p[k]+u*B[k]-r*n[k] for k in range(3)]
            a=[int(round(float(x.mid())*S)) for x in c];b=[int(round(float(x.mid())*S)) for x in n]
            for x,q in zip(c,a):e1=e1.max((x-arb(q)/scale).abs_upper())
            for x,q in zip(n,b):en=en.max((x-arb(q)/scale).abs_upper())
            pts.append(a);norm.append(b)
    return np.array(pts,np.int64),np.array(norm,np.int64),arb(3).sqrt()*e1,arb(3).sqrt()*en


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--hermite-spec',required=True);ap.add_argument('--certified-core-return',required=True)
    ap.add_argument('--finite-skin-archive',required=True);ap.add_argument('--ns',type=int,default=4096)
    ap.add_argument('--nu',type=int,default=11);ap.add_argument('--order',type=int,default=25)
    ap.add_argument('--precision',type=int,default=144);ap.add_argument('--grid-bits',type=int,default=27)
    ap.add_argument('--save-continuous-cloud',help='Save addressed integer generators and dyadic Euclidean error bounds as a standalone NPZ')
    ap.add_argument('--checkpoint-file',default='directed_continuum_support.jsonl')
    o=ap.parse_args();cp=ScientificCheckpoint(o.checkpoint_file);start=time.perf_counter_ns()
    try:
        ctx.prec=o.precision
        if min(o.ns,o.nu)<3 or not 12<=o.grid_bits<=28:raise ValueError('Invalid exact-integer node grid')
        ret=json.loads(Path(o.certified_core_return).read_text())
        original_spec=Path(o.hermite_spec).read_bytes()
        spec_hash=sha256(original_spec).hexdigest()
        if spec_hash!=ret['spec_NPZ_sha256']:raise ArithmeticError('Unaddressed source specification')
        # Persist exactly the original compressed NPZ bytes, including every
        # dyadic field and its shape, without regenerating any scientific input.
        print('TRUE_HERMITE_EXACT_STATE '+json.dumps(dict(format='numpy-npz-base64',sha256=spec_hash,
            byte_count=len(original_spec),data=base64.b64encode(original_spec).decode('ascii')),separators=(',',':')),flush=True)
        data,ids,box=restore(o.hermite_spec,ret);it=Integrator(data,o.order)
        query={fold(Q(4*i,o.ns))[1] for i in range(o.ns)}
        M,_,mapping,_=it.run(box,ids,False,query)
        curve=TrueCurve(M,mapping);width=Q(3,200);rQ=Q.from_float(.27872);r=exact(rQ);w=exact(width)
        with np.load(o.finite_skin_archive,allow_pickle=False) as d:
            n0=int(d['original_site_count']);extra=d['centers'][n0:];sizes=d['squared_radii'][n0:]
        if len(extra)!=12 or len(sizes)!=12:raise ArithmeticError('Use the actual twelve-auxiliary-center finite skin')
        if any(Q.from_float(float(v))>rQ*rQ for v in sizes):raise ArithmeticError('An auxiliary radius exceeds the support radius')
        b=curve_bounds(data,ids,box,r,w);ds=exact(4*data.h/o.ns);du=2*w/(o.nu-1)
        interp=(b['Css']*ds*ds+b['Cuu']*du*du)/8
        cp.save('true_curve_uniform_bilinear_center_enclosure',dict(ns=o.ns,nu=o.nu,curvature=ball(b['K']),
             curvature_derivative=ball(b['Kp']),center_interpolation=ball(interp)))
        S=1<<o.grid_bits;c,n,ec,en=integer_cloud(curve,o.ns,o.nu,width,r,S)
        if o.save_continuous_cloud:
            # Each rational upper is rounded up from an Arb upper endpoint.
            qbits=48;den=1<<qbits
            def ceil_bound(v):
                return int((v.abs_upper()*den).upper().ceil().fmpz())
            path=Path(o.save_continuous_cloud);path.parent.mkdir(parents=True,exist_ok=True)
            with path.open('wb') as stream:
                np.savez_compressed(stream,centers_grid=c,normals_grid=n,ns=np.int64(o.ns),nu=np.int64(o.nu),
                    grid_denominator=np.int64(S),error_denominator=np.int64(den),
                    center_node_error_numerator=np.int64(ceil_bound(ec)),normal_node_error_numerator=np.int64(ceil_bound(en)),
                    center_panel_error_numerator=np.int64(ceil_bound(interp)),
                    center_ss_numerator=np.int64(ceil_bound(b['Css'])),center_uu_numerator=np.int64(ceil_bound(b['Cuu'])),
                    quarter_length=np.float64(data.h),halfwidth_fraction=np.array([width.numerator,width.denominator],np.int64),
                    support_radius=np.float64(rQ),auxiliary_centers=extra,auxiliary_q2=sizes,
                    core_spec_sha256=np.array(sha256(Path(o.hermite_spec).read_bytes()).hexdigest()),
                    core_summary_sha256=np.array(sha256(Path(o.certified_core_return).read_bytes()).hexdigest()),
                    finite_input_sha256=np.array(sha256(Path(o.finite_skin_archive).read_bytes()).hexdigest()))
            cp.save('addressed_continuous_integer_ribbon_cloud',dict(file=path.name,sha256=sha256(path.read_bytes()).hexdigest(),
                ns=o.ns,nu=o.nu,grid_denominator=S,error_denominator=den,
                center_node_error_numerator=ceil_bound(ec),normal_node_error_numerator=ceil_bound(en),
                center_panel_error_numerator=ceil_bound(interp)))
        zi=np.rint(extra*S).astype(np.int64)
        ez=arb(0)
        for row,g in zip(extra,zi):
            err=sum((exact(Q.from_float(float(x)))-arb(int(q))/S)**2 for x,q in zip(row,g)).sqrt()
            ez=ez.max(err.abs_upper())
        p=np.vstack((c,zi))
        range1=int(np.max(np.ptp(p,axis=0)))
        maxn=int(np.max(abs(n)))
        if max(3*range1**2,3*range1*maxn)>=2**63-1:
            raise ArithmeticError('Integer inner-product length guard failed')
        ds2,pair,search=diameter(p)
        d0=arb(ds2).sqrt()/S
        max_label_error=ec.max(ez)
        # Every bilinear element is a convex combination of its corner points.
        Dhi=d0+2*(max_label_error+interp)+2*r
        source_Dlo=None
        if max(pair)<len(c):source_Dlo=d0-2*ec+2*r
        mat=min(Q(v['exact_dyadic_lower']) for v in ret['ribbon_material'].values())
        cert=bool(exact(mat)>3*Dhi/10)
        qden=1<<44
        def down(v):return str(Q(int((v.lower()*qden).lower().floor().fmpz()),qden))
        def up(v):return str(Q(int((v.upper()*qden).upper().ceil().fmpz()),qden))
        cp.save('true_continuous_center_hull_diameter_and_material_threshold',dict(
             node_pair=pair,node_diameter_squared_integer=str(ds2),grid_bits=o.grid_bits,coordinate_rad=ball(ec),
             normal_rad=ball(en),original_aux_roundoff_rad=ball(ez),continuous_D_upper=ball(Dhi),
             sampled_original_two_ball_D_lower=ball(source_Dlo) if source_Dlo is not None else None,
             exact_material_witness=str(mat),both_closed_carrier_material_D_compatible=cert,search=search))
        # For the exact cap as a function of labels use per-variable second
        # derivatives. Since n.c_s=n.c_u=0, differentiating once cancels that term.
        far=d0+2*(max_label_error+interp)
        Hss=b['Cs']**2+far*b['Css']+2*r*(far*b['Nss']+b['Ns']*b['Cs'])
        Huu=b['Cu']**2+far*b['Cuu']+2*r*(far*b['Nuu']+b['Cu'])
        gc=(Hss*ds*ds+Huu*du*du)/8
        delta=ec+ez
        nodeerr=.5*(2*far*delta+delta**2)+2*r*(en*far+(1+en)*delta)
        allcaps=[]
        for j,v in enumerate(zi):
            diff=v-c;dd=np.sum(diff*diff,axis=1);dn=np.sum(diff*n,axis=1)
            # Exact comparison on the integer lattice, including the dyadic r.
            nom,den=rQ.numerator,rQ.denominator
            val,index=min((den*int(d)-4*nom*int(a),i) for i,(d,a) in enumerate(zip(dd,dn)))
            gridcap=r*r+exact(Q(val,2*den*S*S))
            old=exact(Q.from_float(float(sizes[j])))
            lo=gridcap-nodeerr-gc;hi=gridcap+nodeerr
            row=dict(site=n0+j,minimum_grid_label=[index//o.nu,index%o.nu],current_q2=ball(old),
                 certified_q2_floor=down(lo),certified_q2_ceiling=up(hi),true_admissible_q2_lower=ball(lo),true_admissible_q2_upper=ball(hi),
                 uniform_jet_slack_lower=ball(lo-old),one_label_slack_upper=ball(hi-old),
                 compatible=bool(lo>=old),incompatible=bool(hi<old))
            cp.save('directed_every_label_cap_for_one_actual_auxiliary_site',row);allcaps.append(row)
        result=dict(ns=o.ns,nu=o.nu,D_upper=ball(Dhi),exact_D_upper=up(Dhi),
              D_lower_from_true_marks=ball(source_Dlo) if source_Dlo is not None else None,
              material_witness=str(mat),material_margin=ball(exact(mat)-3*Dhi/10),
              material_ratio_certified_on_any_carrier_with_this_D_bound=cert,
              auxiliary_caps=allcaps,uniform_cap_interpolation_tail=ball(gc),node_cap_tail=ball(nodeerr),
              source_sha256={str(k):sha256(Path(k).read_bytes()).hexdigest() for k in
                    [o.hermite_spec,o.certified_core_return,o.finite_skin_archive]},
              science_ns=time.perf_counter_ns()-start,
              scope='All true center labels and twelve actual auxiliary weights. Original-to-original two-label contacts, continuous envelope reach, smoothing and the closed material flow are separate.')
        print(json.dumps(json_safe(result),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close();print('TRUE_CONTINUOUS_SUPPORT_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    main()
