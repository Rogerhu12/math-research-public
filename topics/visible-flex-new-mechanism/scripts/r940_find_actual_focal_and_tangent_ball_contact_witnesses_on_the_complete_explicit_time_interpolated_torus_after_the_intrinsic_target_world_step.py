"""Inspect both principal curvatures and all signed tangent-ball contacts of a genuinely specified interpolated world."""
from pathlib import Path
import json
import numpy as np
from scipy.spatial import cKDTree
from explicit_forward_torus import ForwardTorus


def grid(n,m,phase):
    i,j=np.indices((n,m))
    return np.column_stack(((i.ravel()+phase)/n,(j.ravel()+.5*phase)/m))


def extract(W,r):
    T=W[:,1:3];cr=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(cr,axis=1)
    if np.min(area)<=0:raise ValueError('degenerate chart')
    N=cr/area[:,None];G=T@T.swapaxes(1,2);Q=np.linalg.inv(np.linalg.cholesky(G))
    II=np.einsum('ni,nji->nj',N,W[:,3:])
    M=II[:,[0,1,1,2]].reshape(-1,2,2)
    ks=r*np.linalg.eigvalsh(Q@M@Q.swapaxes(1,2))
    return N,ks,area


def all_sampled_ball_pairs(X,N,r,tree):
    """The point nearest X_i+s*N_i witnesses whether any other sampled point enters that ball."""
    ids=np.arange(len(X));best=(-np.inf,0,0,0)
    for sign in (-1,1):
        _,q=tree.query(X+sign*r*N,k=2)
        sel=np.where(q[:,0]==ids,q[:,1],q[:,0]);delta=X[sel]-X
        den=np.einsum('ij,ij->i',delta,delta)
        if den.min()<=0:raise ArithmeticError('coincident physical material sites')
        v=2*r*sign*np.einsum('ij,ij->i',N,delta)/den
        h=int(np.argmax(v));record=(float(v[h]),int(h),int(sel[h]),int(sign))
        if record[0]>best[0]:best=record
    return best


def measure(F,t,z,r):
    data=[];raw=[]
    for i in range(0,len(z),2400):
        W,Q=F.forward(t,z[i:i+2400]);data.append(W);raw.append(Q)
    W,Q=np.concatenate(data),np.concatenate(raw)
    N,k,area=extract(W,r);X=W[:,0]
    det=np.linalg.det(Q[:,1:3]);a,sg=np.unravel_index(np.argmax(abs(k)),k.shape)
    tree=cKDTree(X)
    value,h,j,s=all_sampled_ball_pairs(X,N,r,tree)
    return dict(time=float(t),curvature=float(abs(k[a,sg])),signed_rkappa=float(k[a,sg]),
                focal_station=z[a].tolist(),focal_xyz=X[a].tolist(),ball_test_witness=value,
                ball_base=z[h].tolist(),ball_other=z[j].tolist(),ball_sign=s,ball_chord=float(np.linalg.norm(X[h]-X[j])),
                signed_ball_threshold_pass=bool(value<=1.),near_threshold_indicator=bool(abs(value-1.)<3e-10),area_min=float(area.min()),
                q_det_min=float(det.min())),W


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    result=json.loads((p/'all-nonlinear-local-cartesian-world-steps-with-one-spatial-tensor-and-a-shared-harmonic-measure.json').read_text())
    rows=result['rows'];valid=[i for i,x in enumerate(rows) if i and x.get('all_new_sampled_gates',False)]
    if valid:
        index=min(valid,key=lambda i:rows[i]['registered_global_target_error'])
    else:
        # Use the least violated actual nonzero proposal solely to locate witnesses.
        def penalty(i):
            a=rows[i];return (max(max(a['geometry']),a['initial_diameter']/a['cap'],.30/min(a['signed'])),a['registered_global_target_error'])
        index=min(range(1,len(rows)),key=penalty)
    F=ForwardTorus(p,index)
    transfer=rows[index].get('directed_motion_transfer',{})
    D=float(max(F.cap,transfer.get('whole_initial_diameter_upper',F.cap)))
    r=float(np.nextafter(D/10,np.inf))
    names={'c':'core','chart':'chart','shift':'shift','b':'first_mobius','normal_field':'normal_field',
           'linear':'right_matrix','outer':'outer','return_coeff':'parent_return'}
    discrepancies=[]
    for i,j in ((0,0),(1,-1)):
        original=np.load(p/f'forward-coordinates-and-all-composed-physical-endpoint-fields-{i}.npz')
        entry={}
        for a,b in names.items():
            x=original[a];y=F.data[b][j].reshape(x.shape)
            entry[a]=dict(bitwise=bool(np.array_equal(x,y)),max_absolute=float(np.max(abs(x-y))))
        discrepancies.append(entry)
    ts=np.sort(np.r_[F.t,(F.t[:-1]+F.t[1:])/2])
    sites=grid(101,111,.371);marks=[]
    for i,t in enumerate(ts):
        row,_=measure(F,float(t),sites,r);marks.append(row)
        if (i+1)%24==0:
            (out/'dense-interpolated-torus-contact-witnesses.json').write_text(json.dumps(dict(index=index,r=r,rows=marks),indent=2)+'\n')
            print('checked full forward-field vertex set and each of its signed tangent balls',i+1,len(ts),
                  max(v['curvature'] for v in marks),max(v['ball_test_witness'] for v in marks),flush=True)
    dense=grid(193,209,.213)
    inds=set(np.argsort([v['curvature'] for v in marks])[-7:])|set(np.argsort([v['ball_test_witness'] for v in marks])[-7:])
    fine=[measure(F,float(ts[i]),dense,r)[0] for i in sorted(inds)]
    output=dict(index=index,passed_old_sampled_hard_gates=index in valid,step=F.h,r=r,
                coarse_sites=len(sites),fine_sites=len(dense),times=len(ts),rows=marks,refined=fine,
                tested_diameter_budget=D,original_endpoint_parameter_comparison=discrepancies)
    (out/'dense-interpolated-torus-contact-witnesses.json').write_text(json.dumps(output,indent=2)+'\n')
    print('actual new closed forward physical family diagnostics',index,F.h,r,len(ts),len(sites),len(fine),len(dense),
          max(v['curvature'] for v in marks+fine),max(v['ball_test_witness'] for v in marks+fine),flush=True)


if __name__=='__main__':main()
