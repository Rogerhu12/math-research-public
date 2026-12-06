"""One-sided, material-registered physical rim frames from a flipped convex cap.
Faces are piecewise flat. Both endpoint traces of every subedge are retained;
no smoothing of their normals or change of intrinsic triangulation is used.
"""
from pathlib import Path
import argparse,json
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.optimize import least_squares,minimize

def length(a):return np.linalg.norm(a,axis=-1)
def unit(a):return a/np.maximum(length(a)[...,None],1e-25)
def interp(a,s,L):
    n=len(a);v=np.remainder(s,L)*(n/L);j=np.floor(v).astype(int)
    w=(v-j).reshape((-1,)+(1,)*(a.ndim-1))
    l,c,r,rr=(a[(j+k)%n] for k in (-1,0,1,2))
    return c+w*(.5*(r-l)+w*(l-2.5*c+2*r-.5*rr+w*(.5*(rr-l)+1.5*(c-r))))
def angle(a,b):return np.arctan2(length(np.cross(a,b)),np.einsum('ij,ij->i',a,b))

def restore(stem):
    src=np.load(str(stem)+'-source.npz');orig=src['upper_xyz'];faces=src['faces'];n=int(src['rim'])
    nup=len(faces)-(2*len(src['lower_xyz'])-n-2);scale=float(src['units'])
    order=np.loadtxt(str(stem)+'.initial-order',dtype=int,ndmin=2);poly=np.empty_like(order[:,1:]);poly[order[:,0]]=order[:,1:]
    lines=Path(str(stem)+'.overlay').read_text().splitlines();nv,nf=map(int,lines[0].split())
    vv=np.loadtxt(lines[1:1+nv]);idx=vv[:,0].astype(int);vv=vv[np.argsort(idx)]
    assert np.array_equal(vv[:,0].astype(int),np.arange(nv))
    x=vv[:,1:4]/scale;sp=poly[vv[:,4].astype(int)];sw=vv[:,5:8]
    of=np.loadtxt(lines[nv+1:],dtype=int)
    dv=np.einsum('ij,ij->',x[of[:,0]],np.cross(x[of[:,1]]-x[of[:,0]],x[of[:,2]]-x[of[:,0]]))
    if dv<0:x[:,0]*=-1
    idxs=[];lo=[];hi=[];ends=[];Es=[];Ev=[];Ns=[];srcangle=[];gram=[];linkerr=[];allfaces=[];allU=[]
    ds=np.linalg.norm(orig[1]-orig[0]);L=ds*n
    for va,vb,vc,j,k in of:
        if j>=nup:continue
        ids=[va,vb,vc];p=poly[j]
        weights=(sw[ids,:,None]*(sp[ids,:,None]==p[None,None,:])).sum(axis=1)
        missed=np.max(abs(weights.sum(axis=1)-1));linkerr.append(missed)
        if missed>2.e-6:raise ValueError(('wrong material face',j,missed))
        weights/=weights.sum(axis=1)[:,None];material=weights@orig[p];world=x[ids]
        bmat=material[1:]-material[0];bw=world[1:]-world[0]
        smat=bmat@bmat.T
        if np.linalg.det(smat)<=1e-24:continue
        eig,Q=np.linalg.eigh(smat);Hi=(Q/np.sqrt(eig))@Q.T
        materr=np.max(abs(np.linalg.eigvalsh(Hi@(bw@bw.T)@Hi)-1))
        allfaces.append(ids);allU.append([j,k,materr])
        if np.sum(p<n)!=2:continue
        pair=p[p<n];kk=p[p>=n][0]
        if (pair[0]+1)%n==pair[1]:aa,bb=pair
        elif (pair[1]+1)%n==pair[0]:bb,aa=pair
        else:continue
        ik,ib=[int(np.where(p==v)[0][0]) for v in (kk,bb)]
        on=np.flatnonzero(abs(weights[:,ik])<1e-9)
        if len(on)!=2:continue
        a0,a1=on[np.argsort(weights[on,ib])];w0,w1=weights[[a0,a1],ib]
        if w1-w0<1e-10:continue
        e=unit(orig[bb]-orig[aa]);t=orig[kk]-orig[aa];c=unit(t-(t@e)*e)
        # A tangent in the reference parent face has intrinsic coordinates
        # along its directed boundary edge and inward unit conormal.
        J=np.linalg.solve(np.stack((bmat@e,bmat@c),axis=1),bw)
        idxs.append(aa);lo.append((aa+w0)*ds);hi.append((aa+w1)*ds);ends.append(world[[a0,a1]])
        Es.append(J[0]);Ev.append(J[1]);Ns.append(unit(np.cross(J[1],J[0])))
        srcangle.append(np.arccos(np.clip(c[1],-1,1)));gram.append(materr)
    sort=np.argsort(lo);lo=np.array(lo)[sort];hi=np.array(hi)[sort];ends=np.array(ends)[sort]
    if max(abs(hi[:-1]-lo[1:]),default=0)>1e-7 or abs(lo[0])+abs(hi[-1]-L)>1e-7:raise ValueError('rim coverage gap')
    result=dict(lo=lo,hi=hi,X0=ends[:,0],X1=ends[:,1],Es=np.array(Es)[sort],Ev=np.array(Ev)[sort],
        N=np.array(Ns)[sort],source_conormal_angle=np.array(srcangle)[sort],
        rim_gram_error=np.array(gram)[sort],world_overlay_xyz=x,upper_faces=np.array(allfaces),
        upper_material_face_final_face_gram_error=np.array(allU),max_material_weight_loss=max(linkerr),period=L)
    return result

def evaluated(d,s):
    q=np.remainder(s,d['period']);ix=np.minimum(len(d['hi'])-1,np.searchsorted(d['hi'],q,side='right'))
    z=(q-d['lo'][ix])/(d['hi'][ix]-d['lo'][ix])
    return d['X0'][ix]+z[:,None]*(d['X1'][ix]-d['X0'][ix]),unit(d['Ev'][ix]),d['N'][ix]

def kabsch(x,y):
    u,_,v=np.linalg.svd((x-x.mean(0)).T@(y-y.mean(0)))
    d=np.eye(3);d[2,2]=np.linalg.det(v.T@u.T)
    a=v.T@d@u.T;b=y.mean(0)-x.mean(0)@a.T
    return np.r_[Rotation.from_matrix(a).as_rotvec(),b]

def audit(stem,out,feet,co):
    d=restore(stem);L=d['period'];lo,hi=d['lo'],d['hi']
    # Include every one-sided limit, not only a coarse original edge midpoint.
    s=np.sort(np.r_[np.arange(512)*L/512,lo+1e-8*(hi-lo),hi-1e-8*(hi-lo)])
    x,e,n=evaluated(d,s)
    P=interp(feet['terminal_hard_position'],s,L);T=unit(interp(feet['terminal_hard_forward'],s,L))
    N=unit(interp(feet['terminal_hard_normal'],s,L));U=interp(feet['U'],s,L)
    ah=interp(feet['hard_hinge_angle'],s,L);ap=interp(feet['cap_hinge_angle'],s,L)
    target=interp(co['six'][-1,:,0],s,L);tn=unit(interp(co['N'][-1],s,L))
    te=unit(interp(co['six'][-1,:,1],s,L))
    xi=np.sqrt((1-1.e-6)/(1+1.e-6));r=.946345;b=U/xi
    def gates(q):
        A=Rotation.from_rotvec(q[:3]).as_matrix();Y=x@A.T+q[3:];t=e@A.T;m=n@A.T
        v=Y-P
        arr=[length(v)-b, r*angle(m,N)-b, r*(angle(t,T)-ah-ap)-b]
        for tangent,al in [(T,ah),(t,ap)]:
            along=np.sum(v*tangent,axis=1);trans=length(v-along[:,None]*tangent)
            low=r*(np.sin(al+xi*U/r)-np.sin(al))
            side=r*(np.cos(al)-np.cos(al+b/r))
            radius=4*r*(1-np.cos(b/(2*r)))+2*b*np.sin(al/2)+b-U
            arr.extend([low-along,trans-side,length(v-U[:,None]*tangent)-radius])
        return np.array(arr)
    def mark(q):
        A=Rotation.from_rotvec(q[:3]).as_matrix();Y=x@A.T+q[3:]
        return dict(max_coframe_position=float(max(length(Y-target))),rms_coframe_position=float(np.sqrt(np.mean(length(Y-target)**2))),
            max_coframe_normal_angle=float(max(angle(n@A.T,tn))),max_coframe_inward_angle=float(max(angle(e@A.T,te))))
    q0=kabsch(x,target);q1=kabsch(x,P+U[:,None]*T)
    best=None
    for q in (q0,q1):
        sol=least_squares(lambda g:np.maximum(gates(g),0).ravel(),q,max_nfev=75)
        if best is None or gates(sol.x).max()<gates(best).max():best=sol.x
    op=best.copy();active=set()
    for it in range(9):
        allv=gates(op).ravel();active.update(np.argsort(allv)[-28:].tolist())
        ids=np.array(sorted(active));qeps=np.r_[op,max(allv)+1.e-7]
        sol=minimize(lambda z:z[-1],qeps,method='SLSQP',
            constraints=[dict(type='ineq',fun=lambda z:z[-1]-gates(z[:-1]).ravel()[ids])],
            options=dict(maxiter=120,ftol=1.e-11))
        if not np.all(np.isfinite(sol.x)):break
        old=op.copy();op=sol.x[:-1];vmax=gates(op).max()
        if vmax<gates(best).max():best=op.copy()
        if vmax<=sol.x[-1]+3e-7 or max(abs(op-old))<2e-8:break
    arr=gates(best);w=np.unravel_index(np.argmax(arr),arr.shape)
    np.savez_compressed(out/(stem.name+'-upper-rim-all-registration.npz'),**d,material_s=s,upper_x=x,upper_inward=e,upper_n=n,
        hard_x=P,hard_forward=T,hard_n=N,U=U,coframe_x=target,coframe_inward=te,coframe_normal=tn,
        optimal_pose=best,initial_pose=q0,all_gate_residuals=arr,gate_names=np.array(['path','normal','turn','forward','transverse','shoot','back_forward','back_transverse','back_shoot']))
    printdata=dict(stem=stem.name,segments=len(lo),upper_overlay=len(d['upper_faces']),max_rim_gram=max(d['rim_gram_error']),
        src_conormal_angle=max(d['source_conormal_angle']),max_upper_subface_gram=max(d['upper_material_face_final_face_gram_error'][:,2]),
        initial_worst=float(gates(q0).max()),final_worst=float(arr.max()),gate=int(w[0]),s=float(s[w[1]]),
        per_gate=np.max(arr,axis=1).tolist(),**mark(best))
    return printdata

def main(args):
    out=args.out;out.mkdir(exist_ok=True,parents=True)
    feet=np.load(args.feet);co=np.load(args.coframe);ret=[]
    for f in sorted(args.cap.glob('*-source.npz')):
        stem=f.with_name(f.name[:-len('-source.npz')]);src=np.load(f)
        if src['shift']==0:continue
        try:row=audit(stem,out,feet,co)
        except Exception as e:row=dict(stem=stem.name,error=repr(e))
        ret.append(row);print('WHOLE_CONVEX_CAP_PLACEMENT',json.dumps(row),flush=True)
        (out/'full-registered-cap-gates.json').write_text(json.dumps(ret,indent=2))
if __name__=='__main__':
    pa=argparse.ArgumentParser();pa.add_argument('--cap',type=Path,required=True);pa.add_argument('--feet',type=Path,required=True)
    pa.add_argument('--coframe',type=Path,required=True);pa.add_argument('--out',type=Path,required=True);main(pa.parse_args())
