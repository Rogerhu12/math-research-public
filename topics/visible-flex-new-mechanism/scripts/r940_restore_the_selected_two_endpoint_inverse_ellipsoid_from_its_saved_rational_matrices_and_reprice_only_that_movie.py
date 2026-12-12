"""Restore the already-selected inverse matrices after a scalar JSON encoding failure."""
from fractions import Fraction as F
from pathlib import Path
import json
import shutil
import numpy as np
from flint import ctx
import saved_two_endpoint_inverse_movie as old

JET='true_six_jet_material_corrections_at_directed_hotspots_of_the_three_world_projection.json'
OUT='verified_selected_two_endpoint_inverse_world_and_its_previously_unsaved_finite_spectrum.json'


def main():
    ctx.prec=220
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    proof,phys,direct=old.proof,old.physical,old.direct
    K,d,tau,field,sha,oldnodes,B,ep,kind,W,chart,mat=direct.endpoints_and_source(p)
    nodes,base=direct.make_nodes(oldnodes,B)
    report=json.loads((p/old.OUT).read_text())
    if report['finished'] or report['source']!=old.MATRIX_RUN or report['archive']!=old.MATRIX_ZIP or report['base_world_sha']!=sha:
        raise ValueError('the interrupted report does not correspond to this physical movie')
    parent=json.loads((p/direct.REPORT).read_text())
    cap=F(*parent['trials'][parent['selected']]['endpoint']['D_rational'])
    with np.load(p/old.PAR,allow_pickle=False) as z:
        ic=int(z['choice']);alpha=F(*map(int,z['alpha']));enddiam=F(*map(int,z['diameter']))
        num,den=z['spatial_inverse_numerators'],z['spatial_inverse_denominators']
        A=[phys.unflatten(np.array([F(int(n),int(d)) for n,d in zip(row,div)],dtype=object)) for row,div in zip(num,den)]
        if not (str(z['base_sha'].item())==sha and np.array_equal(z['nodes_in_quarters'],nodes)
                and np.array_equal(z['clock'],tau) and np.array_equal(z['material_field'],field)):
            raise ValueError('different exact inverse-matrix parameter payload')
    row=report['candidates'][ic]
    # The freshly covered first edge and all checked candidate coefficients were saved before the final print failed.
    raw=[phys.unflatten(np.array([F(v) for v in entry],dtype=object)) for entry in row['raw_inverse_matrices']]
    initial=F(row['new_diameter'])
    if enddiam!=initial*alpha or enddiam>F(258686377,100000000) or alpha<=0:
        raise ArithmeticError('the final common scale or diameter does not agree with the saved integers')
    release=not row['initial_transfer']
    recovered,multipliers=proof.correct_nodes(raw,initial,cap,release_initial=release)
    if recovered is None or len(recovered)!=len(A) or not all(np.array_equal(a,b) for a,b in zip(A,recovered)) or row['interior_inverse_multipliers']!=multipliers:
        raise ArithmeticError('the selected spatial matrices do not reconstruct from the certified candidate')
    if release:
        early=list(range((int(nodes[1])+3)//4))
        supported=[F(item['diameter_proxy']) for item in report['early_stronger_old_radii']
                   if item['requested']==early and set(item['positive'])==set(early) and item['remaining']==[0,0]]
        if not supported or max(supported)<F(row['needed_ordinary_cap_on_first_matrix_edge']):
            raise ArithmeticError('the initial stronger rolling claim has no complete certificate')
    cert=phys.law.parent.certified;cert.DEN=d;phys.law.DEN=d
    raw_data=json.loads((p/phys.law.parent.OUT).read_text())
    _,witness=phys.small_witnesses(K,cap,raw_data)
    data=proof.signs.marked_endpoint_data(cert,K[0],K[-1],witness)
    signed=proof.endpoint(data,proof.inverse(A[0]),proof.inverse(A[-1]),initial)
    if not signed['valid'] or signed['signed']!=row['endpoint']['signed'] or signed['image_lower']!=row['endpoint']['image_lower']:
        raise ArithmeticError('the stored endpoint bounds do not refer to the selected pair')
    q=np.vstack([phys.EARLY,phys.law.grid((37,41),.313),phys.law.grid((31,37),.547),
                 phys.law.grid((53,59),.719),phys.law.grid((41,43),.113),
                 phys.law.grid((67,71),.109),phys.law.grid((47,53),.889)])
    times=np.unique(np.r_[nodes/4,np.arange(0,436.,6),np.arange(.25,435.,13),.9998779296875,
                          np.arange(0,436.,3),np.arange(.5,435.,9),np.arange(0,435.01,.5),np.arange(.25,435.,1.)])
    original=[proof.eye()+phys.unflatten(np.array([F(int(v),direct.BASE) for v in a[:6]],dtype=object)) for a in base]
    numeric=[np.asarray(a,float) for a in original]
    chosen=[np.asarray(a,float) for a in A]
    donor,out=direct.blank(),direct.blank()
    for t,T in phys.build_frames(K,d,field,q,W(q),times):
        weights=list(phys.weights(nodes,4*t))
        M=sum(v*numeric[i] for i,v in weights)
        N=np.linalg.inv(sum(v*chosen[i] for i,v in weights))
        for r,P in [(donor,M),(out,N)]:
            ev=np.linalg.eigvalsh(T@P@T.swapaxes(1,2))
            i=int(np.argmin(ev[:,0]));j=int(np.argmax(ev[:,1]))
            direct.append(r,(ev[i,0],ev[j,1],[t,q[i].tolist()],[t,q[j].tolist()]))
    a=float(alpha**2)
    scaled=max(1-a*out['lower'],a*out['upper']-1)
    unrestricted=(donor['upper']-donor['lower'])/(donor['upper']+donor['lower'])
    donor_scale=min(float(F(258686377,100000000)/cap),float(np.sqrt(2/(donor['lower']+donor['upper']))))
    feasible=max(1-donor_scale**2*donor['lower'],donor_scale**2*donor['upper']-1)
    result=dict(finished=True,recovered_choice=ic,alpha=str(alpha),diameter=str(enddiam),rolling_radius=str(enddiam/10),
                signed=signed['signed'],image_lower=str(alpha*F(*signed['image_lower'])),
                scaled_lower=a*out['lower'],scaled_upper=a*out['upper'],finite_peak=float(scaled),
                beats_best_feasible_donor=bool(scaled<feasible-1.e-9),
                beats_best_unrestricted_donor=bool(scaled<unrestricted-1.e-9),
                donor_feasible=float(feasible),donor_unrestricted=float(unrestricted),strong_initial=bool(release))
    jet=json.loads((p/JET).read_text())
    if not jet['finished'] or jet['selected']!=5:
        raise ValueError('different retained metric-jet surface')
    j=jet['candidates'][5]
    result['jet']=dict(parent=jet['baseline'],repaired=j['spectrum'],endpoint=j['endpoint'],
                       initial_scale=j['initial_scale'],changed_nodes=j['changed_nodes'],order=j['order'])
    print('retained jet price on identical material sites',jet['baseline'],j['spectrum'],j['endpoint'],j['initial_scale'],flush=True)
    print('recovered signed endpoint ellipsoid and full rolling radius',result['recovered_choice'],result['alpha'],
          float(enddiam),signed['signed'],result['finite_peak'],result['donor_unrestricted'],result['donor_feasible'],flush=True)
    (o/OUT).write_text(json.dumps(result,default=lambda z:z.item()))
    shutil.copyfile(p/old.PAR,o/old.PAR)

if __name__=='__main__':main()
