"""Revisit the 414 surviving boxes on the actual physical squared clock."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from math import nextafter, inf
import hashlib
import json
import shutil
import numpy as np
from flint import ctx
import saved_harmonic_squared_clock_enclosure as old
from original_eighth_rectangle_repair import refine
from verified_cardinal_second_differences import verified_second_differences

OUT='full_material_and_time_completion_of_the_cubic_squared_clock_on_the_real_harmonic_torus.json'
EPS=[F(663,2048),F(2659,8192),F(345,1024)]
GRADES=[411643162,12,72,330]

def replace_once(s,a,b):
    if s.count(a)!=1:raise ValueError('different compiled interval source '+a[:60])
    return s.replace(a,b)

def data_file(z,common,rho):
    def export(v):
        q=float(v)
        lo=q if F(q)<=v else nextafter(q,-inf)
        hi=q if F(q)>=v else nextafter(q,inf)
        return f'{lo!r} {hi!r}\n'
    with Path('actual-scalar-Bernstein-and-derivative.txt').open('w') as out:
        for k in range(435):
            a,b=[F(int(n),old.UNIT) for n in z[k:k+2]]
            l,h=old.total_gain(F(k),rho),old.total_gain(F(k+1),rho)
            controls=[common*a*l*l,common*(b*l*l+2*a*l*h)/3,
                      common*(a*h*h+2*b*l*h)/3,common*b*h*h]
            if min(controls)<=0:raise ArithmeticError('nonpositive true squared scale')
            for x in [F(1,3),F(2,5)]:
                expected=common*((1-x)*a+x*b)*((1-x)*l+x*h)**2
                if sum(v*c*(1-x)**(3-i)*x**i for i,(v,c) in enumerate(zip(controls,[1,3,3,1])))!=expected:
                    raise ArithmeticError('different cubic scale')
            for v in controls+[3*(controls[i+1]-controls[i]) for i in range(3)]:out.write(export(v))

def install():
    path=Path('frozen_product_tile.hpp');s=path.read_text();raw=s
    s=replace_once(s,'double weight1,factor;','#include "true_squared_clock_derivative.hpp"\ndouble weight1,factor;')
    a='auto mv=gram(v);array<I,3> ref{},L{},U{},delta{};'
    s=replace_once(s,a,a+'\n    I stretch=clock_bounds(t);for(int j=0;j<3;j++){delta[j]=(stretch-I(1))*mv[j];mv[j]=stretch*mv[j];}')
    path.write_text(s)
    cp=Path('centered_conformal_minors.hpp');s=cp.read_text();centered=s
    s=replace_once(s,'    return z;\n}', '''    if(moving){
        I scale=clock_bounds(t),derivative=clock_derivative(t);
        for(int m=0;m<3;m++){
            for(int k=0;k<3;k++)z.derivative[k][m]=scale*z.derivative[k][m]+(k==2?derivative*z.form[m]:I(0));
            z.form[m]=scale*z.form[m];
        }
    }
    return z;
}''')
    s=replace_once(s,'return gram(two_jets(g,i,j,t,moving));','auto m=gram(two_jets(g,i,j,t,moving));if(moving){I s=clock_bounds(t);for(auto&v:m)v=s*v;}return m;')
    cp.write_text(s)
    jp=Path('joined_metric.cpp');j=jp.read_text();anchor='    rest.open("world/continuous-joined-material-boxes-remaining.txt");'
    jp.write_text(replace_once(j,anchor,anchor+'\n    load_squared_clock();'))
    return [(path,raw),(cp,centered),(jp,j)]

def main():
    ctx.prec=215;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    rep=json.loads((p/old.OUT).read_text());original=json.loads((p/old.SCALE_REPORT).read_text())
    core=json.loads((p/old.CORE_REPORT).read_text());prec=core['cases'][old.MODE];case=original['cases'][old.MODE];idx=case['selected']
    if not(rep['finished'] and original['finished'] and core['finished'] and old.MODE==rep['mode']=='harmonic'
        and rep['source']==old.SCALE_RUN and rep['archive']==old.SCALE_ZIP and rep['choice']==idx==1
        and rep['positive_grade_counts']==GRADES and rep['visits']==823100595 and [F(*v['epsilon']) for v in rep['tests']]==EPS
        and prec['all_435_slabs_complete'] and prec['original_focal_boxes']==265 and prec['unchanged_rolling_slabs']==433
        and (original['source'],original['archive'])==(old.CORE_RUN,old.CORE_ZIP) and prec['endpoints']['valid']
        and F(*prec['selected_core_gain'])==F(1025,1024)):raise ValueError('different physical source or retained graded calculation')
    row=case['candidates'][idx]
    rho=F(1025,1024);common=F(rep['total_squared_scale'])
    with np.load(p/(old.MODE+'-'+old.CORE_PARAMS),allow_pickle=False) as za,np.load(p/(old.MODE+'-true_diameter_and_rolling_scale_selection.npz'),allow_pickle=False) as sc:
        Y=za['controls'];d=int(za['spatial_denominator']);ref=za['reference_controls'];rd=int(za['reference_spatial_denominator'])
        factor=za['log_metric'];fd=int(za['log_metric_denominator']);pr=za['initial_product'];z=sc['squared_scale_numerators']
        digest=hashlib.sha256(Y.tobytes()).hexdigest()
        cap=F(int(sc['diameter_numerator']),int(sc['diameter_denominator']))
        if not(digest==str(za['world_sha256'].item())==str(sc['source_world'].item())==prec['base_control_sha256']==rep['source_world']
            and int(sc['source'])==old.CORE_RUN and str(sc['archive'].item())==old.CORE_ZIP and int(sc['choice'])==idx
            and int(sc['squared_scale_denominator'])==old.UNIT and np.array_equal(sc['clock'],za['clock'])
            and np.array_equal(sc['nodes'],np.arange(436)) and np.array_equal(z,row['squared_scale_numerators'])
            and F(int(za['gain_numerator']),int(za['gain_denominator']))==rho and np.array_equal(za['scale_ramp'],[429,430,432,433])
            and common*F(int(z[0]),old.UNIT)*cap**2==F(rep['initial_diameter_squared_upper']) and row['endpoint']['valid']):
            raise ValueError('different actual harmonic torus, time law or marks')
    w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]))
    data_file(z,common,rho)
    Path('static-log-factor.meta').write_text(f'{factor.shape[0]} {factor.shape[1]} {fd}\n'+' '.join(str(int(v)) for v in factor.ravel())+'\n')
    counts=np.loadtxt(p/'clock-graded-leaves.txt',dtype=np.int64,ndmin=2);tiles=np.loadtxt(p/'clock-original-tile-counts.txt',dtype=np.int64,ndmin=2)
    lines=[v.split() for v in (p/'clock-original-addresses.txt').read_text().splitlines() if v.strip()]
    if counts.shape!=(9797,4) or counts.sum(0).tolist()!=GRADES or tiles.shape!=(9797,5) or set(map(tuple,tiles[:,:2]))!={(i,j) for i in range(97) for j in range(101)} or len(lines)!=414 or len(set(map(tuple,lines)))!=414 or any(len(a)!=12 for a in lines):raise ValueError('original partition missing')
    tally=Counter(tuple(map(int,a[:3])) for a in lines)
    for i,j,_,good,left in tiles:
        if any(counts[101*i+j,g]!=tally[g,i,j] for g in (1,2,3)) or sum(counts[101*i+j,1:])!=left or counts[101*i+j,0]!=good:raise ValueError('incorrect original coordinates')
    if tiles[:,2].sum()!=823100595:raise ValueError("wrong original visits")
    result=dict(finished=False,world=digest,source=49030107666,any_constant_scale_lower=rep['any_constant_scale_lower'],specific_new_world_lower=rep['specific_new_world_lower'],tests=[])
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
            print('true squared scale and derivative on the surviving harmonic torus boxes',test,flush=True)
            if not left:break
    finally:
        for path,content in originals:path.write_text(content)
    result['finished']=True;save()
if __name__=='__main__':
    with verified_second_differences():
        main()
