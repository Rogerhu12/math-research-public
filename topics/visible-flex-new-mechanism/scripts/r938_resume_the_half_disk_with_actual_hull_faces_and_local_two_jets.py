"""Continue a real half-disk state with local spatial two-jets and hull support rows."""
import argparse
from functools import lru_cache,partial
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.spatial import ConvexHull
import r938_two_mesh_spatial_steps_with_interior_and_exterior_ball_centers as run
from r938_embedded_half_disk_overhang_and_51_physical_directions import (
    OverhangGrid,check as prior_check,FOLD_ID)
from r938_half_radius_disk_and_the_translated_wider_parallel_wall import EDGE,END,FLAT,SIX

ID='R938-half-disk-same-material-retained-51-and-local-195-with-hull-support-v1'
KNOTS=(.04,.10,.18,.35,.70,1.30,2.,2.70,3.20,3.47,3.59,3.66,3.715)
COUNT=51+3*5*len(KNOTS)
BASE_SCORE=run.scores
BASE_ROWS=run.rows_at

def physical_coefficients(q,parent):
    result=np.array(q,dtype=float,copy=True)
    result[:51]+=parent
    return result

class Grid(OverhangGrid):
    def __init__(self,nr,na,parent):
        super().__init__(nr,na); self.parent=parent
        knots=np.r_[np.repeat(EDGE,6),KNOTS,np.repeat(END-FLAT,6)]
        ns=len(knots)-6
        spl=BSpline(knots,np.eye(ns),5)
        vals=[]
        for i in (0,1,2):
            z=spl(np.clip(self.s,EDGE,END-FLAT),nu=i)[:,3:-3]
            z[(self.s<EDGE)|(self.s>END-FLAT)]=0.
            vals.append(z)
        p=self.phi
        modes=(np.c_[np.ones_like(p),np.cos(p),np.sin(p),np.cos(2*p),np.sin(2*p)],
               np.c_[np.zeros_like(p),-np.sin(p),np.cos(p),-2*np.sin(2*p),2*np.cos(2*p)],
               np.c_[np.zeros_like(p),-np.cos(p),-np.sin(p),-4*np.cos(2*p),-4*np.sin(2*p)])
        self.local=np.stack([np.einsum('si,pj->spij',vals[i],modes[j]).reshape(
            len(self.s),len(p),-1) for i,j in SIX],axis=-2)

    @lru_cache(maxsize=1)
    def computed(self,key):
        q=physical_coefficients(np.frombuffer(key,dtype='<f8'),self.parent)
        return super().jets(q[:51])+np.einsum('...ij,jk->...ik',self.local,q[51:].reshape(-1,3))
    def jets(self,q):
        return self.computed(np.asarray(q,dtype='<f8').tobytes())

def support(grid,q,report):
    P,n,_,g=grid.state(q,0.)
    tau=report['required_radius'];I=P-tau*n
    all_ids=np.arange(len(P))
    # Include the Enneper open continuation, the entire fixed core, and all wall marks.
    end=grid.active_start+(np.searchsorted(grid.s,EDGE,side='right'))*grid.na
    hard=np.r_[np.arange(end),np.arange(grid.active_stop,len(P))]
    normals=ConvexHull(P).equations[:,:3]
    normals=np.vstack((np.array([[0.,0.,1.],[0.,0.,-1.]]),normals))
    top={'all':[],'hard':[]};topaxis=None
    for j in range(0,len(normals),96):
        raw=normals[j:j+96]
        dirs=raw/np.linalg.norm(raw,axis=1)[:,None]
        ps=P@dirs.T
        support_ids=ps.argmax(axis=0)
        for label,ids in (('all',all_ids),('hard',hard)):
            centers=I[ids]@dirs.T
            si=ids[centers.argmax(axis=0)]
            gaps=np.einsum('ij,ij->i',I[si]-P[support_ids],dirs)+tau
            for k,(gap,src,dst,u) in enumerate(zip(gaps,si,support_ids,dirs,strict=True)):
                item=(float(gap),int(src),int(dst),u.tolist())
                top[label].append(item)
                if j+k==0 and label=='hard':topaxis=item
    result={}
    for label,items in top.items():
        chosen=[]
        for item in sorted(items,key=lambda a:-a[0]):
            if all(np.dot(item[3],r[3])<.98 for r in chosen):
                chosen.append(item)
                if len(chosen)==12:break
        result[label]=chosen
    result['upward_hard']=topaxis
    result['hull_directions']=len(normals)-2
    result['maximum_height']=float(P[:,2].max())
    result['hard_inner_ball_height']=float((I[hard,2]+tau).max())
    result['source_and_surface_labels']=[grid.label(i) for i in topaxis[1:3]]
    return result

def assess(grid,q):
    row=prior_check(grid,q)
    row['support']=support(grid,q,row)
    y=grid.jets(q)
    A=y[...,1,:];B=y[...,2,:]/grid.d[:,None,None]
    E=(A*A).sum(axis=-1);F=(A*B).sum(axis=-1);G=(B*B).sum(axis=-1)
    lam=np.linalg.eigvalsh(np.stack((E,F,F,G),axis=-1).reshape(E.shape+(2,2)))
    idx=np.unravel_index(np.argmin(lam[...,0]),E.shape)
    row['lowest_metric']={'s':float(grid.s[idx[0]]),'phi':float(grid.phi[idx[1]]),
      'eigenvalues':lam[idx].tolist(),'area_relative':float(np.linalg.norm(np.cross(A[idx],B[idx])))}
    return row

def selection_rows(grid,q,old,sel):
    out=BASE_ROWS(grid,q,old,sel)
    P,n,_,_=grid.state(q,0.)
    a,b=old['diameter_pair'];D=np.linalg.norm(P[a]-P[b]);tau=.1*D
    extra=[]
    for r in old['support']['all']+old['support']['hard']+[old['support']['upward_hard']]:
        _,i,j,u=r;u=np.asarray(u,float)
        gap=u@(P[i]-tau*n[i]-P[j])+tau
        extra.append(16*max(0.,gap)/D)
    return np.r_[out,extra]

def scores(reports):
    return [b+(8/r['diameter'])*(max(0.,r['support']['all'][0][0])
              +max(0.,r['support']['upward_hard'][0])) for r,b in zip(reports,BASE_SCORE(reports),strict=True)]

def main():
    p=argparse.ArgumentParser()
    p.add_argument('cfg',type=Path);p.add_argument('parent',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();cfg=json.loads(args.cfg.read_bytes())
    prev=json.loads(args.parent.read_bytes());parent=np.array(prev['q'],dtype='<f8')
    sha=hashlib.sha256(parent.tobytes()).hexdigest()
    if not (prev['identity']==FOLD_ID and parent.shape==(51,) and np.isfinite(parent).all()
            and sha==cfg['parent_q_sha256']==prev['q_sha256'] and prev['work_accepts']==4
            and prev['all_sampled_gates']==0):
        raise ValueError('parent state identity does not match the completed 51-coefficient solve')
    args.out.mkdir(parents=True,exist_ok=True)
    run.ID=ID;run.N=COUNT;run.Grid=partial(Grid,parent=parent)
    run.check=assess;run.scores=scores;run.rows_at=selection_rows
    try:
        state=run.solve(cfg,args.out)
    except Exception as exc:
        run.write(args.out/'failure.json',{'exception':repr(exc),'parent_q_sha256':sha})
        raise
    finally:
        if (args.out/'state.json').is_file():
            state=json.loads((args.out/'state.json').read_bytes())
            actual=physical_coefficients(state['q'],parent)
            run.write(args.out/'physical-coefficients.json',{
                'identity':ID,'parent_q_sha256':sha,'physical_q':actual.tolist(),
                'physical_q_sha256':hashlib.sha256(actual.astype('<f8').tobytes()).hexdigest(),
                'old_51_increments_and_195_new_q':state['q'],'actual_cost_ns':state['exclusive_total_ns']})
    for i,r in enumerate(state['last']):
        print('R938_HULL_STATE',i,json.dumps({k:r[k] for k in ('diameter','strain','curv','ball',
            'hold','complementary','phase_zero_interior','lowest_metric','support')},sort_keys=True))
    print('R938_HULL_FINAL',json.dumps({k:state[k] for k in ('identity','status','work_accepts',
       'all_sampled_gates','counts','exclusive_science_ns','exclusive_total_ns')},sort_keys=True))
if __name__=='__main__':main()
