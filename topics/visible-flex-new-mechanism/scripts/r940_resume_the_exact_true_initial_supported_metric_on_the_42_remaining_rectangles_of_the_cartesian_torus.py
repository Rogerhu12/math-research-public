"""Resume the 42 directed material-time rectangles left by the exact initial-support comparison."""
from fractions import Fraction as F
from pathlib import Path
import json
import os
import subprocess
import numpy as np
import sharper_supported_initial_cover as first

joint=first.joint
RUN=48955270630
HASH='388927b7e5e75b49812b5b71f74d46da2c2b929e8486960c777e61beca35e303'
OUT='remaining_42_directed_material_and_time_rectangles_of_the_true_initial_gauss_metric.json'

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    prior=json.loads((p/first.OUT).read_text());parent=json.loads((p/first.previous.OUT).read_text())
    if not prior['finished'] or prior['source']!=first.RUN or prior['source_zip']!=first.HASH or prior['choice']!=6 or prior['tolerance']!=[25,32] or prior['left']!=42 or prior['complete'] or prior['leaves']!=50503832:raise ValueError('wrong incomplete certificate')
    pending=(p/'unresolved_source_rectangles.txt').read_text().splitlines()
    if len(pending)!=42 or len(set(pending))!=42:raise ValueError('missing or duplicated residual rectangle')
    oldcounts=np.loadtxt(p/'initial_complete_counts_except_42.txt',dtype=np.int64,ndmin=2)
    if set(map(tuple,oldcounts[:,:2]))!={(i,j) for i in range(97) for j in range(101)} or len(oldcounts)!=97*101 or tuple(oldcounts[:,2:].sum(axis=0))!=(prior['visits'],prior['leaves'],42):raise ValueError('unmatched directed ledger')
    data,rec,a0,end,axes,cut,res,oldlaws,Y,early,late=joint.restore(p);K,tk,den,ep,R,cap,guards,cells,nodes,scales,_=data
    with np.load(p/joint.PAR,allow_pickle=False) as z:
        pick=int(z['chosen']);a=z['normal_laws'][pick].copy();unit=int(z['unit'])
    if pick!=6 or den&(den-1) or np.max(abs(Y))>=2**53:raise ArithmeticError('different true initial metric')
    rho=F(*parent['total_radius_norm']);r=cap/10;terms=[]
    for i,x in enumerate(a0):
        if x:terms.append([*joint.early.axes[i][:3],int(x),joint.early.UNIT,-1])
    for e,c,x in zip(axes,cut,a):
        if x:terms.append([*map(int,e),int(x),unit,int(c)])
    Path('actual-initial-support.meta').write_text(f'{r.numerator} {r.denominator} {len(terms)}\n'+''.join(' '.join(map(str,z))+'\n' for z in terms))
    bounds=[]
    for k in range(len(tk)-1):
        leaves=[(lo,hi,min(int(scales[z]),int(scales[z+1])),max(int(scales[z]),int(scales[z+1]))) for z,(j,lo,hi,_) in enumerate(cells) if j==k]
        if leaves[0][0]!=0 or leaves[-1][1]!=1 or any(x[1]!=y[0] for x,y in zip(leaves,leaves[1:])):raise ArithmeticError('phase partition changed')
        bounds.append((min(x[2] for x in leaves)/joint.old.UNIT,max(x[3] for x in leaves)/joint.old.UNIT,float(rho) if k==0 else 0.))
    nx,ny=Y.shape[1:3]
    Path('joined-cover.meta').write_text(f'{len(tk)} {nx} {ny} {25/32} {float(rho)}\n'+''.join(f'{sl} {sh} {rt}\n' for sl,sh,rt in bounds))
    Path('remaining-addresses.meta').write_text('\n'.join(pending)+'\n')
    binary=Path('joined-cover.f64')
    with binary.open('wb') as fp:
        for x in Y:(x.astype('<f8')/den).tofile(fp)
    D=dict(finished=False,source=RUN,zip=HASH,tolerance=[25,32],old_visits=prior['visits'],already_certified_leaves=prior['leaves'],address_count=len(pending))
    def save():(o/OUT).write_text(json.dumps(D))
    save()
    try:
        first.compile_source();cpp=Path('exact_joined_metric.cpp').read_text();cpp=first.replace(cpp,'load_normal_terms();terminal_points();','load_normal_terms();')
        a=cpp.index('    ofstream log("world/continuous-joined');b=cpp.index('    return 0;',a)
        cpp=cpp[:a]+r'''
    ifstream roots("remaining-addresses.meta");vector<Tile> pending;vector<pair<int,int>> tiles;int i,j;Tile t;
    while(roots>>i>>j>>t.x0>>t.x1>>t.y0>>t.y1>>t.k0>>t.k1>>t.level>>t.a>>t.b){
        if(i<0||i>=nx||j<0||j>=ny||t.k0<0||t.k0>=t.k1||t.k1>=nt||t.x0<0||t.x0>=t.x1||t.x1>1||t.y0<0||t.y0>=t.y1||t.y1>1||t.a<0||t.a>=t.b||t.b>1)return 8;
        t.level=0;pending.push_back(t);tiles.emplace_back(i,j);
    }
    if(!roots.eof()||pending.size()!=42)return 9;
    vector<Count> rows(pending.size());
    #pragma omp parallel for schedule(dynamic,1) num_threads(3)
    for(int k=0;k<int(pending.size());k++){
        box_power_cache.clear();initial_reference_cache.clear();
        visit(tiles[k].first,tiles[k].second,pending[k],rows[k]);
    }
    ofstream report("world/resumed-tensor-rectangles.txt");
    for(int k=0;k<int(rows.size());k++)report<<k<<" "<<rows[k].visits<<" "<<rows[k].leaves<<" "<<rows[k].left<<"\n";
''' + cpp[b:]
        cpp=first.replace(cpp,'c.visits>=350000','c.visits>=850000')
        Path('resume_true_tensor.cpp').write_text(cpp)
        subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-ffp-contract=off','-fno-fast-math','resume_true_tensor.cpp','-o','resume_true_tensor'],check=True)
        subprocess.run(['./resume_true_tensor',str(int(os.environ['BOUR_SCIENCE_START'])+295*60)],check=True)
    finally:binary.unlink(missing_ok=True)
    v=np.loadtxt(o/'resumed-tensor-rectangles.txt',dtype=np.int64,ndmin=2)
    if v.shape!=(42,4) or not np.array_equal(v[:,0],np.arange(42)):raise ValueError('missing residual rectangle')
    visits,leaves,left=map(int,v[:,1:].sum(axis=0));D.update(finished=True,complete=left==0,visits=visits,leaves=leaves,left=left,total_positive_leaves=prior['leaves']+leaves);save()
    print('exact remaining metric rectangles',len(v),visits,leaves,left,'total directed positive leaves',D['total_positive_leaves'],flush=True)

if __name__=='__main__':main()
