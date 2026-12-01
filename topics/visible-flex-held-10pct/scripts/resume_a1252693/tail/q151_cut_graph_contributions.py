"""Split differences of endpoint variational evaluations into changes of the paid cut state and its paid shooting tangent graph."""
import argparse
import json
from pathlib import Path
import numpy as np
from q151_analytic_cut import analytic,read,sha


def peak(mat):
    i=np.unravel_index(int(np.argmax(abs(mat))),mat.shape)
    return dict(index=list(map(int,i)),signed=float(mat[i]),maximum=float(abs(mat[i])))


def summary(raw,m):
    slope=np.longdouble(float(.295))*np.vstack((raw[2*m],raw[:m]))
    p=peak(slope);p.update(output_frequency=2*p['index'][0],input_frequency=2*(p['index'][1]+1))
    return dict(normalized_slope=p,physical_nonzero_second=peak(raw[m:2*m]),physical_mean_second=peak(raw[2*m+1:2*m+2]))


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--pack',required=True,type=Path);p.add_argument('--out',required=True,type=Path)
    a=p.parse_args();pack=a.pack.resolve();report=read(pack/'analytic-comparison.json');data=[];mat=[]
    for i,check in enumerate(report['checks']):
        path=pack/f'original-material-{i}.json';matrix=pack/f'analytic-cut-{i}.npz'
        assert sha(path)==check['raw_data_sha256'] and sha(matrix)==check['matrix']
        d=read(path);data.append(d);v,_=analytic(d,np.longdouble)
        with np.load(matrix) as z:assert np.array_equal(np.asarray(v,float),z['raw_J'])
        mat.append(v)
    pairs=[]
    for i,j in [(0,1),(1,2),(0,3)]:
        d0,d1=data[i],data[j];m=d0['modes'];assert d1['modes']==m
        for k in ('orientation','rho','mu','g','spacing','quadrature','original_root_cosines','original_root_sines','original_jet_cosines','original_jet_sines'):
            assert d0[k]==d1[k],k
        mixed0,_=analytic({**d0,'graph':d1['graph']},np.longdouble)
        mixed1,_=analytic({**d1,'graph':d0['graph']},np.longdouble)
        total=mat[j]-mat[i]
        g_at_new=mat[j]-mixed1;state_at_old=mixed1-mat[i]
        g_at_old=mixed0-mat[i];state_at_new=mat[j]-mixed0
        res=np.maximum(abs(g_at_new+state_at_old-total),abs(g_at_old+state_at_new-total))
        at=summary(total,m)['normalized_slope']['index'];row,col=at
        def pick(a):
            z=np.longdouble(float(.295))*np.vstack((a[2*m],a[:m]))
            return float(z[row,col])
        pair=dict(pair=[i,j],old_source=report['sources'][i],new_source=report['sources'][j],
            max_cut_native_state_difference=peak(np.asarray(d1['state'])-np.asarray(d0['state'])),
            max_full_graph_difference=peak(np.asarray(d1['graph']).reshape(m,m)-np.asarray(d0['graph']).reshape(m,m)),
            direct=summary(total,m),graph_at_new_state=summary(g_at_new,m),state_at_old_graph=summary(state_at_old,m),
            graph_at_old_state=summary(g_at_old,m),state_at_new_graph=summary(state_at_new,m),interaction=summary(g_at_new-g_at_old,m),
            largest_additive_replay_roundoff=peak(res),at_largest_slope_delta=dict(output_frequency=2*row,input_frequency=2*(col+1),
                total=pick(total),graph_at_new_state=pick(g_at_new),state_at_old_graph=pick(state_at_old),
                graph_at_old_state=pick(g_at_old),state_at_new_graph=pick(state_at_new)))
        pairs.append(pair);print('PAID GRAPH AND STATE DECOMPOSITION',i,j,json.dumps({k:pair[k] for k in ['direct','graph_at_new_state','state_at_old_graph','at_largest_slope_delta','largest_additive_replay_roundoff']}),flush=True)
    a.out.write_text(json.dumps(dict(anchored_on=sha(pack/'analytic-comparison.json'),results=pairs,
        scope='Linear differential of the endpoint functional includes the paid shooting graph as input direction. Each cross contraction acts at one actual state on another paid graph. These contractions do not assert a new nonlinear root, change the original consistency gate, or provide an interval derivative error bound.'),indent=2)+'\n')


if __name__=='__main__':main()
