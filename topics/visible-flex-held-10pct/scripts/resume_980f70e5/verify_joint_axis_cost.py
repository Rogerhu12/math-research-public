"""Verify the exact joint slope/C0 control costs by rational primal and dual signed faces."""
import argparse
from fractions import Fraction as F
from itertools import product
import json
import math
from pathlib import Path
import numpy as np
from verify_rim_box import sha, solve


def bounds(value):
    return [math.nextafter(float(value),-math.inf),math.nextafter(float(value),math.inf)]


def optimum(A,b,g,G,face,axis_intervals):
    n=len(g);m=len(b)
    assert len(face)==n and set(face)<={-1,0,1}
    free=[j for j,sgn in enumerate(face) if not sgn]
    assert len(free)==m-1
    M=[[row[j] for j in free]+[sum(v*s for v,s in zip(row,face,strict=True))] for row in A]
    y=solve(zip(*M,strict=True),[F(0)]*(m-1)+[F(1)])
    adj=[sum(v*row[j] for row,v in zip(A,y,strict=True)) for j in range(n)]
    assert sum(map(abs,adj))==1 and all(not q or q*s>0 for q,s in zip(adj,face,strict=True))

    def check(rhs):
        v=solve(M,[-q for q in rhs]);t=v[-1]
        x=[t*s for s in face]
        for j,c in zip(free,v[:-1],strict=True):x[j]=c
        assert t>0 and max(map(abs,x))==t
        assert all(sum(u*z for u,z in zip(row,x,strict=True))==-q for row,q in zip(A,rhs,strict=True))
        assert -sum(q*w for q,w in zip(rhs,y,strict=True))==t
        Gnew=G+sum(c*w for c,w in zip(x,g,strict=True))
        assert Gnew>G>F('.2990')
        return t,Gnew

    t,Gnew=check(b)
    # The right side varies affinely and the dual is unchanged. The verified
    # corner primals extend by convex combination to every point in this box.
    corners=[check(b[:-2]+list(pair)) for pair in product(*axis_intervals)]
    return dict(norm_rational=str(t),norm_interval=bounds(t),G_rational=str(Gnew),G_interval=bounds(Gnew),
                dual_l1=1,exact_gap=0,free_columns=free,
                center_interval_norm=[bounds(min(v[0] for v in corners))[0],bounds(max(v[0] for v in corners))[1]],
                center_interval_G_lower=bounds(min(v[1] for v in corners))[0])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('columns','first','readback','scales','faces','out'):p.add_argument('--'+name,required=True,type=Path)
    a=p.parse_args();load=lambda q:json.loads(q.read_bytes())
    cert,first,actual,scale=map(load,(a.faces,a.first,a.readback,a.scales))
    col=a.columns/'macro-columns.npz';rc=a.columns/'receipt.json';r=load(rc)
    assert sha(rc)==cert['source_column_receipt']==first['sources']['columns_receipt']
    assert sha(col)==cert['source_packet']==first['sources']['macro_columns']==r['guard_and_column_packet']==scale['source_columns']
    assert sha(a.first)==cert['source_original_axes']==actual['initial_rows_sha256']
    assert sha(a.readback)==cert['source_readback'] and sha(a.scales)==cert['source_scales']
    assert actual['field']==cert['field']==first['sources']['field']==scale['source_field']==r['field']
    assert actual['metric']==cert['metric']==r['metric']==first['metric']==scale['source_metric']
    assert actual['true_cut']==r['true_cut']==first['true_cut'] and actual['native_root']==r['native_root']
    assert actual['node_tangents']==r['nodal_tangent_file'] and first['actual_outer']==r['actual_outer']
    assert actual['angles']==first['angles']==['0','pi/2'] and actual['column_order']==first['column_order']
    assert actual['center']==first['center'] and actual['center_intervals']==first['center_intervals']
    sc=[F(float.fromhex(s)) for s in scale['control_scales_hex']]
    assert len(sc)==45 and min(sc)>0
    G=F(r['actual_G'])
    with np.load(col) as z:
        assert z['field'].item()==r['field'] and z['metric'].item()==r['metric'] and z['nonlinear_deep'].item()
        assert z['inner_boundary'].item()==r['true_cut'] and len(z['physical_H'])==32
        A=[];b=[];g=[F(0)]*13+[F(u)*w for u,w in zip(z['support_gap_height_jacobian'],sc[13:],strict=True)]
        for j in (64,*range(32)):
            row=[-F(v) for v in z['columns'][j]]+[F(v)-F(u) for v,u in zip(z['actual_shoulder_jacobian'][j],z['Jphysical'][j],strict=True)]
            A.append([u*w for u,w in zip(row,sc,strict=True)])
            b.append(F(z['actual_shoulder_values'][j])-F(z['value'][j]))
    B=[[F(v)*w for v,w in zip(row,sc,strict=True)] for row in actual['rows']]
    c=list(map(F,actual['center']))
    box=[[F(lo),F(hi)] for lo,hi in actual['center_intervals']]
    assert len(B)==len(c)==len(box)==2 and all(lo<=v<=hi for (lo,hi),v in zip(box,c,strict=True))
    result={}
    for k in (0,5,33):
        result[str(k)]=optimum(A[:k]+B,b[:k]+c,g,G,cert['faces'][str(k)],box)
    out=dict(field=r['field'],metric=r['metric'],native_root=r['native_root'],true_cut=r['true_cut'],source_faces=sha(a.faces),
             source_readback=sha(a.readback),source_column_packet=sha(col),source_scales=sha(a.scales),
             source_witness_rational=str(G),cases=result,
             scope='Exact solutions for the finite stored axis response and physical slope rows. The center interval check varies only the two axis values; higher-order geometry and derivative errors have independent obligations.')
    a.out.write_text(json.dumps(out,indent=2)+'\n')
    print([(k,res['norm_interval'],res['G_interval'],res['center_interval_norm']) for k,res in result.items()],flush=True)

if __name__=='__main__':main()
