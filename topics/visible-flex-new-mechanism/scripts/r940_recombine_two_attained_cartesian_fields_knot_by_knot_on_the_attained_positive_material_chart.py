"""Recombine the two saved physical fields at the actual world knots in the returned material registration."""
from fractions import Fraction
from math import isqrt, lcm
from pathlib import Path
import json
import numpy as np
import attained_two_direction_solver as core
import handed_physical_world_with_harmonic_loads as physical
import registered_world_tangents as tangent
import attained_both_positive_material_layers as chart
import combined_positive_material_clock as combined
from stable_quintic_world_linearisations import LinearizedChords
from bound_actual_positive_clock_and_physical_world import CHART_RUN,CHART_SHA,CHART_DATA,CHART_MEM,CHART_TYPE

OUT='physical_knot_path_with_a_registered_tensor_on_the_second_torus.json'
NET='retained_registered_physical_torus_from_the_knot_graph.npz'
states=np.array([(0,0),(4,0),(0,4),(16,0),(0,16),(64,0),(0,64),
                 (192,0),(0,192),(-16,0),(0,-16),(12,12),(32,-16),(-16,32)],dtype=int)


def dot(x,y):
    return np.sum(x*y,axis=-1)


def strain(T):
    u,v=T[...,0,:],T[...,1,:]
    a,b,c=dot(u,u),dot(u,v),dot(v,v)
    spread=np.hypot(a-c,2*b)
    return np.stack((1-(a+c-spread)/2,(a+c+spread)/2-1),axis=-1)


def focal(F,r):
    u,v,l,m,n=[F[...,i,:] for i in range(1,6)]
    normal=np.cross(u,v);s=dot(normal,normal)
    with np.errstate(over='ignore',invalid='ignore',divide='ignore'):
        L,M,N=[dot(normal,x)/np.sqrt(s) for x in (l,m,n)]
        h=(dot(v,v)*L-2*dot(u,v)*M+dot(u,u)*N)/(2*s)
        k=(L*N-M*M)/s
        c=r*(abs(h)+np.sqrt(np.maximum(0,h*h-k)))
    return np.where((s>0)&np.isfinite(c),c,np.inf)


def active_sites(base,variations,measure,count):
    probe=[base]
    for v in variations:probe.extend((base+.5*v,base-.125*v))
    return np.unique(np.concatenate([core.repair.top(measure(u),min(len(u),count)) for u in probe]))


def combine(base,physical_rows,weights):
    return base[None,...]+np.einsum('ki,i...->k...',weights,physical_rows,optimize=False)


def short_chord_atoms(stable,F,dF,coeff,dc,r,sg):
    i,j,val,den,secant,n,near,at=stable.ordered(F,coeff,sg,r)
    ix=core.repair.top(val,7);ii=i[ix];jj=j[ix];near=near[ix];k=at[ix][near]
    T=F[ii,1:3];dT=dF[:,ii,1:3]
    d=F[jj,0]-F[ii,0];dd=dF[:,jj,0]-dF[:,ii,0]
    c=secant[ix].copy();cc=dd.copy()
    if len(k):
        op=stable.second[k]
        d[near]=op@coeff.reshape(-1,3)
        dd[:,near]=[op@u.reshape(-1,3) for u in dc]
        cc[:,near]=np.einsum('qi,nqic->nqc',stable.unit[k],dT[:,near])+stable.length[k][None,:,None]*dd[:,near]
    return (sg,T,dT,d,dd,c,cc)


def observe_edges(K,fields,den,field_den,tk,j,t,clock,nodes,q,W,G,stable,r):
    w=(t-tk[j])/(tk[j+1]-tk[j])
    B=tangent.moved_basis(q,t,clock,nodes)
    coeff=((1-w)*K[j]+w*K[j+1])/den
    dc=np.asarray([f[j+k].astype(float)/field_den for k in range(2) for f in fields])
    T=W@B.jets(coeff)[:,1:3]
    U=np.asarray([W@B.jets(f)[:,1:3] for f in dc])
    F=G.jets(coeff);V=np.asarray([G.jets(z) for z in dc])
    ix=active_sites(T,U,lambda a:strain(a).max(axis=-1),9)
    ix=np.unique(np.r_[ix,active_sites(T,U,lambda a:strain(a)[:,0],6)])
    iz=active_sites(F,V,lambda z:focal(z,r),9)
    atoms=[short_chord_atoms(stable,F,V,coeff,dc,r,sg) for sg in (-1,1)]
    left,right=np.meshgrid(np.arange(len(states)),np.arange(len(states)),indexing='ij')
    weights=np.column_stack(((1-w)*states[left.ravel()],w*states[right.ravel()]))/256
    score=[];geometry=[]
    for start in range(0,len(weights),24):
        weights_now=weights[start:start+24]
        s=strain(combine(T[ix],U[:,ix],weights_now)).max(axis=1)
        c=focal(combine(F[iz],V[:,iz],weights_now),r).max(axis=1)
        for sg,T0,dT,d,dd,sec,dsec in atoms:
            tang=combine(T0,dT,weights_now);normal=np.cross(tang[:,:,0],tang[:,:,1])
            a=combine(d,dd,weights_now);b=combine(sec,dsec,weights_now)
            with np.errstate(divide='ignore',invalid='ignore'):
                val=2*r*sg*dot(normal,a)/(np.sqrt(dot(normal,normal))*dot(b,b))
            c=np.maximum(c,np.where(np.isfinite(val),val,np.inf).max(axis=1))
        score.extend(s);geometry.extend(c)
    return np.asarray(score).reshape(*left.shape,2),np.asarray(geometry).reshape(left.shape)


def best_path(spectrum,geom,term_ok,window,side_weight):
    # First minimize the worst edge in the whole movie. Then minimize the sum at that attained bottleneck.
    cost=np.maximum(spectrum[...,0]*side_weight,spectrum[...,1])
    edge=np.where(geom<=window,cost,np.inf);n=len(states)
    score=np.full(n,np.inf);score[0]=0
    for E in edge:score=np.min(np.maximum(score[:,None],E),axis=0)
    thresh=np.where(term_ok,score,np.inf).min()
    if not np.isfinite(thresh):return None
    score=np.full(n,np.inf);score[0]=0;prev=[]
    for E in edge:
        c=score[:,None]+np.where(E<=np.nextafter(thresh,np.inf),E,np.inf)
        parent=np.argmin(c,axis=0);score=c[parent,np.arange(n)];prev.append(parent)
    end=int(np.argmin(np.where(term_ok,score,np.inf)));path=[end]
    for parent in reversed(prev):path.append(int(parent[path[-1]]))
    return list(reversed(path))

def end_record(first,last,den,ep,guards,clock):
    cap=Fraction(*ep['D_rational']);old=core.parent.cert;old.DEN=den
    signs=combined.endpoint_prices([first,last],den,clock,chart.DEN,guards,cap)
    a,b=[old.exact_point(last,x) for x in ep['terminal_pair']]
    sq=sum((v-u)**2 for v,u in zip(a,b));d=10**12
    chord=Fraction(isqrt(sq.numerator*d*d//sq.denominator),d);image=(chord-cap)/2
    return {**ep,'valid':bool(image>0 and all(Fraction(*z['ratio'])>Fraction(3,10) for z in signs)),
            'signed':[str(old.aq(Fraction(*z['ratio'])).lower()) for z in signs],
            'absolute_signed':[z['absolute'] for z in signs],'terminal_chart_witnesses':signs,
            'image':str(old.aq(image).lower())}


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);core.ctx.prec=180
    K,tk,den,ep,_,_,record=physical.restore(p)
    incoming=json.loads((p/CHART_DATA).read_text());patches=[]
    if CHART_TYPE=='patches':
        if not incoming['finished'] or incoming['physical']!=chart.ID or incoming['reference']!=record['reference']:
            raise ValueError('wrong source for the registered disks')
        patches=incoming['patches']
        if not patches:raise ValueError('a genuine retained material disk is required')
        incoming=json.loads((p/'released_terminal_material_labels_on_the_certified_two_end_physical_torus.json').read_text())
    elif CHART_TYPE!='free':raise ValueError('endpoint-free material chart expected')
    nodes=np.asarray(incoming['nodes']);guards=incoming['guards']
    if any(not combined.valid(a,guards) for a in patches):raise ValueError('invalid disk map or changed protected terminal feet')
    with np.load(p/CHART_MEM,allow_pickle=False) as z:
        pieces=list(z['layers'].copy())
        if int(z['world_source'] if 'world_source' in z else z['source'])!=chart.ID or int(z['denominator'])!=chart.DEN or not np.array_equal(z['nodes'],nodes):
            raise ValueError('incompatible material registration')
    if not pieces or len(pieces)!=incoming['retained_layers'] or any(np.any(c[0]) or min(chart.diagonal_bound(c))<=0 for c in pieces):
        raise ValueError('the actual starting chart must be positive and fix the initial registration')
    clock=combined.Clock(pieces,patches);fields=[];units=[]
    for i in range(2):
        with np.load(p/('all_coupled_knot_direction_%d.npz'%i),allow_pickle=False) as z:
            if int(z['source'])!=48916112820 or z['field'].shape!=K.shape or not np.array_equal(z['times'],tk):
                raise ValueError('unrelated physical field')
            fields.append(z['field'].copy());units.append(int(z['denominator']))
    if units[0]!=units[1] or min(units)<=0:raise ValueError('physical field units differ')
    unit=units[0];nd=lcm(den,256*unit);ref=core.parent.cert;ref.prepare()
    ends=[]
    for a,b in states:
        last=(nd//den)*K[-1]+(nd//(256*unit))*(int(a)*fields[0][-1].astype(np.int64)+int(b)*fields[1][-1].astype(np.int64))
        ends.append(end_record((nd//den)*K[0],last,nd,ep,guards,clock))
    if not ends[0]['valid']:
        (out/OUT).write_text(json.dumps(dict(physical=physical.RUN,chart=CHART_RUN,endpoint=ends[0],baseline_end_unresolved=True)))
        return
    point=core.parent.points;basis=core.parent.geom.Basis
    def union(*qs):return np.unique(np.vstack(qs)%1,axis=0)
    feet=json.loads((p/'continuous_focal_and_double_normal_check_on_the_selected_endpoint_released_world.json').read_text())
    if feet['source']!=48916112820 or not feet['all_continuous']:raise ValueError('incorrect ancestral foot bank')
    seen=set();witness=[]
    for hit in sorted(feet['witnesses'],key=lambda z:-z['price']):
        v=(hit['knot'],hit['kind'],hit.get('sign',0))
        if v not in seen:seen.add(v);witness.append(hit)
        if len(witness)>=128:break
    mat=union(point((31,35),.427),point((25,29),.173));geo=union(point((31,35),.539),point((25,29),.753),
                [h['q'] for h in witness],[h['other'] for h in witness if 'other'in h])
    initial=basis(mat,*core.SH,1).jets(K[0].astype(float)/den)[:,1:3]
    W=np.linalg.inv(np.linalg.cholesky(initial@initial.swapaxes(1,2)))
    G=basis(geo,*core.SH,2);stable=LinearizedChords(geo);r=np.nextafter(float(Fraction(*ep['D_rational'])/10),np.inf)
    ids=len(states);sides=np.zeros((len(tk)-1,ids,ids,2));geom=np.zeros(sides.shape[:-1])
    for j,(a,b) in enumerate(zip(tk[:-1],tk[1:])):
        T=np.unique(np.r_[a,(a+b)/2,b,nodes[(a<nodes)&(nodes<b)]])
        for t in T:
            v,g=observe_edges(K,fields,den,unit,tk,j,t,clock,nodes,mat,W,G,stable,r)
            sides[j]=np.maximum(sides[j],v);geom[j]=np.maximum(geom[j],g)
        if j%64==63:print('physical knot edge tables',j+1,float(sides[:j+1,0,0].max()),float(geom[:j+1,0,0].max()),flush=True)
    np.savez_compressed(out/'attained_physical_knot_graph_edges.npz',spectrum=sides,geometry=geom,states=states,times=tk)
    windows=[1.,.998,.993];end_ok=np.array([z['valid'] for z in ends]);paths=[];signatures=set()
    for w in windows:
        for weight in [1.,1.65]:
            path=best_path(sides,geom,end_ok,w,weight)
            if path is not None and max(path)>0 and tuple(path) not in signatures:
                paths.append(dict(path=path,threshold=w,lower_weight=weight));signatures.add(tuple(path))
    D=dict(physical=physical.RUN,physical_zip=physical.HASH,initial_tensor='pullback of this actual first shape',
           material=CHART_RUN,material_zip=CHART_SHA,positive_shear_layers=len(pieces),compact_disks=len(patches),states=states.tolist(),endpoint_states=ends,proposals=paths,
           mesh=dict(slabs=len(tk)-1,metric=len(mat),geometry=len(geo)),choice=None,completed=False)
    save=lambda:(out/OUT).write_text(json.dumps(D));save()
    if not paths:
        D.update(completed=True,no_nonconstant_path=True);save();return
    def displacement(path):
        v=states[path];return v[:,0,None,None,None]*fields[0].astype(np.int64)+v[:,1,None,None,None]*fields[1].astype(np.int64)
    waves=[displacement(z['path']) for z in paths]
    endpoints=[ends[0],*[ends[z['path'][-1]] for z in paths]]
    keys=[[-1,0],*[[i,1] for i in range(len(waves))]]
    mq=union(mat,point((61,67),.239),point((59,65),.873),point((53,59),.717))
    gq=union(geo,point((61,67),.393),point((59,65),.879),point((53,59),.437))
    mt=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,nodes,(nodes[:-1]+nodes[1:])/2,(np.arange(109)+.391)/109,(np.arange(101)+.839)/101])
    gt=np.unique(np.r_[tk,(tk[:-1]+tk[1:])/2,(np.arange(113)+.517)/113,(np.arange(107)+.783)/107])
    peaks,ratios,bad,live=tangent.price_many(K,tk,den,waves,unit,keys,endpoints,clock,nodes,mq,gq,mt,gt)
    D.update(full_price_indices=live,measured_spectral=peaks.tolist(),measured_geometry=ratios.tolist(),
             worst=bad,independent_grid=[len(mt),len(mq),len(gt),len(gq)],carried=[])
    best=max(peaks[0,1]);B2=basis(point((35,39),.483),*core.SH,1)
    for i in live:
        Y=K if not i else (nd//den)*K+(nd//(256*unit))*waves[i-1]
        d=nd if i else den
        if np.max(np.abs(Y))>=2**53:raise OverflowError('stored integer is not binary64-exact')
        core.repair.DEN=core.parent.cert.DEN=d
        extra,fail=core.price_carried_points(Y,tk,witness,endpoints[i],d)
        row=dict(index=i,geometry=extra.tolist(),exact_overloads=fail)
        if max(extra)<1 and not fail:
            row['harmonic_area']=physical.offsets(Y,tk,d,B2,(35,39))
            if i and max(peaks[i,1])<best-1e-9:
                D['choice']=i;best=max(peaks[i,1])
                np.savez_compressed(out/NET,controls=Y,times=tk,denominator=d,source=physical.RUN,choice=i,
                                    material=CHART_RUN,reference=record['reference'])
        D['carried'].append(row);save()
    D['completed']=True;save()
    print('true physical knot path and unchanged initial metric',keys,live,D['choice'],peaks[:,1].tolist(),ratios.tolist(),flush=True)


if __name__=='__main__':main()
