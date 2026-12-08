"""The initial limb and every first threshold crossing of one integer torus.
All near-foot exclusions are conditional on the separately checked focal bound.
"""
import json, os, pathlib, time
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
import r940_make_one_exact_periodic_biquintic_torus_movie_and_price_its_entire_initial_diameter_two_terminal_witnesses_and_focal_obstructions as body
import r940_enclose_both_principal_curvatures_over_every_spacetime_patch_of_the_fixed_biquintic_cropped_torus as focal

R=4741/5000
TWOR2=(2*R)**2
SCALE=2**20
PAD=2.**-23


def make_net(P,Q):
    derivatives=np.stack([focal.derivative_net(P),focal.derivative_net(Q)],axis=2)
    X=np.stack([P,Q],axis=2).astype(float)/body.D
    return np.concatenate((X[...,None,:],derivatives[...,:2,:]),axis=-2).reshape(-1,2,6,6,3,3)


def intrinsic(net,nx=96,ny=32,full=False):
    # For any displacement in the square with components in [-1/2,1/2],
    # the maximum of the convex norm occurs at one of its four vertices.
    # The same bound controls the distance to the material center by a
    # straight material segment. No distance lower bound enters here.
    T=net[...,1:,:];ints={}
    for a,b in [(1,0),(0,1),(1,1),(1,-1)]:
        S=a*T[...,0,:]+b*T[...,1,:]
        maximum=np.sqrt(np.max(np.sum(S*S,axis=-1),axis=(1,2,3)))
        ints[a,b]=np.ceil((maximum+PAD)*SCALE).astype(np.int64)
    cover=(np.maximum(ints[1,1],ints[1,-1])+1)//2
    rows=[];cols=[];cost=[]
    index=np.arange(nx*ny).reshape(nx,ny)
    for ((a,b),val) in ints.items():
        p=index.ravel();q=np.roll(index,(-a,-b),axis=(0,1)).ravel()
        edge=(val[p]+val[q]+1)//2
        rows.extend([p,q]);cols.extend([q,p]);cost.extend([edge,edge])
    G=csr_matrix((np.concatenate(cost),(np.concatenate(rows),np.concatenate(cols))),shape=(nx*ny,nx*ny))
    limit=(31415926*4741*SCALE)//(10_000_000*5000)
    data=dijkstra(G,directed=False,limit=np.inf if full else limit,return_predecessors=False)
    if not np.all(np.equal(data[np.isfinite(data)],np.floor(data[np.isfinite(data)]))):raise ArithmeticError('integer graph')
    return cover,data,limit


def pair_test(p,q,initial):
    k=len(p)
    p=p.reshape(k,2,36,3,3);q=q.reshape(k,2,36,3,3)
    X=p[...,0,:];Y=q[...,0,:]
    low=Y.min(axis=(1,2))-X.max(axis=(1,2))
    high=Y.max(axis=(1,2))-X.min(axis=(1,2))
    center=(high+low)/2
    extent=np.maximum(abs(high-center),abs(low-center))+PAD
    # The following Taylor terms share the time endpoint. The nonlinear
    # remainder is bounded separately, never used to subtract a positive square.
    dx=np.einsum('btkj,bj->btk',X,center);dy=np.einsum('btkj,bj->btk',Y,center)
    c2=np.sum(center*center,axis=1)
    dbox=np.sum(np.maximum(np.maximum(low-PAD,-high-PAD),0.)**2,axis=1)
    dlo=np.maximum(dbox,2*(dy.min(2)-dx.max(2)).min(1)-c2)-PAD
    dhi=2*(dy.max(2)-dx.min(2)).max(1)-c2+np.sum(extent**2,axis=1)+PAD
    done=dlo>TWOR2+PAD
    if not initial:done|=dhi<TWOR2-PAD
    for foot,other,sign in [(p,q,1.),(q,p,-1.)]:
        Z=foot[...,0,:];W=other[...,0,:]
        d=sign*center
        for j in (1,2):
            tangent=foot[...,j,:];T=tangent.mean(axis=(1,2))
            change=tangent-T[:,None,None,:]
            # (W-Z).T + d.(t-T) is linear in the two nets and has the
            # spatial p dependency combined before taking the Bernstein hull.
            tpart=-np.einsum('btkj,bj->btk',Z,T)+np.einsum('btkj,bj->btk',change,d)
            opart=np.einsum('btkj,bj->btk',W,T)
            err=np.sum(extent*abs(change).max(axis=(1,2)),axis=1)+PAD
            lo=(tpart.min(2)+opart.min(2)).min(1)-err
            hi=(tpart.max(2)+opart.max(2)).max(1)+err
            done|=(lo>PAD)|(hi< -PAD)
    if np.all(done):return done,np.zeros(k,dtype=np.int8)
    # Only affects work order. A shared time split is made at both feet.
    scores=[]
    pp=p.reshape(k,2,6,6,3,3);qq=q.reshape(k,2,6,6,3,3)
    def size(net,axis):
        # Position and tangent transforms are only used for prioritization.
        dot=abs(np.diff(net,axis=axis)).reshape(len(net),-1).max(axis=1)
        return dot*(1 if axis==1 else 5)
    scores.append(np.zeros(k) if initial else np.maximum(size(pp,1),size(qq,1)))
    for net in (pp,qq):
        for ax in (2,3):scores.append(size(net,ax))
    return done,np.argmax(scores,axis=0)


def search(net,ii,jj,initial,depth_limit=10,budget=22000):
    p=net[ii];q=net[jj];which=np.arange(len(ii));code=np.zeros(len(ii),dtype=np.int64)
    initial_count=len(ii);visited=0;unresolved=[]
    for depth in range(depth_limit+1):
        children=[];partners=[];ids=[];paths=[]
        for k in range(0,len(p),100):
            a=p[k:k+100];b=q[k:k+100];ind=which[k:k+100];pat=code[k:k+100]
            done,ax=pair_test(a,b,initial);visited+=len(a)
            for ray in range(5):
                use=np.where((~done)&(ax==ray))[0]
                if not len(use):continue
                if depth==depth_limit or visited+2*len(p)>budget:
                    unresolved.extend(zip(ind[use].tolist(),pat[use].tolist()));continue
                pa=[a[use],a[use]];pb=[b[use],b[use]]
                if ray==0:
                    pa=focal.subdiv(a[use],1);pb=focal.subdiv(b[use],1)
                elif ray<=2:pa=focal.subdiv(a[use],ray+1)
                else:pb=focal.subdiv(b[use],ray-1)
                for side in range(2):
                    children.append(pa[side]);partners.append(pb[side])
                    ids.append(ind[use]);paths.append(11*pat[use]+2*ray+side+1)
        if not children:break
        p=np.concatenate(children);q=np.concatenate(partners);which=np.concatenate(ids);code=np.concatenate(paths)
    return visited,[[int(ii[i]),int(jj[i]),int(c)] for i,c in unresolved]


def run(net,initial):
    tile_count=len(net);cover,paths,threshold=intrinsic(net,full=initial)
    diam_upper=None
    if initial:
        diam_upper=int(max(np.max(paths[k:k+80]+cover[k:k+80,None]+cover[None]) for k in range(0,tile_count,80)))
    X=net[...,0,:];lo=X.min(axis=(1,2,3));hi=X.max(axis=(1,2,3))
    near=box=0;keepers=[];tested=0;left=[]
    for k in range(0,tile_count,40):
        inds=np.arange(k,min(k+40,tile_count))
        use=inds[:,None]<=np.arange(tile_count)[None]
        short=cover[inds,None]+paths[inds]+cover[None,:]<threshold
        near+=int(np.sum(use&short));use&=~short
        low=lo[None]-hi[inds,None];high=hi[None]-lo[inds,None]
        dl=np.sum(np.maximum(np.maximum(low-PAD,-high-PAD),0.)**2,axis=-1)
        veto=dl>TWOR2+PAD
        if not initial:
            dh=np.sum((np.maximum(abs(low),abs(high))+PAD)**2,axis=-1)
            veto|=dh<TWOR2-PAD
        box+=int(np.sum(use&veto));i,j=np.where(use&~veto)
        for off in range(0,len(i),84):
            a,b=inds[i[off:off+84]],j[off:off+84]
            v,rest=search(net,a,b,initial);tested+=v;left.extend(rest)
    total=tile_count*(tile_count+1)//2
    return dict(initial=initial,all_unordered_patch_pairs=total,short_intrinsic=near,
        broad_world_range=box,other_root_pairs=total-near-box,visited=tested,unresolved=len(left),
        initial_intrinsic_diameter_upper_times_2_to_20=diam_upper),left


def main():
    group=int(os.environ['FOOT_GROUP']);path=next(pathlib.Path('.').rglob('rational-cropped-moving-torus-node-jets-and-all-unresolved-rank-cells.npz'))
    J=np.load(path)['J'];phases=np.array_split(np.arange(47),8)[group]
    out=[];pending=[];start=time.monotonic()
    for i in phases:
        p=body.control(J[i]);q=body.control(J[i+1])
        if i==0:
            curve=p.reshape(96,32,6,6,3)[:,8,:,0]
            edge=np.diff(curve,axis=1)
            import math
            lens=np.array([sum(math.isqrt(sum(int(v)**2 for v in row)*SCALE**2)//body.D+1 for row in piece) for piece in edge])
            L=int(min(lens[36:84].sum(),lens.sum()-lens[36:84].sum()))
        for initial in ([True,False] if i==0 else [False]):
            net=make_net(p,p if initial else q)
            rep,left=run(net,initial);rep['segment']=int(i)
            if initial:
                dint=rep['initial_intrinsic_diameter_upper_times_2_to_20']
                # For the anchored clocks m>=2.8794732; for any terminal
                # material witness the threshold is >=.3*9.4811364.
                def fraction_floor(m_num,m_den,length,power):
                    x=m_num**2*SCALE**2
                    return 10**12*x//(x+power*47**2*(m_den*length)**2)
                m=28794732;d0=94811364
                rep.update(path_between_marked_vertices_upper_times_2_to_20=L,
                    affine_clock_mark_error_per_trillion=fraction_floor(m,10**7,L,2),
                    affine_clock_any_macro_error_per_trillion=fraction_floor(3*d0,10**8,dint,3))
            out.append(rep)
            pending.extend([[int(i),int(initial),*r] for r in left])
            print('SEGMENT',rep,flush=True)
    summary=dict(group=group,radius=[4741,5000],geometry='same rational 96x32x48 biquintic torus',
        reports=out,unresolved=len(pending),seconds=time.monotonic()-start)
    np.savez_compressed('retained-cropped-torus-remote-foot-cells-'+str(group)+'.npz',
        rows=np.array(pending,dtype=np.int64).reshape(-1,5))
    with open('actual-cropped-torus-global-first-contact-'+str(group)+'.json','w') as fp:json.dump(summary,fp)
    print('RESULT '+json.dumps(summary,separators=(',',':')),flush=True)


if __name__=='__main__':main()
