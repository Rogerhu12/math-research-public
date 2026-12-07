"""Continue an initially convex cap through its physical hard-ring load.

A fixed polyhedral disk metric is represented by triangle lengths. At a
coplanar internal edge of an intrinsically convex quadrilateral, unfold the
old pair of triangles and insert the other diagonal. This preserves the
marked metric on the entire quadrilateral; all fold events are recorded.
"""
from pathlib import Path
import argparse,json
import numpy as np
from scipy.spatial import ConvexHull
from scipy.linalg import svd,lstsq
from r940_restore_every_upper_material_rim_subedge_and_fit_one_rigid_placement_to_the_full_hard_receiver import interp
from r940_continue_four_complete_registered_cap_meshes_in_their_edge_length_kernel_and_restore_every_material_subface import Cap
def norm(a):return np.linalg.norm(a,axis=-1)
def unit(a):return a/np.maximum(norm(a)[...,None],1e-28)
def key(i,j):return tuple(sorted((int(i),int(j))))
def make(ref,n):
    hull=ConvexHull(ref);f=[]
    y0=np.median(ref[:n,1])
    if np.ptp(ref[:n,1])>1e-7:raise ValueError(('wrong actual rim',np.ptp(ref[:n,1])))
    for row,eq in zip(hull.simplices,hull.equations):
        if np.max(abs(ref[row,1]-y0))<1e-8:continue
        a,b,c=ref[row]
        if np.dot(np.cross(b-a,c-a),eq[:3])<0:row=row[[0,2,1]]
        f.append(row)
    f=np.array(f);ids=np.unique(f);inv=np.full(len(ref),-1,int);inv[ids]=np.arange(len(ids))
    if min(inv[:n])<0:raise ValueError('missing physical rim mark')
    x=ref[ids].copy();f=inv[f];cap=Cap.__new__(Cap)
    cap.faces=f;cap.nv=len(x);cap.letters=inv[np.arange(4)*n//4]
    lengths={key(i,j):float(norm(x[i]-x[j])) for face in f for i,j in zip(face,np.roll(face,-1))}
    return cap,x,lengths,inv[:n],ids

def update(cap,d):
    es={};G=[]
    for k,face in enumerate(cap.faces):
        i,j,l=face;x,y,z=[d[key(a,b)] for a,b in ((i,j),(i,l),(j,l))]
        q=(x*x+y*y-z*z)/2;G.append([[x*x,q],[q,y*y]])
        for a,b,c in ((i,j,l),(j,l,i),(l,i,j)):es.setdefault(key(a,b),[]).append((k,a,b,c))
    cap.edges=np.array(list(es));cap.ll=np.array([d[e] for e in es])
    ev,u=np.linalg.eigh(G)
    if np.min(ev)<1e-14:raise ValueError('collapsed intrinsic face')
    cap.wh=(u/np.sqrt(ev[:,None,:]))@u.transpose(0,2,1)
    inside=[(i,a,b,c,j,v) for entries in es.values() if len(entries)==2 for (i,a,b,c),(j,bb,aa,v) in [entries] if a==aa and b==bb]
    if len(inside)!=sum(len(a)==2 for a in es.values()) or any(len(a)>2 for a in es.values()):raise ValueError('nonoriented disk')
    return np.array(inside,dtype=int),{e for e,o in es.items() if len(o)==1}

def folding(x,tab):
    fi,a,b,c,gj,d=tab.T
    return np.sum((x[d]-x[a])*unit(np.cross(x[b]-x[a],x[c]-x[a])),axis=1)

def flip(cap,x,lengths,row):
    fi,a,b,c,gi,d=map(int,row);ab=key(a,b);cd=key(c,d)
    if cd in lengths:return None
    base=lengths[ab]
    def unfolded(j):
        ac=lengths[key(a,j)];bc=lengths[key(b,j)]
        u=(base*base+ac*ac-bc*bc)/(2*base)
        return u,np.sqrt(max(0,ac*ac-u*u))
    uc,hc=unfolded(c);ud,hd=unfolded(d);p=(uc*hd+ud*hc)/(hc+hd)
    if not 1.e-7*base<p<(1-1.e-7)*base:return None
    intrinsic=np.hypot(uc-ud,hc+hd);real=norm(x[c]-x[d])
    if abs(intrinsic-real)>3.e-7:return None
    cap.faces[[fi,gi]]=[[c,d,b],[d,c,a]];del lengths[ab];lengths[cd]=float(intrinsic)
    return dict(old=[a,b],new=[c,d],faces=[fi,gi],old_opposites=[c,d],base=base,
                development=[uc,hc,ud,-hd],intersection=p,new_length=float(intrinsic),real_error=float(abs(intrinsic-real)))

def data(root,feet,s):
    L=float(feet['period']);foot=interp(feet['hard_s_lift'],s,L);ds=interp(feet['ds_dy'],s,L)
    # Interpolating a lifted periodic coordinate across its endpoint requires
    # removing its degree-one linear part first.
    foot=s+interp(feet['hard_s_lift']-feet['upper_s'],s,L)
    out=[]
    for file in sorted(root.rglob('d180-phase*-negative-belt.npz')):
        with np.load(file) as z:
            phase=float(z['phase']);v=z['v'];i=int(np.argmin(abs(v-.30)))
            if abs(v[i]-.30)>1e-8:raise ValueError('missing true hard cut')
            all_jets=z['jets']
            jet=all_jets[i];normal=unit(np.cross(jet[:,1],jet[:,2]))
            if abs(phase)<1e-10:
                si=z['s'];iv=int(np.argmin(abs(z['v'])))
                if abs(z['v'][iv])>1e-12 or abs(si[0])>1e-10 or max(abs(si-np.arange(len(si))*L/len(si)))>1e-8:
                    raise ValueError('initial physical waist grid')
                initial_rim=interp(all_jets[iv,:,0],s,L)+np.array([0.,1.34,0.])
        v=foot+.32*phase/.95
        jp=interp(jet,v,L);forward=unit(jp[:,1]+ds[:,None]*jp[:,2])
        current=dict(phase=phase,P=jp[:,0],T=forward,N=unit(interp(normal,v,L)),U=interp(feet['U'],s,L),
                     angle=interp(feet['hard_hinge_angle'],s,L))
        if abs(phase)<1e-10:current['physical_initial_rim']=initial_rim
        out.append(current)
    out.sort(key=lambda z:z['phase'])
    if len(out)!=5:raise ValueError(('true phase count',len(out)))
    # The original 384-station cache is an independent computation of the
    # shifted terminal world; it also determines the shift convention.
    err=max(norm(out[-1]['P']-interp(feet['terminal_hard_position'],s,L)))
    if err>.001:raise ValueError(('terminal material registration',err))
    return out,float(err)

def prices(x,idx,h):
    z=x[idx]-h['P'];T=h['T'];U=h['U'];a=h['angle'];r=.94634
    xi=np.sqrt((1-1e-6)/(1+1e-6));b=U/xi;para=np.sum(z*T,axis=1);off=z-para[:,None]*T
    low=r*(np.sin(a+xi*U/r)-np.sin(a));side=r*(np.cos(a)-np.cos(a+b/r))
    radius=4*r*(1-np.cos(b/(2*r)))+2*b*np.sin(a/2)+b-U
    e=z-U[:,None]*T
    vals=np.stack((norm(z)-b,low-para,norm(off)-side,norm(e)-radius))
    grad=np.stack((unit(z),-T,unit(off),unit(e)))
    return vals,grad,e

def align_initial_material(ref,idx,h):
    """Restore the origin used by the material sampler, without fitting a pose.

    The reference generator saves every true upper point with WALL_END
    subtracted from its world y component. A single inverse translation
    restores the true initial embedding, including all interior vertices.
    """
    transformed=ref.copy()
    transformed[:,1]+=1.34
    target=h['physical_initial_rim']
    detail=dict(translation=[0.,1.34,0.],source_center=ref[idx].mean(axis=0).tolist(),
                target_center=target.mean(axis=0).tolist(),rim_error=norm(transformed[idx]-target).tolist(),
                before_gates=prices(ref,idx,h)[0].max(axis=1).tolist(),
                after_gates=prices(transformed,idx,h)[0].max(axis=1).tolist())
    return transformed,detail

def advance(cap,x,lengths,idx,h,path,n,stage,allow_flips):
    tab,bd=update(cap,lengths);events=[];history=[];tabu=set()
    if bd!={key(a,b) for a,b in zip(idx,np.roll(idx,-1))}:raise ValueError('upper disk boundary changed')
    for it in range(180):
        val,grad,err=prices(x,idx,h);cost=np.sum(np.maximum(val+.012,0)**2)+.025*np.sum(err**2)
        M,_=cap.matrix(x);_,ss,vt=svd(M,full_matrices=True);Z=vt[np.sum(ss>1.e-9*ss[0]):].T
        zs=Z.reshape(len(x),3,-1)[idx]
        jac=np.einsum('kni,nij->knj',grad,zs);active=val>-.012
        J=np.vstack((jac[active],np.sqrt(.025)*zs.reshape(-1,Z.shape[1]),np.eye(Z.shape[1])*.14))
        residual=np.r_[np.maximum(val[active]+.012,0),np.sqrt(.025)*err.ravel(),np.zeros(Z.shape[1])]
        d=(Z@lstsq(J,-residual,cond=1.e-10)[0]).reshape(-1,3);d/=max(1.,max(norm(d))/.18)
        before=folding(x,tab);found=False
        for t in (1.,.5,.22,.08,.025,.008,.0025):
            y=cap.correct(x+t*d);fold=folding(y,tab);vv,gg,ee=prices(y,idx,h)
            cost2=np.sum(np.maximum(vv+.012,0)**2)+.025*np.sum(ee**2)
            if cost2>=cost-1.e-10 or cap.report(y)['max_gram']>4.e-7:continue
            crossing=np.flatnonzero(fold>3.e-8)
            if not len(crossing):
                x=y;tabu=set();found=True;history.append([it,float(cost2),float(t),float(vv.max()),float(fold.max()),None]);break
            if not allow_flips:continue
            # At the first actual flat event, correct every pre-event edge
            # length, then install the other physical diagonal.
            low=0.;high=t
            for _ in range(38):
                mid=(low+high)/2;q=cap.correct(x+mid*d)
                if np.max(folding(q,tab))>2.e-9:high=mid
                else:low=mid
            q=cap.correct(x+low*d);joint=folding(q,tab)
            candidates=sorted((k for k in crossing if joint[k]>-1.e-6),key=lambda k:-(fold[k]-before[k]))
            for k in candidates:
                row=tab[k];old=key(row[1],row[2]);new=key(row[3],row[5])
                if new in tabu:continue
                en=flip(cap,q,lengths,row)
                if en is None:continue
                if low>.001:tabu=set()
                tabu.add(old);en.update(iteration=it,step=float(low),pre_event_signed_distance=float(joint[k]),phase=float(h['phase']))
                events.append(en);x=q;tab,_=update(cap,lengths);found=True
                history.append([it,float(cost),float(low),float(val.max()),float(joint.max()),len(events)-1]);break
            if found:break
        if not found:break
    val,_,_=prices(x,idx,h);met=cap.report(x)
    tag=f'n{n}-phase{stage}-flips{int(allow_flips)}'
    record=dict(phase=float(h['phase']),max=float(val.max()),per_gate=val.max(axis=1).tolist(),material=met,
                turns=len(history),flips=len(events),max_nonconvex_fold=float(folding(x,tab).max()),events=events,history=history)
    (path/(tag+'-continuation.json')).write_text(json.dumps(record,indent=2))
    np.savez_compressed(path/(tag+'-actual-cap.npz'),x=x,faces=cap.faces,edge=cap.edges,ll=cap.ll,whitener=cap.wh,
                         rim=idx,phase=h['phase'],P=h['P'],T=h['T'],N=h['N'],U=h['U'],actual_gates=val)
    print('CONVEX_FLIP_CAP',n,stage,allow_flips,len(history),len(events),record['max'],record['per_gate'],
          met['max_gram'],record['max_nonconvex_fold'],met['width'],flush=True)
    return x,record

def main(root,out):
    out.mkdir(exist_ok=True,parents=True)
    feet=np.load(next(root.rglob('*entire-initial-cap-normal-foot-map-and-terminal-rays.npz')))
    for n in (16,32):
        candidates=sorted(root.rglob(f'original-hull-n{n}-*-s{n//4}-h0-source.npz'))
        if len(candidates)!=1:raise ValueError(('actual initial material input',n,len(candidates)))
        with np.load(candidates[0]) as z:ref=z['reference_xyz'];mat=z['upper_tags']
        s=np.arange(n)*float(feet['period'])/n;hs,registration=data(root,feet,s)
        if max(abs(mat[:n,1]-s))>1.e-7:raise ValueError('source material arc mismatch')
        ref,anchor=align_initial_material(ref,np.arange(n),hs[0])
        (out/f'n{n}-physical-initial-anchor.json').write_text(json.dumps(anchor,indent=2))
        print('PHYSICAL_INITIAL_MATERIAL_ANCHOR',n,anchor,flush=True)
        if max(anchor['rim_error'])>1.e-5 or max(anchor['after_gates'])>1.e-5:
            raise ValueError('the measured reference rim failed its physical initial material check')
        for active in ((False,True) if n==16 else (True,)):
            cap,x,es,idx,ids=make(ref,n);tab,_=update(cap,es)
            np.savez_compressed(out/(f'n{n}-actual-initial-material.npz'),original_xyz=x,original_faces=cap.faces,
                                material_tags=mat[ids],source_ids=ids,rim=idx,s=s,actual_terminal_registration=registration)
            initial_gates=prices(x,idx,hs[0])[0]
            print('CONVEX_REFERENCE',n,len(x),len(tab),registration,initial_gates.max(),flush=True)
            for k,h in enumerate(hs):
                if k==0:continue
                x,rec=advance(cap,x,es,idx,h,out,n,k,active)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();main(a.input,a.out)
