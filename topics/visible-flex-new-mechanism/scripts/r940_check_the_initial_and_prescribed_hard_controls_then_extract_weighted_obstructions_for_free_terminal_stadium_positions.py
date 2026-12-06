"""Audit each free-position infeasibility with original spatial controls and an explicit weighted inequality."""
from pathlib import Path
import json
import numpy as np
import cvxpy as cp
from scipy.optimize import minimize_scalar
import freewindow as f
from nested import surf,dot
R=f.R

def dual_certificate(H,O,L,l,up,low,balls,rounding=10**9):
    a=np.round(np.maximum(up,0)*rounding).astype(np.int64)
    b=np.round(np.maximum(low,0)*rounding).astype(np.int64)
    c=np.round(np.maximum(balls,0)*rounding).astype(np.int64)
    den=int(sum(a)+sum(b)+sum(c))
    if den==0:return None
    u=a/den;v=b/den;t=c/den
    d=float(sum(u)-sum(v)-sum(t))
    W=(-u+v)@H+t@O
    rad=min(np.linalg.norm(H,axis=1)+L)
    C=float(u@(dot(H,H)-L*L)/2-v@(dot(H,H)-l*l)/2-t@(dot(O,O)-R*R)/2)
    wn=np.linalg.norm(W);s=min(rad,wn/d) if d>0 else rad
    gap=float(C-wn*s+d*s*s/2)
    return dict(sum=den,up=[[int(i),int(a[i])] for i in np.flatnonzero(a)],
        low=[[int(i),int(b[i])] for i in np.flatnonzero(b)],
        balls=[[int(i),int(c[i])] for i in np.flatnonzero(c)],
        linear=W.tolist(),quadratic=d,constant=C,max_true_radius=float(rad),weighted_minimum=gap)

def audit(H,N,X,Xbase,L,l,mode):
    H=np.array(H);O=np.vstack((H+R*N,H-R*N,-H+R*N,-H-R*N))
    q=cp.Variable(3);F=cp.Variable();s=cp.Variable()
    U=F+(dot(H,H)-L**2)/2-H@q
    V=H@q-F-(dot(H,H)-l**2)/2
    S=O@q-F-(dot(O,O)-R**2)/2
    con=[cp.sum_squares(q)<=2*F,U<=s]
    if 'B' in mode:con.append(V<=s)
    if 'A' in mode:con.append(S<=s)
    if mode=='upper-outside':con.append(S[:2*len(H)]<=s)
    prob=cp.Problem(cp.Minimize(s),con)
    prob.solve(solver='CLARABEL',max_iter=180,tol_feas=1.e-10,tol_gap_abs=5.e-9)
    if q.value is None:return dict(status=prob.status)
    up=con[1].dual_value;lo=np.zeros(len(H));bs=np.zeros(len(O))
    if 'B' in mode:lo=con[2].dual_value
    if 'A' in mode:bs=con[-1].dual_value
    if mode=='upper-outside':bs[:2*len(H)]=con[-1].dual_value
    dc=dual_certificate(H,O,L,l,up,lo,bs)
    return dict(status=prob.status,slack=float(s.value),Y=q.value.tolist(),f=float(F.value),
        dual=dc,original_direct_path_error=float(max(np.linalg.norm(Xbase-X,axis=1)-L)))

def main():
    out=Path('out');out.mkdir(exist_ok=True);ref=surf.Reference(.95)
    r={}
    for stride in (2,1):
        d=np.load('prev/initial-material-paths-and-free-polar-duals-'+str(stride)+'.npz')
        n=len(ref.s);grid=tuple(d['graph_shape']);I=d['return_rows'];A=d['cap_rows'];cols=d['s_columns'];stations=d['hard_stations']
        L=d['initial_path_lengths'];H=d['hard_edge'];N=d['hard_normal'];m=len(H)
        J0=ref.raw[0,cols[stations]];H0=J0[:,0];N0=surf.unpack(J0)
        ids=stations*len(ref.hard.j)//len(cols)
        if max(abs(ref.hard.j[ids,0]-H).ravel())>1e-12:raise ValueError('inconsistent saved hard labels')
        xyz=np.vstack((ref.raw[I][:,cols,0].reshape(-1,3),ref.capjet[A[1:]][:,cols,0].reshape(-1,3),[[0,surf.cap.B+surf.cap.R,0]]))
        direct=np.linalg.norm(xyz[:,None]-H0[None],axis=2).T
        bad=direct-L
        row={'initial_path_max_chord_minus_length':float(bad.max()),'where':np.unravel_index(bad.argmax(),bad.shape)}
        route=d['targets']
        selected=[('pole',int(route[0])),('return054-slot1',int(route[2])),
            ('return096-axis',int(route[17])),('receiver-axis',int(route[33])),('cut-axis',int(route[-9]))]
        selected+=[('hard-label-'+str(i),int(stations[i])) for i in [0,1,m//4,m//2]]
        rec={}
        for name,idx in selected:
            X=xyz[idx];ll=L[:,idx]*f.SCALE
            lower=2*R*np.sin(np.minimum(np.pi/2,np.linalg.norm(X-H0,axis=1)/(2*R*f.SCALE)))
            v={}
            for tag,h,mn in [('zero',H0,N0),('terminal',H,N)]:
                O=np.vstack((h+R*mn,h-R*mn,-h+R*mn,-h-R*mn))
                refY=X if tag=='zero' else None
                if name.startswith('hard-label'):refY=h[int(name.split('-')[-1])]
                if refY is not None:
                    v[tag+'-true-position-prices']=[float(max(np.linalg.norm(refY-h,axis=1)-ll)),
                        float(max(lower-np.linalg.norm(refY-h,axis=1))),float(max(R-np.linalg.norm(refY-O,axis=1)))]
                for kind in (['AB'] if tag=='zero' else ['upper','B','upper-outside','A','AB']):
                    a=audit(h,mn,X,H0,ll,lower,kind)
                    v[tag+'-'+kind]=a
            rec[name]=v
            best=v['terminal-AB'];cer=best.get('dual') or {}
            print('FREE_POSITION_FARKAS',stride,name,json.dumps(dict(zero=v['zero-AB'].get('slack'),
                known_zero=v.get('zero-true-position-prices'),known_terminal=v.get('terminal-true-position-prices'),
                partial={key:v['terminal-'+key].get('slack') for key in ('upper','B','upper-outside','A','AB')},
                bound=cer.get('weighted_minimum'),weights=[cer.get(key) for key in ('up','low','balls')])),flush=True)
        row['where']=[int(j) for j in row['where']]
        print('INITIAL_INTRINSIC_LENGTH_AUDIT',stride,json.dumps(row),flush=True)
        rows=dict(fields=rec,initial=row,hard=H.tolist(),initial_hard=H0.tolist(),hard_n=N.tolist(),
            points={name:dict(xyz0=xyz[idx].tolist(),route_distances=L[:,idx].tolist(),graph_node=int(idx)) for name,idx in selected})
        r[str(stride)]=rows
        (out/'known-controls-and-dual-window-certificates.json').write_text(json.dumps(r,indent=2))
if __name__=='__main__':main()
