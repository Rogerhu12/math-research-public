"""Refine precisely the remaining tensor cells of the genuinely scaled torus and retain all previously proved cells."""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import json,shutil
import numpy as np
from exact_product_metric_window import complete_window
import physical_product_coframe_update as law
from actual_continuous_physical_scales import RUN,HASH,REPORT,PARAMETERS
OUT='directed_completion_of_the_remaining_continuous_tensor_cells_of_the_rescaled_physical_torus.json'

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    a=json.loads((p/REPORT).read_text())
    if not a['finished'] or a['remaining']!=121 or a['leaves']!=131551302 or a['bound']!=[211,512] or a['source']!=48956031723 or a['zip']!='2ee72bb855324e511714bb9d9aa17bfcaf747291c870e10482cef14b6ba49d34':raise ValueError('different inherited continuous scale calculation')
    d=json.loads((p/law.OUT).read_text());w=F(d['weight_eighths'],8);c=F(d['scalar_numerator'],d['scalar_denominator'])
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:K=z['controls'];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        controls=z['reciprocal_squared_scales'].copy();unit=int(z['denominator'])
        if int(z['source'])!=law.RUN or str(z['source_sha256'])!=law.HASH or not np.array_equal(clock,z['clock']) or not np.array_equal(z['frozen_product'],a['product']) or not np.array_equal(z['frozen_product'],[d['weight_eighths'],d['scalar_numerator'],d['scalar_denominator']]):raise ValueError('different scale controls or original metric')
    ledger=np.loadtxt(p/'scale-parent-tile-ledger.txt',dtype=np.int64,ndmin=2)
    if ledger.shape!=(97*101,5) or set(map(tuple,ledger[:,:2]))!={(i,j) for i in range(97) for j in range(101)} or tuple(ledger[:,2:].sum(axis=0))!=(a['visits'],a['leaves'],a['remaining']):raise ValueError('unmatched original leaf ledger')
    boxes=(p/'scale-parent-remaining-cells.txt').read_text().splitlines();count=Counter()
    for row in boxes:
        t=row.split();i,j=map(int,t[:2]);x0,x1,y0,y1=map(float,t[2:6]);k0,k1,level=map(int,t[6:9]);u0,u1=map(float,t[9:])
        if len(t)!=11 or not (0<=i<97 and 0<=j<101 and 0<=x0<x1<=1 and 0<=y0<y1<=1 and 0<=u0<u1<=1 and 0<=k0<k1<=435):raise ValueError('invalid literal parent address')
        count[i,j]+=1
    if len(boxes)!=121 or any(count[int(i),int(j)]!=n for i,j,_,_,n in ledger):raise ValueError('missing one or more original cells')
    shutil.copyfile(p/'scale-parent-remaining-cells.txt','revisit-scale-cells.txt')
    source=Path('joined_metric.cpp');whole=source.read_text()
    def replace(s,a,b):
        if s.count(a)!=1:raise ValueError('unidentified common kernel: '+a)
        return s.replace(a,b)
    q=replace(whole,'c.visits>=350000','c.visits>=3500000')
    q=replace(q,'if(t.level>=42)','if(t.level>=46)')
    start=q.index('    ofstream log("world/continuous-joined-material-tile-counts.txt")')
    end=q.index('    Count total;',start)
    q=q[:start]+'''
    ifstream records("revisit-scale-cells.txt");vector<vector<Tile>> cells(nx*ny);
    int i0,j0;Tile r0;
    while(records>>i0>>j0>>r0.x0>>r0.x1>>r0.y0>>r0.y1>>r0.k0>>r0.k1>>r0.level>>r0.a>>r0.b){
        if(i0<0||j0<0||i0>=nx||j0>=ny)return 12;
        r0.level=0;cells[i0*ny+j0].push_back(r0);
    }
    if(!records.eof())return 13;
    ofstream log("world/continuous-joined-material-tile-counts.txt");
    ofstream adverse("world/true-failed-rescaled-metric-points.txt");vector<Count> rows(nx*ny);
    #pragma omp parallel for schedule(dynamic,1) num_threads(3)
    for(int ij=0;ij<nx*ny;ij++){
        int i=ij/ny,j=ij%ny;auto& c=rows[ij];
        for(const auto& t:cells[ij]){
            box_power_cache.clear();Count one;bool bad=false;
            for(int k:{t.k0,(t.k0+t.k1-1)/2,t.k1-1}){
                for(double u:{t.a,(t.a+t.b)/2,t.b}){
                    double x=(t.x0+t.x1)/2,y=(t.y0+t.y1)/2;Tile pt{x,x,y,y,k,k+1,0,u,u};
                    if(strict_failure(i,j,pt)){
                        #pragma omp critical(adverse_write)
                        {adverse<<i<<" "<<j<<" "<<setprecision(17)<<x<<" "<<y<<" "<<k<<" "<<u<<endl;}
                        bad=true;break;
                    }
                }
                if(bad)break;
            }
            if(bad)remaining(i,j,t,one);else visit(i,j,t,one);
            c.visits+=one.visits;c.leaves+=one.leaves;c.left+=one.left;
        }
        #pragma omp critical(tile_counts)
        {log<<i<<" "<<j<<" "<<c.visits<<" "<<c.leaves<<" "<<c.left<<endl;}
    }
''' + q[end:]
    source.write_text(q)
    header=Path('frozen_product_tile.hpp');old=header.read_text()
    pos=old.index('bool pass(');original=old[pos:]
    # Both public creation passes remain unique for the scale helper's guarded source substitution.
    pi=original.index('    Tang v=');pe=original.index('    for(int z=0;z<2;z++){')
    start=original[pi:pe].replace('auto mv=gram(v);','auto trial_gram=gram(v);').replace('I lo=(I(1)-I(tolerance))*I(factor),hi=(I(1)+I(tolerance))*I(factor);','I rate=reciprocal_on(t);I lo=(I(1)-I(tolerance))*I(factor)*rate,hi=(I(1)+I(tolerance))*I(factor)*rate;')
    if 'reciprocal_on(t)' not in start:raise ValueError('unexpected point evaluator prefix')
    pred='''bool strict_failure(int i,int j,const Tile&t){
'''+start+'''
    for(int z=0;z<2;z++){base[z]=whiten(base[z],f,c,h);auto b=gram(base[z]);for(int k=0;k<3;k++)ref[k]=ref[k]+w[z]*b[k];}
    for(int k=0;k<3;k++){L[k]=trial_gram[k]-lo*ref[k];U[k]=hi*ref[k]-trial_gram[k];}
    for(auto s:{L,U})if(s[0].h<0||s[2].h<0||(s[0]*s[2]-s[1]*s[1]).h<0)return true;
    return false;
}
'''
    header.write_text(old+'\n'+pred)
    olderr=F(*map(int,a['old_exact_lower']));const=F(*map(int,a['old_all_constant_scale_bound']));original_eps=F(*a['bound']);next_eps=F((const.numerator*512-1)//const.denominator,512)
    goals=[original_eps]+([next_eps] if next_eps>original_eps else [])
    result=dict(finished=False,source=RUN,archive=HASH,initially_proved=a['leaves'],original_boxes=len(boxes),inherited_endpoint=a['signed'],physical_radius=a['rolling_radius_lower'],physical_diameter=a['diameter_upper'],physical_unmarked=a['image_lower'],actual_old_lower=a['old_exact_lower'],actual_all_constant_lower=a['old_all_constant_scale_bound'],tests=[])
    def save():(o/OUT).write_text(json.dumps(result))
    try:
        for e in goals:
            v,n,left=complete_window(K,K[[0,-1]],w,c,e,reciprocal=controls/unit)
            tag=str(e.numerator)+'-'+str(e.denominator)
            for x in ('continuous-joined-material-tile-counts.txt','continuous-joined-material-boxes-remaining.txt','true-failed-rescaled-metric-points.txt'):
                shutil.copyfile(o/x,o/('restricted-'+tag+'-'+x))
            bad=(o/'true-failed-rescaled-metric-points.txt').read_text().splitlines();true=left==0
            result['tests'].append(dict(tolerance=[e.numerator,e.denominator],visits=v,extra_positive=n,remaining=left,strict_witnesses=bad,complete=true,below_unchanged=true and e<olderr,below_all_constant_world_scales=true and e<const));save()
            print('actual restricted scale proof',tag,v,n,left,len(bad),true and e<const,flush=True)
            if true or not bad:break
    finally:
        source.write_text(whole);header.write_text(old)
    result['finished']=True;save()
if __name__=='__main__':main()
