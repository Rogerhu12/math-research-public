"""Differentiate the actual two temporal raw knots and every coefficient knot they depend on at each held physical phase."""
import numpy as np
from flint import arb
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from spatial_quadratic_world import knot_fields,Patch,COUNT
from affine_conformal_rows import time_row
from endpoint_conformal_proof import end_proof,BDEN,quadratic,mapped_endpoint,transformed,points

def station(K,ts,t,nodes,g,vs,keep=False):
    i,u=time_row(ts,t);x=u[1];h=x*x*(3-2*x)
    physical=(1-h)*K[i]+h*K[i+1];support={}
    for raw,blend in ((i,1-h),(i+1,h)):
        if not blend:continue
        j,c=time_row(nodes,ts[raw]);F=knot_fields(K[raw])
        for block,a in zip((j,j+1),c):
            if a:support[block]=support.get(block,0.)+blend*a*F
    components={};saved=None
    for block,fields in support.items():
        st=Patch(physical,t,g,vs,field_ticks=fields);v,d,hv,dh=st.cuts();components[block]=(d,dh)
        if keep:saved=st
    if keep and len(support)!=1:raise ArithmeticError('true endpoint support')
    return (v,hv,components),saved

def preserved(Y,source,f,C,ix,chart,bnet,weights,prior):
    rec=end_proof(Y,source,f,C,ix,chart,bnet,weights)
    sl,su=map(arb,rec['relative_scales']);D=arb(rec['raw_diameter'])
    mats=[[z[k] for z in chart['layers']]+[C['chart'][ix][k]] for k in (0,-1)]
    den=[int(chart['denominator'])]*len(chart['layers'])+[int(C['chart_denominator'])]
    bp=[[arb(int(x))/BDEN for x in v] for v in bnet];q=points((25,29));out=[]
    for sign,item in zip((1,-1),prior['signed']):
        ids=item['labels'];w=item['weights']
        xy=[[transformed(mapped_endpoint(Y[k],q[i],mats[j],den,f['registered_shift'][k]),bp[j]) for i in ids] for j,k in enumerate((0,-1))]
        a,b,c=quadratic(*xy,dict(labels=list(range(len(ids))),weights=w,sign=sign))
        v=a+b*sl**2-2*c*sl if c/b<sl else a+b*su**2-2*c*su if c/b>su else a-c*c/b
        out.append(dict(lower=str((v.sqrt()/D).lower()) if v>0 else '0',labels=ids,weights=w))
    rec['signed']=out
    return rec

def fit_step(rows,motion,basis,trust,n):
    # Share one world at every point on each time slice. Its held phases are
    # obtained only by reconstructing genuine integer knot surfaces.
    m=len(basis);nc=n*COUNT;em=nc;eg=em+1;dg=eg+1;spread=dg+1
    low=spread+1;high=low+m;local=high+m;nv=local+len(rows)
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
    maxgeom=max(v[1].max() for v,_,_ in rows)
    margin=min(.99965,max(.99855,maxgeom-.00015))
    for k,(vs,logs,components) in enumerate(rows):
        for j,v in enumerate(vs[0]):
            terms=[(block,a[0][0][j]) for block,a in components.items()]
            row(terms,[(em,-1)],-v);row(terms,[(local+k,-1)],-v)
        for j,v in enumerate(vs[1]):
            row([(block,a[0][1][j]) for block,a in components.items()],[(dg,v),(eg,-1)],margin-v)
        if k==0:
            for j,v in enumerate(vs[2]):
                row([(block,a[0][2][j]/dbase) for block,a in components.items()],[(dg,-1)],1-v/dbase)
        for j,v in enumerate(logs):
            terms=[(block,a[1][j]) for block,a in components.items()]
            row(terms,[(high+j,-1)],-v)
            row([(block,-u) for block,u in terms],[(low+j,1)],v)
    for j in range(m):row([],[(high+j,1),(low+j,-1),(spread,-1)],0)
    for value,g0,g1,threshold in motion:
        row([(0,-g0),(n-1,-g1)],[(dg,threshold)],value-threshold)
    # Keep adjacent coefficient increments correlated in physical time to curb
    # between-knot ringing while preserving both endpoint shape freedoms.
    for k in range(1,n):
        for j in range(COUNT):
            e=np.eye(COUNT)[j]
            for s in (-1,1):row([(k,s*e),(k-1,-s*e)],[],1.3*trust)
    c=np.zeros(nv);c[em]=1;c[eg]=60;c[spread]=.92;c[local:]=.16/len(rows)
    c[high+8]=.48;c[low+8]=-.48
    bounds=[(-trust,trust)]*nc+[(0,None),(0,max(0.,maxgeom-margin)+2e-6),(-.018,.018),(0,None)]+[(None,None)]*(2*m)+[(0,None)]*len(rows)
    A=coo_matrix((vv,(ii,jj)),shape=(len(rhs),nv)).tocsr()
    ans=linprog(c,A_ub=A,b_ub=rhs,bounds=bounds,method='highs')
    if not ans.success:raise ArithmeticError(ans.message)
    return ans.x[:nc].reshape(n,COUNT)
