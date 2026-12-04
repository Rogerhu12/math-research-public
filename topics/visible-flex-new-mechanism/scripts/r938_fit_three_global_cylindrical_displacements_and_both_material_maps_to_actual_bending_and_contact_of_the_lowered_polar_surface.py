"""Trade physical curvature, horizontal support, normal contacts and strain on a complete polar surface."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
import r938_move_the_entire_lowered_polar_surface_in_three_physical_cylindrical_coordinates_and_recompute_its_material_and_curvature_variations as physical
import r938_fit_two_material_coordinates_and_the_physical_height_support_to_one_rotational_metric_on_the_lowered_polar_surface as labels
import r938_evaluate_general_horizontal_support_sections_and_recover_the_true_spatial_jet_in_world_azimuth as shared
import r938_update_the_full_lowered_polar_world_and_both_material_labels_on_a_frozen_nonconstant_metric_with_local_principal_bends as previous


def subset(st,ids):
    return [v[:,ids] for v in st[:3]]+[v[ids] for v in st[3:]]


def diverse(values,W,limit):
    """First take one actual extremum per height/longitude cell, then fill remaining spots."""
    rad=np.arctan2(W[0,:,1],W[0,:,0]);cell=(np.floor(W[0,:,2]*31)*96+np.floor((rad+np.pi)*14)).astype(int)
    order=np.argsort(-values);_,i=np.unique(cell[order],return_index=True)
    return order[np.sort(i)[:limit]]


def contacts(W,N,hard,r,count):
    X=np.vstack((W[0],hard[0]));Z=np.vstack((N,hard[1]))
    base=len(X);flip=np.array([1.,1.,-1.]);X=np.vstack((X,X*flip));Z=np.vstack((Z,Z*flip))
    tree=cKDTree(X);result=[]
    for sg in (-1,1):
        ids=[];tar=[];val=[];dirs=[]
        for l in range(0,len(X),4019):
            i=np.arange(l,min(l+4019,len(X)));C=X[i]+sg*r*Z[i]
            d,j=tree.query(C,k=12)
            sep=np.linalg.norm(X[j]-X[i,None],axis=2)
            d=np.where(sep>1e-5,d,np.inf);k=np.argmin(d,axis=1);g=np.arange(len(i))
            mag=d[g,k];to=j[g,k];okay=np.isfinite(mag)&(mag>1e-9)
            ids.append(i[okay]);tar.append(to[okay]);val.append(r-mag[okay])
            dirs.append((C[okay]-X[to[okay]])/mag[okay,None])
        i=np.concatenate(ids);to=np.concatenate(tar);dep=np.concatenate(val);ray=np.concatenate(dirs)
        # Different physical source/target cells give different separating directions.
        order=np.argsort(-dep);key=np.column_stack((np.floor(X[i]*27),np.floor(X[to]*23))).astype(int)
        _,take=np.unique(key[order],axis=0,return_index=True);take=order[np.sort(take)[:count]]
        result.append(dict(sign=sg,depth=dep[take],i=i[take],j=to[take],ray=ray[take],base=base))
    return result


def hit_columns(pair,D,dN,r):
    n=D.shape[-1];out=np.zeros((len(pair['i']),n));flip=np.array([1.,1.,-1.])
    for ids,factor,source in ((pair['i'],-1,True),(pair['j'],1,False)):
        lower=ids>=pair['base'];j=ids%pair['base'];active=j<D.shape[1];orig=j[active]
        dir=pair['ray'][active]*np.where(lower[active,None],flip,1.)
        columns=D[0,orig]+(r*pair['sign']*dN[orig] if source else 0.)
        out[active]+=factor*np.einsum('ni,nic->nc',dir,columns)
    return out


def hard_cut(collar,end,z,u):
    """For a prescribed original material u, solve first for z, then scalar horizontal normal angle."""
    lo=np.zeros(len(u));hi=np.full(len(u),end)
    def height(u):
        a=lo.copy();b=hi.copy()
        for _ in range(43):
            s=(a+b)/2;w=collar.evaluate(s,u);at=w[0,:,2]<z;a=np.where(at,s,a);b=np.where(at,b,s)
        w=collar.evaluate((a+b)/2,u)
        return w
    w=height(u);q=np.unwrap(shared.horizontal(w)[1]);gap=np.diff(np.r_[q,q[0]+2*np.pi])
    if gap.min()<=0:return dict(minimum_angle_increment=float(gap.min()),status='resolved degree check fails at sampled material labels')
    # Test inversion independently on a sparse set without redoing the first run's fitted bank.
    desired=(2*np.pi*(np.arange(73)+.319)/73-q[0])%(2*np.pi)+q[0]
    ext=np.r_[q,q[0]+2*np.pi];grid=np.r_[u,2*np.pi];idx=np.clip(np.searchsorted(ext,desired)-1,0,len(u)-1)
    left=grid[idx];right=grid[idx+1]
    A=np.zeros(len(left));B=np.full(len(left),end)
    for _ in range(34):
        v=(left+right)/2;s=(A+B)/2;al=A.copy();bl=B.copy()
        for __ in range(6):
            w=collar.evaluate(s,v);err=w[0,:,2]-z
            al=np.where(err<0,s,al);bl=np.where(err>=0,s,bl);pro=s-err/w[1,:,2]
            s=np.where(abs(err)<8e-14,s,np.where((pro>al)&(pro<bl),pro,(al+bl)/2))
        w=collar.evaluate(s,v);H,theta,frame=shared.horizontal(w)
        delta=np.angle(np.exp(1j*(theta-desired)));left=np.where(delta<0,v,left);right=np.where(delta>=0,v,right)
    return dict(status='two nested scalar roots',root_angle_error=float(abs(delta).max()),root_height_error=float(abs(w[0,:,2]-z).max()),
                minimum_chart_determinant=float(frame[-1].min()),minimum_section_rho=float(H[5].min()),minimum_angle_increment=float(gap.min()))


def main():
    cfg,src,out=map(Path,sys.argv[1:4]);op=json.loads(cfg.read_text())['operator'];t0=time.perf_counter_ns()
    world,_,hard,collar,_,_,_,error=previous.reconstruct(src,op);metric=world.selected;r=op['tube_radius']
    ambient=physical.Ambient(op['physical_height_knots'],op['physical_angle_modes'])
    basis=labels.CoordinateBasis(op['coordinate_knots'],op['coordinate_modes'])
    n=ambient.size;c=np.zeros(n+basis.size);report=dict(batches=[],held=[],recovered=error)
    def emit(k,v):print('POLAR_PHYSICAL_CYLINDER',k,json.dumps(v,allow_nan=False),flush=True)
    def save():
        report['inner_ns']=time.perf_counter_ns()-t0;p=out/'partial.json';p.write_text(json.dumps(report,allow_nan=False)+'\n');p.replace(out/'summary.json')
    def archive(name,**data):
        f=out/name;np.savez_compressed(f,**data)
        with f.open('rb') as ff:return dict(name=name,bytes=f.stat().st_size,sha256=hashlib.file_digest(ff,'sha256').hexdigest())
    try:report['lower_cut']=hard_cut(collar,world.xh,op['lower_cut'],2*np.pi*np.arange(1301)/1301)
    except (ArithmeticError,ValueError) as e:report['lower_cut']=dict(status=str(e))
    emit('lower_cut',report['lower_cut']);save()
    sites=[]
    for rec in op['last_surfaces']:
        p=src/rec['name']
        with p.open('rb') as f:
            if p.stat().st_size!=rec['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=rec['sha256']:raise ValueError(p)
        with np.load(p) as f:sites.append([f['working_six'],f['material_x_jet'],f['material_u_jet'],f['working_x'],f['working_u']])
    def packet(st,y,columns=False,data=None):
        W0,Q0,A0=st[:3];bodydata=ambient.basis(W0) if data is None else data
        if columns:W,D=ambient.evaluate(bodydata,y[:n],True);k,N,dk,dN=physical.curvature(W,D)
        else:W=ambient.evaluate(bodydata,y[:n]);k,N=physical.curvature(W);D=dk=dN=None
        Q,A=basis.evaluate(Q0[0],A0[0],y[n:])
        q=labels.compose(Q,Q0,A0);a=labels.compose(A,Q0,A0);Y,j=shared.material_jets(W,q,a)
        return W,Y,k,N,q,a,j,(Q,A,D,dk,dN)
    def read(st,y,full=False):
        blocks=[packet(subset(st,np.arange(i,min(i+801,len(st[3])))),y)[:7] for i in range(0,len(st[3]),801)]
        W,Y,k,N,q,a,j=[np.concatenate(b,axis=dim) for b,dim in zip(zip(*blocks),(1,1,0,0,1,1,0))]
        g,(fr,e,V)=labels.metric_read(Y,metric,q[0]);G=e[:,0]*0+k[:,0]*k[:,1]
        sup=np.einsum('nc,nc->n',W[0,:,:2],N[:,:2])-r*np.sum(N[:,:2]**2,axis=1)
        nr=np.linalg.norm(W[0],axis=1);cur=np.max(abs(k),axis=1);hits=contacts(W,N,hard,r,85)
        values=[cur,abs(np.log(e[:,0])),abs(np.log(e[:,1])),-sup,nr]
        info=dict(**g,k=float(cur.max()),horizontal_support=float(sup.min()),origin_radius=float(nr.max()),
                  jacobian=float(j.min()),gauss=float(abs(G-metric.fields(q[0])[5]).max()),
                  max_spatial_movement=float(np.linalg.norm(W[0]-st[0][0],axis=1).max()),points=len(k),
                  signs=[dict(sign=p['sign'],penetration=float(p['depth'][0]),pair=[int(p['i'][0]),int(p['j'][0])]) for p in hits])
        if full:return info,(W,Y,k,N,q,a,j),values,hits
        return info
    def active(st,records,num,random):
        Y,fields,vals,hits=records;W=fields[0];ix=[diverse(v,W,num) for v in vals]
        for h in hits:
            for key in ('i','j'):
                i=h[key]%h['base'];ix.append(i[i<len(st[3])])
        if random:ix.append(rng.choice(len(st[3]),size=min(random,len(st[3])),replace=False))
        return np.unique(np.concatenate(ix))
    rng=np.random.default_rng(726118);initial=[read(st,c,True) for st in sites]
    report['initial']=[s[0] for s in initial];emit('initial',report['initial']);save()
    probes=[subset(st,active(st,info,270,1400)) for st,info in zip(sites,initial)];del initial
    def merit(v):
        return (.68*v['log_error']+1.28*max(0.,r*v['k']-1)+
                .90*sum(max(0.,a['penetration'])/r for a in v['signs'])+
                1.6*max(0.,-v['horizontal_support'])+2.8*max(0.,v['origin_radius']-5*r))
    total=c.size
    def prepare(st,y):
        W,Y,k,N,q,a,j,extra=packet(st,y,True)
        Q,A,D,dk,dN=extra;B=basis.design(st[1][0],st[2][0],0);U=basis.design(st[1][0],st[2][0],1)
        rows=[]
        for val,J in physical.gram_rows(Y,metric,Q,A,st[1],st[2],D,B,U):
            for sg in (-1,1):rows.append((0,sg*val,sg*J))
        def add(g,v,J):
            pad=np.zeros((len(J),total));pad[:,:n]=J;rows.append((g,v,pad))
        for side in (0,1):
            for sig in (-1,1):add(1,sig*r*k[:,side]-1,sig*r*dk[:,side])
        xx=W[0];nh=N[:,:2];xh=xx[:,:2];s=np.sum(xh*nh,axis=1)-r*np.sum(nh*nh,axis=1)
        ds=np.einsum('ni,nij->nj',nh,D[0,:,:2])+np.einsum('ni,nij->nj',xh-2*r*nh,dN[:,:2])
        add(2,-s/r,-ds/r)
        norm=np.linalg.norm(xx,axis=1);add(2,(norm-5*r)/r,np.einsum('ni,nij->nj',xx,D[0])/norm[:,None]/r)
        hits=contacts(W,N,hard,r,65)
        for slot,h in enumerate(hits):add(3+slot,h['depth']/r,hit_columns(h,D,dN,r)/r)
        return rows
    scales=np.r_[np.full(n,.0055),np.full(basis.count[0],.004),np.full(basis.count[1],.011)]
    def differences():
        st=subset(probes[0],np.arange(min(53,len(probes[0][3]))))
        W,Y,k,N,q,a,_,(Q,A,D,dk,dN)=packet(st,c,True)
        B=basis.design(st[1][0],st[2][0],0);U=basis.design(st[1][0],st[2][0],1)
        jac=physical.gram_rows(Y,metric,Q,A,st[1],st[2],D,B,U)
        delta=scales*np.cos(np.arange(total)*.919+.315);eps=2e-5
        P=packet(st,c+eps*delta);M=packet(st,c-eps*delta)
        eig=lambda z:np.log(labels.metric_read(z[1],metric,z[4][0])[1][1])
        dgram=(eig(P)-eig(M))/(2*eps);dshape=(P[2]-M[2])/(2*eps)
        answers=dict(log_eigen=float(abs(dgram-np.stack([v[1]@delta for v in jac],axis=1)).max()),
                     curvature=float(abs(dshape-dk@delta[:n]).max()),
                     Cartesian_six=float(abs((P[0]-M[0])/(2*eps)-D@delta[:n]).max()),
                     unit_normal=float(abs((P[3]-M[3])/(2*eps)-dN@delta[:n]).max()))
        report['nonzero_center_difference']=answers;emit('derivative_check',answers);save()
    differences()
    for iteration in range(6):
        guards=[read(st,c,True) for st in probes]
        chosen=[subset(st,active(st,x,42,62)) for st,x in zip(probes,guards)]
        rows=[piece for st in chosen for piece in prepare(st,c)]
        dx,ep=physical.linear_step(rows,scales,[.68,1.28,.74,.90,.90],65)
        base=max(merit(v[0]) for v in guards);trial=[];best=None
        for amp in (1.,.58,.29,.13,.052):
            y=c+amp*dx;physical_bound=ambient.coordinate_bound(y[:n]);label_bound=basis.global_bound(y[n:])
            radial_ctrl=y[:ambient.breaks[1]].reshape(ambient.rad,-1)
            if max(physical_bound,label_bound)>=.84 or abs(radial_ctrl).sum(axis=1).max()>.18:
                trial.append(dict(amplitude=amp,chart_bounds=[physical_bound,label_bound]));continue
            G=[read(st,y) for st in probes];grade=max(merit(v) for v in G)
            trial.append(dict(amplitude=amp,merit=grade,metrics=[v['gram'] for v in G],curvatures=[v['k'] for v in G]))
            if grade<base-1e-5 and (best is None or grade<best[0]):best=(grade,y,amp)
        rec=dict(iteration=iteration,epigraph=ep.tolist(),before=base,amplitudes=trial,
                 direction_hash=hashlib.sha256(dx.tobytes()).hexdigest(),working_points=[len(s[3]) for s in chosen])
        if best is not None:_,c,rec['accepted']=best
        report['batches'].append(rec);emit('batch',rec);save()
        if best is None:break
    report['definition']=archive('three-physical-fields-and-two-material-fields-on-the-original-full-world.npz',
        physical_knots=ambient.knots,physical_modes=op['physical_angle_modes'],physical_coefficients=c[:n],
        coordinate_knots=basis.knots,coordinate_modes=op['coordinate_modes'],material_coefficients=c[n:],
        parent_hashes=[d['sha256'] for d in op['last_surfaces']],frozen_clock=op['clock']['sha256'])
    for i,st in enumerate(sites):
        info,fields,_,hits=read(st,c,True);W,Y,k,N,q,a,j=fields
        info['object']=archive('complete-three-field-cylindrical-polar-surface-and-both-material-maps-'+str(i)+'.npz',
            working_x=st[3],working_u=st[4],working_six=W,material_x_jet=q,material_u_jet=a,material_six=Y,
            actual_normal=N,principal_curvatures=k,target_P=metric.first(q[0])[0],target_lapse=metric.first(q[0])[1],
            inside_source=hits[0]['i'],inside_target=hits[0]['j'],outside_source=hits[1]['i'],outside_target=hits[1]['j'],
            definition_hash=report['definition']['sha256'])
        report['held'].append(info);emit('held',info);save()
    report['physical_chart_derivative_bound']=ambient.coordinate_bound(c[:n]);report['material_chart_derivative_bound']=basis.global_bound(c[n:])
    report['scope']='Finite physical curvature, two signed balls, horizontal degree-one tube criterion and material Gram on both complete layouts. The two coordinate maps have a global sufficient derivative bound; this does not certify the spatial curvature or reach.'
    save();emit('complete',dict(held=report['held'],definition=report['definition'],inner_ns=report['inner_ns']))

if __name__=='__main__':main()
