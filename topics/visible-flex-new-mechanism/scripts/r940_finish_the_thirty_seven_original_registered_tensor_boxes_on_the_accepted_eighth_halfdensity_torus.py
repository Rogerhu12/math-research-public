"""Complete only the undecided material-time regions on the eighth verified half-density torus."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json
import hashlib
import shutil
import numpy as np
from old_eighth_halfdensity_window import OUT as INPUT,PAR,OLD,RUN as BASE_RUN,ZIP as BASE_ZIP,DONOR
from exact_product_metric_window import complete_window
from verified_cardinal_second_differences import verified_second_differences

OUT='continuation_of_the_thirty_seven_actual_halfdensity_eight_spectral_boxes.json'
RUN=49000151097
ZIP='35f78b9eed28da6bc1c3f383e1f848e3da6645378fa351230f24fcb5bf72262e'

def refine(o,Y,ref,w,c,threshold,den,rd):
    source=Path('joined_metric.cpp');whole=source.read_text()
    q=whole.replace('c.visits>=350000','c.visits>=800000').replace('if(t.level>=42)','if(t.level>=48)')
    start=q.index('    ofstream log("world/continuous-joined-material-tile-counts.txt")');end=q.index('    Count total;',start)
    q=q[:start]+'''
    ifstream records("revisit-scale-cells.txt");vector<vector<Tile>> cells(nx*ny);
    int i0,j0;Tile r0;
    while(records>>i0>>j0>>r0.x0>>r0.x1>>r0.y0>>r0.y1>>r0.k0>>r0.k1>>r0.level>>r0.a>>r0.b){
        if(i0<0||j0<0||i0>=nx||j0>=ny)return 12;
        r0.level=0;cells[i0*ny+j0].push_back(r0);
    }
    if(!records.eof())return 13;
    ofstream log("world/continuous-joined-material-tile-counts.txt");
    vector<Count> rows(nx*ny);
    #pragma omp parallel for schedule(dynamic,1) num_threads(3)
    for(int ij=0;ij<nx*ny;ij++){
        int i=ij/ny,j=ij%ny;auto& c=rows[ij];
        for(const auto& t:cells[ij]){
            box_power_cache.clear();Count one;visit(i,j,t,one);
            c.visits+=one.visits;c.leaves+=one.leaves;c.left+=one.left;
        }
        #pragma omp critical(tile_counts)
        {log<<i<<" "<<j<<" "<<c.visits<<" "<<c.leaves<<" "<<c.left<<endl;}
    }
''' +q[end:]
    visit='    if(pass(i,j,t)){c.leaves++;return;}'
    if q.count(visit)!=1:raise ValueError('unknown leaf test')
    q=q.replace(visit,visit+'''
    bool negative=false;
    if(centered_minor_test(i,j,t,negative)){c.leaves++;return;}
    if(negative){
        remaining(i,j,t,c);
        #pragma omp critical(confirmed_violations)
        {ofstream witness("world/confirmed-central-violations.txt",ios::app);
         witness<<i<<" "<<j<<" "<<setprecision(17)<<(t.x0+t.x1)*.5<<" "<<(t.y0+t.y1)*.5<<" "<<t.k0<<" "<<(t.a+t.b)*.5<<endl;}
        return;
    }''')
    header=Path('frozen_product_tile.hpp');saved=header.read_text()
    line='I lo=(I(1)-I(tolerance))*I(factor),hi=(I(1)+I(tolerance))*I(factor);'
    change='I fq=exp_logjet(logjet(i,j,I(t.x0,t.x1),I(t.y0,t.y1),0,0)); I lo=(I(1)-I(tolerance))*I(factor)*fq,hi=(I(1)+I(tolerance))*I(factor)*fq;'
    if saved.count(line)!=1:raise ValueError('unknown scalar factor insertion')
    header.write_text('#include "static_log_factor.hpp"\n'+saved.replace(line,change)+'\n#include "centered_conformal_minors.hpp"\n')
    anchor='    rest.open("world/continuous-joined-material-boxes-remaining.txt");'
    if q.count(anchor)!=1:raise ValueError('unknown frozen factor initialization')
    source.write_text(q.replace(anchor,anchor+'\n    read_logfactor();'))
    try:
        v,n,left=complete_window(Y,ref,w,c,threshold,net_den=den,reference_den=rd)
    finally:
        source.write_text(whole);header.write_text(saved)
    negfile=o/'confirmed-central-violations.txt';neg=negfile.read_text().splitlines() if negfile.exists() else []
    return v,n,left,neg

def main():
    p=Path('previous')
    o=Path('world')
    o.mkdir(exist_ok=True)
    source=json.loads((p/INPUT).read_text())
    parent=json.loads((p/OLD).read_text())
    r=parent['remaining']['8']
    if (source['source'],source['archive'])!=(BASE_RUN,BASE_ZIP) or not source['finished'] or not parent['finished'] or parent['selected']!=8 or not r['endpoint']['valid'] or r['tube']['remaining_box_counts']!=[0,0] or set(r['tube']['certified_slabs'])!=set(range(435)):
        raise ValueError('different actual fully rolling body')
    wref=source['full_eighth']
    grades=wref['grade_counts']
    if grades!=[316697286,7,0,30] or wref['visits']!=633208466 or wref['diagnostic_point_violations']:
        raise ValueError('different frozen cover')
    eps=list(map(F,source['thresholds']))
    if eps!=[F(337,1024),F(345,1024),F(5529,16384)]:
        raise ValueError('different old thresholds')
    with np.load(p/PAR,allow_pickle=False) as z,np.load(p/DONOR,allow_pickle=False) as donor:
        Y=z['controls']
        if hashlib.sha256(Y.tobytes()).hexdigest()!=str(z['world_sha256'].item()) or str(z['world_sha256'].item())!=source['hashes'][1] or int(z['choice'])!=8:
            raise ValueError('different selected integral world')
        if any(not np.array_equal(z[k],donor[k]) for k in ('reference_controls','spatial_denominator','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product','clock')):
            raise ValueError('frozen metric or registration changed')
        den=int(z['spatial_denominator']);rd=int(z['reference_spatial_denominator'])
        ref=z['reference_controls'];h=z['log_metric'];hd=int(z['log_metric_denominator']);pr=z['initial_product']
    w=F(int(pr[0]),8)
    c=F(int(pr[1]),int(pr[2]))
    if any(F(float(x))!=x for x in [w,c,*eps]):
        raise ValueError('non-dyadic labels')
    Path('static-log-factor.meta').write_text(f'{h.shape[0]} {h.shape[1]} {hd}\n'+' '.join(str(int(x)) for x in h.ravel())+'\n')
    ledger=np.loadtxt(p/'eighth-true-grade-counts.txt',dtype=np.int64,ndmin=2)
    receipts=np.loadtxt(p/'eighth-material-tile-counts.txt',dtype=np.int64,ndmin=2)
    entries=[v.split() for v in (p/'eighth-remaining-grade-boxes.txt').read_text().splitlines() if v.strip()]
    if ledger.shape!=(9797,4) or ledger.sum(0).tolist()!=grades or receipts.shape!=(9797,5) or set(map(tuple,receipts[:,:2]))!={(i,j) for i in range(97) for j in range(101)}:
        raise ValueError('missing an original material tile')
    if len(entries)!=37 or any(len(e)!=12 for e in entries) or len(set(map(tuple,entries)))!=37:
        raise ValueError('incomplete original addresses')
    tally=Counter(tuple(map(int,e[:3])) for e in entries)
    for i,j,v,g,left in receipts:
        row=ledger[i*101+j]
        if any(tally[t,i,j]!=row[t] for t in (1,2,3)) or left!=sum(row[1:]) or g!=row[0]:
            raise ValueError('original per-tile counts do not match their stated exact coordinates')
    donor_lower=max(F(z[0]) for z in source['directed_points'][0])
    result=dict(finished=False,source=RUN,archive=ZIP,choice=8,sha256=source['hashes'][1],previous_counts=grades,source_lower=str(donor_lower),tests=[])
    def save():
        (o/OUT).write_text(json.dumps(result))
    save()
    for t in [eps[0],F(2739,8192),eps[1],eps[2]]:
        selection=[e[1:] for e in entries if int(e[0])==3 or eps[int(e[0])]>t]
        previous=sum(grades[i] for i in range(3) if eps[i]<=t)
        if previous+len(selection)!=sum(grades):
            raise ValueError('old positive leaves and remaining rows do not partition')
        Path('revisit-scale-cells.txt').write_text(''.join(' '.join(row)+'\n' for row in selection))
        (o/'confirmed-central-violations.txt').unlink(missing_ok=True)
        visited,positive,left,neg=refine(o,Y,ref,w,c,t,den,rd)
        test=dict(tolerance=str(t),previous_positive=previous,revisited=len(selection),visits=visited,new_positive=positive,remaining=left,points=neg,strict_parent=left==0 and t<donor_lower)
        for f in ('continuous-joined-material-boxes-remaining.txt','continuous-joined-material-tile-counts.txt'):
            if (o/f).exists():
                shutil.copyfile(o/f,o/(str(t.numerator)+'-'+str(t.denominator)+'-'+f))
        print('actual whole conformal spectrum on the thirty-seven original grade boxes',test,flush=True)
        result['tests'].append(test);save()
        if left==0:
            break
    result['finished']=True;save()

if __name__=='__main__':
    with verified_second_differences():
        main()
