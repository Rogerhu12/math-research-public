"""Choose a homogeneous positive matrix path on a returned rolling surface with its physical chart held at the original time."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from flint import ctx
import released_ellipsoid_matrices as physics
from selected_ellipsoid_movie import SELECTED_RUN,SELECTED_ZIP,MOVE_REPORT,MOVE_PARAMETERS
from actual_two_new_physical_tori import RUN,ZIP,REPORT,PARAMETERS
from actual_homogeneous_ellipsoid_input import MATRIX_RUN,MATRIX_ZIP

OUT='actual_projective_time_and_physical_ellipsoid_release_on_the_retained_torus.json'
PAR='physical_affine_numerator_and_time_denominator_of_the_new_rolling_chart_torus.npz'
UNIT=1<<20
BASE=1<<32

def endpoints_and_source(p):
    parent=json.loads((p/REPORT).read_text());chart=json.loads((p/MOVE_REPORT).read_text())
    result=json.loads((p/physics.OUT).read_text());row=parent['trials'][parent['selected']]
    if not (parent['finished'] and chart['finished'] and result['finished'] and parent['selected']==0 and chart['selected'] is not None):
        raise ValueError('incomplete physical data')
    if (chart['parent'],chart['archive'])!=(RUN,ZIP) or (result['parent'],result['archive'])!=(SELECTED_RUN,SELECTED_ZIP):
        raise ValueError('different input chain')
    if not row['endpoint']['valid'] or row['tube']['remaining_box_counts']!=[0,0] or set(row['tube']['certified_slabs'])!=set(range(435)):
        raise ValueError('the physical base must be certified at every time')
    with np.load(p/PARAMETERS,allow_pickle=False) as a,np.load(p/MOVE_PARAMETERS,allow_pickle=False) as b:
        K=a['controls'];d=int(a['spatial_denominator']);ref=a['reference_controls'];rd=int(a['reference_spatial_denominator'])
        f=a['log_metric'];fd=int(a['log_metric_denominator']);pr=a['initial_product'];clock=a['clock'];field=b['coefficients']
        sha=hashlib.sha256(K.tobytes()).hexdigest()
        if (sha,)*4!=(str(a['world_sha256'].item()),str(b['base_control_sha'].item()),chart['physical_control_sha'],result['source_control']):
            raise ValueError('different saved Cartesian base')
        if int(b['choice'])!=chart['selected'] or int(a['choice'])!=0 or not np.array_equal(b['clock'],clock) or not np.array_equal(b['material_shape'],physics.old.SHAPE) or not np.array_equal(b['physical_axes'],physics.old.AXES) or not np.array_equal(b['nodes'],physics.old.NODES) or int(b['unit'])!=physics.old.UNIT:
            raise ValueError('different original material path')
    if [physics.old.proof(field),physics.old.UNIT]!=chart['positive_chart_exact'] or not 0<=chart['positive_chart_exact'][0]<physics.old.UNIT:
        raise ValueError('missing exact positive material registration')
    if result['selected'] is None:
        nodes=physics.old.NODES.copy()
        # These nine axes have squared length one or two, hence denominators divide BASE.
        B=np.zeros((len(nodes),7),dtype=np.int64)
        for j in range(len(nodes)):
            for k,a in enumerate(physics.old.AXES):
                n=int(a@a);v=int(field[j,physics.old.NX+k]);A=n*np.eye(3,dtype=int)+np.outer(a,a)
                B[j,:6]+=np.array([int(A[i,l])*v*(BASE//(physics.old.UNIT*n)) for i,l in physics.IJ],dtype=np.int64)
                B[j,6]+=v*(BASE//physics.old.UNIT)
        endpoint=row['endpoint'];key='original accepted chart'
    else:
        j=result['selected']
        with np.load(p/physics.PAR,allow_pickle=False) as b:
            if int(b['choice'])!=j or str(b['base_sha'].item())!=sha or int(b['unit'])!=physics.UNIT or not np.array_equal(b['clock'],clock) or not np.array_equal(b['nodes'],physics.NODE) or not np.array_equal(b['material_field'],field[:,:physics.old.NX]) or not np.array_equal(b['material_nodes'],physics.old.NODES) or int(b['material_unit'])!=physics.old.UNIT:
                raise ValueError('wrong released terminal ellipsoid')
            B=b['coefficients']*(BASE//physics.UNIT);nodes=b['nodes']
        endpoint=result['accepted'][j]['endpoint'];key='complete terminal release'
    if not endpoint['valid'] or B.shape!=(len(nodes),7) or B[0].any():raise ValueError('wrong physical endpoint')
    for x in B:
        M=physics.unflatten(x[:6].astype(object));I=np.eye(3,dtype=int).astype(object);u=int(x[6])
        if u<0 or not physics.psd(M-u*I) or not physics.psd(2*u*I-M):raise ValueError('donor matrix outside rolling cone')
    target=lambda q:physics.target(q,ref,rd,pr[0]/8,pr[1]/pr[2],f,fd)
    return K,d,clock,field,sha,nodes,B,endpoint,key,target,chart,result

def make_nodes(times,B):
    # Insert genuine intermediate physical forms in every original matrix interval.
    # Time coordinates are in integer quarter-interval units; all interpolants here are dyadic.
    result=[];base=[]
    for i in range(len(times)-1):
        for a in (0,2):
            result.append((4-a)*int(times[i])+a*int(times[i+1]))
            v=(4-a)*B[i]+a*B[i+1]
            if (v%4).any():raise ArithmeticError('increase exact node denominator')
            base.append(v//4)
    result.append(4*int(times[-1]));base.append(B[-1])
    return np.asarray(result),np.asarray(base)

def canonical(raw,reference):
    # Output homogeneous numerators C/BASE and denominators D/UNIT.
    # Its true dimensionless spatial matrix is I+(C/BASE)/(D/UNIT).
    n=len(reference);out=np.empty((n,8),dtype=np.int64);I=np.eye(3,dtype=int).astype(object)
    for j in range(n):
        dn=int(np.rint(raw[j,7]*UNIT))
        if not UNIT//4<=dn<=4*UNIT:raise ValueError('positive clock outside the integration window')
        if j in (0,n-1):
            # End multipliers are constrained to one in the solver so the original endpoint matrices survive exactly.
            dn=UNIT;c=reference[j].copy()
        else:
            c=np.rint(raw[j,:7]*UNIT).astype(np.int64);M=physics.unflatten(c[:6].astype(object));u=int(c[6]);e=0
            while not (u+2*e>=0 and physics.psd(M+(e-u)*I) and physics.psd((2*u+e)*I-M)):
                e=max(1,2*e)
                if e>UNIT//3:raise ArithmeticError('failed to restore exact positive matrix cone')
            c[:3]+=3*e;c[6]+=2*e;c*=BASE//UNIT
        out[j,:7]=c;out[j,7]=dn
    return out

def rule(z):
    x=z.astype(float);x[:,:7]/=BASE;x[:,7]/=UNIT;return x

def forms(loc,nodes,t):
    W=physics.weights(nodes,4*t);u=sum(w*loc[j] for j,w in W)
    return np.eye(3)+physics.unflatten(u[:6]/u[7]),W

def shape_price(t,T,q,loc,nodes):
    P,weights=forms(loc,nodes,t)
    v,V=np.linalg.eigh(T@P@T.swapaxes(1,2))
    lo=int(np.argmin(v[:,0]));hi=int(np.argmax(v[:,1]))
    return v,V,weights,(float(v[lo,0]),float(v[hi,1]),[t,q[lo].tolist()],[t,q[hi].tolist()])

def blank():return dict(lower=float('inf'),upper=-float('inf'),arg=[None,None])

def append(out,row):
    lo,hi,a,b=row
    if lo<out['lower']:out['lower']=lo;out['arg'][0]=a
    if hi>out['upper']:out['upper']=hi;out['arg'][1]=b
    out['peak']=max(1-out['lower'],out['upper']-1)

class Cuts:
    def __init__(self,n,e):
        self.n=n;self.e=e;self.row=[];self.col=[];self.val=[];self.rhs=[]
    def add(self,weights,ray,bound,slack):
        r=len(self.rhs)
        for j,w in weights:
            for l,v in enumerate(ray):
                if v:self.row.append(r);self.col.append(8*j+l);self.val.append(float(w*v))
        if slack:self.row.append(r);self.col.append(8*self.n);self.val.append(-1.)
        self.rhs.append(bound)
    def metric(self,tm,T,q,x,nodes,num,price):
        ev,V,weights,row=shape_price(tm,T,q,x,nodes);append(price,row)
        for i,sign in ((0,-1),(1,1)):
            ids=np.argsort(-sign*(ev[:,i]-1))[:num]
            for a in ids:
                y=V[a,:,i]@T[a]
                r=np.r_[sign*physics.quadratic_rows(y),0.,sign*(y@y-1)-self.e]
                self.add(weights,r,0.,True)
    def geometry(self,x):
        slack=0.
        for j,row in enumerate(x):
            M=physics.unflatten(row[:6]);u=row[6]
            for sg,term in ((-1,1),(1,-2)):
                val,V=np.linalg.eigh(sg*M+term*u*np.eye(3))
                slack=max(slack,float(val[-1]))
                self.add([(j,1.)],np.r_[sg*physics.quadratic_rows(V[:,-1]),term,0.],0.,False)
        return slack
    def solve(self,bounds):
        M=sparse.csr_matrix((self.val,(self.row,self.col)),shape=(len(self.rhs),8*self.n+1))
        fit=linprog(np.r_[np.zeros(8*self.n),1.],A_ub=M,b_ub=self.rhs,bounds=bounds+[(-.2,2.)],method='highs')
        if not fit.success:return None
        return fit.x[:-1].reshape(self.n,8)

def main():
    ctx.prec=200;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,d,tau,mat,sha,times,B,endpoint,key,W,chart,parent=endpoints_and_source(p)
    nodes,ref=make_nodes(times,B)
    start=np.column_stack((ref,np.full(len(nodes),UNIT,dtype=np.int64)));x=rule(start)
    train=np.vstack([physics.EARLY,physics.law.grid((31,37),.734),physics.law.grid((41,43),.259)])
    check=np.vstack([train,physics.law.grid((53,59),.347),physics.law.grid((43,47),.619)])
    actual=chart['accepted'][chart['selected']]['fine']['arg']
    active=[float(a[0]) for a in actual];extra=[a[2] for a in actual]
    if parent['selected'] is not None:
        ps=parent['accepted'][parent['selected']]['fine']['arg'];active.extend(float(a[0]) for a in ps);extra.extend(a[1] for a in ps)
    train=np.vstack([train,extra]);check=np.vstack([check,extra])
    tt=np.unique(np.r_[nodes/4,active,np.arange(0,436,7),np.arange(.25,435,9),.9998779296875])
    tc=np.unique(np.r_[tt,np.arange(0,436,3),np.arange(.5,435,7),np.arange(.75,435,11)])
    T=list(physics.build_frames(K,d,mat,train,W(train),tt))
    C=list(physics.build_frames(K,d,mat,check,W(check),tc))
    def price(frames,q,y):
        out=blank()
        for t,v in frames:append(out,shape_price(t,v,q,y,nodes)[3])
        return out
    donor=price(C,check,x);cur=donor['peak'];archive=[]
    report=dict(finished=False,source=MATRIX_RUN,archive=MATRIX_ZIP,chart=SELECTED_RUN,base_sha=sha,
        physical_start=key,endpoint=endpoint,initial=donor,actual_candidates=[],accepted=[],selected=None)
    path=o/OUT
    def save():path.write_text(json.dumps(report))
    save()
    for decrease,trust in ((.002,.03),(.005,.055),(.010,.095),(.015,.10),(.006,.06)):
        cuts=Cuts(len(nodes),max(0.,cur-decrease));box=[]
        for j,row in enumerate(x):
            if j in (0,len(nodes)-1):
                box.extend((v,v) for v in row);continue
            box.extend((v-trust,v+trust) for v in row[:6])
            box.append((0,max(.2,row[6]+trust)));box.append((max(.4,row[7]-.28),min(2.5,row[7]+.28)))
        for t,v in T:cuts.metric(t,v,train,x,nodes,2,blank())
        for t,v in C:cuts.metric(t,v,check,x,nodes,1,blank())
        cuts.geometry(x);fit=None
        for _ in range(12):
            fit=cuts.solve(box)
            if fit is None:break
            deficiency=cuts.geometry(fit);worse=blank()
            for t,v in T:cuts.metric(t,v,train,fit,nodes,1,worse)
            if deficiency<2.e-10 and worse['peak']<cur-1.e-8:break
        if fit is None:continue
        choice=None
        for a in (1.,.5,.25,.125):
            z=canonical((1-a)*x+a*fit,ref);y=rule(z)
            if not np.any(z[1:-1,7]!=UNIT):continue
            val=price(C,check,y)
            report['actual_candidates'].append(dict(gain=a,desired=cuts.e,price=val,coefficients=z.tolist()))
            if val['peak']<cur-1.e-9 and (choice is None or val['peak']<choice[0]):choice=(val['peak'],z,val)
        save()
        if choice:
            cur,z,val=choice;x=rule(z);archive.append(z.copy());report['accepted'].append(val);save()
            print('actual changed spatial matrices and physical time denominators',cur,flush=True)
    del T,C
    if archive:
        fine=np.vstack([check,physics.law.grid((67,71),.113),physics.law.grid((47,53),.783)])
        grid=np.unique(np.r_[tc,np.arange(0,435.01,.5),np.arange(.25,435.,1.),.9998779296875])
        vals=[blank() for _ in range(len(archive)+1)];states=[rule(start)]+[rule(z) for z in archive]
        for t,v in physics.build_frames(K,d,mat,fine,W(fine),grid):
            for j,y in enumerate(states):append(vals[j],shape_price(t,v,fine,y,nodes)[3])
        report['fine_donor']=vals[0];report['independent']=vals[1:]
        j=min(range(len(archive)),key=lambda i:vals[i+1]['peak'])
        if vals[j+1]['peak']<vals[0]['peak']-1.e-9:
            z=archive[j];report['selected']=j
            np.savez_compressed(o/PAR,shape_and_time=z,spatial_units=BASE,clock_unit=UNIT,nodes_in_quarters=nodes,
                base_control_sha=sha,source_matrix_run=MATRIX_RUN,material_coefficients=mat,clock=tau,choice=j)
    report['finished']=True;save();print('retained integrable projective physical matrix path',report['selected'],report.get('fine_donor'),report.get('independent'),flush=True)
if __name__=='__main__':main()
