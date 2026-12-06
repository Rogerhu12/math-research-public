"""Remove the remote support and test the actual closed-body interior and exterior ball obligations."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation



def meridian_trees(I,O,r):
    xi,yi,nxi,nyi=I;ro,zo,nro,nzo=O
    dic={}
    for sg in (-1,0,1):
        ic=np.column_stack((xi+sg*r*nxi,abs(yi+sg*r*nyi)))
        oc=np.column_stack((abs(ro+sg*r*nro),zo+sg*r*nzo))
        dic['I',sg]=(cKDTree(ic),ic)
        dic['O',sg]=(cKDTree(oc),oc)
    return dic


def input_projection(v,which,H,dx):
    if which=='O':return np.column_stack((np.hypot(v[:,0],v[:,1]),v[:,2]))
    return np.column_stack((v[:,0]-dx,np.hypot(v[:,1],v[:,2]-H)))


def diameter_lower(I,O,P,N,r,sg,H,dx,az,work):
    # These are actual interior sphere centers on all three pieces. Their convex hull plus rB is mandatory.
    xi,yi,nxi,nyi=I;ro,zo,nro,nzo=O
    x=xi-r*nxi; y=abs(yi-r*nyi)
    ro=abs(ro-r*nro); zo=zo-r*nzo
    yaws=np.linspace(0,np.pi,az)
    def revol(x,y):
        return np.stack(np.broadcast_arrays((dx+x)[:,None],y[:,None]*np.sin(yaws),
                                H-y[:,None]*np.cos(yaws)),axis=-1).reshape(-1,3)
    ic=revol(x,y);icp=input_projection(ic,'O',H,dx)
    pairs={}
    def far_profile(p,z,w,vertical,side):
        best=(-np.inf,None)
        for k in range(0,len(p),500):
            sub=p[k:k+500]
            if vertical:dist=(sub[:,0,None]+w)**2+(sub[:,1,None]-z)**2
            else:dist=(sub[:,0,None]-z)**2+(sub[:,1,None]+w)**2
            at=np.unravel_index(dist.argmax(),dist.shape)
            v=float(np.sqrt(dist[at]))
            if v>best[0]:best=(v,[k+int(at[0]),int(at[1])])
        pairs[side]=[best[0]+2*r,best[1]]
    far_profile(icp,zo,ro,True,'handle_shell')
    centers=P-sg*r*N
    far_profile(input_projection(centers,'I',H,dx),x,y,False,'middle_handle')
    far_profile(input_projection(centers,'O',H,dx),zo,ro,True,'middle_shell')
    far_profile(np.column_stack((ro,zo)),zo,ro,True,'shell_self')
    far_profile(np.column_stack((x,y)),x,y,False,'handle_self')
    dirs=work
    vals=centers@dirs.T
    ds=vals.max(axis=0)-vals.min(axis=0)
    k=int(ds.argmax())
    pairs['middle_self']=[float(ds[k]+2*r),[int(vals[:,k].argmax()),int(vals[:,k].argmin())]]
    return pairs


def cross(I,O,P,N,r,sg,H,dx,az):
    data=meridian_trees(I,O,r)
    vals={}
    for which in ('I','O'):
        for inner in (-1,1):
            src=P+inner*sg*r*N
            dst=input_projection(src,which,H,dx)
            ds,at=data[which,-inner][0].query(dst)
            p=int(ds.argmin())
            vals[which+str(inner)]=[float(ds[p]-2*r),p,int(at[p])]
    xi,yi,nxi,nyi=I;yaws=np.linspace(0,np.pi,az)
    for s in (-1,1):
        x=xi+s*r*nxi;y=yi+s*r*nyi
        points=np.stack(np.broadcast_arrays((dx+x)[:,None],y[:,None]*np.sin(yaws),
                         H-y[:,None]*np.cos(yaws)),axis=-1).reshape(-1,3)
        ds,at=data['O',-s][0].query(input_projection(points,'O',H,dx))
        k=int(ds.argmin());vals['hard'+str(s)]=[float(ds[k]-2*r),k,int(at[k])]
    return vals


def design(I,O,H,dx,ell):
    # The full horizontal shoulder is genuinely moved. The nose/cylinder tangent remains unchanged.
    a=I.copy()
    # In the stored 384-piece geometry, the straight cylinder has indices 396 through 780.
    ti=np.clip((np.arange(I.shape[1])-396)/384.,0.,1.)
    smooth=ti**3*(10-15*ti+6*ti**2)
    a[0]+=ell*smooth
    return a,O


def mark_lower(I,O,H,dx):
    x,m=I[:2];r,z=O[:2]
    best=(-1,None)
    for j,(ro,zo) in enumerate(zip(r,z)):
        l0=np.hypot(dx+x-ro,H-m-zo)
        l1=np.hypot(-dx-x-ro,H+m-zo)
        d=abs(l1-l0)/2;i=int(np.argmax(d))
        if d[i]>best[0]:best=(float(d[i]),[i,j])
    return best


def run(cfg,out):
    out.mkdir(exist_ok=True,parents=True)
    input0=np.load(cfg['field'])
    I0=input0['complete_centered_inner']
    O=input0['complete_deep_centered_outer']
    # Original dyadics have <=32 position units and <=2 normal units at each node.
    P=input0['physical'];N=input0['normal']
    iw=I0[:,::12];ow=O[:,::8]
    msel=np.arange(len(P)).reshape(29,337)[::5,::7].ravel()
    dirs=np.asarray([[np.cos(u)*np.sin(v),np.sin(u)*np.sin(v),np.cos(v)]
                     for u in np.linspace(0,2*np.pi,20,endpoint=False) for v in np.linspace(0,np.pi,9)])
    r=cfg['test_r']
    # r=.987 follows already from twice the true outer equatorial radius b+r_o.
    assert r<=.987 and abs(cfg['opening']-3.9)<1e-12
    rows=[]
    for H,dx,ell in cfg['hard_designs']:
        I,_=design(I0,O,H,dx,ell)
        # Radius, first and second rim jets survive; changed objects have separately saved true poses.
        for orient in (-1,1):
            src=P[msel];nor=N[msel]
            dd=diameter_lower(I[:,::12],ow,src,nor,r,orient,H,dx,25,dirs)
            gg=cross(I[:,::12],ow,src,nor,r,orient,H,dx,25)
            rec=dict(H=H,dx=dx,cylinder_change=ell,orientation=orient,
                      lower_required_D=max(v[0] for v in dd.values()),min_opposed_gap=min(v[0] for v in gg.values()),
                      lower_by_pair=dd,opposed=gg,material_chord=mark_lower(I[:,::12],ow,H,dx))
            rows.append(rec)
            print('REMOVED_REMOTE_SUPPORT_REAL_CLOSED_BALLS',json.dumps(rec),flush=True)
        (out/'continuation.json').write_text(json.dumps(rows,indent=2))
    # Refine the unchanged bridge rims, plus the strongest distinct design for each orientation.
    def loss(row):
        return max(row['lower_required_D']-10.11,-row['min_opposed_gap'])
    hold=[r0 for r0 in rows if r0['H']==3.04 and r0['dx']==.32 and r0['cylinder_change']==0]
    for ori in (-1,1):
        other=[a for a in rows if a['orientation']==ori and a not in hold]
        if other:hold.append(min(other,key=loss))
    held=[]
    for row in hold:
        H,dx,ell,ori=(row[k] for k in ('H','dx','cylinder_change','orientation'))
        I,_=design(I0,O,H,dx,ell)
        dd=diameter_lower(I,O,P,N,r,ori,H,dx,101,dirs)
        gg=cross(I,O,P,N,r,ori,H,dx,101)
        v=dict(row,lower_by_pair=dd,opposed=gg,material_chord=mark_lower(I,O,H,dx),lower_required_D=max(a[0] for a in dd.values()),
               min_opposed_gap=min(a[0] for a in gg.values()))
        held.append(v);print('NEW_OPPOSED_HELD',json.dumps(v),flush=True)
        np.savez_compressed(out/f'necessary-{H}-{dx}-{ell}-{ori}.npz',
                            I=I,O=O,P=P,N=N,r=r,orientation=ori,H=H,dx=dx)
        (out/'held.json').write_text(json.dumps(held,indent=2))
if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
