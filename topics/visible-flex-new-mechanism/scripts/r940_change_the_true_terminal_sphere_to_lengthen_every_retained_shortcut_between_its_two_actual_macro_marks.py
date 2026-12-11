"""Change the world coefficients and reselect intrinsic paths while retaining a small terminal chord and both signed radii."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix,csr_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.optimize import linprog
import r940_connect_the_actual_spherical_curvature_regions_before_selecting_the_entire_physical_time_path as geo
import r940_test_the_intrinsic_lengths_of_the_three_conformal_marks_on_the_fully_thick_sphere_and_screen_other_triples as fixed
joint,prev,last,actual,pair=geo.joint,geo.prev,geo.last,geo.actual,geo.pair

def paths(x,r,pert):
    n=len(x);edges=cKDTree(x).query_pairs(1.81*r,output_type='ndarray')
    l,m=edges.T;dist=np.linalg.norm(x[l]-x[m],axis=1);ell=2*r*np.arcsin(dist/(2*r))
    bank=[]
    for k in range(pert):
        w=ell if k==0 else ell*(1+.033*np.cos((k*.59+1.21)*(x[l,0]+x[m,0])+(.72+k*.31)*(x[l,1]+x[m,1]))*(1+np.sin((k+.38)*(x[l,2]+x[m,2]))))
        G=coo_matrix((np.r_[w,w],(np.r_[l,m],np.r_[m,l])),shape=(n,n)).tocsr()
        d,pred=dijkstra(G,directed=False,indices=0,return_predecessors=True)
        assert np.isfinite(d[5]);route=tuple(fixed.chain(pred,0,5))
        if route not in bank:bank.append(route)
    return bank

def arc(x,dx,chain,r):
    a=np.array(chain[:-1]);b=np.array(chain[1:]);edge=x[a]-x[b];c=np.linalg.norm(edge,axis=1)
    if np.max(c)>=1.94*r:return None,None
    J=2*r*np.arcsin(c/(2*r));der=None if dx is None else np.einsum('ei,eki->k',edge/(c*np.sqrt(1-(c/(2*r))**2))[:,None],dx[a]-dx[b])
    return J.sum(),der

def chord(x,dx):
    e=x[0]-x[5];c=np.linalg.norm(e)
    return c,None if dx is None else (dx[0]-dx[5])@(e/c)

def true_X(sec,n,der):
    if not der:return sec.metric(n)[1],None
    xy=[];grad=[]
    for a in np.array_split(n,max(1,(len(n)+159)//160)):
        z=sec.metric(a,True);xy.append(z[1]);grad.append(z[-1])
    return np.vstack(xy),np.vstack(grad)

def main():
    q=json.loads(Path(sys.argv[1]).read_text());rt=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda s:np.load(next(rt.rglob(s)));cur=get('complete-three-integral-contact-corrected-spherical-motion.npz');par=get('changed-complete-registered-three-integral-movie.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    store=get('directed-two-physical-endpoint-chains-and-other-shortest-path-screened-witnesses.npz');rays=store['directions1'];axis=get('analytic-reciprocal-sphere-6-0.npz')['axes']
    m=joint.Model(6);m.centers=list(np.split(axis,np.cumsum([2*j+1 for j in range(6)])))
    v=cur['donor'];ang,w=joint.quad(q['quad']);tab=m.tab(ang);raw=last.RawGeometry(axis,ang);z=raw.B@cur['coeff'][0]
    _,_,A,M,_=geo.moments(z,np.zeros_like(z),raw.B@v,w,0.,0.,True);ref=np.array([M,M*M-4*np.pi*A]);offset=float(bal['offset']);target=float(cur['target'])
    def section(c):return prev.Section(m,prev.fit_mass(c,v,tab,w,target)[0],offset,tab,w,v,ref)
    sc=section(cur['coeff'][16]);initial=section(cur['coeff'][0]);orig=sc.c.copy()
    guard=joint.sphere(q['guard'])[0];gt=m.tab(guard);oracle=last.RawGeometry(axis,joint.sphere(q['guard']+1)[0])
    R=q['radius'];D0=8.15285089;macro=8.11832962420-.6*D0-.005
    bank=[];states=[];records=[];trials=[];oldX,_=true_X(sc,rays,False);span=0.
    for it in range(q['steps']+1):
        x,dx=true_X(sc,rays,True);new=paths(x,R,12);val0,_=arc(x,None,new[0],R)
        bank=list(dict.fromkeys(new+bank))[:100]
        vals=[];jac=[];keep=[]
        for z in bank:
            v0,grad=arc(x,dx,z,R)
            if v0 is not None:vals.append(v0);jac.append(grad);keep.append(z)
        bank=keep;active=np.argsort(vals)[:32];g=np.array(jac)[active];rhs=np.array(vals)[active]
        c,dc=chord(x,dx);gg=actual.guards(sc,gt,R);ix=np.unique(np.argpartition(gg,26,axis=0)[:26].ravel());h,J=actual.guards(sc,m.tab(guard[ix]),R,True)
        states.append(sc.c.copy());records.append([it,val0,c,*oracle.budget(sc),span]);np.savez_compressed(out/'physical-shortcut-exchange-on-the-terminal-three-integral-sphere.npz',coefficients=states,accepted=records,attempts=trials,terminal_directions=rays,initial_chord_lower=8.11832962420,radius=R)
        print('ACTUAL MACRO PAIR TERMINAL SHAPE AND SHORTEST UPPER PATH',records[-1],len(bank),flush=True)
        if it==q['steps']:break
        if it==0:
            dr=np.cos(np.arange(len(v)-1)*.66);dr/=np.linalg.norm(dr);step=1.5e-6;cp=sc.c.copy();cm=cp.copy();cp[1:]+=step*dr;cm[1:]-=step*dr
            xp,_=true_X(section(cp),rays,False);xm,_=true_X(section(cm),rays,False);p0=arc(xp,None,new[0],R)[0];m0=arc(xm,None,new[0],R)[0]
            discrepancy=abs((p0-m0)/(2*step)-jac[bank.index(new[0])]@dr)
            print('TRUE PHYSICAL SHORTCUT DERIVATIVE',discrepancy,flush=True);assert discrepancy<.008
        # t is the new path lower objective in this finite upper-bound graph. Fresh shortest paths are exchanged on every trial.
        npar=len(dc);Aub=np.vstack([np.c_[-g,np.ones(len(g))],np.r_[dc,0.],np.c_[-J.reshape(-1,npar),np.zeros(h.size)]])
        bounds=np.r_[rhs,macro-c,h.ravel()-q['contact_margin']]
        scale=q['coeff_step'];sol=linprog(np.r_[np.zeros(npar),-1.],A_ub=csr_matrix(Aub),b_ub=bounds,bounds=[(-scale,scale)]*npar+[(None,9.)],method='highs')
        if not sol.success:break
        ok=False
        for f in .5**np.arange(13):
            cp=sc.c.copy();cp[1:]+=f*sol.x[:-1]
            try:
                ns=section(cp);nx,_=true_X(ns,rays,False);rad=oracle.budget(ns);nc,_=chord(nx,None)
                if min(rad)<R+q['geom_margin'] or nc>macro+1e-7:continue
                fresh=paths(nx,R,3);newval=arc(nx,None,fresh[0],R)[0]
            except (AssertionError,ValueError,FloatingPointError,np.linalg.LinAlgError):continue
            trials.append([it,f,newval,nc,*rad]);bank=list(dict.fromkeys(fresh+bank))[:100]
            if newval>val0+1e-5:
                sc=ns;span=max(np.linalg.norm(nx-oldX,axis=1));ok=True;break
        if not ok:break
    # Brand-new ray graph, including the actual two endpoints and angular samples absent from the work graph.
    fguard=joint.sphere(q['validation'])[0];pr=np.vstack((rays[:6],fguard));ff,_=true_X(sc,pr,False);id0=paths(ff,R,2)[0];fl=arc(ff,None,id0,R)[0]
    model=joint.sphere(3)[0];p,J=pair.maps(par,cur,bal,model,1.);g0,X0,_=initial.metric(model);Ht,Xt,_=sc.metric(p)
    A=joint.gram(joint.local_frame(p),J);L=np.linalg.inv(np.linalg.cholesky(g0));B=A@L.transpose(0,2,1);eig=np.linalg.eigvalsh(joint.gram(B,Ht@B))
    print('PHYSICAL TERMINAL WORLD AFTER REAL SHORTEST-PATH EXCHANGE',len(states)-1,records[0],records[-1],fl,ff.shape,(eig.min(),eig.max()),(np.linalg.norm(ff[0]-ff[5])),flush=True)
    np.savez_compressed(out/'independent-new-terminal-shortcut-and-complete-gram.npz',path=id0,material=pr,positions=ff,spectrum=eig,records=records)
if __name__=='__main__':main()
