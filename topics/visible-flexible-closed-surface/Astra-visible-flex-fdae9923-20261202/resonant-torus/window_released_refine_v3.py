"""Actual Cartesian restoration of all positive-curvature branches under fixed R9009 g.

Every accepted position is checked on all six retained and two added grids.  Sparse contact
rows are exact analytic derivatives of the three-component Gram, Gaussian
curvature and signed principal curvatures, not surrogate displacement rows.
"""
import argparse
from collections import Counter
from copy import copy
import gc
from scipy.interpolate import BSpline
from window_fixed_fit import angular
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack, vstack, eye, csr_matrix
from window_fixed_stream import Grid, WindowField, FixedReference
from released_field_provider import ReleasedField
from parabolic_field_provider import ParabolicField
from meridian_piecewise_evaluator import activate
from reference_audit import dot, radial_metric


def physical(g, c):
    x = g.base[0]+g.change(c, 0, 0)
    v = g.base[1]+g.change(c, 1, 0)
    w = g.base[2]+g.change(c, 0, 1)
    a = g.base[3]+g.change(c, 2, 0)
    b = g.base[4]+g.change(c, 1, 1)
    cc = g.base[5]+g.change(c, 0, 2)
    cross = np.cross(v, w); area = np.linalg.norm(cross, axis=-1)
    n = cross/area[:, :, None]
    E, F, G = dot(v, v), dot(v, w), dot(w, w)
    L, M, N = dot(n, a), dot(n, b), dot(n, cc)
    K = (L*N-M*M)/area**2
    H = (L*G-2*M*F+N*E)/(2*area**2)
    disc = np.sqrt(np.maximum(0., H*H-K))
    return dict(x=x, v=v, w=w, a=a, b=b, c=cc, n=n, area=area,
                E=E, F=F, G=G, L=L, M=M, N=N, K=K,
                km=H-disc, kp=H+disc)


def contacts(values, count):
    """Keep global worst points and worst points from all radial bins."""
    count = min(count, values.size)
    flat = np.argpartition(values.ravel(), -count)[-count:]
    ans = set(zip(*np.unravel_index(flat, values.shape)))
    for rows in np.array_split(np.arange(len(values)), count):
        if len(rows):
            i, j = np.unravel_index(np.argmax(values[rows]), (len(rows), values.shape[1]))
            ans.add((int(rows[i]), int(j)))
    return sorted(ans)


def jet_row(g, i, j, vectors):
    """Pull a linear functional of (v,w,a,b,c) back to physical coefficients."""
    row = np.zeros(g.shape)
    for dy, du, vec in [(1,0,vectors[0]), (0,1,vectors[1]),
                        (2,0,vectors[2]), (1,1,vectors[3]), (0,2,vectors[4])]:
        if vec is not None:
            row += g.B[dy][i, :, None]*(g.A[du][j]@vec)[None, :]
    return row.ravel()


def gram_row(g, state, i, j):
    r, P, Q, norm, _ = state
    err = np.array([[r[i,j,0], r[i,j,1]/np.sqrt(2)],
                    [r[i,j,1]/np.sqrt(2), r[i,j,2]]])
    eig, vec = np.linalg.eigh(err)
    ix = int(np.argmax(abs(eig))); s = 1. if eig[ix]>=0 else -1.
    z = vec[:, ix]; V = z[0]*P[i,j]+z[1]*Q[i,j]
    dv = 2*s*z[0]*V/g.ev[i,0]
    dw = 2*s*(z[1]/g.eu[i,j]-z[0]*g.t[i,j]/g.ev[i,0])*V
    return abs(eig[ix]), jet_row(g, i, j, (dv, dw, None, None, None))


def gauss_row(g, ph, i, j):
    v,w,a,b,c,n = [ph[k][i,j] for k in ('v','w','a','b','c','n')]
    area,E,F,G,L,M,N,K = [ph[k][i,j] for k in ('area','E','F','G','L','M','N','K')]
    q = (N*a+L*c-2*M*b)/area**2
    q = (q-n*np.dot(n,q))/area
    dv = np.cross(w,q)-2*K*(G*v-F*w)/area**2
    dw = np.cross(q,v)-2*K*(E*w-F*v)/area**2
    row = jet_row(g,i,j,(dv,dw,N*n/area**2,-2*M*n/area**2,L*n/area**2))
    return K-g.kg[i,0], row


def focal_row(g, ph, i, j):
    v,w,a,b,c,n = [ph[k][i,j] for k in ('v','w','a','b','c','n')]
    E,F,G,L,M,N,area = [ph[k][i,j] for k in ('E','F','G','L','M','N','area')]
    metric = np.array([[E,F],[F,G]]); second=np.array([[L,M],[M,N]])
    chol = np.linalg.cholesky(metric); inv=np.linalg.inv(chol)
    eig,z=np.linalg.eigh(inv@second@inv.T)
    ix=int(np.argmax(abs(eig))); k=eig[ix]; s=1. if k>=0 else -1.
    z=np.linalg.solve(chol.T,z[:,ix]); T=z[0]*v+z[1]*w
    aa=z[0]**2*a+2*z[0]*z[1]*b+z[1]**2*c
    q=(aa-n*np.dot(n,aa))/area
    dv=np.cross(w,q)-2*k*z[0]*T; dw=np.cross(q,v)-2*k*z[1]*T
    row=jet_row(g,i,j,(dv,dw,z[0]**2*n,2*z[0]*z[1]*n,z[1]**2*n))
    return abs(k),s*row



class RepairedReference(FixedReference):
    def __init__(self,original,repaired,order=768):
        super().__init__(original,order);self.repaired=repaired
    def evaluate(self,y,u):
        _,e,g,uu,t=super().evaluate(y,u)
        return self.repaired.jets(y,u),e,g,uu,t

def branch_state(g,ph):
    a=(ph['L']-2*g.t*ph['M']+g.t*g.t*ph['N'])/g.e
    b=(ph['M']-g.t*ph['N'])/(g.ev*g.eu)
    d=ph['N']/g.eu**2
    sign=np.where(g.y<.5,1.,-1.)[:,None]
    minimum=sign*(a+d)/2-np.hypot((a-d)/2,b)
    margin=.001*np.maximum(g.kg,0.)/8
    gap=np.where(g.kg>1e-12,margin-minimum,-1e10)
    return gap,minimum

def branch_row(g,ph,i,j):
    a=(ph['L'][i,j]-2*g.t[i,j]*ph['M'][i,j]+g.t[i,j]**2*ph['N'][i,j])/g.e[i,0]
    b=(ph['M'][i,j]-g.t[i,j]*ph['N'][i,j])/(g.ev[i,0]*g.eu[i,j])
    d=ph['N'][i,j]/g.eu[i,j]**2
    sign=1. if g.y[i]<.5 else -1.
    val,vec=np.linalg.eigh(sign*np.array([[a,b],[b,d]]));z=vec[:,0]
    aa=z[0]/g.ev[i,0];bb=z[1]/g.eu[i,j]-g.t[i,j]*aa
    v,w,n=[ph[k][i,j] for k in ('v','w','n')]
    H=aa*aa*ph['a'][i,j]+2*aa*bb*ph['b'][i,j]+bb*bb*ph['c'][i,j]
    q=(H-n*np.dot(n,H))/ph['area'][i,j]
    row=jet_row(g,i,j,(np.cross(w,q),np.cross(q,v),aa*aa*n,2*aa*bb*n,bb*bb*n))
    return .001*max(g.kg[i,0],0.)/8-val[0],-sign*row


def run(args):
    knots=np.r_[np.zeros(6),np.arange(1,args.spans)/args.spans,np.ones(6)]
    raw=np.load(args.parent);order=int(raw['reference_order'])
    assert hashlib.sha256(raw['coeff'].astype('<f8').tobytes()).hexdigest()=='253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630'
    field=WindowField(args.source);activate()
    repaired=ReleasedField(field,raw,args.model)
    patch_sha=''
    if args.parabolic:
        patch_sha=hashlib.sha256(args.parabolic.read_bytes()).hexdigest()
        assert patch_sha=='faf0a3c57a6088a9608724410ce5f9edc92f7752f667cdd1afecf1f4d8e1750f'
        repaired=ParabolicField(repaired,args.parabolic)
    ref=RepairedReference(field,repaired,order)
    grids=[]
    rules=[(73,72,.37,0.,1),(101,84,.61,.29,1),(129,96,.37,0.,1),
           (197,128,.61,.29,1),(271,144,.19,.43,1),(383,192,.53,.17,1),
           (769,312,.71,.47,1),(1401,384,.751,.287,3)]
    for ny,nu,sy,su,sector in rules:
        roots=np.array([.06041659577,.19662580091,.50006154983,.78312466065,.96802310697])
        near=(roots[:,None]+np.array([-.001,-.0001,-.00001,-.0000001,0,.0000001,.00001,.0001,.001])[None,:]).ravel()
        y=np.unique(np.r_[0.,(np.arange(ny)+sy)/ny,.4,.5,.88,.966,.985,1.,near])
        u=2*np.pi*(np.arange(nu)+su)/(nu*sector)
        gr=Grid(ref,knots,args.modes,y,u,f'{ny}x{nu}-{sy}-{su}-sector{sector}')
        # Four controls per side preserve the corrected complete third seam jet.
        gr.B=[b[:,1:-1] for b in gr.B];gr.shape=(gr.B[0].shape[1],gr.shape[1])
        gr.kg=np.empty((len(y),1))
        for i in range(0,len(y),8):
            sl=slice(i,min(i+8,len(y)))
            gr.kg[sl]=radial_metric(field.jets(y[sl],ref.u),True)[0][5]
        grids.append(gr)
    shape=grids[0].shape;c=np.zeros(shape)
    if args.resume:
        previous=np.load(args.resume);assert str(previous['model'])==args.model and int(previous['zero_controls'])==4
        assert str(previous.get('parabolic_sha',''))==patch_sha
        desc=angular(np.array([0.]),args.modes)[0]
        old_desc=[tuple(v) for v in previous['desc']]
        if not set(old_desc).issubset(set(desc)):raise ValueError('new angular space is not nested')
        old=BSpline(previous['knots'],np.pad(previous['coeff'],((4,4),(0,0))),5)
        fine=old;want,have=Counter(knots),Counter(old.t)
        if any(want[k]<n for k,n in have.items()):raise ValueError('new knots are not nested')
        for k in sorted(want):
            if want[k]>have[k]:fine=fine.insert_knot(k,want[k]-have[k])
        full=np.zeros((len(knots)-6,len(desc)));cols=[desc.index(x) for x in old_desc]
        full[:,cols]=fine.c;c=full[4:-4]
        if not np.array_equal(fine.t,knots) or np.any(full[:4]) or np.any(full[-4:]):raise ValueError('third cuff trace lost')
        yy=np.r_[0.,(np.arange(173)+.381)/173,1.];new=BSpline(knots,full,5)
        errors=[float(np.max(abs(new(yy,nu=k)[:,cols]-old(yy,nu=k)))) for k in range(4)]
        print(json.dumps(dict(nested_parent=hashlib.sha256(previous['coeff'].astype('<f8').tobytes()).hexdigest(),embedding_derivative_0_3_errors=errors,variables=c.size)),flush=True)
        assert c.shape==shape

    nc=c.size
    angular_scale=np.array([1/(1+(int(k)/12)**2) for k,_,_ in grids[0].desc])
    scale=np.broadcast_to(args.trust*angular_scale[None,:],shape).copy().ravel()

    def slicegrid(fullg, rows, cols=slice(None)):
        g=copy(fullg);g.y=fullg.y[rows];g.u=fullg.u[cols]
        g.B=[v[rows] for v in fullg.B];g.A=[v[cols] for v in fullg.A]
        g.base=[v[rows,cols] for v in fullg.base]
        for name in ('e','g','ev','kg'):setattr(g,name,getattr(fullg,name)[rows])
        for name in ('eu','t'):setattr(g,name,getattr(fullg,name)[rows,cols])
        g.npoints=len(g.y)*len(g.u)
        return g

    def observed(fullg,co,keep=False):
        record=dict(gram=0.,rms=0.,label=fullg.label,gauss=0.,curvature=0.,area=float('inf'),
                    diameter_observation=0.,positive_target_negative_actual=0,branch=0.,wrong_definite_points=0)
        maps={k:np.empty((len(fullg.y),len(fullg.u))) for k in ('gram','gauss','curvature','branch')} if keep else None
        square_sum=0.
        for start in range(0,len(fullg.y),24):
            rows=slice(start,min(start+24,len(fullg.y)));g=slicegrid(fullg,rows)
            st=g.state(co);ph=physical(g,co);gap,minimum=branch_state(g,ph)
            gauss=ph['K']-g.kg;curvature=np.maximum(abs(ph['km']),abs(ph['kp']))
            record['gram']=max(record['gram'],float(st[3].max()));square_sum+=float(np.sum(st[0]*st[0]))
            record['gauss']=max(record['gauss'],float(abs(gauss).max()))
            record['curvature']=max(record['curvature'],float(curvature.max()))
            record['area']=min(record['area'],float(ph['area'].min()))
            record['diameter_observation']=max(record['diameter_observation'],float(2*np.linalg.norm(ph['x'],axis=-1).max()))
            record['positive_target_negative_actual']+=int(np.sum((g.kg[:,0]>1e-6)&(ph['K'].min(axis=1)<-1e-6)))
            record['branch']=max(record['branch'],float(gap.max()))
            record['wrong_definite_points']+=int(np.sum((g.kg>1e-12)&(minimum<0.)))
            if keep:
                for key,value in [('gram',st[3]),('gauss',gauss),('curvature',curvature),('branch',gap)]:maps[key][rows]=value
        record['rms']=float(np.sqrt(square_sum/(3*fullg.npoints)))
        return record,maps

    def evaluate(co, retain=False):
        records=[observed(g,co)[0] for g in grids]
        peaks=np.array([max(r[k] for r in records) for k in ('gram','gauss','curvature','branch')])
        return records,peaks,[],[]

    records,peaks,_,_=evaluate(c)
    print(json.dumps(dict(initial=records,variables=nc,reference_order=order,trust=args.trust)),flush=True)
    for step in range(args.steps):
        records,peaks,_,_=evaluate(c)
        rr=[]; cc=[]; data=[]; bounds=[]
        def add(row, epigraph, rhs):
            pos=len(bounds); nz=np.flatnonzero(row)
            rr.append(np.full(len(nz),pos,dtype=np.int32));cc.append(nz.astype(np.int32));data.append(row[nz]*scale[nz])
            if epigraph:
                rr.append(np.array([pos],dtype=np.int32));cc.append(np.array([nc],dtype=np.int32));data.append(np.array([-epigraph]))
            bounds.append(rhs)
        for fullg in grids:
            _,maps=observed(fullg,c,True)
            for i,j in contacts(maps['gram'],args.contacts):
                g=slicegrid(fullg,slice(i,i+1),slice(j,j+1));st=g.state(c)
                value,row=gram_row(g,st,0,0)
                add(row,0. if args.branch_restore else peaks[0],args.gram_budget-value if args.branch_restore else -value)
            if not args.gram_only:
                for i,j in contacts(abs(maps['gauss']),args.contacts):
                    g=slicegrid(fullg,slice(i,i+1),slice(j,j+1));ph=physical(g,c)
                    value,row=gauss_row(g,ph,0,0);sgn=1 if value>=0 else -1
                    add(sgn*row,0. if args.branch_restore else peaks[1],args.gauss_budget-abs(value) if args.branch_restore else -abs(value))
            for i,j in contacts(maps['branch'],args.contacts):
                if fullg.kg[i,0]<=1e-12:continue
                g=slicegrid(fullg,slice(i,i+1),slice(j,j+1));ph=physical(g,c)
                value,row=branch_row(g,ph,0,0);add(row,max(peaks[3],1e-10),-value)
            for i,j in contacts(maps['curvature'],args.contacts):
                g=slicegrid(fullg,slice(i,i+1),slice(j,j+1));ph=physical(g,c)
                value,row=focal_row(g,ph,0,0);add(row,0.,args.curvature-value)
            del maps
        del st,ph
        mat=coo_matrix((np.concatenate(data),(np.concatenate(rr),np.concatenate(cc))),shape=(len(bounds),nc+1)).tocsc()
        del rr,cc,data
        ep=-np.asarray(mat[:,-1].toarray()).ravel()
        objrows=ep>0
        price=np.zeros(len(bounds))
        price[objrows]=np.exp(40*(-np.asarray(bounds)[objrows]/ep[objrows]-1))/ep[objrows]
        score=abs(np.asarray(mat[:,:nc].T@price).ravel())
        chosen=set(np.argsort(-score,kind='stable')[:max(1,args.active-2*shape[0])])
        for radial in range(shape[0]):
            offset=radial*shape[1]
            chosen.update(offset+np.argsort(-score[offset:offset+shape[1]],kind='stable')[:2])
        active=np.array(sorted(chosen),dtype=int);nf=len(active)
        mat=mat[:,np.r_[active,nc]].tocsc()
        objective=np.zeros(nf+1);objective[-1]=1.
        print(json.dumps(dict(active_columns=nf,full_position_columns=nc,
                              active_sha=hashlib.sha256(active.astype('<i8').tobytes()).hexdigest())),flush=True)
        solution=linprog(objective,A_ub=mat,b_ub=np.array(bounds),bounds=[(-1,1)]*nf+[(0,None)],
                         method='highs',options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9,'threads':1,'parallel':False})
        print(json.dumps(dict(step=step+1,lp_success=bool(solution.success),message=solution.message,
                              rows=len(bounds),nnz=mat.nnz,linear_fraction=float(solution.fun) if solution.success else None)),flush=True)
        if not solution.success:break
        if args.minimal_contact:
            # Keep half of the available predicted joint decrease, then select
            # the least coefficient variation instead of a saturated LP vertex.
            fraction=(1+float(solution.fun))/2
            ident=eye(nf,format='csc');zero=csr_matrix((nf,1))
            upper=hstack([mat,csr_matrix((mat.shape[0],nf))],format='csc')
            absolute=vstack([hstack([ident,zero,-ident]),hstack([-ident,zero,-ident])],format='csc')
            extended=vstack([upper,absolute],format='csc')
            costs=np.r_[np.zeros(nf+1),np.ones(nf)]
            second=linprog(costs,A_ub=extended,b_ub=np.r_[bounds,np.zeros(2*nf)],
                           bounds=[(-1,1)]*nf+[(0,fraction)]+[(0,1)]*nf,method='highs',
                           options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9,'threads':1,'parallel':False})
            print(json.dumps(dict(minimal_contact_success=bool(second.success),retained_fraction=fraction,
                                  coefficient_l1=float(second.fun) if second.success else None)),flush=True)
            if second.success: solution=second
            del extended,upper,absolute,second
        direction=np.zeros(nc);direction[active]=solution.x[:nf]*scale[active];direction=direction.reshape(shape)
        del mat,solution
        if step==0:
            rng=np.random.default_rng(8419); dc=rng.normal(size=shape);dc/=np.linalg.norm(dc)
            fullg=grids[-1];_,maps=observed(fullg,c,True)
            i,j=contacts(maps['gram'],1)[0];del maps
            g=slicegrid(fullg,slice(i,i+1),slice(j,j+1));i=j=0;h=1e-7
            st=g.state(c);ph=physical(g,c)
            sp,sm=g.state(c+h*dc),g.state(c-h*dc)
            pp,pm=physical(g,c+h*dc),physical(g,c-h*dc)
            vals=[]
            for fn,plus,minus in [(gram_row,sp,sm),(gauss_row,pp,pm),(focal_row,pp,pm),(branch_row,pp,pm)]:
                obj=st if fn is gram_row else ph
                val,row=fn(g,obj,i,j);fd=(fn(g,plus,i,j)[0]-fn(g,minus,i,j)[0])/(2*h)
                analytic=float(row@dc.ravel())
                vals.append(dict(kind=fn.__name__,fd=fd,analytic=analytic,relative=abs(fd-analytic)/max(abs(fd),abs(analytic),1e-9)))
            print(json.dumps(dict(derivative_checks=vals)),flush=True)
            if max(v['relative'] for v in vals)>5e-5:
                raise ArithmeticError('physical contact derivative check failed')
            del st,ph,sp,sm,pp,pm,plus,minus,obj,g
            gc.collect()
        accepted=False
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
            candidate=c+alpha*direction; report,p,_,_=evaluate(candidate)
            good=p[0]<peaks[0]*(1-1e-10) and (args.gram_only or p[1]<peaks[1]*(1-1e-10))
            if args.branch_restore:good=p[0]<=args.gram_budget and p[1]<=args.gauss_budget
            good=good and p[3]<max(peaks[3]*(1-1e-8),1e-10)
            good=good and p[2]<args.curvature and min(r['area'] for r in report)>.05 and max(r['diameter_observation'] for r in report)<1.30
            if good:
                c=candidate;out=args.output.with_name(args.output.stem+f'-{step+1}.npz')
                tmp=out.with_suffix('.tmp.npz');np.savez(tmp,coeff=c,knots=knots,desc=np.asarray(grids[0].desc),reference_order=order,zero_controls=4,model=args.model,parabolic_sha=patch_sha);tmp.replace(out)
                print(json.dumps(dict(accepted=step+1,alpha=alpha,grids=report,coeff_sha=hashlib.sha256(c.astype('<f8').tobytes()).hexdigest(),archive_sha=hashlib.sha256(out.read_bytes()).hexdigest())),flush=True)
                accepted=True;break
            print(json.dumps(dict(rejected=step+1,alpha=alpha,gram=p[0],gauss=p[1],curvature=p[2],branch=p[3])),flush=True)
        if not accepted:break
    print(json.dumps(dict(final_coeff_sha=hashlib.sha256(c.astype('<f8').tobytes()).hexdigest(),final=evaluate(c)[0])),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path,required=True);p.add_argument('--parent',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True);p.add_argument('--spans',type=int,default=48)
    p.add_argument('--modes',type=int,default=8);p.add_argument('--steps',type=int,default=4)
    p.add_argument('--contacts',type=int,default=36);p.add_argument('--trust',type=float,default=.00001)
    p.add_argument('--curvature',type=float,default=7.65);p.add_argument('--gram-only',action='store_true')
    p.add_argument('--minimal-contact',action='store_true')
    p.add_argument('--active',type=int,default=600)
    p.add_argument('--model',default='n:.88/.966/.015');p.add_argument('--resume',type=Path)
    p.add_argument('--parabolic',type=Path)
    p.add_argument('--branch-restore',action='store_true');p.add_argument('--gram-budget',type=float,default=.0036)
    p.add_argument('--gauss-budget',type=float,default=3.1)
    run(p.parse_args())
