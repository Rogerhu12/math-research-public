"""Check the whole signed parallel family using interval jets, a finite pair tree, and its true labels."""
import sys,json,heapq
from pathlib import Path
import numpy as np
from flint import arb,ctx
from r940_enclose_both_integrals_and_the_scale_and_offset_over_every_time_of_the_analytic_spheres import WorldGrid,sm,evalc,dy
from r940_certify_the_complete_time_tube_and_the_new_material_clock_of_three_analytic_reciprocal_spheres import ThreeWorlds,dot,unit,vec,frame,signed_enclosure


def span(x): return (x.lower(),x.upper())
def upper(x):return float(x.upper())+1e-12
def lower(x):return float(x.lower())-1e-12


def proof_controls(poly,j,n):
    t=np.empty((n+1,));boxes=[]
    for i in range(n+1):t[i]=sm((arb(1)+(arb.pi()*i/n).cos())/2)
    for name,ix in [('scale',2),('offset',3)]:
        cc=[dy(v) for v in poly[f'{name}_{j}']]
        rad=arb.pi()/(2*n);rem=sum(k*k*abs(v) for k,v in enumerate(cc))*rad**2/2+dy(poly[f'errors_{j}'][ix])
        bb=[]
        for i in range(n):
            th=(2*i+1)*rad;a=evalc(cc,th);dv=sum(k*v*(k*th).sin() for k,v in enumerate(cc))
            e=abs(dv)*rad+rem;bb.append([lower(a-e),upper(a+e)])
        boxes.append(np.array(bb))
    return t,boxes


class PairNode:
    def __init__(self,points,idx):
        self.ids=idx;self.lo=points[idx].min(axis=0);self.hi=points[idx].max(axis=0);self.children=[]
        if len(idx)>36:
            k=np.argmax(self.hi-self.lo);order=idx[np.argsort(points[idx,k])];h=len(order)//2
            self.children=[PairNode(points,order[:h]),PairNode(points,order[h:])]


def diam_grid(x):
    scale=2**24
    a=np.rint(scale*x).astype(np.int64);assert np.max(abs(a))<300000000
    P=PairNode(a,np.arange(len(a)));best=0;pair=(0,0);tested=0
    def sq(v):return np.sum(v*v,axis=-1)
    def take(i,j):
        nonlocal best,pair
        v=int(sq(a[i]-a[j]))
        if v>best:best=v;pair=(int(i),int(j))
    for st in np.linspace(0,len(a)-1,40,dtype=int):
        i=st
        for q in range(3):
            j=int(np.argmax(sq(a-a[i])));take(i,j);i=j
    todo=[(P,P)]
    while todo:
        A,B=todo.pop()
        if int(sq(np.maximum(abs(A.hi-B.lo),abs(B.hi-A.lo))))<=best:continue
        if not A.children and not B.children:
            z=sq(a[A.ids,None,:]-a[B.ids][None]);i,j=np.unravel_index(np.argmax(z),z.shape);take(A.ids[i],B.ids[j]);tested+=1
        elif A is B:
            l,r=A.children;todo.extend(((l,l),(l,r),(r,r)))
        elif A.children and (not B.children or np.max(A.hi-A.lo)>=np.max(B.hi-B.lo)):
            todo.extend((c,B) for c in A.children)
        else:todo.extend((A,c) for c in B.children)
    v=arb(best).sqrt()/scale
    # Cartesian rounding and <=1e-12 in each interpolated component, U>.1859.
    er=arb(3).sqrt()/scale+arb('2e-9')
    return v+er,v-er,tested,pair


def cone_bounds(model,poly,r,delta,out,levels):
    nx,ny=levels[-1][0],2*levels[-1][0];fine=model.grid(nx,ny,False)
    fake=model.axes(ny,False,False);south=(fake@model.samples[8].reshape(16,-1)).reshape(ny,3,6).transpose(1,2,0)
    fine=np.concatenate((fine,south[:,:,None,:]),axis=2)
    def cells(j,n,nt,stage,ix,iy,it,record):
        t,boxes=record;step=nx//n
        # Bilinear interpolation remainder uses the second Bernstein bound of each real component, at fixed time.
        ang=36*(2*(np.pi/n)**2)/8+2e-11
        lo,hi=None,None
        for i0 in (0,1):
            for j0 in (0,1):
                a=fine[j].transpose(1,2,0)[(ix+i0)*step,((iy+j0)*step)%ny];b=fine[j+1].transpose(1,2,0)[(ix+i0)*step,((iy+j0)*step)%ny]
                for z in (0,1):
                    v=t[it+z,None];p=a+(b-a)*v
                    if lo is None:lo,hi=p.copy(),p.copy()
                    else:np.minimum(lo,p,out=lo);np.maximum(hi,p,out=hi)
        mid=(hi+lo)*.5;rad=(hi-lo)*.5+ang;U,x,y,a,b,c=mid.T;eu,ex,ey,aa,bb,cc=rad.T
        ul=U-eu;ok=ul>.1
        denom=np.maximum(ul,.09);px=x/np.maximum(U,.1);py=y/np.maximum(U,.1);pm=np.hypot(px,py)
        dp=(np.hypot(ex,ey)+pm*eu)/denom;Berr=dp*(2*pm+dp)
        Aerr=np.maximum(aa+bb,bb+cc);sl,sh=boxes[0][it].T;dl,dh=boxes[1][it].T;dl=dl+delta;dh=dh+delta
        whi=np.hypot(U+eu,np.hypot(x,y)+np.hypot(ex,ey))
        support=sl/whi+dl-r;ok&=(support>1e-8)&(sl>0)&(r+dl>0)&(r-dh>0)
        margin=support.copy()
        for sg,coef in ((1,r-dl),(-1,r+dh)):
            alpha=coef/(sl*np.sqrt(1+np.maximum(0.,pm-dp)**2))
            A=1+px*px-sg*alpha*a;B=px*py-sg*alpha*b;C=1+py*py-sg*alpha*c
            least=(A+C-np.hypot(A-C,2*B))/2
            m=np.minimum(1,least)-Berr-alpha*Aerr
            ok&=m>1e-8;margin=np.minimum(m,margin)
        return ok,margin
    reports=[];unpaid=[]
    for j in range(2):
        bad=None
        for stage,(n,nt) in enumerate(levels):
            controls=proof_controls(poly,j,nt)
            if stage==0:
                ix,iy=np.indices((n,2*n));xy=np.c_[ix.ravel(),iy.ravel()]
                work=[(xy[:,0],xy[:,1],np.full(len(xy),it,dtype=int)) for it in range(nt)]
            if stage:
                def children(previous):
                    for block in np.array_split(previous,max(1,(len(previous)+9999)//10000)):
                        for di in (0,1):
                            for dj in (0,1):
                                for dt in (0,1):
                                    yield 2*block[:,0]+di,2*block[:,1]+dj,2*block[:,2]+dt
                work=children(bad)
            blocks=[];mmin=100;count=0
            for ix,iy,it in work:
                ok,vals=cells(j,n,nt,stage,ix,iy,it,controls)
                if np.any(ok):mmin=min(mmin,vals[ok].min())
                if not ok.all():blocks.append(np.stack((ix[~ok],iy[~ok],it[~ok]),axis=1))
                count+=len(ix)
            bad=np.vstack(blocks) if blocks else np.empty((0,3),dtype=int)
            reports.append([j,n,nt,count,len(bad),mmin])
            print('PHYSICAL CONTINUUM CELLS',reports[-1],flush=True)
            if not len(bad):break
        if len(bad): unpaid.append(bad)
    np.savez_compressed(out/'continuum-physical-cell-check.npz',summary=reports,**{f'pending_{i}':x for i,x in enumerate(unpaid)})
    return reports,unpaid


def distance_tests(world,model,poly,rmin,delta,report):
    from scipy.spatial import cKDTree
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import dijkstra
    from r940_price_the_complete_material_metric_and_steiner_moment_controls_on_the_analytic_reciprocal_sphere_movie import Model,physical,unit as nunit,sphere
    M=Model(6);M.centers=list(np.split(model.data[0]['axes'],np.cumsum([2*l+1 for l in range(6)])))
    raw=[[unit(vec(x)) for x in d['marks']] for d in model.data]
    co=np.stack([d['coeff'] for d in model.data]);base=sphere(4)[0];B=len(base)
    scal=[];nodes=[];upperD=[];lowerD=[];paths=[];raw_marks=[]
    rr=lower(rmin)
    for ti in range(17):
        j=min(1,ti//8);t=arb(ti-8*j)/8
        wave=(2*t-1).acos()
        sd=[]
        for name,k in (('scale',2),('offset',3)):
            coef=[dy(v) for v in poly[f'{name}_{j}']]
            val=evalc(coef,wave);err=dy(poly[f'errors_{j}'][k]);sd.append((val-err).union(val+err))
        if ti==0:sd=[arb(1),arb(0)]
        sd[1]+=delta;scal.append(sd)
        pm=[unit([(1-t)*x+t*y for x,y in zip(a,b)]) for a,b in zip(raw[j],raw[j+1])]
        raw_marks.append(pm);n=np.vstack((base,[[float(v.mid()) for v in p] for p in pm]));nodes.append(n)
        v,X=sd[0],sd[1];x,N,*other=physical(M,(1-float(t))*co[j]+float(t)*co[j+1],n)
        YY=float(v.mid())*x+float(X.mid())*N
        tree=cKDTree(YY);ii,jj=tree.query_pairs(.72*rr,output_type='ndarray').T
        ii=np.r_[ii,np.tile(B+np.arange(10),10)];jj=np.r_[jj,np.repeat(B+np.arange(10),10)]
        cc=np.linalg.norm(YY[ii]-YY[jj],axis=1);use=(cc>0)&(cc<1.8*rr);ii,jj,cc=ii[use],jj[use],cc[use]
        # Duplicate edges use their single physical length.
        key=np.unique(np.c_[np.minimum(ii,jj),np.maximum(ii,jj)],axis=0);ii,jj=key.T
        cc=np.linalg.norm(YY[ii]-YY[jj],axis=1);wt=2*rr*np.arcsin(cc/(2*rr))
        graph=coo_matrix((np.r_[wt,wt],(np.r_[ii,jj],np.r_[jj,ii])),shape=(len(n),len(n))).tocsr()
        d,prev=dijkstra(graph,indices=B+np.arange(10),return_predecessors=True)
        upperD.append(d[:,B:]);paths.append(prev)
        xy=YY[B:];nn=N[B:];Y=xy[:,None]-xy[None,:];ell=np.linalg.norm(Y,axis=2);e=Y/np.maximum(ell[:,:,None],1e-9)
        beta=np.arcsin(np.clip(abs(np.einsum('ija,ia->ij',e,nn)),0,1));theta=np.arccos(np.clip(nn@nn.T,-1,1))
        low=np.maximum(ell,rr*theta);aa=beta+beta.T
        low=np.maximum(low,ell+np.where(ell>=rr*aa,rr*(aa-np.sin(beta)-np.sin(beta.T)),0))
        lowerD.append(low)
    good=[];pool=[]
    for i in range(10):
        for j in range(i):
            hi=int(np.argmax(np.array(lowerD)[:,i,j]));lo=int(np.argmin(np.array(upperD)[:,i,j]))
            if lowerD[hi][i,j]>upperD[lo][i,j]*.999:pool.append((lowerD[hi][i,j]/upperD[lo][i,j],hi,lo,i,j))
    def zframe(ti,idx):
        key=(ti,int(idx))
        if key in cache:return cache[key]
        sec=min(1,ti//8);t=arb(ti-8*sec)/8
        p=(raw_marks[ti][idx-B] if idx>=B else unit(vec(nodes[ti][idx])))
        kk=min(range(3),key=lambda i:abs(float(p[i].mid())));E,F=frame(p,kk);v=world.eval(p,kk)
        u,g,h,*_=[(1-t)*a+t*b for a,b in zip(v[sec],v[sec+1])]
        w=(u*u+g*g+h*h).sqrt();N=[(u*x+g*y+h*z)/w for x,y,z in zip(p,E,F)]
        cache[key]=([v/u for v in p],N);return cache[key]
    def edge(ti,i,j):
        x,n=zframe(ti,i);y,m=zframe(ti,j);s,d=scal[ti];a=[s*(v-w)+d*(k-l) for v,w,k,l in zip(x,y,n,m)]
        return a,n,m
    def length(v):return sum(x*x for x in v).sqrt()
    cache={}
    for _,ti,tj,i,j in sorted(pool,reverse=True)[:14]:
        a,n,m=edge(ti,B+i,B+j);c=length(a);el=c.lower();b1=abs(dot(a,n))/c;b2=abs(dot(a,m))/c
        if b1.upper()<1 and b2.upper()<1:
            t1=b1.asin();t2=b2.asin()
            if c.lower()>=rmin.upper()*(t1+t2).upper():el=max(el,(c+rmin*(t1+t2-b1-b2)).lower())
        cosine=dot(n,m)
        if cosine.lower()>-1 and cosine.upper()<1:el=max(el,(rmin*cosine.acos()).lower())
        chain=[B+j]
        while chain[-1]!=B+i:
            f=int(paths[tj][i,chain[-1]])
            if f<0:raise ValueError('Disconnected selected path')
            chain.append(f)
        total=arb(0)
        for h,k in zip(chain,chain[1:]):
            e,_,_=edge(tj,h,k);cl=length(e)
            if not cl.upper()<2*rmin.lower():raise ArithmeticError('Lost reach window')
            total+=2*rmin*(cl/(2*rmin)).asin()
        e=(el**2-total.upper()**2)/(el**2+total.upper()**2)
        good.append(dict(lower_time=ti,upper_time=tj,labels=[i,j],intrinsic_lower=str(el),intrinsic_upper=str(total.upper()),eps=str(e.lower()),nodes=chain))
    report['material_distance_tests']=good
    print('COMPLETE MATERIAL DISTANCE COMPARISONS',json.dumps(good[:3]),flush=True)

def main():
    ctx.prec=136;cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    model=WorldGrid(root);pol=np.load(next(root.rglob('all-time-area-mean-scale-offset-cosine-polynomials.npz')))
    delta=arb(cfg['delta']);r=arb(cfg['radius']);world=ThreeWorlds(model.data,6)
    def ends(name,j,it):
        vals=[dy(v) for v in pol[f'{name}_{j}']]
        v=evalc(vals,arb.pi() if it==0 else arb(0));er=dy(pol[f'errors_{j}'][2 if name=='scale' else 3])
        return (v-er).union(v+er)
    sc=[arb(1),ends('scale',1,1)];ds=[delta,delta+ends('offset',1,1)]
    n=cfg['diameter_angles'];phi=model.axes(2*n,False,False);theta=model.axes(n,True,True)
    # Midpoints in theta and endpoints in phi. All angular trig centers checked against Arb.
    th=[arb.pi()*(2*i+1)/(2*n) for i in range(n)];ph=[arb.pi()*i/n for i in range(2*n)]
    si=np.array([sm(v.sin()) for v in th])[:,None];co=np.array([sm(v.cos()) for v in th])[:,None]
    pp=np.stack((si*np.array([sm(v.cos()) for v in ph]),si*np.array([sm(v.sin()) for v in ph]),np.broadcast_to(co,(n,2*n))),axis=-1)
    D=[];marks=[]
    for i,j in enumerate([0,2]):
        U=theta@model.samples[:,:,j,0]@phi.T;x=(pp/U[:,:,None]).reshape(-1,3);hi,lo,tested,_=diam_grid(x)
        l=arb('.2302' if j==0 else '.1859');W=arb('.752');a=arb('.95')
        second=(2*W+a)/l**2+2*W**2/l**3
        # At both true diameter feet the first height derivative is zero.
        net2=arb.pi()**2/(2*n*n)
        D.append(sc[i]*lo.union(hi+second*net2)+2*ds[i])
        state=[]
        for raw in model.data[j]['marks']:
            p=unit(vec(raw));k=min(range(3),key=lambda l:abs(float(p[l].mid())));E,F=frame(p,k)
            u,g,h,*_=world.eval(p,k)[j];ww=(u*u+g*g+h*h).sqrt();N=[(u*v+g*e+h*f)/ww for v,e,f in zip(p,E,F)]
            state.append([sc[i]*v/u+ds[i]*n for v,n in zip(p,N)])
        marks.append(state)
        print('DIRECTED RAW GRID DIAMETER',j,str(lo),str(hi+second*net2),tested,flush=True)
    weights=cfg['measures'];st=0;signs=[]
    for sgn,ww in zip((1,-1),weights):
        end=st+len(ww);signs.append(signed_enclosure(marks[0][st:end],marks[1][st:end],ww,sgn));st=end
    answer=dict(diameters=list(map(str,D)),signed=list(map(str,signs)),hausdorff_lower=str((D[1].lower()-D[0].upper())/2),required=str(arb('.3')*D[0].upper()),tube=str(r))
    print('PARALLEL ENDPOINT BUDGETS',json.dumps(answer),flush=True)
    assert D[1].lower()>D[0].upper() and min(signs)>arb('.3')*D[0].upper() and r>D[0].upper()/10
    distance_tests(world,model,pol,D[0].lower()/10,delta,answer)
    (out/'directed-registered-paths.json').write_text(json.dumps(answer,indent=2))
    reps,bad=cone_bounds(model,pol,float(r.mid()),float(delta.mid()),out,cfg['levels'])
    answer['full_tube_complete']=not bad
    (out/'all-time-geometry-and-signed-material-results.json').write_text(json.dumps(answer,indent=2))
    print('PARALLEL COMPLETE OR CONDITIONAL',json.dumps(answer),flush=True)
if __name__=='__main__':main()
