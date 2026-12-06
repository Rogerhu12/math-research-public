"""A joint linearized common-metric cone with independently translating material discs and actual compact spatial changes at the most active positive times."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy import sparse
from scipy.spatial import cKDTree
import clarabel
import r940_join_the_genuine_seventeen_time_positive_material_motion_to_all_six_actual_interior_spindle_maps_and_locate_the_new_middle_focal_peak as joined
import r940_orient_each_real_material_layout_at_its_own_waist_before_using_both_ordered_ball_maxima_to_repair_the_exposed_middle_spindle as middle

joint=joined.changed.joint
rep=joint.rep;fit=joined.fit;tm=joined.phys.spatial.tm
twopi=2*np.pi


class Translation(rep.Label):
    """One third of a compact radial cutoff gives gradient norm strictly below one."""
    def scalar(self,x,u):
        d=np.column_stack((x-self.center[0],(u/twopi-self.center[1]+.5)%1.-.5))/self.r
        sq=np.einsum('ij,ij->i',d,d);ix=np.flatnonzero(sq<1);y=d[ix];w=1-sq[ix]
        grad=(-10/3)*w[:,None]**4*y
        hess=((80/3)*w[:,None,None]**3*y[:,:,None]*y[:,None,:]-(10/3)*w[:,None,None]**4*np.eye(2))/self.r
        scale=np.array([1.,twopi])
        return ix,self.r*w**5/3,grad/scale,hess/(scale[:,None]*scale[None,:])


def source_name(j,k,corrected):
    if corrected and j==12:return f'current-exposed-middle-world-{k}.npz'
    if corrected and j in (11,13):return f'new-completely-transferred-middle-shape-time-{j}-{k}.npz'
    if j%2:return f'new-middle-of-thirty-three-spindle-times-{j//2}-{k}.npz'
    if j==0:return f'accepted-joint-reference-{k+2}.npz'
    if j==14:return f'joined-material-and-physical-interior-spindle-world-{k}.npz'
    return f'joint-seventeen-material-trial-0-{j//2}-{k}.npz'


def label_columns(layouts):
    candidates=[]
    for d,g in layouts:
        for i in np.argsort(g['actual_error'])[-230:]:
            candidates.append((float(g['actual_error'][i]),float(d['x'][i]),float(d['u'][i])/twopi))
    pts=[];fields=[];degrees=[]
    for risk,x,u in sorted(candidates,reverse=True):
        gap=min(x-.012,.988-x)
        if gap<.016 or any(np.hypot(x-a,(u-b+.5)%1.-.5)<.047 for a,b in pts):continue
        pts.append((x,u))
        for r in np.unique(np.minimum([.066,.155],.87*gap)):
            for e in np.eye(2):
                fields.append(Translation((x,u),e,e,r));degrees.append(0)
                for v in np.eye(2):
                    fields.append(rep.Label((x,u),e,v,r));degrees.append(1)
        if len(pts)>=20:break
    return fields,np.array(degrees)


def active_times(proofs):
    score={}
    for proof in proofs:
        for i,w in enumerate(proof['witnesses']):
            for side in ('numerator','denominator'):
                for term in w[side]:
                    j=int(term['time_index'])
                    if j>0:
                        score[j]=score.get(j,0.)+float(Q(term['weight']))/(i+1)
    order=[]
    for proof in proofs:
        for side in ('numerator','denominator'):
            for a in proof['witnesses'][0][side]:
                j=int(a['time_index'])
                if j>0 and j not in order:order.append(j)
    for j in sorted(score,key=score.get,reverse=True):
        if j not in order:order.append(j)
    return sorted(order[:4])


def geometry_columns(movie,ts,idx,states,shared):
    t=float(ts[idx]);H=movie.hard(t);cap,fill=movie.clearance(H[:2],1.49,.723,192,29)
    hard=dict(X=H[0],N=H[1],cover=cap,fill=float(fill))
    d=[middle.outward(frames[idx])[0] for frames in states]
    C=middle.active.contacts(d,hard,1.,fit.RAD);tree=cKDTree(cap);waist=cKDTree(H[0])
    far=[];fields=[];focal=[]
    for z in d:
        K,V,_,_=tm.field_rows(z['W'],z['N'],[])
        focal.append((z,K,V))
    for k,z in enumerate(d):
        g=shared[k];L=np.linalg.inv(np.linalg.cholesky(g['metric']));ev,v=np.linalg.eigh(L@z['G']@L.transpose(0,2,1))
        severity=np.max(abs(ev-1),axis=1);eligible=np.flatnonzero(g['actual_error']>=.72*max(g['actual_error']))
        candidates=eligible[np.argsort(severity[eligible])[::-1]];n=0
        for i in candidates:
            X=z['W'][0,i]
            if any(np.linalg.norm(X-P)<.074 for P in far):continue
            room=min(X[2]-.052,tree.query(X)[0]-fill,waist.query(X)[0])-.002
            R=min(.18,.90*room)
            if R<.025:continue
            far.append(X);n+=1
            T=fit.tangent(z['W'])[i];v0=tm.normalized(v[i,:,np.argmax(abs(ev[i]-1))]@L[i]@T)
            for r in np.unique([R,min(R,.072)]):
                for e in (v0,tm.normalized(v0+.24*z['N'][i]),z['N'][i]):
                    fields.append(tm.Field(X,e,v0,float(r),1))
                fields.append(tm.Field(X,z['N'][i],v0,float(r),2))
            if n==4:break
    # A normal quadratic centered on a true extremal point pays the finite curvature load separately.
    for z,K,V in focal:
        n=0
        for i in np.argsort(abs(K).max(axis=1))[::-1]:
            X=z['W'][0,i];room=min(X[2]-.052,tree.query(X)[0]-fill,waist.query(X)[0])-.002
            if room<.012 or any(np.linalg.norm(X-P)<.036 for P in far):continue
            far.append(X);n+=1
            for a in (0,1):fields.append(tm.Field(X,z['N'][i],V[i,a],float(min(.11,.91*room)),2))
            if n==3:break
    return fields,C,hard,focal


def model(states,shared,labels,grid,geometries,area_refs,target):
    m=len(labels);nmat=m*(len(grid)-1);ranges={};pos=nmat
    for j,(fs,_,_,_) in geometries.items():ranges[j]=np.arange(pos,pos+len(fs));pos+=len(fs)
    nphys=pos-nmat;nvar=pos
    ids=[joint.select_sites(g,s[0],labels) for s,g in zip(states,shared,strict=True)]
    N=2*nvar+3*sum(len(z) for z in ids)+1;pivot=2*nvar;coo_r=[];coo_c=[];data=[];rhs=[];cones=[]
    def block(b,terms):
        start=len(rhs);rhs.extend(np.asarray(b).ravel())
        for rr,cc,v in terms:
            v=np.asarray(v);use=v!=0
            coo_r.extend((start+np.broadcast_to(rr,v.shape)[use]).ravel());coo_c.extend(np.broadcast_to(cc,v.shape)[use].ravel())
            data.extend(v[use].ravel())
    def gate(cols,vals,b):
        block([b],[(0,np.asarray(cols),np.asarray(vals))])
    for j in range(nvar):
        gate([j,nvar+j],[1.,-1.],0.);gate([j,nvar+j],[-1.,-1.],0.);gate([nvar+j],[1.],.12 if j<nmat else .022)
    near=sorted({tuple(x) for x in joint.overlap([f.center for f in labels],[f.r for f in labels])})
    for j in range(len(grid)-1):
        for box in near:gate(nvar+j*m+np.array(box),np.ones(len(box)),.43)
    for s in (-1.,1.):gate([N-1],[s],.4)
    for j,(fs,C,hard,focal) in geometries.items():
        ix=ranges[j];gate(nvar+ix,[f.lip for f in fs],.045)
        di,dp=middle.active.responses(C,fs)
        for key,change,relax in [('inv',di,.001),('pen',dp,.00000035)]:
            for sign in (-1,1):
                ii=np.flatnonzero(C['sgn']==sign);hi=np.max(C[key][ii])
                for a in ii:gate(ix,change[a],hi-C[key][a]+relax)
        for k,(d,K,V) in enumerate(focal):
            r=area_refs[k];inv=np.linalg.inv(d['G'])
            density=np.sqrt(np.linalg.det(d['G']));alpha=np.einsum('pij,pijl->pl',inv,rep.gradG(d,[(False,f) for f in fs]))*density[:,None]/2
            for w in np.atleast_2d(r['weights']):
                cost=w@alpha/(w@np.sqrt(np.linalg.det(r['G']))+fit.core.HARD)
                gate(ix,cost,.000008);gate(ix,-cost,.000008)
    cones.append(clarabel.NonnegativeConeT(len(rhs)))
    mult=(1+target)/(1-target)
    for (states_k,metric,idx) in zip(states,shared,ids,strict=True):
        li=np.linalg.inv(np.linalg.cholesky(metric['metric'][idx]))
        for j,(t,d) in enumerate(zip(metric['times'],states_k,strict=True)):
            weights=joint.temporal(float(t),grid);active=np.flatnonzero(weights);b=joint.spatial.cone(li@d['G'][idx]@li.transpose(0,2,1))
            z=dict(x=d['x'][idx],u=d['u'][idx],W=d['W'][:,idx]);der=[]
            if len(active):
                E=rep.gradG(z,[(True,f) for f in labels]).transpose(0,3,1,2)
                E=joint.spatial.cone(li[:,None]@E@li[:,None].transpose(0,1,3,2))
                der.extend((a*m+np.arange(m),weights[a]*E) for a in active)
            if j in ranges and len(ranges[j]):
                E=rep.gradG(z,[(False,f) for f in geometries[j][0]]).transpose(0,3,1,2)
                E=joint.spatial.cone(li[:,None]@E@li[:,None].transpose(0,1,3,2))
                der.append((ranges[j],E))
            for i,val in enumerate(b):
                for sc,ys in ((1.,-1.),(-mult,1.)):
                    cols=[(np.arange(3),pivot+3*i+np.arange(3),np.full(3,ys)),(0,N-1,np.array(-1.))]
                    cols.extend((np.arange(3)[:,None],rr[None,:],sc*E[i].T) for rr,E in der)
                    block(-sc*val,cols);cones.append(clarabel.SecondOrderConeT(3))
        pivot+=3*len(idx)
    for j,(fs,C,hard,focal) in geometries.items():
        # Use a fixed zero extra bend variable. At these measured points both full physical pencils are constrained.
        base=max(float(abs(K).max()) for d,K,V in focal)
        def shift_block(b,cols):
            translated=[]
            for rows,col,val in cols:
                p=np.asarray(col)
                if np.all(p==len(fs)):continue
                translated.append((rows,ranges[j][p],val))
            block(b,translated)
        middle.pencil_cones(focal,fs,base+.005,len(fs),shift_block,cones)
    A=sparse.coo_matrix((data,(coo_r,coo_c)),shape=(len(rhs),N)).tocsc();b=np.array(rhs)
    q=np.zeros(N);q[-1]=1;q[nvar:nvar+nmat]=.00007;q[nvar+nmat:2*nvar]=.00001
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_threads=1;settings.max_iter=110;settings.time_limit=200.
    s=clarabel.DefaultSolver(sparse.csc_matrix((N,N)),q,A,b,cones,settings).solve()
    z=np.array(s.x);y=np.array(s.z);slack=np.array(s.s)
    matrix=dict(b=b,objective=q,primal=z,dual=y,slack=slack)
    record=dict(status=str(s.status),rows=A.shape[0],nonzeros=A.nnz,variables=N,material_sites=[len(x) for x in ids],time_nodes=grid.tolist(),
                material_columns=nmat,physical_columns=nphys,physical_times=list(ranges),target=target,model_slack=float(z[-1]),
                primal_residual=float(np.max(abs(A@z+slack-b))),dual_residual=float(np.max(abs(q+A.T@y))))
    return z[:nmat].reshape(len(grid)-1,m),{j:z[ix] for j,ix in ranges.items()},record,A,matrix

def main(cfg,src,out):
    tic=time.perf_counter()
    import r940_transfer_the_actual_exterior_calibrated_middle_shape_repair_to_every_time_of_the_registered_spindle_and_update_the_thirty_three_time_common_metric as latest
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    movie=latest.registered(pc,src)
    states=[];shared=[];proofs=[];errors=[];refs=[];residual=0.
    for k in (0,1):
        g=joined.read(src/f'thirty-three-time-common-tensors-after-exposed-middle-spindle-repair-{k}.npz')
        proof=json.loads((src/f'exact-balanced-rays-after-the-physical-middle-repair-{k}.json').read_text())
        frames=[joined.read(src/source_name(j,k,True)) for j in range(33)]
        for j,d in enumerate(frames):
            if not np.array_equal(d['x'],g['x']) or not np.array_equal(d['u'],g['u']):raise ArithmeticError(('Material chart mismatch',j,k))
            T=fit.tangent(d['W']);G=T@T.transpose(0,2,1)
            z=float(np.max(abs(G-g['all_material_tensors'][:,j])/(1+abs(G))))
            if z>2e-10:raise ArithmeticError(('The physical tensor fingerprint changed',j,k,z))
            residual=max(residual,z);d['G']=G
        states.append(frames);shared.append(g);proofs.append(proof);refs.append(frames[0]);errors.append(float(g['actual_error'].max()))
    times=shared[0]['times']
    if not np.array_equal(times,shared[1]['times']):raise ArithmeticError('Temporal samples differ')
    selected=active_times(proofs);weights=np.array(cfg['material_time_slots'],int)
    grid=times[weights]
    fields,degrees=label_columns([(d[0],g) for d,g in zip(states,shared,strict=True)])
    geoms={j:geometry_columns(movie,times,j,states,shared) for j in selected}
    if any(not fs for fs,C,H,f in geoms.values()):raise ArithmeticError('An active physical time has no movable columns')
    c,sp,info,A,save=model(states,shared,fields,grid,geoms,refs,max(errors)-.055)
    sparse.save_npz(out/'actual-thirty-three-time-joint-physical-and-material-cone-matrix.npz',A)
    np.savez_compressed(out/'actual-thirty-three-time-joint-physical-and-material-primal-dual.npz',**save)
    np.savez_compressed(out/'proposed-translating-and-linear-material-discs-on-thirty-three-spindle-times.npz',centers=[f.center for f in fields],
                        axes=[f.e for f in fields],directions=[f.v for f in fields],radii=[f.r for f in fields],degree=degrees,coeff=c,time_controls=grid)
    near=joint.overlap([f.center for f in fields],[f.r for f in fields])
    bound=max(sum((abs(Q(float(v[i]))) for i in ix),Q()) for ix in near for v in c)
    if bound>=Q(1,2):raise ArithmeticError('The proposed finite material map is outside the global derivative budget')
    geometry=[]
    for j,(fs,C,H,focal) in geoms.items():
        ph=sum(abs(a)*f.lip for a,f in zip(sp[j],fs,strict=True))
        if ph>=.08:raise ArithmeticError('Spatial global derivative budget exceeded')
        np.savez_compressed(out/f'proposed-physical-source-at-thirty-three-spindle-time-{j}.npz',**fit.field_data(fs,sp[j]))
        np.savez_compressed(out/f'real-moving-hard-disks-at-thirty-three-spindle-time-{j}.npz',**H)
        np.savez_compressed(out/f'real-active-directed-pairs-at-thirty-three-spindle-time-{j}.npz',**C)
        B,area,bend=joined.phys.measures([d for d,K,V in focal],refs,H,1.)
        geometry.append(dict(time=float(times[j]),index=j,source_shapes=len(fs),contacts=len(C['a']),physical_D=float(ph),
                             rolling=B.tolist(),area=area.tolist(),curvature=bend))
    info.update(elapsed_seconds=time.perf_counter()-tic,original_errors=errors,original_two_jet_to_tensor_error=residual,
                translation_discs=int(np.count_nonzero(degrees==0)),material_D_bound=float(bound),physical=geometry)
    (out/'summary.json').write_text(json.dumps(info,allow_nan=False));print('REGISTERED_THIRTY_THREE_JOINT_PHYSICAL_MATERIAL_MODEL',json.dumps(info,allow_nan=False),flush=True)


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
