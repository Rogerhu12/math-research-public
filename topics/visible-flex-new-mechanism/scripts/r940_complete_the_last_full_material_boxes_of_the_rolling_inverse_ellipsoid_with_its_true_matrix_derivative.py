"""Revisit the 51 unresolved boxes on the actual continuously changing inverse ellipsoid."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from math import nextafter, inf
import hashlib
import json
import shutil
import numpy as np
from flint import ctx
import saved_inverse_matrix_enclosure as old
from original_eighth_rectangle_repair import refine
from verified_cardinal_second_differences import verified_second_differences

OUT='last_material_boxes_on_the_actual_rolling_inverse_ellipsoid_and_its_fixed_conformal_target.json'
EPS=[F(2659,8192),F(2687,8192),F(1371,4096)]
GRADES=[370698185,4,2,45]

def replace_once(s,a,b):
    if s.count(a)!=1:raise ValueError('different compiled interval source '+a[:60])
    return s.replace(a,b)

def write_derivatives(matrices):
    with Path('actual-inverse-derivative.meta').open('w') as stream:
        for a,b in zip(matrices,matrices[1:]):
            for i,j in old.AXES:
                v=b[i,j]-a[i,j]
                q=float(v);l=q if F(q)<=v else nextafter(q,-inf);h=q if F(q)>=v else nextafter(q,inf)
                stream.write(f'{l!r} {h!r}\n')

def install():
    path=Path('frozen_product_tile.hpp');s=path.read_text();raw=s
    s=replace_once(s,'double weight1,factor;', '#include <tuple>\n#include <map>\n#include "actual_inverse_matrix_bernstein.hpp"\n#include "inverse_derivative_at_the_actual_ellipsoid.hpp"\ndouble weight1,factor;')
    a='auto mv=gram(v);array<I,3> ref{},L{},U{},delta{};'
    s=replace_once(s,a,a+'\n    auto increment=inverse_correction(v,t);for(int j=0;j<3;j++){mv[j]=mv[j]+increment[j];delta[j]=increment[j];}')
    path.write_text(s)
    cp=Path('centered_conformal_minors.hpp');s=cp.read_text();centered=s
    a='    return z;\n}'
    s=replace_once(s,a,'''    if(moving){
        auto R=actual_matrix(t),dotR=actual_matrix_derivative(t,R);
        auto pair=[&](int u,int v,const InvMat&A){return inverse_pair(T[u],T[v],A);};
        for(int m=0;m<3;m++){
            int i=m==2?1:0,j=m==0?0:1;
            z.form[m]=pair(i,j,R);
            for(int k=0;k<3;k++)z.derivative[k][m]=inverse_pair(D[k][i],T[j],R)+inverse_pair(T[i],D[k][j],R)+(k==2?pair(i,j,dotR):I(0));
        }
    }
    return z;
}''')
    a='return gram(two_jets(g,i,j,t,moving));'
    s=replace_once(s,a,'''auto u=two_jets(g,i,j,t,moving);
    if(!moving)return gram(u);
    auto R=actual_matrix(t);
    return {inverse_pair(u[0],u[0],R),inverse_pair(u[0],u[1],R),inverse_pair(u[1],u[1],R)};''')
    cp.write_text(s)
    jp=Path('joined_metric.cpp');j=jp.read_text();anchor='    rest.open("world/continuous-joined-material-boxes-remaining.txt");'
    # Complete_window overwrites code before its first rest.open, so initialize AFTER that line.
    jp.write_text(replace_once(j,anchor,anchor+'\n    load_actual_inverse(); load_actual_derivative();'))
    return [(path,raw),(cp,centered),(jp,j)]

def main():
    ctx.prec=210;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    rep=json.loads((p/old.OUT).read_text());model=old.model
    record=json.loads((p/model.OUT).read_text());base=json.loads((p/model.BOUNDS).read_text())
    if not(rep['finished'] and rep['source']==old.RUN and rep['archive']==old.ZIP and rep['choice']==record['selected']==0
        and rep['full']['positive_grade_counts']==GRADES and rep['full']['visits']==741210278 and not rep['full']['adverse_points']
        and [F(*v['epsilon']) for v in rep['full']['tests']]==EPS and record['trials'][0]['certified_rolling_intervals']==435
        and base['strict_against_parent'] and base['grade_counts']==[11404741,267180583,0,0]):raise ValueError('changed original inverse certificate')
    with np.load(p/model.anchor.PAR,allow_pickle=False) as z,np.load(p/model.PAR,allow_pickle=False) as a:
        Y=z['controls'];d=int(z['spatial_denominator']);ref=z['reference_controls'];rd=int(z['reference_spatial_denominator'])
        factor=z['log_metric'];fd=int(z['log_metric_denominator']);pr=z['initial_product']
        nodes=a['nodes'];coeff=a['coeff'];su=int(a['inverse_scale'])
        digest=hashlib.sha256(Y.tobytes()).hexdigest()
        if not(digest==str(z['world_sha256'].item())==str(a['base_control_sha'].item())==record['world_sha']==base['physical_control']==rep['control_sha']
            and int(a['choice'])==0 and su==16844325 and int(a['unit'])==model.UNIT and np.array_equal(a['clock'],z['clock'])
            and np.array_equal(a['physical_axes'],model.AXES) and np.array_equal(nodes,record['nodes']) and np.array_equal(coeff,record['trials'][0]['coeff'])
            and np.all(coeff>=0) and np.all(2*coeff.sum(1)<=su) and not coeff[[0,-1]].any()):raise ValueError('changed spatial matrix, clock or marked world')
    w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]));matrices,small=old.node_matrices(su,coeff,nodes)
    if [str(v) for v in old.common_floor(small)]!=rep['inverse_eigen_bounds']:raise ValueError('different affine pencil')
    old.data_file(matrices);write_derivatives(matrices)
    Path('static-log-factor.meta').write_text(f'{factor.shape[0]} {factor.shape[1]} {fd}\n'+' '.join(str(int(v)) for v in factor.ravel())+'\n')
    counts=np.loadtxt(p/'inverse-graded-leaves.txt',dtype=np.int64,ndmin=2);tiles=np.loadtxt(p/'inverse-original-tile-counts.txt',dtype=np.int64,ndmin=2)
    lines=[v.split() for v in (p/'inverse-unresolved-graded-boxes.txt').read_text().splitlines() if v.strip()]
    if counts.shape!=(9797,4) or counts.sum(0).tolist()!=GRADES or tiles.shape!=(9797,5) or set(map(tuple,tiles[:,:2]))!={(i,j) for i in range(97) for j in range(101)} or len(lines)!=51 or len(set(map(tuple,lines)))!=51 or any(len(a)!=12 for a in lines):raise ValueError('original partition missing')
    tally=Counter(tuple(map(int,a[:3])) for a in lines)
    for i,j,_,good,left in tiles:
        if any(counts[101*i+j,g]!=tally[g,i,j] for g in (1,2,3)) or sum(counts[101*i+j,1:])!=left or counts[101*i+j,0]!=good:raise ValueError('incorrect original coordinates')
    result=dict(finished=False,world=digest,source=49027416467,tests=[])
    def save():(o/OUT).write_text(json.dumps(result))
    save();originals=install()
    try:
        for grade,e in enumerate(EPS):
            rows=[a[1:] for a in lines if int(a[0])>grade]
            if len(rows)+sum(GRADES[:grade+1])!=sum(GRADES):raise ArithmeticError('wrong complement')
            Path('revisit-scale-cells.txt').write_text(''.join(' '.join(row)+'\n' for row in rows))
            (o/'confirmed-central-violations.txt').unlink(missing_ok=True)
            visits,leaves,left,adverse=refine(o,Y,ref,w,c,e,d,rd)
            test=dict(epsilon=str(e),previous_positive=sum(GRADES[:grade+1]),addresses=len(rows),
                      visits=visits,positive=leaves,left=left,negative=adverse)
            result['tests'].append(test);save()
            for filename in ['continuous-joined-material-tile-counts.txt','continuous-joined-material-boxes-remaining.txt']:
                shutil.copyfile(o/filename,o/(str(grade)+'-'+filename))
            print('actual inverse matrix with its derivative on the raw remainder',test,flush=True)
            if not left:break
    finally:
        for path,content in originals:path.write_text(content)
    result['finished']=True;save()
if __name__=='__main__':
    with verified_second_differences():
        main()
