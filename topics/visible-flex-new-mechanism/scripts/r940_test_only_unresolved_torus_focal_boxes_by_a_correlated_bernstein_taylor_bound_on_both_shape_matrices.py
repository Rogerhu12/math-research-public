"""Each new proof covers named unresolved leaves of the original fixed torus."""
import json, os, pathlib, time
import numpy as np
import r940_make_one_exact_periodic_biquintic_torus_movie_and_price_its_entire_initial_diameter_two_terminal_witnesses_and_focal_obstructions as body
import r940_enclose_both_principal_curvatures_over_every_spacetime_patch_of_the_fixed_biquintic_cropped_torus as first

def prepare(net):
    count=len(net);m=net.reshape(count,72,5,3).mean(1)
    t=m[:,:2]
    f=np.linalg.inv(np.linalg.cholesky(t@t.swapaxes(1,2)))
    n=np.cross(t[:,0],t[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    B=np.einsum('bjd,bd->bj',m[:,2:],n)[:,[0,1,1,2]].reshape(-1,2,2)
    _,vec=np.linalg.eigh(f@B@f.swapaxes(1,2))
    C=np.rint((vec.swapaxes(1,2)@f)*first.SX).astype(np.int64)
    assert np.max(abs(C))<(2**25)
    c=C/first.SX;tc=c@t
    u=tc[:,0]/np.linalg.norm(tc[:,0],axis=1)[:,None]
    w=np.cross(tc[:,0],tc[:,1]);w/=np.linalg.norm(w,axis=1)[:,None]
    v=np.cross(w,u)
    Q=np.rint(np.stack([u,v,w],axis=1)*first.WX).astype(np.int64)
    ident=Q@Q.swapaxes(1,2)-np.eye(3,dtype=np.int64)[None]*first.WX**2
    # Exact integer Frobenius/Gershgorin criterion on squared singular values.
    assert int(abs(ident).sum(axis=2).max())*10**6<first.WX**2
    q=Q/first.WX
    M=np.zeros((count,5,5));M[:,:2,:2]=c
    for a,(i,j) in enumerate([(0,0),(0,1),(1,1)]):
        # These products and their sum are exact binary64 from quantized c.
        M[:,2+a,2]=c[:,i,0]*c[:,j,0]
        M[:,2+a,3]=c[:,i,0]*c[:,j,1]+c[:,i,1]*c[:,j,0]
        M[:,2+a,4]=c[:,i,1]*c[:,j,1]
    cov=M[:,2:,2:]@m[:,2:]
    # Any added tangent vector pairs to zero with the true normal.
    M[:,2:,:2]=-cov@t.swapaxes(1,2)@np.linalg.inv(t@t.swapaxes(1,2))
    shape=net.shape
    jc=M[:,None]@net.reshape(count,72,5,3)@q[:,None].swapaxes(-1,-2)
    jcube=jc.reshape(count,2,6,6,5,3)
    # Raw derivative nets are <15 componentwise. At depth <=20 each
    # coefficient has accumulated at most 100 rounded midpoint operations,
    # initial division and at most four one-degree elevations. Absolute raw
    # error is below 2^-37. Five- and three-term dot products of these
    # data cost below 2^-33 times the absolute M row sum in total.
    mag=first.up(1+abs(M).sum(axis=2))*2.**-32
    return jc,mag


def cross_abs(x,y):
    return np.stack([x[...,1]*y[...,2]+x[...,2]*y[...,1],
        x[...,2]*y[...,0]+x[...,0]*y[...,2],
        x[...,0]*y[...,1]+x[...,1]*y[...,0]],axis=-1)


def classify(net):
    j,err=prepare(net);n=len(net)
    c=j.mean(1);d=j-c[:,None]
    e=err[:,:,None]*np.ones((1,1,3))
    span=np.max(abs(d),axis=1)+e
    a,b=c[:,0],c[:,1];da,db=d[:,:,0],d[:,:,1]
    norm=np.cross(a,b)
    lin=np.cross(da,b[:,None])+np.cross(a[:,None],db)
    lin_err=cross_abs(e[:,0],abs(b))+cross_abs(abs(a),e[:,1])
    lin_bound=abs(lin).max(axis=1)+lin_err
    qnorm=cross_abs(span[:,0],span[:,1])
    # C, q and the gamma subtraction used in prepare are constant on a box.
    # The scalar arithmetic below has degree at most four in exact central
    # jet values. A uniform bound covers binary64 rounding in this calculation.
    size=1+np.max(abs(j)+e[:,None],axis=(1,2,3))
    slack=2.**-27*size**4
    good=norm[:,2]-lin_bound[:,2]-qnorm[:,2]>slack
    data=[[],[]];errors=[[],[]];r=np.nextafter(4741/5000*1.000004,np.inf)
    for z,(i,k) in enumerate([(0,0),(0,1),(1,1)]):
        g0=np.sum(c[:,i]*c[:,k],axis=1)
        lg=np.sum(d[:,:,i]*c[:,None,k]+c[:,None,i]*d[:,:,k],axis=2)
        lgerr=np.sum(e[:,i]*abs(c[:,k])+abs(c[:,i])*e[:,k],axis=1)
        lgmax=np.max(abs(lg),axis=1)+lgerr
        qg=np.sum(span[:,i]*span[:,k],axis=1)
        pg=norm[:,None,2]*g0[:,None]+lin[:,:,2]*g0[:,None]+norm[:,None,2]*lg
        eg=(abs(g0)*lin_err[:,2]+abs(norm[:,2])*lgerr
            +qnorm[:,2]*abs(g0)+abs(norm[:,2])*qg
            +(lin_bound[:,2]+qnorm[:,2])*(lgmax+qg))
        h=c[:,z+2];dh=d[:,:,z+2]
        pk=np.sum(norm[:,None,:]*h[:,None,:]+lin*h[:,None,:]+norm[:,None,:]*dh,axis=2)
        ek=np.sum((lin_err+qnorm)*abs(h)+abs(norm)*e[:,z+2]
            +(lin_bound+qnorm)*span[:,z+2],axis=1)
        for idx,sign in enumerate([1,-1]):
            data[idx].append(pg+sign*r*pk)
            errors[idx].append(eg+r*ek+slack)
    for mats,rad in zip(data,errors):
        a=mats[0]-(rad[0]+rad[1])[:,None]
        b=mats[2]-(rad[2]+rad[1])[:,None]
        good&=np.all((a>slack[:,None])&(b>slack[:,None])
                    &(a*b-mats[1]**2>slack[:,None]),axis=1)
    if np.all(good):return good,np.zeros(n,dtype=int)
    shape=j.reshape(n,2,6,6,5,3)
    sizes=np.stack([deg*abs(np.diff(shape,axis=axis)).reshape(n,-1).max(1)
        for axis,deg in [(1,1),(2,5),(3,5)]],axis=1)
    return good,sizes.argmax(1)


def digits(code):
    ds=[]
    while code:
        ds.append(int(code%7));code//=7
    return ds[::-1]


def replay(nets,ids,codes):
    ds=[digits(int(c)) for c in codes];block=nets[ids].copy()
    for k in range(max([len(d) for d in ds],default=0)):
        dig=np.array([d[k] if k<len(d) else 0 for d in ds])
        for axis in range(3):
            select=np.where((dig==1+2*axis)|(dig==2+2*axis))[0]
            if len(select):
                left,right=first.subdiv(block[select],axis+1)
                pick=(dig[select]==2+2*axis)
                block[select[~pick]]=left[~pick]
                block[select[pick]]=right[pick]
    return block


def prefix(x,k):
    d=digits(int(x))[:k];v=0
    for a in d:v=7*v+a
    return v


def more(block,codes,depth=6):
    outcomes=[];left=[];idx=np.arange(len(block));suffix=np.zeros(len(block),dtype=np.int64)
    visited=0
    for level in range(depth+1):
        sub=[];ii=[];dd=[]
        for j in range(0,len(block),80):
            sel=slice(j,j+80);z=block[sel];rows=idx[sel];v=suffix[sel]
            good,axis=classify(z);visited+=len(z)
            for k in range(3):
                use=np.where((~good)&(axis==k))[0]
                if not len(use):continue
                if level==depth:
                    left.extend(zip(rows[use].tolist(),v[use].tolist()))
                else:
                    children=first.subdiv(z[use],k+1)
                    for side in range(2):
                        sub.append(children[side]);ii.append(rows[use])
                        dd.append(7*v[use]+1+2*k+side)
        if not sub:break
        block=np.concatenate(sub);idx=np.concatenate(ii);suffix=np.concatenate(dd)
    return visited,left


def run(h,nets,old):
    if not len(old):return dict(phase=int(h),old=0,new=0),[]
    reduced=np.array([[i,prefix(c,5)] for i,c in old],dtype=np.int64)
    parent,mapping=np.unique(reduced,axis=0,return_inverse=True)
    done=[]
    for i in range(0,len(parent),96):
        row=parent[i:i+96];a=replay(nets,row[:,0],row[:,1]);done.extend(classify(a)[0].tolist())
    todo=old[~np.array(done)[mapping]]
    new=[];visited=0
    for i in range(0,len(todo),64):
        row=todo[i:i+64];a=replay(nets,row[:,0],row[:,1]);n,left=more(a,row[:,1])
        visited+=n
        new.extend([[int(h),int(row[j,0]),int(row[j,1]),int(v)] for j,v in left])
    return dict(phase=int(h),old=len(old),ancestors=len(parent),ancestor_cleared=len(old)-len(todo),
        tested_new=visited,new=len(new)),new


def main():
    group=int(os.environ['FOCAL_GROUP']);p=pathlib.Path('.')
    frozen=np.load(next(p.rglob('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz')))
    left=np.load(next(p.rglob('uncertified-cropped-focal-cells-'+str(group)+'.npz')))['rows']
    J=frozen['J'];out=[];rec=[];start=time.monotonic()
    first.self_test()
    t=np.zeros((4,2,6,6,5,3))
    for i,k in enumerate([1.03,-1.03,1.07,-1.07]):
        t[i,:,:,:,0,0]=.33;t[i,:,:,:,1,1]=.19
        t[i,:,:,:,2,2]=k*.33**2;t[i,:,:,:,4,2]=k*.19**2
    assert classify(t)[0].tolist()==[True,True,False,False]
    for k in np.array_split(np.arange(47),8)[group]:
        nets=np.stack([first.derivative_net(body.control(J[k])),
                       first.derivative_net(body.control(J[k+1]))],axis=2).reshape(-1,2,6,6,5,3)
        rep,more=run(k,nets,left[left[:,0]==k,1:]);out.extend(more);rec.append(rep)
        print('PHASE',rep,flush=True)
    old_volume=int(sum(2**(17-len(digits(int(c)))) for c in left[:,2]))
    new_volume=int(sum(2**(23-len(digits(c))-len(digits(v))) for _,_,c,v in out))
    result=dict(group=group,reused_old_leaves=len(left),new_unresolved=len(out),
        old_volume_numerator_at_depth17=old_volume,new_volume_numerator_at_depth23=new_volume,
        per_phase=rec,seconds=time.monotonic()-start)
    np.savez_compressed('correlated-cropped-focal-remainders-'+str(group)+'.npz',
        rows=np.array(out,dtype=np.int64).reshape(-1,4))
    with open('correlated-cropped-focal-results-'+str(group)+'.json','w') as f:json.dump(result,f)
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)


if __name__=='__main__':main()
