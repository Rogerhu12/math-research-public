"""Fit spatially varying physical torus changes against all marked harmonic periods, both metric signs, and actual tube and motion witnesses."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from scipy.linalg import eigh
from affine_conformal_rows import Sheet,E,DEN,SH,coordinates,Basis,mapped,Periods
from endpoint_conformal_proof import world_nodes
from successive_anisotropic_world import signed_distance

FIELD_DEN=2**19
COUNT=23

def knot_fields(K):
    """Exact integer increments in the original spatial knot denominator."""
    K=np.ascontiguousarray(K,dtype=np.int64)
    small=(K+2**17)//2**18
    if np.abs(small).max()>=2**19:raise OverflowError('quadratic knot range')
    linear=[K@v.T for v in E.astype(np.int64)]
    for i in range(3):
        for j in range(i,3):
            xy=4*small[...,i]*small[...,j]
            for axis in range(3):
                q=np.zeros_like(K);q[...,axis]=xy;linear.append(q)
    return np.stack(linear)

def apply_movie(K,coefficients):
    if coefficients.shape!=(len(K),COUNT):raise ValueError('physical control table')
    Y=np.empty_like(K)
    for k,(X,c) in enumerate(zip(K,coefficients)):
        d=knot_fields(X)
        if int(abs(d).max())*int(abs(c).sum())+FIELD_DEN>=2**62:raise OverflowError('physical increment')
        delta=(c@d.reshape(COUNT,-1)).reshape(X.shape)
        Y[k]=X+(delta+FIELD_DEN//2)//FIELD_DEN
    return Y

def class_directions(H,ref):
    th=np.pi*np.arange(8)/8
    vs=[np.column_stack((np.cos(th),np.sin(th))),np.array([[11.,12.]])]
    worst=(0,None)
    for i,h in enumerate(H):
        for j in range(i):
            ev,vec=eigh(h,H[j]);val=np.max(abs(np.log(ev)))
            if val>worst[0]:worst=val,vec.T
    if worst[1] is not None:vs.append(worst[1])
    for h in (H[0],H[-1],H[len(H)//2]):
        vs.append(eigh(h,ref)[1].T)
    a=np.concatenate(vs);a/=np.linalg.norm(a,axis=1)[:,None]
    return a

def gradients(ph,field_tangent,vs):
    # The stationarity of the periodic Dirichlet potential removes the
    # potential derivative from this variation of each true trial class.
    out=[];logs=[]
    for v in vs:
        alpha=ph.D@v;q=ph.inverse@alpha[...,None]
        sq=(alpha*q[...,0]).sum(-1);energy=np.mean(ph.density*sq)
        stress=.5*sq[...,None,None]*ph.inverse-q@q.swapaxes(-1,-2)
        load=2*ph.density[...,None,None]*(stress@ph.T)/(energy*ph.density.size)
        out.append(field_tangent.reshape(COUNT,-1)@load.ravel());logs.append(np.log(energy))
    return np.array(logs),np.array(out)

class Patch:
    def __init__(self,K,t,g,vs,field_ticks=None):
        self.g=g;self.sheet=Sheet(K/DEN,t,g)
        self.K=K;self.raw=knot_fields(K) if field_ticks is None else field_ticks
        if 'material_map' in g:y,_=g['material_map'](g['q'],t)
        else:y,_=mapped(g['q'],t,g['f'],g['c'],g['ix'],g['chart'])
        bases=(g['BA'],Basis(y,*SH,1),g['BG'],g['BH'])
        self.origin=(self.sheet.wa,self.sheet.wm,self.sheet.wg,self.sheet.wh)
        self.variation=[]
        for i,b in enumerate(bases):
            fields=[b.jets(d/DEN) for d in self.raw]
            if i==3:fields=[w[:,1:3] for w in fields]
            self.variation.append(np.array(fields))
        hgrid=g['hgrid'];ph=Periods(self.origin[3].reshape(*hgrid,2,3))
        self.H=ph.H
        self.class_values,self.class_grads=gradients(ph,self.variation[3],vs)

    def set_column(self,j,eps):
        st=self.sheet
        args=[a+eps*b[j] for a,b in zip(self.origin,self.variation)]
        st.wa,st.wm,st.wg,st.wh=args

    def cuts(self):
        zero=np.zeros(5);st=self.sheet
        base=st.shape(zero,False,find=True)
        vals=[z.ravel() for z in base[:3]]
        ids=[np.argsort(-x)[:n] for x,n in zip(vals,(50,65,10))]
        rows=[np.empty((len(i),COUNT)) for i in ids];eps=3.e-6
        for j in range(COUNT):
            self.set_column(j,eps);hi=st.shape(zero,False)
            self.set_column(j,-eps);lo=st.shape(zero,False)
            for k in range(3):rows[k][:,j]=(hi[k].ravel()[ids[k]]-lo[k].ravel()[ids[k]])/(2*eps)
        st.wa,st.wm,st.wg,st.wh=self.origin
        if st.t==0.:
            j=11
            self.set_column(j,eps);hp=Periods(st.wh.reshape(*self.g['hgrid'],2,3)).H
            self.set_column(j,-eps);hm=Periods(st.wh.reshape(*self.g['hgrid'],2,3)).H
            st.wa,st.wm,st.wg,st.wh=self.origin
            v=np.array([11.,12.]);v/=np.linalg.norm(v)
            d=(np.log(v@hp@v)-np.log(v@hm@v))/(2*eps)
            err=abs(d-self.class_grads[8,j])
            if err>5.e-7:raise ArithmeticError('period gradient '+str(err))
            print('full class shape gradient check',err,flush=True)
        return ([v[i] for v,i in zip(vals,ids)],rows,self.class_values.copy(),self.class_grads.copy())

    def marked(self,k,labels):
        gs=self.g;st=self.sheet
        from registered_harmonic_balanced import points
        q=points((25,29))[labels];C=gs['c']
        mats=[r[k]/gs['chart']['denominator'] for r in gs['chart']['layers']]
        mats.append(C['chart'][gs['ix']][k]/int(C['chart_denominator']))
        beta=gs['f']['registered_shift'][k]
        x=world_nodes(self.K,q,mats,beta)
        dx=np.stack([world_nodes(row,q,mats,beta) for row in self.raw])
        A=self.origin[0];dA=self.variation[0];ta=A[:,1:3]
        def run(z,pts):
            t=z[:,1:3];w,_=coordinates(st.b,z[:,0])
            scale=np.sqrt(gs['astar']/np.mean(np.linalg.norm(np.cross(t[:,0],t[:,1]),axis=1)/w**2))
            d=(pts*pts).sum(axis=1);w,_=coordinates(st.b,pts)
            return scale*(pts-d[:,None]*st.b)/w[:,None]
        base=run(A,x);eps=3e-6
        inc=np.stack([(run(A+eps*di,x+eps*vi)-run(A-eps*di,x-eps*vi))/(2*eps) for di,vi in zip(dA,dx)])
        return base,inc

def two_signed_rows(initial,terminal,proof):
    out=[];D=initial.g['D'];eps=2e-6
    for sg,rec,minval in zip((1,-1),proof['signed'],(.308,.49)):
        x,dx=initial.marked(0,rec['labels']);y,dy=terminal.marked(-1,rec['labels']);w=rec['weights']
        def value(a,b):return signed_distance(a,b,w,sg)/D
        v=value(x,y)
        gx=np.array([(value(x+eps*h,y)-value(x-eps*h,y))/(2*eps) for h in dx])
        gy=np.array([(value(x,y+eps*h)-value(x,y-eps*h))/(2*eps) for h in dy])
        out.append((v,gx,gy,minval))
    return out

def fit_step(rows,motion,basis,trust):
    # Share one world at every point on each time slice. Its held phases are
    # obtained only by reconstructing genuine integer knot surfaces.
    n=len(rows);m=len(basis);nc=n*COUNT;em=nc;eg=em+1;dg=eg+1;spread=dg+1
    low=spread+1;high=low+m;local=high+m;nv=local+n
    ii=[];jj=[];vv=[];rhs=[]
    def row(terms,scalar,value):
        nr=len(rhs)
        for k,a in terms:
            cols=np.flatnonzero(a)
            ii.extend([nr]*len(cols));jj.extend((COUNT*k+cols).tolist());vv.extend(a[cols].tolist())
        for k,a in scalar:
            if a:ii.append(nr);jj.append(k);vv.append(a)
        rhs.append(float(value))
    dbase=max(rows[0][0][2])
    for k,(vs,ds,logs,dlogs) in enumerate(rows):
        for v,a in zip(vs[0],ds[0]):
            row([(k,a)],[(em,-1)],-v);row([(k,a)],[(local+k,-1)],-v)
        for v,a in zip(vs[1],ds[1]):
            row([(k,a)],[(dg,v),(eg,-1)],.9978-v)
        if k==0:
            for v,a in zip(vs[2],ds[2]):row([(k,a/dbase)],[(dg,-1)],1-v/dbase)
        for j,(v,a) in enumerate(zip(logs,dlogs)):
            row([(k,a)],[(high+j,-1)],-v)
            row([(k,-a)],[(low+j,1)],v)
    for j in range(m):row([],[(high+j,1),(low+j,-1),(spread,-1)],0)
    for value,g0,g1,threshold in motion:
        row([(0,-g0),(n-1,-g1)],[(dg,threshold)],value-threshold)
    # Keep adjacent coefficient increments correlated in physical time to curb
    # between-knot ringing while preserving both endpoint shape freedoms.
    for k in range(1,n):
        for j in range(COUNT):
            e=np.eye(COUNT)[j]
            for s in (-1,1):row([(k,s*e),(k-1,-s*e)],[],1.3*trust)
    c=np.zeros(nv);c[em]=1;c[eg]=36;c[spread]=.92;c[local:]=.16/n
    c[high+8]=.48;c[low+8]=-.48
    bounds=[(-trust,trust)]*nc+[(0,None),(0,None),(-.03,.03),(0,None)]+[(None,None)]*(2*m)+[(0,None)]*n
    A=coo_matrix((vv,(ii,jj)),shape=(len(rhs),nv)).tocsr()
    ans=linprog(c,A_ub=A,b_ub=rhs,bounds=bounds,method='highs')
    if not ans.success:raise ArithmeticError(ans.message)
    return ans.x[:nc].reshape(n,COUNT)
