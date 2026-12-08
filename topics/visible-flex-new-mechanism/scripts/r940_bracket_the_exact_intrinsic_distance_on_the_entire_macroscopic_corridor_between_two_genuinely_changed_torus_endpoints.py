"""Bracket a genuinely equal intrinsic marker distance along an entire macroscopic endpoint corridor."""
from fractions import Fraction as F
from pathlib import Path
import json, math,os,subprocess
import numpy as np
from scipy.sparse.csgraph import dijkstra
from flint import ctx
import r940_release_the_two_physical_torus_markers_and_find_connected_macroscopic_corridors_across_the_true_endpoint_distance as move
import r940_certify_the_full_terminal_distance_gradients_and_both_exact_harmonic_markers_of_the_retained_physical_torus as chain
old=move.old
def dyadic(x):
    x=F(x)*2**40
    return str(math.floor(x))+' '+str(math.ceil(x))
def point(z,mode):
    a,b=[v*q for v,q in zip(z,(96,32))];i,j=math.floor(a),math.floor(b)
    return f'{mode} {i%96} {j%32} '+' '.join(map(dyadic,(a-i,b-j,0,0)))
def record(a,b,mode,N=32):
    step=[(v-u+F(1,2))%1-F(1,2) for u,v in zip(a,b)]
    if not any(step):return [point(a,mode)]
    p=[a[0]*96,a[1]*32];ds=[step[0]*96,step[1]*32];cut={F(0),F(1)}
    for x,d in zip(p,ds):
        if not d:continue
        for k in range(math.floor(min(x,x+d)),math.ceil(max(x,x+d))+1):
            u=(k-x)/d
            if 0<u<1:cut.add(u)
    out=[];cut=sorted(cut)
    for l,r in zip(cut,cut[1:]):
        sub=(r-l)/N
        for j in range(N):
            mid=l+(j+F(1,2))*sub;y=[u+d*mid for u,d in zip(p,ds)]
            i,k=map(math.floor,y)
            out.append(f'{mode} {i%96} {k%32} '+' '.join(map(dyadic,(y[0]-i,y[1]-k,sub*ds[0],sub*ds[1]))))
    return out
def write_cpp():
    core=chain.binary_source('r940_enclose_material_subpatches_of_the_repaired_torus_under_all_three_world_derivatives_using_interval_bernstein_nets.cpp')
    core=core[:core.index('inline double mid(')]
    auth=Path(chain.ep.__file__).read_text();aa=core.index('inline I readI');b=core.index('inline V readV',aa)
    checked=auth.split("core=core[:a]+'''",1)[1].split("'''+core[b:]",1)[0]
    core=core[:aa]+checked+core[b:]
    orig=Path(chain.ep.__file__).with_suffix('.cpp').read_text()
    cc=orig[:orig.index('pair<I,I> increment')]+orig[orig.index('void nonzero_gaussians'):orig.index('int main(int argc')]
    geom=Path(chain.__file__).with_suffix('.cpp').read_text().split('long long leaf=0')[0]
    if 'nu=192,nv=96' not in geom:raise ArithmeticError('parent grid definition')
    geom=geom.replace('nu=192,nv=96','nu=96,nv=64')
    Path('prove-new-endpoint-pair.cpp').write_text(core+cc+geom+Path(__file__).with_suffix('.cpp').read_text())
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','prove-new-endpoint-pair.cpp','-o','price-new'],check=True)
def main():
    ctx.prec=144;t=int(os.environ['TRUE_STATE']);chain.ep.prepare(include_marks=False,all_rows=True);write_cpp()
    a=np.load(next(Path('new-repair').rglob('true-focal-repair-of-the-coupled-physical-and-material-torus-proposal.npz')))
    if a['selected_multiplier']!=1.:raise ArithmeticError('physical parent changed')
    chain.add_fields(a,t)
    # Restore the directed normalization that used the complete old 193x95/99x57 rules.
    import tarfile
    with tarfile.open(next(Path('original-directed-scales').rglob('terminal-gradient-oracle.tgz'))) as archive:
        Path('all-terminal-scale-factors.txt').write_bytes(archive.extractfile('all-terminal-scale-factors.txt').read())
    data=np.load(next(Path('fresh-curvature').rglob('released-endpoint-parabolic-shape-controls.npz')))
    rec=json.loads(next(Path('released-marks').rglob('released-two-mark-geodesic-corridors.json')).read_text());r=rec['selected'][0][1]
    n,m=rec['resolution'];step=F.from_float(rec['shape_step'][t])
    original=old.ray.FastMovie();original.anchor=a['world_centers'];original.direction=a['world_directions']
    ss=tuple(a[k][-1] for k in ('focal_centers','focal_normals','focal_tangents'))
    co=a['coef'];ob=old.Endpoint(original,np.zeros_like(co) if not t else co,None if not t else (ss,a['repair_proposal'][-1]),F(t))
    moved=move.Moved(ob,data,t,float(step))
    moved.inverse=lambda y: old.Endpoint.inverse(moved,y)
    x,g=move.graph(moved,n,m)
    C,N,E=[data[k+str(t)] for k in ('centers','normals','tangents')];v=data['coeff'+str(t)]
    def exact(v):return [F.from_float(float(q)) for q in v]
    rows=[str(len(v))+' '+dyadic(F.from_float(float(data['width'])))]
    disp=F(0);width=F.from_float(float(data['width']))
    for c,num,e,k in zip(C,N,E,v):
        ff=step*F.from_float(float(k));rows.append(' '.join(map(dyadic,exact(c)+exact(num)+exact(e)+[ff])))
        # A rational upper bound on the norm of n and the exact squared norm of e.
        nr=F(1000001,1000000)
        if sum(x*x for x in exact(num))>nr**2:raise ArithmeticError('field normal')
        disp+=abs(ff)*nr*sum(x*x for x in exact(e))*width**2*5**5/(2*6**6)
    Path('two-new-parabolic-end-shapes.txt').write_text('\n'.join(rows)+'\n')
    q=lambda k:(F(int(k)//m,n),F(int(k)%m,m))
    start,end=r['initial'] if not t else [r['terminal_source'],r['terminal_low']]
    ge,pred=dijkstra(g,indices=start,return_predecessors=True)
    seq=[end]
    while seq[-1]!=start:
        nxt=int(pred[seq[-1]])
        if nxt<0:raise ArithmeticError('disconnected path')
        seq.append(nxt)
    seq.reverse()
    requests=[point(q(start),0)]
    for i,j in zip(seq,seq[1:]):requests+=record(q(i),q(j),1)
    if t:
        for i,j in zip(r['corridor'],r['corridor'][1:]):requests+=record(q(i),q(j),2)
    else:requests.append(point(q(end),2))
    Path('true-released-path-and-chord-requests.txt').write_text(str(len(requests))+'\n'+'\n'.join(requests)+'\n')
    hi=r['terminal_high'] if t else end
    pins=np.asarray([[float(x) for x in q(k)] for k in (start,hi)])
    stats,phi,level=old.solve(96,64,moved,pins)
    phi.reshape(96,64).astype('<f8').tofile('new-independent-distance-potential.bin')
    def evaluate(p):
        u,v=p[0]*96,p[1]*64;i=int(u);j=int(v);a,b=u-i,v-j
        V=phi.reshape(96,64);loc=lambda n,m:F.from_float(V[n%96,m%64])
        if a>=b:return (1-a)*loc(i,j)+(a-b)*loc(i+1,j)+b*loc(i+1,j+1)
        return (1-b)*loc(i,j)+a*loc(i+1,j+1)+(b-a)*loc(i,j+1)
    diff=abs(evaluate(q(hi))-evaluate(q(start)))
    subprocess.run(['./price-new',str(t)],check=True)
    pu,slope,lch,uch,count,depth=map(int,Path('full-independent-endpoint-bounds.txt').read_text().split())
    lower=diff/F(slope,10**9)
    out=dict(t=t,phase_shape_weight=str(step),start=start,upper_end=end,lower_end=hi,lower_distance=str(lower),
       lower_display=float(lower),upper_distance=str(F(pu,10**9)),upper_display=pu/1e9,complete_chord_lower=str(F(lch,10**9)),complete_chord_upper=str(F(uch,10**9)),
       path_edges=len(seq)-1,ordered_grid_path=seq,quads_checked=count,max_depth=depth,slope_upper=str(F(slope,10**9)),
       true_world_displacement_upper=str(disp),initial_diameter_upper=str(F(95379,10000)+2*disp) if not t else None,numeric_slope=stats['maximum_slope'])
    Path('proved-released-torus-two-point-bracket-'+str(t)+'.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
