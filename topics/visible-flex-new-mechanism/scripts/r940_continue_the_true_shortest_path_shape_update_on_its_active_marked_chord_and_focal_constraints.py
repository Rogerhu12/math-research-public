"""Continue the saved terminal shapes by simultaneous projection of the true chord and sampled tube constraints."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
import r940_change_the_true_terminal_sphere_to_lengthen_every_retained_shortcut_between_its_two_actual_macro_marks as first

geo,joint,prev,last,actual,pair=first.geo,first.joint,first.prev,first.last,first.actual,first.pair

def correct(section,c,refdirs,tab,R,limit,margin):
    """Shortest parameter correction on the currently violated nonlinear faces."""
    ss=section(c)
    for i in range(9):
        vals=actual.guards(ss,tab,R)
        x,dx=first.true_X(ss,refdirs,True)
        length,der=first.chord(x,dx)
        bad=vals<margin
        excess=np.r_[length-limit,(margin-vals[bad])]
        if np.max(excess)<5.e-9:return ss,i,excess[0]
        ids=np.unique(np.nonzero(bad)[0])
        J=actual.guards(ss,tuple(t[ids] for t in tab),R,True)[1] if len(ids) else []
        rows=[];res=[]
        if length>limit:rows.append(der);res.append(length-limit+4.e-7)
        if len(ids):
            rows.extend(-J[bad[ids]])
            res.extend(margin-vals[bad]+1.e-6)
        mat=np.asarray(rows)
        # Regularized minimum norm on the active faces, with Armijo damping
        # when the newly evaluated nonlinear violation fails to contract.
        dr=np.linalg.lstsq(mat,np.array(res),rcond=.0015)[0]
        before=max(length-limit,float(np.max(margin-vals)))
        ok=False
        for f in (1.,.5,.25,.125,.0625):
            cc=ss.c.copy();cc[1:]-=f*dr
            try:
                nn=section(cc);xx=nn.metric(refdirs)[1]
                after=max(first.chord(xx,None)[0]-limit,float(np.max(margin-actual.guards(nn,tab,R))))
            except (AssertionError,ValueError,FloatingPointError,np.linalg.LinAlgError):continue
            if after<before-1.e-10:ss=nn;ok=True;break
        if not ok:break
    raise ValueError('the active physical faces did not close')

def main(contact_type=None):
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda name:np.load(next(src.rglob(name)))
    cur=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    parent=get('physical-shortcut-exchange-on-the-terminal-three-integral-sphere.npz')
    seed=parent['coefficients'][-1]
    if 'saved_parent' in cfg:seed=get(cfg['saved_parent'])['coefficients'][-1]
    alpha=get('analytic-reciprocal-sphere-6-0.npz')['axes'];m=joint.Model(6)
    m.centers=list(np.split(alpha,np.cumsum([2*j+1 for j in range(6)])))
    v=cur['donor'];ang,w=joint.quad(cfg['quad']);tab=m.tab(ang);raw=last.RawGeometry(alpha,ang)
    _,_,A,M,_=geo.moments(raw.B@cur['coeff'][0],np.zeros_like(raw.B@cur['coeff'][0]),raw.B@v,w,0.,0.,True)
    ref=np.array([M,M*M-4*np.pi*A]);offset=float(bal['offset']);target=float(cur['target']);R=cfg['radius']
    def section(c):return prev.Section(m,prev.fit_mass(c,v,tab,w,target)[0],offset,tab,w,v,ref)
    ss=section(seed);marks=parent['terminal_directions'][:6]
    # Two genuine independent address banks, cross-connected as one graph.
    dirs=np.vstack([parent['terminal_directions'],joint.sphere(4)[0]@np.array([[0,1,0],[0,0,1],[1,0,0.]])])
    key=np.round(dirs,12);_,firstids=np.unique(key,axis=0,return_index=True);dirs=dirs[np.sort(firstids)]
    body=joint.sphere(4)[0];grid=last.RawGeometry(alpha,joint.sphere(5)[0]);gt=m.tab(body)
    contact=contact_type(m,R,joint.sphere(5)[0]) if contact_type is not None else None
    macro=8.11832962420-.6*8.15285089-.005
    states=[];rows=[];tries=[];bank=[];scale=cfg['coefstep']
    for it in range(cfg['steps']+1):
        xx,dX=first.true_X(ss,dirs,True);fresh=first.paths(xx,R,6)
        bank=list(dict.fromkeys(fresh+bank))[:100]
        vals=[];der=[];live=[]
        for path in bank:
            value,dp=first.arc(xx,dX,path,R)
            if value is not None:vals.append(value);der.append(dp);live.append(path)
        bank=live;now=first.arc(xx,None,fresh[0],R)[0];c,dc=first.chord(xx,dX)
        vals=np.array(vals);der=np.array(der);ix=np.argsort(vals)[:48]
        if contact is not None:
            _,addresses=contact.separate(ss);contact.add(addresses)
        active_body=contact.chart(body) if contact is not None else body
        gt=m.tab(active_body)
        vals_guard=actual.guards(ss,gt,R)
        ids=np.unique(np.argpartition(vals_guard,25,axis=0)[:25].ravel());v0,J=actual.guards(ss,m.tab(active_body[ids]),R,True)
        states.append(ss.c.copy());rows.append([int(it),float(now),float(c),*map(float,grid.budget(ss))])
        print('ACTUAL PROJECTED CHORD AND INDEPENDENT PATH ADDRESSES',rows[-1],len(bank),len(xx),flush=True)
        np.savez_compressed(out/'projected-terminal-physical-coefficients-and-independent-addresses.npz',coefficients=states,steps=rows,attempts=tries,directions=dirs)
        if it==cfg['steps']:break
        mat=np.vstack([np.c_[-der[ix],np.ones(len(ix))],np.r_[dc,0.],np.c_[-J.reshape(-1,len(dc)),np.zeros(v0.size)]])
        rhs=np.r_[vals[ix],macro-c,v0.ravel()-cfg['face']]
        sol=linprog(np.r_[np.zeros(len(dc)),-1.],A_ub=csr_matrix(mat),b_ub=rhs,bounds=[(-scale,scale)]*len(dc)+[(None,10.)],method='highs')
        if not sol.success:print('infeasible work faces',sol.message,flush=True);break
        ok=False
        for half in range(12):
            f=.5**half;cc=ss.c.copy();cc[1:]+=f*sol.x[:-1]
            try:
                if contact is None:
                    trial,ncorr,err=correct(section,cc,marks,gt,R,macro,cfg['face'])
                else:
                    trial,ncorr,err=contact.project(section,cc,marks,body,macro,cfg['face'])
                rad=grid.budget(trial)
                if min(rad)<R+.0001:raise ValueError('independent focal or support')
                tx,_=first.true_X(trial,dirs,False);new=first.paths(tx,R,1)
                upper=first.arc(tx,None,new[0],R)[0];tc=first.chord(tx,None)[0]
            except (AssertionError,ValueError,FloatingPointError,np.linalg.LinAlgError) as exc:
                if half in (0,6,11):print('Rejected physical proposal',it,f,str(exc),flush=True)
                tries.append([it,f,-1,0,0,0]);continue
            tries.append([it,f,upper,tc,ncorr,float(min(rad))]);bank=list(dict.fromkeys(new+bank))[:100]
            if upper>now+5e-6:
                ss=trial;ok=True;break
        if not ok:print('no further acceptable projected shape; remaining first-order slope',sol.x[-1]-now,flush=True);break
    # Independent denser graph and the actual old pullback clock on this new physical world.
    verify=np.vstack((marks,joint.sphere(5)[0]));vx,_=first.true_X(ss,verify,False);walk=first.paths(vx,R,1)[0];length=first.arc(vx,None,walk,R)[0]
    par=get('changed-complete-registered-three-integral-movie.npz');angles=joint.sphere(3)[0];p,J=pair.maps(par,cur,bal,angles,1.)
    sc0=section(cur['coeff'][0]);G=sc0.metric(angles)[0];K=ss.metric(p)[0];AA=joint.gram(joint.local_frame(p),J)
    L=np.linalg.inv(np.linalg.cholesky(G));B=AA@L.transpose(0,2,1);spectrum=np.linalg.eigvalsh(joint.gram(B,K@B))
    print('FINAL TRUE REPROJECTED WORLD',rows[0],rows[-1],length,len(verify),spectrum.min(),spectrum.max(),flush=True)
    np.savez_compressed(out/'dense-new-two-mark-world-with-true-projected-chord.npz',rays=verify,positions=vx,path=walk,spectrum=spectrum,coeff=ss.c,attempts=tries)

if __name__=='__main__':main()
