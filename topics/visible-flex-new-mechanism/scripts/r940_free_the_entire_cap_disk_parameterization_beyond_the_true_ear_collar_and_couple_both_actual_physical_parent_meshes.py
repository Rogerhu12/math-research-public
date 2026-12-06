"""Register the entire annulus-filling cap without ever fixing the inner fillet ring across states."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve
import r940_compare_the_two_whole_physical_cap_disks_using_actual_scanline_steiner_points_even_in_the_terminal_thin_core as core
def chart(X,T,lon,radpow):
    k=len(lon);Y=X[k:];tr=T[2*k:]-k;n=len(Y);row=[];col=[];val=[]
    for j in range(3):
        x,y,z=tr[:,j],tr[:,(j+1)%3],tr[:,(j+2)%3]
        A=Y[y]-Y[x];B=Y[z]-Y[x];a=np.linalg.norm(A,axis=1);b=np.linalg.norm(B,axis=1)
        cross=np.linalg.norm(np.cross(A,B),axis=1);den=a*b+np.sum(A*B,axis=1)
        m=cross/np.maximum(den,1e-22);f=m/a**radpow;h=m/b**radpow
        row.extend((x,x,x));col.extend((x,y,z));val.extend((f+h,-f,-h))
    L=sparse.coo_matrix((np.concatenate(val),(np.concatenate(row),np.concatenate(col))),shape=(n,n)).tocsr()
    phi=2*np.pi*lon/core.g.PERIOD;outer=np.rint(np.stack((np.cos(phi),np.sin(phi)),axis=1)*10**9)/10**9
    uv=np.vstack((outer,spsolve(L[k:,k:],-L[k:,:k]@outer)))
    for power in (9,11,13,15):
        scale=10**power;exact=np.rint(uv*scale).astype(np.int64)
        # Every orientation uses arbitrary-sized integer products, including the 10**15 branch.
        def oriented(f):
            a,b,c=[tuple(map(int,exact[i])) for i in f]
            return core.p.orient(a,b,c)
        nums=[oriented(f) for f in tr];sg=1 if nums[0]>0 else -1
        if all(sg*v>0 for v in nums):break
    else:raise ValueError(('positive full physical star failed',min(nums),max(nums)))
    return (Y,tr,exact,sg),scale,core.planar_grad(exact/scale,tr)
def compare(meshes,hard):
    l=meshes[0]['l'];k=len(l);T=[z['faces'] for z in meshes];fixed=[z['fixed'] for z in meshes];X=[z['world'].copy() for z in meshes]
    before=[z['gradient'][:2*k] for z in meshes];charts=[{},{}]
    for j in range(2):
        for pow in (.75,1.,1.25):charts[j][pow]=chart(X[j],T[j],l,pow)
    K0=2*k;common=np.column_stack((np.arange(K0),np.arange(K0)))
    oldforms=[];best=None
    for a,b in [(.75,.75),(1.,1.),(1.25,1.25),(.75,1.25),(1.25,.75)]:
        A,s0,g0=charts[0][a];B,s1,g1=charts[1][b];sc=max(s0,s1)
        A=(A[0],A[1],A[2]*(sc//s0),A[3]);B=(B[0],B[1],B[2]*(sc//s1),B[3]);s0=sc
        assert np.array_equal(A[2][:k],B[2][:k])
        parts=core.overlaps(A,B);pair=np.vstack((common,parts+K0))
        gr=[np.concatenate((q,r)) for q,r in zip(before,[g0,g1])]
        # No geometry search changes any vertex during these five genuine registration tests.
        F=core.frames(X,T,gr,pair);G=[core.p.fundamental(f) for f in F];L=np.linalg.cholesky((G[0]+G[1])/2)
        ff=[np.linalg.solve(L,f) for f in F];d=(core.p.fundamental(ff[1])-core.p.fundamental(ff[0]))/2
        e=np.max(abs(np.linalg.eigvalsh(d)),axis=1);s=(float(e.max()),float(np.mean(e)),float(np.quantile(e,.95)))
        oldforms.append(dict(powers=[a,b],intersection_count=len(parts),metric=s,old_top_to_other=int(np.sum((pair[:,0]>=20*k)!=(pair[:,1]>=20*k)))))
        if best is None or s[:2]<best[0][:2]:best=(s,gr,pair,A,B,s0,a,b)
    return X,T,fixed,oldforms,best
def main(out,source):
    start=time.perf_counter();files=[np.load(source/f'original-physical-parent-disk-{j}.npz') for j in range(2)]
    hard=[np.load(source/f'full-retained-annulus-{j}.npz')['W'][0] for j in range(2)]
    X,tr,fix,forms,(s,gr,pairs,A,B,scale,a,b)=compare(files,hard)
    initial=[x.copy() for x in X];obs=core.audit(X,tr,gr,pairs,hard);first=obs;history=[]
    for step in range(4):
        v,prog=core.program(X,tr,gr,pairs,fix,max(.20,obs['peak']-.045),hard,obs['geom']);rows=[];accepted=False
        for t in [1.,.55,.30,.15,.075,.0375]:
            Y=[x+t*d for x,d in zip(X,v)];res=core.audit(Y,tr,gr,pairs,hard)
            rows.append((t,res));geo=res['geom']
            ok=geo[0]['diameter']<=max(10.,obs['geom'][0]['diameter'])+1e-8
            ok&=all(n['ball']<=max(.003,o['ball'])+.003 and n['hinge_peak']<=max(1.,o['hinge_peak'])*1.10 for o,n in zip(obs['geom'],geo))
            if ok and res['peak']<obs['peak']-1e-8:X=Y;obs=res;accepted=True;break
        history.append(dict(program=prog,accepted=accepted,line=rows))
        if not accepted:break
    for j,uv in enumerate([A[2],B[2]]):
        np.savez_compressed(out/f'whole-cap-free-domain-material-and-world-{j}.npz',world=X[j],baseline=initial[j],tri=tr[j],
                            fixed=fix[j],gradient=gr[j],parameter_after_true_collar=uv,integer_scale=scale,l=files[j]['l'])
    np.savez_compressed(out/'all-positive-area-whole-disk-overlaps.npz',pairs=pairs)
    result=dict(five_actual_registrations=forms,selected=[a,b],overlap_cells=len(pairs),original_annulus_cloud=[len(z) for z in hard],
                initial=first,final=obs,steps=history,seconds=time.perf_counter()-start)
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print('WHOLE_FREE_CAP',json.dumps({k:v for k,v in result.items() if k!='steps'}),'ACCEPTED',sum(x['accepted'] for x in history),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]),Path(sys.argv[2]))
