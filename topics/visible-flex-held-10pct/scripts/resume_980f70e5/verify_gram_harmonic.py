"""Isolate the observed highest slope harmonic in finite Darboux rim rows with rational error enclosures."""
import argparse,hashlib,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from rim_darboux_split import plus,times,product,derivative,at
from verify_earned_rim_ratio import bound_ratio,outward

def sha(f):
    with f.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def read(f):return json.loads(f.read_bytes())
def q(v):return Q(float(v))
def cv(x):return list(map(q,x))

def terms(h,p,r,w):
    c=plus([-4*j*j*v for j,v in enumerate(h)],times(plus(p,[w]),r/(1+w*w)))
    b=plus(derivative(p),times(derivative(h),1/r),-1)
    b2=product(b,b,sines=True)
    lower=c[0]-sum(map(abs,c[1:]));assert lower>0
    return c,b2,lower

def isolate(h,p,true_low,shoulder,r,w,measure_full):
    c,b2,cmin=terms(h,p,r,w);m=len(p)-1;csh,esh,shmin=shoulder
    basis=[[Q(int(j==i)) for i in range(m+1)] for j in range(m+1)]
    columns=[product(c,t)[:m+1] for t in basis]
    G=np.array(columns,dtype=float).T
    a=cv(np.linalg.solve(G,np.asarray(plus(b2[:m+1],true_low),float)))
    ann_e=plus(product(c,a),b2,-1);res=plus(ann_e[:m+1],true_low,-1)
    # A polynomial of cosine degree m has pointwise norm <=sqrt(1+2m) times normalized circular L2.
    # <C v,v> >= cmin <v,v> and ||P_m(C a - b²)-true_low||_2 <= sum |r_j|.
    # All numerical coefficients of a are reinterpreted as exact rationals, and this entire residual is rational.
    assert 1+2*m<=9**2
    error=9*sum(map(abs,c))*sum(map(abs,res))/(cmin*shmin)
    numerator=plus(esh,ann_e,-1)
    value=at(numerator,Q(-1))/at(csh,Q(-1))
    d=dict(axis=[outward(value-error,-1),outward(value+error,1)],error_upper=outward(error,1))
    if measure_full:
        graph=bound_ratio(numerator,csh)
        L=Q(graph['lower'])-error;U=Q(graph['upper'])+error
        d.update(whole_circle=[outward(L,-1),outward(U,1)],ratio_certificate=graph['rational_leaf_digest'],subdivisions=graph['subdivisions'])
    return d,(value-error,value+error)

def main(paid,earned,actual,ratio,out):
    rec=read(paid/'columns/receipt.json');packet=paid/'columns/macro-columns.npz';vsrc=paid/'annulus/field-001.npz'
    assert sha(packet)==rec['guard_and_column_packet'] and sha(vsrc)==rec['field']
    with np.load(packet) as a:
        m=len(a['physical_H']);assert m==32
        pp=list(map(q,[a['value'][2*m],*a['value'][:m]]))
        J=np.c_[a['columns'],a['Jphysical']];J=np.vstack((J[2*m],J[:m]))
        O=cv(np.r_[a['coefficient_origin'],a['physical_H']])
        r,w=q(a['radius']),q(a['background_slope'])
    results=[]
    for case,i in [('half',1),('three-quarters',2),('29-of-32',4)]:
        rim=actual/case/'true-rim.json'; ref=read(rim)['actual'];ctl=read(actual/case/'checkpoint.json'); sh=read(actual/case/'shoulder/dirichlet-001/summary.json')
        assert sha(rim)==ctl['receipts']['true-rim.json'] and ctl['complete']
        actual_ratio=read(ratio/(case+'.json')); assert actual_ratio['paired_receipt']==sha(rim)
        field=earned/'snapshot/annulus'/f'field-{i:03d}.npz'
        assert ref['field']==sha(field)==sh['specification_sha256']==actual_ratio['field'] and ref['physical']==sh['quintic_sha256']==actual_ratio['shoulder_physical']
        with np.load(field) as z:
            h=[Q(0),*cv(z['Hphysical'])];np.testing.assert_array_equal(z['Hphysical'],sh['imposed_height']); assert r==q(z['R']) and w==q(z['W'])
            D=plus(cv(np.r_[z['coefficients'],z['Hphysical']]),O,-1);p=cv(z['slope']);a=cv(z['second'])
        pl=[v+sum(q(row[j])*D[j] for j in range(len(D))) for v,row in zip(pp,J,strict=True)]
        c,b2,cmin=terms(h,p,r,w);capt=plus(product(c,a),b2,-1);low=capt[:m+1]
        sc,sb,smin=terms(h,cv(sh['physical_slope']),r,w);esh=plus(product(sc,cv(sh['physical_second'])),sb,-1)
        actual_signed=at(plus(esh,capt,-1),Q(-1))/at(sc,Q(-1));assert abs(actual_signed)==Q(actual_ratio['ratio']['lower'])==Q(actual_ratio['ratio']['upper'])
        boxes={};intervals={}
        for label,sl in [('all_affine',pl),('only_64_actual',[*pl[:-1],p[-1]]),('only_64_affine',[*p[:-1],pl[-1]])]:
            boxes[label],intervals[label]=isolate(h,sl,low,(sc,esh,smin),r,w,True)
        # Compare signed advances toward the measured extremum. The denominator is signed-negative in these actual cases.
        aL,aU=intervals['all_affine'];tL,tU=intervals['only_64_actual'];assert actual_signed<aL and tU<aL
        portion=(aL-tU)/(aU-actual_signed); complement=(intervals['only_64_affine'][0]-actual_signed)/(aU-actual_signed)
        results.append(dict(case=case,field=sha(field),measured_shoulder=ref['physical'],source_pair=sha(rim),actual_ratio_receipt=sha(ratio/(case+'.json')),
               actual_axis=[outward(actual_signed,-1),outward(actual_signed,1)],whole_circle=actual_ratio['ratio']['outward'],counterfactual=boxes,
               fraction_from_64_alone_lower=outward(portion,-1),fraction_removed_by_reverting_64_lower=outward(complement,-1)))
        print(case,boxes['all_affine']['whole_circle'],boxes['only_64_actual']['whole_circle'],boxes['only_64_affine']['whole_circle'],float(portion),float(complement),flush=True)
    note=dict(source=sha(Path(__file__)),dependencies={name:sha(Path(__import__(name).__file__)) for name in ('rim_darboux_split','verify_earned_rim_ratio','verify_35d_rim')},physical_45=sha(packet),center=sha(vsrc),rows=results,scope='Endpoint counterfactuals preserve the measured annulus P32(Ca-b²) in all 33 rows and the entire observed opposite trace. Only the endpoint annulus slope coefficients are exchanged. These are finite boundary responses, without a claim of nonlinear full annulus realizability.')
    out.write_text(json.dumps(note,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ('paid','earned','actual','ratio','out'):ap.add_argument('--'+name,type=Path,required=True)
    a=ap.parse_args();main(a.paid,a.earned,a.actual,a.ratio,a.out)
