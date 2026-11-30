"""A degree-one periodic angular test gives an upper bound for the true physical conformal width."""
from fractions import Fraction as Q
import argparse,heapq,json,math,time
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from r894_certified_mass_energy_on_registered_tangent_boxes import PI,hull,interval
from r937_first_derivative_boxes_for_the_actual_twenty_cartesian_steps import FirstBoxes
from r937_restore_the_true_limiting_radius_descent_return import restore
from r937_twenty_eight_step_internal_rim_distance_and_physical_variations import fields
from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import LEFT,RIGHT,FROZEN,mesh,T
from r937_directed_two_open_collars_and_frozen_target import tensor_data
from r937_repair_the_actual_bvp_contact_and_curvature import put

def norm2(x):return sum((v.sq() for v in x),interval(0))
def cross(x,y):return (x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0])


def target_box(a,b):
    patch='bridge' if b<=T else 'return'
    (E,F,C),(et,ft,ct),m=tensor_data(FROZEN,patch,a,b);D=C.sqrt();c=F/C
    f=m/D;fp=(et-2*c*ft+c.sq()*ct)/(2*m*D)-f*ct/(2*C)
    mid=(a+b)/2;(_,_,C0),_,m0=tensor_data(FROZEN,patch,mid,mid)
    h=b-a;center=h*m0/C0.sqrt()
    debit=h*h*max(abs(fp.lo),abs(fp.hi))/4
    x=f*h
    lo=max(x.lo,center.lo-debit);hi=min(x.hi,center.hi+debit)
    if lo>hi:raise ArithmeticError('inconsistent centered material integral')
    area=m*D*h
    dm=(et-2*c*ft+c.sq()*ct)/(2*m)
    da=dm*D+m*ct/(2*D)
    a0=h*m0*C0.sqrt();delta=h*h*max(abs(da.lo),abs(da.hi))/4
    al=max(area.lo,a0.lo-delta);au=min(area.hi,a0.hi+delta)
    if al>au:raise ArithmeticError('inconsistent centered material area')
    return lo,hi,al,au


def target_cover(out):
    heap=[];serial=0;lo=Q(0);hi=Q(0);al=Q(0);au=Q(0);unbound=0
    def add(a,b):
        nonlocal lo,hi,al,au,unbound,serial
        serial+=1
        try:u,v,l,h=target_box(a,b);lo+=u;hi+=v;al+=l;au+=h;rank=float(max(v-u,h-l))
        except ArithmeticError:u=v=l=h=None;rank=float('inf');unbound+=1
        heapq.heappush(heap,(-rank,serial,a,b,u,v,l,h))
    pts=mesh()
    for a,b in zip(pts[:-1],pts[1:],strict=True):add(a,b)
    until=time.monotonic()+520
    while (unbound or max(hi-lo,au-al)>Q(1,200)) and serial<9000 and time.monotonic()<until:
        _,_,a,b,u,v,l,h=heapq.heappop(heap)
        if u is None:unbound-=1
        else:lo-=u;hi-=v;al-=l;au-=h
        c=(a+b)/2;add(a,c);add(c,b)
    put(out/'target-complete-radial-cover.json',[[str(a),str(b),None if u is None else str(u),None if v is None else str(v),None if l is None else str(l),None if h is None else str(h)] for _,__,a,b,u,v,l,h in heap])
    return dict(lower=str(lo),upper=None if unbound else str(hi),area_lower=str(al),area_upper=None if unbound else str(au),partial_lower_includes_zero_on_unknown=bool(unbound),leaves=len(heap),unbounded=unbound)


class Trial:
    def __init__(self,shape,grid,n):
        self.mesh=grid;self.n=n;nt=len(grid);ts=np.asarray(grid,float)
        ids=[];mats=[];loads=[];pieces=[]
        sn=np.sqrt(1/3);gauss=((1-sn)/2,(1+sn)/2)
        angular=np.arange(n)*2*np.pi/n
        for i,(a,b) in enumerate(zip(ts[:-1],ts[1:],strict=True)):
            h=b-a;k=2*np.pi/n
            idx=np.arange(n);labels=np.column_stack((i*n+idx,(i+1)*n+idx,i*n+(idx+1)%n,(i+1)*n+(idx+1)%n))
            ids.append(labels);K=np.zeros((n,4,4));rhs=np.zeros((n,4))
            tt=[];pp=[]
            for x in gauss:
                for y in gauss:tt.extend(np.full(n,a+h*x));pp.extend(angular+k*y)
            six=fields(shape,np.asarray(tt),np.asarray(pp)).reshape(4,n,6,3)
            for j,(x,y) in enumerate((z,w) for z in gauss for w in gauss):
                d=np.array([[-(1-y)/h,-(1-x)/k],[(1-y)/h,-x/k],[-y/h,(1-x)/k],[y/h,x/k]])
                t=six[j,:,1:3];g=t@t.swapaxes(1,2);rho=np.linalg.norm(np.cross(t[:,0],t[:,1]),axis=1)
                A=rho[:,None,None]*np.linalg.inv(g)
                K+=h*k/4*(d@A@d.T);rhs-=h*k/4*np.einsum('ia,na->ni',d,A[:,:,1])
                pieces.append((labels,d,A,h*k/4))
            mats.append(K);loads.append(rhs)
        ids=np.vstack(ids);M=np.concatenate(mats);rhs=np.zeros(nt*n)
        np.add.at(rhs,ids.ravel(),np.concatenate(loads).ravel())
        K=coo_matrix((M.ravel(),(np.broadcast_to(ids[:,:,None],M.shape).ravel(),np.broadcast_to(ids[:,None,:],M.shape).ravel())),shape=(nt*n,nt*n)).tocsc()
        self.v=np.r_[0.,spsolve(K[1:,1:],rhs[1:])]
        if not np.isfinite(self.v).all():raise ArithmeticError('angular trial is nonfinite')
        total=0
        for labels,d,A,w in pieces:
            g=self.v[labels]@d+np.array([0.,1.])
            total+=w*np.einsum('ni,nij,nj->',g,A,g)
        self.finite=total/(2*np.pi);self.v=self.v.reshape(nt,n)
        self.rationals=[[Q.from_float(float(v)) for v in row] for row in self.v]

    def slope(self,i,j,a,b,p,q):
        x,y=self.mesh[i:i+2];h=y-x;k=Q(1,self.n);l=Q(j,self.n)
        r=hull((a-x)/h,(b-x)/h);s=hull((p-l)/k,(q-l)/k)
        L=self.rationals[i];R=self.rationals[i+1];u=(j+1)%self.n
        dt=((1-s)*(R[j]-L[j])+s*(R[u]-L[u]))/h
        dp=1+((1-r)*(L[u]-L[j])+r*(R[u]-R[j]))/(2*PI*k)
        return dt,dp


def solve_trials(shape,out):
    # The interpolant itself is freely chosen, so near-coincident floating knots
    # are unnecessary. All physical formula cuts are reinstated at integration.
    grid=sorted(set(mesh())|{LEFT+(RIGHT-LEFT)*i/26 for i in range(27)}|{Q(83,1600),Q(221,3840),Q(31,40),Q(4,5)})
    keep=[LEFT]
    for v in grid[1:-1]:
        if float(v)-float(keep[-1])>1.e-10 and float(RIGHT)-float(v)>1.e-10:keep.append(v)
    g=keep+[RIGHT]
    trial=Trial(shape,g,32)
    np.savez(out/'actual-degree-one-trial.npz',node=np.array(list(map(str,g))),periodic_values=trial.v)
    return trial


def physical_box(model,f,i,j,a,b,p,q):
    x,y=model.field(a,b,p,q);d,c=f.slope(i,j,a,b,p,q)
    density=norm2(cross(x,y)).sqrt()
    area=density*((b-a)*(q-p))
    if density.lo<=0:return None,None,max(Q(0),area.lo),area.hi
    z=[c*v-d*w for v,w in zip(x,y,strict=True)]
    score=norm2(z)/density*((b-a)*(q-p))
    return max(Q(0),score.lo),score.hi,max(Q(0),area.lo),area.hi


def one_part(model,f,jlo,jhi,target,out,budget,parts):
    heap=[];lo=Q(0);hi=Q(0);al=Q(0);au=Q(0);bad=undefined_area=counter=0
    def add(i,j,a,b,p,q):
        nonlocal lo,hi,al,au,bad,undefined_area,counter
        counter+=1
        try:l,h,x,y=physical_box(model,f,i,j,a,b,p,q)
        except ArithmeticError:l=h=x=y=None
        if l is None:rank=float('inf');bad+=1
        else:lo+=l;hi+=h;rank=float(max(h-l,y-x))
        if x is None:undefined_area+=1
        else:al+=x;au+=y
        heapq.heappush(heap,(-rank,counter,i,j,a,b,p,q,l,h,x,y))
    for i,(left,right) in enumerate(zip(f.mesh[:-1],f.mesh[1:],strict=True)):
        actual=sorted({left,right}|{x for x in model.edges if left<x<right})
        for a,b in zip(actual[:-1],actual[1:],strict=True):
            for j in range(jlo,jhi):add(i,j,a,b,Q(j,f.n),Q(j+1,f.n))
    deadline=time.monotonic()+budget
    def progress():
        put(out/f'live-sector-{jlo}.json',dict(lower=str(lo),upper=None if bad else str(hi),unknown=bad,area_lower=str(al),area_upper=None if undefined_area else str(au),count=counter))
    progress()
    while heap and time.monotonic()<deadline and counter<100000:
        if counter%60<2:
            progress()
            if (out/'all-bounds-achieved').exists():break
        # Per-shard upper must be combined with the OTHER sectors. This stopping
        # rule controls work only and does not grant global qualification.
        if not bad and max(hi-lo,au-al)<Q(1,50*parts):break
        _,_,i,j,a,b,p,q,l,h,x,y=heapq.heappop(heap)
        if l is None:bad-=1
        else:lo-=l;hi-=h
        if x is None:undefined_area-=1
        else:al-=x;au-=y
        # Split the longer normalized side of this original bilinear cell. Each
        # true source formula interval remains separate at all depths.
        if (b-a)/(f.mesh[i+1]-f.mesh[i])>=(q-p)*f.n:
            m=(a+b)/2;add(i,j,a,m,p,q);add(i,j,m,b,p,q)
        else:
            v=(p+q)/2;add(i,j,a,b,p,v);add(i,j,a,b,v,q)
    rows=[[i,j,str(a),str(b),str(p),str(q),None if l is None else str(l),None if h is None else str(h),None if x is None else str(x),None if y is None else str(y)] for _,__,i,j,a,b,p,q,l,h,x,y in heap]
    area=sum((Q(r[3])-Q(r[2]))*(Q(r[5])-Q(r[4])) for r in rows)
    if area!=(RIGHT-LEFT)*Q(jhi-jlo,f.n):raise ArithmeticError('incomplete test cover')
    progress();put(out/f'whole-sector-{jlo}.json',rows)
    return dict(jlo=jlo,jhi=jhi,lower=str(lo),upper=None if bad else str(hi),unchecked=bad,area_lower=str(al),area_upper=None if undefined_area else str(au),leaves=len(heap),counter=counter)


PARALLEL=None
def shard(job):
    m,f,B,a,seconds,parts=PARALLEL
    return one_part(m,f,job*f.n//parts,(job+1)*f.n//parts,B,a,seconds,parts)


def main():
    import concurrent.futures as cf
    import multiprocessing as mp
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four','radius_run','radius_sha','out'):
        ap.add_argument(k,type=str if k=='radius_sha' else Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    st=dict(complete=False,strict_obstruction=False,whole_solution=False,parts=[])
    def save():put(a.out/'summary.json',st)
    try:
        W=restore(a,a.radius_sha);st['source_steps']=W.number
        f=solve_trials(W.registered,a.out);st['finite_bilinear_angular_energy_over_two_pi']=float(f.finite);save()
        B=target_cover(a.out);st['true_target_width']=B;save()
        print(json.dumps(dict(target=B,proposed_upper=f.finite),separators=(',',':')),flush=True)
        m=FirstBoxes(W);parts=4;global PARALLEL
        PARALLEL=(m,f,B,a.out,1050,parts)
        with cf.ProcessPoolExecutor(max_workers=4,mp_context=mp.get_context('fork')) as pool:
            pending=set(pool.submit(shard,i) for i in range(parts))
            while pending:
                done,pending=cf.wait(pending,timeout=20,return_when=cf.FIRST_COMPLETED)
                for fut in done:st['parts'].append(fut.result())
                live=[]
                for j in range(parts):
                    fp=a.out/f'live-sector-{j*f.n//parts}.json'
                    if fp.exists():
                        try:live.append(json.loads(fp.read_text()))
                        except json.JSONDecodeError:pass
                if len(live)==parts and all(r['upper'] is not None for r in live):
                    U=sum(Q(r['upper']) for r in live);L=Q(B['lower'])
                    if L>U and (L*L-U*U)/(L*L+U*U)>Q(1,1000):
                        (a.out/'all-bounds-achieved').touch()
                save()
        if len(st['parts'])!=parts:raise ValueError('missing angular sector')
        st['parts'].sort(key=lambda z:z['jlo'])
        if all(s['upper'] is not None for s in st['parts']):
            U=sum(Q(s['upper']) for s in st['parts']);L=Q(B['lower'])
            lower=max(Q(0),(L*L-U*U)/(L*L+U*U));st.update(physical_width_upper=str(U),target_width_lower=str(L),
                relative_eta_lower=str(lower),strict_obstruction=lower>Q(1,10**6))
        # Relative Gram eta in dimension two bounds the area ratio itself between 1-eta and 1+eta.
        hh=sum(Q(z['area_lower']) for z in st['parts'])
        deficit=Q(0)
        if B['area_upper'] is not None:deficit=max(deficit,hh/Q(B['area_upper'])-1)
        if all(z['area_upper'] is not None for z in st['parts']) and Q(B['area_lower'])>0:
            ha=sum(Q(z['area_upper']) for z in st['parts'])
            deficit=max(deficit,1-ha/Q(B['area_lower']))
            st['physical_area_upper_over_two_pi']=str(ha)
        st['physical_area_lower_over_two_pi']=str(hh);st['common_area_eta_lower']=str(deficit)
        st['strict_obstruction']|=deficit>Q(1,10**6)
        st['complete']=True
    except Exception as ex:
        st['error']=type(ex).__name__+': '+str(ex);raise
    finally:
        save();print(json.dumps(st,separators=(',',':')),flush=True)

if __name__=='__main__':main()
