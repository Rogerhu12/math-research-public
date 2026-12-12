"""Choose material strain extrema off-grid, then fit independent physical jets of the two actual sheets."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import linprog,minimize
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.transform import Rotation
import r940_move_the_actual_registered_strain_of_both_opposite_gauss_sheets_with_an_area_neutral_prescribed_second_jet as orig
paired,base,core,joint,free,power=orig.paired,orig.base,orig.core,orig.joint,orig.free,orig.power
normal_frame,transpose,clock=orig.normal_frame,orig.transpose,orig.clock

def refined_extrema(nmat,gridlog,t,material_jets,fixed_tensor,starts):
    indices=np.argsort(-np.max(abs(gridlog),axis=1));taken=[];records=[]
    def measure(n):
        J=material_jets(t,n)[2];W=fixed_tensor(n)
        return np.log(np.linalg.eigvalsh(W@(transpose(J)@J)@transpose(W)))
    for ix in indices:
        initial=nmat[ix]
        if any(abs(np.dot(initial,old))>.992 for old in taken):continue
        taken.append(initial)
        eig=int(np.argmax(abs(gridlog[ix])));sign=np.sign(gridlog[ix,eig]);E=normal_frame(initial[None])[0]
        def value_and_grad(x):
            e=2e-5;pts=np.array([x,x+[e,0],x-[e,0],x+[0,e],x-[0,e]])
            vv=-sign*measure(core.normalize(initial+pts@E.T))[:,eig]
            return vv[0],np.array([vv[1]-vv[2],vv[3]-vv[4]])/(2*e)
        res=minimize(value_and_grad,[0.,0.],jac=True,bounds=[(-.13,.13)]*2,method='L-BFGS-B',
                     options=dict(maxiter=22,ftol=1e-14,gtol=3e-7,maxls=14))
        n=core.normalize((initial+E@res.x)[None])[0];peak=max(abs(measure(n[None])[0]))
        if not any(n@q[1]>.999995 for q in records):
            records.append((float(peak),n,float(np.linalg.norm(res.jac)),float(np.max(abs(res.x))),int(ix)))
        if len(taken)>=starts:break
    return sorted(records,key=lambda z:-z[0])

def dual_coeffs(data,q):
    J,JN,W,Z,weight,F,R,move,room=data
    cm0,cp0=q.reshape(2,3);ds=(cp0-cm0)/2;ss=(cp0+cm0)/2
    mean=weight@F
    cd=np.r_[ds,-mean[:3]@ds/mean[3]]
    w=weight*np.trace(R[1]-R[0],axis1=1,axis2=2);v=weight*np.trace(R[1]+R[0],axis1=1,axis2=2)
    dQ=np.einsum('nkij,k->nij',Z,cd);cof=dQ[:,::-1,::-1].copy();cof[:,0,1]*=-1;cof[:,1,0]*=-1
    wr=w@F;zr=wr+2*np.einsum('n,nkij,nij->k',weight,Z,cof)
    if abs(zr[3])<.2*abs(wr[3]) or abs(zr[3])<1e-16:raise ArithmeticError('vanished mixed area denominator')
    cs=np.r_[ss,-(zr[:3]@ss+(v@F)@cd)/zr[3]]
    return np.stack((cs-cd,cs+cd))

def dual_values(data,q,full=False):
    J,JN,W,Z,weight,F,R,move,room=data
    co=dual_coeffs(data,q);dR=[np.einsum('nkij,k->nij',Z,c) for c in co]
    DV=np.concatenate(dR)@JN;U=J+DV
    vals=np.log(np.linalg.eigvalsh(W@(transpose(U)@U)@transpose(W)))
    if not full:return vals
    shifts=[np.einsum('nki,k->ni',move,c) for c in co]
    debit=max(np.max(np.linalg.norm(u,axis=1)) for u in shifts)
    radius=min(np.min(abs(np.linalg.eigvalsh(rr+v))) for rr,v in zip(R,dR))
    newarea=weight@(np.linalg.det(R[1]+dR[1])-np.linalg.det(R[0]+dR[0])-np.linalg.det(R[1])+np.linalg.det(R[0]))
    newmean=.5*weight@np.trace(dR[1]-dR[0],axis1=1,axis2=2)
    return vals,debit,radius,min(np.min(z) for z in room)-debit,co,float(newarea),float(newmean)

def direction(data,trust):
    q=np.zeros(6);hist=[]
    for _ in range(7):
        val=dual_values(data,q).ravel();peak=max(abs(val));eps=2e-7*max(1,trust)
        dq=eps*np.eye(6)
        grad=np.stack([((dual_values(data,q+v)-dual_values(data,q-v))/(2*eps)).ravel() for v in dq],axis=1)
        A=np.r_[np.c_[grad,-np.ones(len(val))],np.c_[-grad,-np.ones(len(val))]]
        res=linprog([0]*6+[1],A_ub=A,b_ub=np.r_[-val,val],bounds=[(-trust-x,trust-x) for x in q]+[(0,None)],method='highs')
        if not res.success:break
        for alpha in (1.,.5,.25,.125,.0625,.03125):
            z=q+alpha*res.x[:6]
            try:price=np.max(abs(dual_values(data,z)))
            except ArithmeticError:continue
            if price<peak-2e-10:q=z;hist.append((peak,price,alpha));break
        else:break
    return q,hist
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda name:np.load(next(root.rglob(name)))
    seed=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    saved=get('continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz')
    axes=seed['axes'];P=seed['physical'];rawfield=seed['field'];mat=seed['material']
    L=int(np.sqrt(rawfield.shape[1]))-1
    def coefficients(t):
        a=(1-t)*rawfield[0]+t*rawfield[1]+t*(1-t)*np.einsum('j,jab->ab',np.cos(np.arange(len(rawfield)-2)*np.arccos(2*t-1)),rawfield[2:])
        a[:mat.shape[1]]+=np.einsum('j,jab->ab',clock(t)[1:],mat)
        return a
    def material(t,n):
        a=coefficients(t);H,X,Y=core.smooth.basis(n,L);v=H@a;z=np.linalg.norm(v,axis=1);ray=v/z[:,None]
        F=np.stack((X@a,Y@a),axis=2)
        return ray,(F-ray[:,:,None]*np.einsum('ni,nij->nj',ray,F)[:,None,:])/z[:,None,None]
    model=joint.Model(6);model.centers=list(np.split(axes,np.cumsum([2*k+1 for k in range(6)])))
    pts,ws=joint.quad(cfg['quad']);tab=model.tab(pts);raw=free.first.last.RawGeometry(axes,pts)
    ref=raw.B@old['coeff'][0];don=old['donor']
    _,_,A0,M0,_=free.geo.moments(ref,np.zeros_like(ref),raw.B@don,ws,0.,0.,True)
    off=float(bal['offset'])+float(saved['offset'])
    def section(c):return free.prev.Section(model,c,off,tab,ws,don,[M0,M0*M0-4*np.pi*A0])
    working=list(seed['times']);sections={}
    def physical(t):
        if t not in sections:sections[t]=section(clock(t)@P)
        return sections[t]
    def material_jets(t,n):
        ray,F=material(t,n);X,N,V,D,E=base.surface(free.first.last.RawGeometry(axes,ray),ray,physical(t))
        C=transpose(normal_frame(N));dr=transpose(E)@F
        return X,N,C@V@dr,C@D@dr,ray
    def fixed_tensor(n):
        gg=[]
        for t in working:
            J=material_jets(t,n)[2];gg.append(transpose(J)@J)
        return np.linalg.inv(np.linalg.cholesky(power.solve(np.stack(gg,axis=1),(2,8,32,64),5e-15)[0]))
    nmat=joint.sphere(cfg['material_level'])[0]@Rotation.from_rotvec([-.051,.093,.017]).as_matrix()
    wh=np.concatenate([fixed_tensor(a) for a in np.array_split(nmat,max(1,len(nmat)//128))])
    georays=joint.sphere(cfg['inverse_level'])[0]@Rotation.from_rotvec([.052,-.029,.066]).as_matrix()
    rec=get('actual-opposite-unexposed-gauss-sheets-and-the-linear-area-rows.npz')['domains']
    bank=[];details=[];logs=[]
    for t in cfg['times']:
        sc=physical(t);X,N,J,JN,ray=material_jets(t,nmat)
        full=np.log(np.linalg.eigvalsh(wh@(transpose(J)@J)@transpose(wh)));pks=np.max(abs(full),axis=1)
        gp,gN,gJ,gJN,gS,_=paired.jets(sc,axes,georays);ks=np.linalg.eigvalsh((gS+transpose(gS))/2);det=ks[:,0]*ks[:,1]
        eq=ConvexHull(gp).equations;clear=paired.interior(gp,eq)
        realmap=material(t,nmat)[0];lookup=cKDTree(realmap);known=[]
        for sign in (-1,1):known.append(np.flatnonzero((sign*det>0)&(clear>.003)&(np.min(abs(ks),axis=1)>.015)))
        realroots=refined_extrema(nmat,full,t,material_jets,fixed_tensor,cfg['refined_starts'])
        active=[]
        print('REFINED SPATIAL MAXIMA OF THE ACTUAL FROZEN TENSOR',t,[(v,n.tolist(),g,x) for v,n,g,x,i in realroots],flush=True)
        for peak,matray,grad,bbox,ix in realroots:
            X1,nn,jv,jn,ray1=material_jets(t,matray[None]);normal=nn[0]
            if paired.interior(X1,eq)[0]<.002:continue
            sign=np.linalg.det(jn[0]@np.linalg.inv(jv[0]))>0;other=known[0 if sign else 1]
            for oi in other[np.argsort(np.linalg.norm(gN[other]-normal,axis=1))[:15]]:
                if np.dot(ray1[0],georays[oi])>.978:continue
                try:
                    r1,xx,R,err=paired.invert(sc,axes,normal,georays[oi],normal[None])
                    if (np.linalg.det(R[0])>0)==sign or paired.interior(xx,eq)[0]<.002:continue
                    arms=([r1[0],ray1[0]] if sign else [ray1[0],r1[0]])
                    active.append((peak,normal,arms,matray,grad));break
                except (ArithmeticError,np.linalg.LinAlgError):continue
            if len(active)>=cfg['active_disks']:break
        for active_price,n0,starts,matray,grad in active:
            for delta in cfg['normal_halfwidths']:
                try:
                    def sites(nr,na):
                        cel,w=paired.disk(n0,float(np.arctan(delta)),nr,na)
                        e=normal_frame(n0[None])[0];ang=2*np.pi*(np.arange(na)+.43)/na
                        circle=np.cos(ang)[:,None]*e[:,0]+np.sin(ang)[:,None]*e[:,1]
                        boundary=core.normalize(n0+delta*circle)
                        ns=np.vstack((n0,cel,boundary));wt=np.r_[0,w,np.zeros(na)]
                        f,Z,move=orig.support_jets(ns,n0,delta);J0=[];N0=[];G0=[];Rs=[];cr=[]
                        for v0 in starts:
                            rays,x,RR,err=paired.invert(sc,axes,n0,v0,ns)
                            rr=orig.inverse_material(lambda n:material(t,n),rays,nmat[lookup.query(rays)[1]])
                            xx,n2,jv,jn,_=material_jets(t,rr)
                            if np.max(np.linalg.norm(n2-ns,axis=1))>3e-8:raise ArithmeticError('material inverse')
                            J0.append(jv);N0.append(jn);G0.append(fixed_tensor(rr));Rs.append(jv@np.linalg.inv(jn));cr.append(paired.interior(xx,eq))
                        if np.max(np.linalg.det(Rs[0]))>=0 or np.min(np.linalg.det(Rs[1]))<=0 or np.min(cr)<.0002:raise ArithmeticError('sheets or hull')
                        wgt=np.trace(Rs[1]-Rs[0],axis1=1,axis2=2)
                        if np.min(wgt)*np.max(wgt)<=0:raise ArithmeticError('area donor changes sign')
                        return np.concatenate(J0),np.concatenate(N0),np.concatenate(G0),Z,wt,f,Rs,move,cr
                    work=sites(cfg['radial'],cfg['azimuth']);q,hist=direction(work,cfg['trust'])
                    if not hist:continue
                    test=sites(cfg['audit_radial'],cfg['audit_azimuth']);b0=dual_values(test,np.zeros(6))
                    v0=np.max(abs(b0))
                    for alpha in (1,.5,.25,.125,.0625,.03125,.015625):
                        z=q*alpha;vals,debit,radius,room,co,area,mean=dual_values(test,z,True);v1=np.max(abs(vals))
                        if v1<v0-2e-11 and room>0 and radius>cfg['required_radius']:break
                    else:alpha=0.;z=q;vals,debit,radius,room,co,area,mean=dual_values(test,z,True);v1=np.max(abs(vals))
                    n=len(vals)//2;iso=cfg['audit_azimuth'];cb=max(abs(b0[0]).max(),abs(b0[n]).max())
                    edge=max(abs(b0[n-iso:n]).max(),abs(b0[-iso:]).max())
                    alt=dual_coeffs(work,z);tr=q.reshape(2,3)
                    info=dict(t=t,active=active_price,normal=n0.tolist(),material=matray.tolist(),gradient=grad,roots=[x.tolist() for x in starts],
                            delta=delta,hessians=z.reshape(2,3).tolist(),max_difference_of_the_two_hessians=float(np.max(abs(z[:3]-z[3:]))),
                            positive_negative_coefficients=co.tolist(),independent_compensator_difference=float(np.max(abs(alt-co))),
                            before=float(v0),after=float(v1),at_center_before=b0[[0,n]].tolist(),at_center_after=vals[[0,n]].tolist(),
                            original_boundary_peak=float(edge),original_central_peak=float(cb),debit=debit,radius=radius,hull=room,
                            area=area,mean=mean,worked=len(hist),accepted_scale=alpha)
                    details.append(info)
                    if alpha:bank.append(info)
                    print('INDEPENDENT TWO-SHEET FROZEN MATERIAL RESULT',json.dumps(info),flush=True)
                    if alpha and v0-v1>cfg['stop_gain']:break
                except (ArithmeticError,np.linalg.LinAlgError,AssertionError) as e:
                    print('UNRESOLVED OFF-GRID PHYSICAL PATCH',t,delta,str(e),flush=True)
        (out/'refined-material-extrema-and-independent-area-solved-two-sheet-directions.json').write_text(json.dumps(dict(results=details,accepted=bank)))
if __name__=='__main__':main()
