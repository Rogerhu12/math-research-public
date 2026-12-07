"""Price two genuinely independent complementary material points on the short hard movie."""
import json,math,time
from pathlib import Path
import numpy as np
from numba import njit
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.optimize import minimize
import ast

def restore(path,name):
    text=Path(path).read_text();node=next(n for n in ast.parse(text).body if isinstance(n,ast.FunctionDef) and n.name==name)
    exec(compile(ast.Module([node],[]),path,'exec'),globals())

restore('audit.py','far_chords')
restore('prepare.py','field')

R=.435
PHI=1.000002


def normal(p,u,t):
    a=u+t
    nx=-2*p*np.cos(a)/(1+p*p);ny=2*p*np.sin(a)/(1+p*p)
    return np.c_[np.cos(t)*nx+np.sin(t)*ny,-np.sin(t)*nx+np.cos(t)*ny,(1-p*p)/(1+p*p)]


def directions(count):
    z=1-2*(np.arange(count)+.5)/count
    t=2*np.pi*np.arange(count)*(.5*(np.sqrt(5)-1))
    return np.c_[np.sqrt(1-z*z)*np.cos(t),np.sqrt(1-z*z)*np.sin(t),z]


@njit
def free_rays(orig,dirs,upper,outer,lo,holes):
    n=len(upper);out=np.zeros((4*len(dirs),3));count=0
    for v in dirs:
        left=-20.;right=20.;bad=False
        for j in range(n):
            d=upper[j]-orig;proj=d@v
            disc=outer[j]**2-d@d+proj*proj
            if disc<0:bad=True;break
            root=np.sqrt(disc);left=max(left,proj-root);right=min(right,proj+root)
            if left>right:bad=True;break
        if bad:continue
        # Each forbidden sphere removes a closed interval along the line.
        # Store the extreme endpoints and two interior points of what survives.
        bins=np.empty((len(lo),2));k=0
        for j in range(len(lo)):
            d=lo[j]-orig;proj=d@v;disc=holes[j]**2-d@d+proj*proj
            if disc<=0:continue
            root=np.sqrt(disc);a=proj-root;b=proj+root
            if b>=left and a<=right:bins[k,0]=a;bins[k,1]=b;k+=1
        inds=np.argsort(bins[:k,0]);cursor=left;first=20.;last=-20.;widest=0.;middle=0.
        for jj in range(k):
            j=inds[jj];a=min(right,bins[j,0])
            if a>cursor+1e-8:
                first=min(first,cursor);last=max(last,a)
                if a-cursor>widest:widest=a-cursor;middle=.5*(a+cursor)
            cursor=max(cursor,bins[j,1])
            if cursor>=right:break
        if cursor<right-1e-8:
            first=min(first,cursor);last=max(last,right)
            if right-cursor>widest:widest=right-cursor;middle=.5*(right+cursor)
        if first<=last and widest>0.:
            for t in (first,last,middle-.18*widest,middle+.18*widest):
                out[count]=orig+t*v;count+=1
    return out[:count]


def windows(X,U,L,h0,h,N,dirs):
    # The upper radii are measured graph paths on the certified thick initial
    # body. The lower estimates include all-time hard chord triangle bounds.
    v=np.argsort(U)[:8];weights=1/np.maximum(.04,U[v])**2;weights/=weights.sum()
    orig0=X+weights@(h[v]-h0[v])
    orig1=X+h[v[0]]-h0[v[0]]
    oo=np.r_[h,h+R*N,h-R*N];lower=np.r_[L,np.full(2*len(h),R)]
    sets=[free_rays(O,dirs,h,U,oo,lower) for O in (orig0,orig1,X)]
    arr=np.concatenate(sets)
    if not len(arr): return arr
    ids=np.unique(np.rint(arr/.023).astype(int),axis=0,return_index=True)[1]
    return arr[ids]


@njit
def normal_search(y,H,N,dirs,r):
    d=y-H;best=-1e6;nBest=np.zeros(3)
    for v in dirs:
        slack=1e6
        for j in range(len(H)):
            dist=d[j]@d[j];dp=d[j]@v;dn=d[j]@N[j];dot=v@N[j]
            slack=min(slack,dist-2*r*abs(dp))
            # Both opposite center distances use the SAME chosen normal.
            for sign in (-1.,1.):
                gap=dist+2*sign*r*(dp+dn)+2*r*r*(dot-1.)
                slack=min(slack,gap)
            if slack<best:break
        if slack>best:best=slack;nBest=v
    return best,nBest


def cross_pair(d,n,m):
    chord=float(d@d)
    return min(chord-2*R*abs(d@n),chord-2*R*abs(d@m),
               chord+2*R*R*(n@m-1)-2*R*abs(d@(n+m)))


def priced(x,y,w):
    w=w/w.sum();xc=x-w@x;yc=y-w@y
    C=(xc*w[:,None]).T@yc;ss=np.linalg.svd(C,compute_uv=False)
    v=np.sum(w*(np.sum(xc*xc,axis=1)+np.sum(yc*yc,axis=1)))
    s=1 if np.linalg.det(C)>=0 else -1
    values=[np.sqrt(max(0.,v-2*(ss.sum()-(0 if d==s else 2*ss[-1])))) for d in (1,-1)]
    return min(values),values


def main():
    tic=time.perf_counter();out=Path('out');out.mkdir(exist_ok=True)
    data=np.load(next(Path('old').rglob('complete-new-thick-cap-material-distance-audit.npz')))
    X=data['physical'];ids=data['original_ids'];uv=data['uv'];h0=data['h0'];U=PHI*(data['path_upper']+3e-6)
    T=.30;D0=4.346151;h=field(*uv.T,T);N=normal(*uv.T,T);hardfar=far_chords(uv,T)
    shortest=cdist(X,h0);low=np.maximum(shortest,0.)
    for j in range(0,len(X),30):
        low[j:j+30]=np.maximum(low[j:j+30],(hardfar[None,:,:]/PHI-U[j:j+30,None,:]/PHI).max(axis=2))
    lower=2*R*np.sin(np.minimum(np.pi/2,low/(2*R*PHI)))
    # Reuse the registered 2,122 free stations and retain a farthest-point
    # angular-spatial covering of the body, rather than a previously rigid patch.
    selected=[int(np.argmax(U.min(axis=1)))];mins=np.full(len(X),np.inf)
    for _ in range(179):
        mins=np.minimum(mins,np.linalg.norm(X-X[selected[-1]],axis=1))
        selected.append(int(mins.argmax()))
    sel=np.array(selected)
    pairs=cKDTree(X).query_pairs(.68,output_type='ndarray')
    chord=np.linalg.norm(X[pairs[:,0]]-X[pairs[:,1]],axis=1)
    w=2*R*np.arcsin((chord+3e-6)/(2*R))
    sparse=coo_matrix((w,(pairs[:,0],pairs[:,1])),shape=(len(X),)*2).tocsr()
    uf=dijkstra(sparse+sparse.T,indices=sel)[:,sel]*PHI
    for i,k in enumerate(sel):uf[i]=np.minimum(uf[i],(U[k]+U[sel]).min(axis=1))
    d0=cdist(X[sel],X[sel]);lf=2*R*np.sin(np.minimum(np.pi/2,d0/(2*R*PHI)))
    dirs=directions(118);nd=directions(420)
    cloud=[windows(X[k],U[k],lower[k],h0,h,N,dirs) for k in sel]
    ok=np.array([len(v)>0 for v in cloud])
    # Each tested pair is screened against the actual mutual upper path and
    # the reach lower chord before pricing its marked displacement.
    candidates=[]
    for i in range(len(sel)):
        if not ok[i]:continue
        a=cloud[i]
        ea=a[np.unique(np.r_[np.argmax(a@dirs.T,axis=0),np.argmin(a@dirs.T,axis=0)])]
        ta=cKDTree(a)
        for j in range(i):
            if not ok[j]:continue
            b=cloud[j]
            eb=b[np.unique(np.r_[np.argmax(b@dirs.T,axis=0),np.argmin(b@dirs.T,axis=0)])]
            d=cdist(ea,eb)
            use=(d>=lf[i,j]+2e-6)&(d<=uf[i,j]-2e-6)
            if not use.any():continue
            disp=np.abs(d-d0[i,j]);disp[~use]=-1
            ii,jj=np.unravel_index(np.argmax(disp),disp.shape)
            candidates.append((float(disp[ii,jj]/2),i,j,ea[ii].copy(),eb[jj].copy()))
            # Include a near pair at the allowed lower boundary when both
            # points lie inside their respective feasible placement windows.
            k=min(12,len(a))
            res=ta.query(eb,k=k)
            dd0=np.reshape(res[0],(len(eb),k));idx=np.reshape(res[1],(len(eb),k))
            good=(dd0>=lf[i,j]+2e-6)&(dd0<=uf[i,j]-2e-6)
            if good.any():
                pp=np.where(good,np.abs(dd0-d0[i,j]),-1)
                ib,ka=np.unravel_index(np.argmax(pp),pp.shape)
                candidates.append((float(pp[ib,ka]/2),i,j,a[idx[ib,ka]].copy(),eb[ib].copy()))
    candidates.sort(key=lambda e:-e[0])
    rows=[];seen=set();winners=[]
    hardmarks=np.arange(0,256,32)
    for gap,i,j,pa,pb in candidates[:950]:
        if (i,j) in seen:continue
        seen.add((i,j));a,b=sel[i],sel[j]
        na,va=normal_search(pa,h,N,nd,R);nb,vb=normal_search(pb,h,N,nd,R)
        normal_slack=min(na,nb,cross_pair(pa-pb,va,vb))
        xx=np.r_[X[[a,b]],h0[hardmarks]];yy=np.r_[[pa,pb],h[hardmarks]]
        best=(gap,None,None)
        for alpha1 in (.10,.20,.30,.45,.55):
            for alpha2 in (.10,.20,.30,.45,.55):
                if alpha1+alpha2>=1:continue
                w=np.r_[alpha1,alpha2,np.full(8,(1-alpha1-alpha2)/8)]
                price,br=priced(xx,yy,w)
                if price>best[0]:best=(price,br,w)
        item=dict(pair=[int(ids[a]),int(ids[b])],rows=[int(a),int(b)],pair_macro=gap,
                  covariance_or_pair=best[0],normal_slack=normal_slack,initial_chord=float(d0[i,j]),terminal_chord=float(np.linalg.norm(pa-pb)),
                  mutual_lower=float(lf[i,j]),mutual_upper=float(uf[i,j]),terminal_pair=[pa.tolist(),pb.tolist()],
                  terminal_normals=[va.tolist(),vb.tolist()],weights=None if best[2] is None else best[2].tolist())
        rows.append(item)
        if normal_slack>=-5e-7:winners.append(item)
        if len(rows)>=110:break
    rows.sort(key=lambda x:-x['covariance_or_pair']);winners.sort(key=lambda x:-x['covariance_or_pair'])
    # Keep the material endpoints independent at the five interior phases.
    # Report the actual positions and a common normal for each free point.
    # A finite path through these windows supplies a seed only.
    for item in winners[:12]:
        ia,ib=item['rows'];i=int(np.flatnonzero(sel==ia)[0]);j=int(np.flatnonzero(sel==ib)[0])
        track=[dict(t=0.,positions=X[[ia,ib]].tolist())]
        for t in np.linspace(0.,T,7)[1:-1]:
            ht=field(*uv.T,t);nt=normal(*uv.T,t)
            choices=[]
            for k,goal in zip((ia,ib),item['terminal_pair']):
                site=(1-t/T)*X[k]+t/T*np.asarray(goal)
                opts=windows(X[k],U[k],lower[k],h0,ht,nt,dirs)
                if not len(opts):choices.append([]);continue
                args=np.argsort(np.linalg.norm(opts-site,axis=1))[:12]
                group=[]
                for ix in args:
                    val,nx=normal_search(opts[ix],ht,nt,nd,R)
                    if val>=-5e-7:group.append((opts[ix],nx,float(np.linalg.norm(opts[ix]-site))))
                choices.append(group)
            top=None
            for a0,aa,ca in choices[0]:
                for b0,bb,cb in choices[1]:
                    distance=np.linalg.norm(a0-b0)
                    if not lf[i,j]-1e-8<=distance<=uf[i,j]+1e-8:continue
                    if cross_pair(a0-b0,aa,bb)<-5e-7:continue
                    if top is None or ca+cb<top[0]:top=(ca+cb,a0,b0,aa,bb)
            if top is None:break
            track.append(dict(t=float(t),positions=[top[1].tolist(),top[2].tolist()],normals=[top[3].tolist(),top[4].tolist()]))
        if len(track)==6:track.append(dict(t=T,positions=item['terminal_pair'],normals=item['terminal_normals']))
        item['track']=track
    marks=np.array([len(c) for c in cloud])
    summary=dict(T=T,required=.3*D0,stations=len(sel),nonempty=int(ok.sum()),registered_candidates=int(marks.sum()),
                 pair_choices=len(candidates),fully_normal_priced=len(rows),signed_normal_feasible=len(winners),
                 best_position=rows[:2],best_normal=winners[:2],seconds=time.perf_counter()-tic)
    np.savez_compressed(out/'independent-two-marker-terminal-samples.npz',selected=sel,ids=ids[sel],initial=X[sel],position_count=marks,
                        mutual_upper=uf,mutual_lower=lf)
    (out/'two-free-mark-work.json').write_text(json.dumps(dict(summary=summary,rows=rows),indent=2,default=lambda v:v.item()))
    print('ACTUAL_INDEPENDENT_FREE_MARKS',json.dumps(summary,default=lambda v:v.item()),flush=True)


if __name__=='__main__':main()
