"""Necessary short-chord tests on the unchanged475273 initial surface.
No new physical evaluations or material solves. Coordinate boxes are a stated
robustness hypothesis until their relation to the analytic surface is proved.
"""
import argparse,hashlib,json,math,time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import cdist
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as mat

def record(p):
    return dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())

def sqrt_dyadic(q,upper,scale=2**50):
    a=math.isqrt((q*scale**2).numerator//(q*scale**2).denominator)
    if upper and Q(a*a,scale**2)<q:a+=1
    return Q(a,scale)

def distance(a,b,err,upper):
    d=[abs(Q(float(x))-Q(float(y))) for x,y in zip(a,b)]
    v=[z+2*err if upper else max(Q(0),z-2*err) for z in d]
    return sqrt_dyadic(sum(z*z for z in v),upper)

def arc_upper(d,r):
    x=d/(2*r);u=x*x
    if not 0<=x<1:raise ArithmeticError('An exact chord does not satisfy the short-chord hypothesis')
    c=Q(1);p=Q(1);total=Q(0)
    for j in range(24):
        total+=c*p;p*=u;c*=Q((2*j+1)**2,2*(j+1)*(2*j+3))
    value=d*(total+c*p/(1-u));scale=2**40
    return Q((value.numerator*scale+value.denominator-1)//value.denominator,scale)

def eps_lower(d,U):
    return (d*d-U*U)/(d*d+U*U)

def main(args,cfg):
    start=time.perf_counter_ns();out=args.out;out.mkdir(exist_ok=True)
    op=cfg['probe'];book=dict(status='working',rows=[],counts=dict(new_physical_evaluations=0,new_solver_models=0,old_path_banks_repeated=0))
    def emit(tag,row):
        book['rows'].append(dict(kind=tag,**row))
        (out/'summary.json').write_text(json.dumps(book,default=mat.scalar,allow_nan=False)+'\n')
        print('LOWER_RIM_NECESSARY',tag,json.dumps(row,default=mat.scalar,allow_nan=False),flush=True)
    try:
        with np.load(args.input/'actual-fixed-initial-full-work-six-jet.npz') as z:
            x=z['x'];u=z['u'];W=z['W'];cuts=z['cuts'];G=z['G'];reference=str(z['reference'])
        if reference!=op['reference'] or mat.digest((x,u,W))!=reference:
            raise ArithmeticError('The true fixed initial reference changed')
        if np.max(abs(mat.gram(W)-G))>2e-12:raise ArithmeticError('Initial reference tensor mismatch')
        with np.load(args.input/'retained-endpoint-source.npz') as z:
            xx=z['x'];uu=z['u'];WT=z['W'];definition=str(z['definition'])
        physical=json.loads(definition.split(';time=')[0])
        if physical['current_world']!=op['physical_source'] or physical['source_adapter']!=op['source_adapter']:
            raise ArithmeticError('The retained physical source differs')
        if not definition.endswith(';time=1.0') or not(np.array_equal(xx[:len(x)],x) and np.array_equal(uu[:len(u)],u)):
            raise ArithmeticError('Endpoint source labels differ')
        count=int(cuts[1]);nr=len(np.unique(x[:count]));na=count//nr
        X=x[:count].reshape(nr,na);U=u[:count].reshape(nr,na)
        if na!=64 or nr*na!=count or np.max(abs(X-X[:,:1])) or np.max(abs(U-U[:1])):
            raise ArithmeticError('Unexpected retained complete tensor grid')
        if X[0,0]!=0 or X[-1,0]!=1:raise ArithmeticError('Both hard rims must belong to the retained grid')
        lower=W[0,:na];later=WT[0,:na]
        shifted=np.roll(lower,-na//4,axis=0);audit=float(np.max(abs(later-shifted)))
        if audit>3e-9:raise ArithmeticError('The actual lower hard ring is not its stated uniform quarter shift')
        emit('input_audit',dict(reference=reference,retained_points=len(x),radial_nodes=nr,angles=na,
             actual_lower_quarter_shift_error=audit,physical_source=op['physical_source']))
        reflected=W[0]*np.array([1.,1.,-1.])
        poles=np.array([[0.,0.,op['pole_height']],[0.,0.,-op['pole_height']]])
        raw=np.concatenate((W[0],reflected,poles))
        P,inv=np.unique(raw,axis=0,return_inverse=True);m=len(P);anchors=inv[:na]
        K=mat.curvature(mat.unpack(W));ki=np.unravel_index(np.argmax(abs(K)),K.shape)
        hull=ConvexHull(P).vertices;D2=0.;pair=(0,0)
        for first in range(0,len(hull),256):
            h=hull[first:first+256];dist=cdist(P[h],P[hull],'sqeuclidean')
            k=np.unravel_index(np.argmax(dist),dist.shape)
            if dist[k]>D2:D2=float(dist[k]);pair=(int(h[k[0]]),int(hull[k[1]]))
        D=math.sqrt(D2);peak=float(abs(K[ki]))
        np.savez_compressed(out/'retained-initial-cloud-and-curvature.npz',points=P,original_to_cloud=inv,
            anchors=anchors,x=x,u=u,curvature=K,diameter_pair=pair,curvature_index=ki,reference=reference)
        emit('initial_necessary_diagnostic',dict(curvature_peak=peak,curvature_material=[float(x[ki[0]]),float(u[ki[0]])],
             sampled_diameter=D,diameter_pair=pair,product=peak*D,necessary_upper=10.,
             pole_distance=2*op['pole_height'],directed_continuum_claim=False))
        r=float(Q(*op['reach_floor']));radius=op['maximum_graph_chord']
        tree=cKDTree(P);dd,nn=tree.query(P,k=op['neighbors']+1,workers=1)
        ai=np.repeat(np.arange(m),op['neighbors']);bi=nn[:,1:].ravel()
        ok=(dd[:,1:].ravel()>0)&(dd[:,1:].ravel()<radius)
        pairs=np.sort(np.column_stack((ai[ok],bi[ok])),axis=1)
        # Material-neighbor and reflected-part edges keep the uneven retained
        # sampling connected without replacing any physical point.
        extra=[]
        for hemi in (0,len(x)):
            ids=inv[hemi:hemi+count].reshape(nr,na)
            for dr,du in ((0,1),(1,-2),(1,-1),(1,0),(1,1),(1,2),(2,0)):
                aa=ids[:nr-dr if dr else nr].ravel()
                bb=np.roll(ids[dr:],-du,axis=1).ravel()
                extra.append(np.sort(np.column_stack((aa,bb)),axis=1))
        extra.append(np.sort(np.column_stack((inv[:len(x)],inv[len(x):2*len(x)])),axis=1))
        pairs=np.unique(np.concatenate((pairs,*extra)),axis=0)
        chord=np.linalg.norm(P[pairs[:,0]]-P[pairs[:,1]],axis=1)
        keep=(chord>1e-14)&(chord<radius);pairs=pairs[keep];chord=chord[keep]
        weight=2*r*np.arcsin(chord/(2*r))
        A=sparse.csr_matrix((np.r_[weight,weight],(np.r_[pairs[:,0],pairs[:,1]],np.r_[pairs[:,1],pairs[:,0]])),shape=(m,m))
        sparse.save_npz(out/'initial-short-chord-graph.npz',A)
        dist,pred=dijkstra(A,directed=False,indices=anchors,return_predecessors=True)
        lengths=dist[:,anchors]
        if not np.isfinite(lengths).all():raise ArithmeticError('The retained lower anchors are disconnected')
        np.savez_compressed(out/'all-lower-rim-short-chord-paths.npz',distances=dist,predecessors=pred,anchors=anchors,
                            pairs=pairs,weights=weight,r=r,reference=reference)
        phases=[];choices=[]
        for phase in range(na):
            end=np.roll(lower,-phase,axis=0);d=cdist(end,end)
            ratios=np.divide(d,lengths,out=np.zeros_like(d),where=lengths>0)
            i,j=np.unravel_index(np.argmax(ratios),ratios.shape)
            phases.append(dict(shift=phase,ratio=float(ratios[i,j]),pair=[int(i),int(j)],
                               path=float(lengths[i,j]),chord=float(d[i,j])))
            if phase==na//4:
                for q in np.argsort(np.triu(ratios,1).ravel())[-4:][::-1]:
                    a,b=np.unravel_index(q,ratios.shape);choices.append((phase,int(a),int(b)))
        for row in sorted(phases,key=lambda d:d['ratio'],reverse=True)[:4]:
            choices.append((row['shift'],*row['pair']))
        choices=list(dict.fromkeys(choices))
        emit('all_phase_screen',dict(vertices=m,undirected_edges=len(pairs),required_reach_floor=r,
             maximum_edge_chord=float(chord.max()),phases=phases,
             claim='Finite floating path selection under the required reach hypothesis; no point-enclosure claim'))
        err=Q(1,2**op['coordinate_error_bits']);rq=Q(*op['reach_floor']);witnesses=[]
        for phase,i,j in choices:
            end=np.roll(lower,-phase,axis=0);chain=[int(anchors[j])]
            while chain[-1]!=int(anchors[i]):
                q=int(pred[i,chain[-1]])
                if q<0 or len(chain)>m:raise ArithmeticError('Invalid retained predecessor chain')
                chain.append(q)
            chain.reverse();costs=[]
            for a,b in zip(chain,chain[1:]):
                costs.append(arc_upper(distance(P[a],P[b],err,True),rq))
            upper=sum(costs,Q(0));d=distance(end[i],end[j],err,False);e=eps_lower(d,upper)
            row=dict(shift=phase,pair=[i,j],vertices=chain,edge_numerators=[int(q*2**40) for q in costs],
                edge_denominator=2**40,total_numerator=int(upper*2**40),terminal_chord_lower=str(d),
                epsilon_lower=str(e),epsilon_lower_float=float(e),
                coordinate_error_per_component=str(err),required_reach_floor=str(rq),
                analytic_point_boxes_verified=False)
            witnesses.append(row)
        (out/'conditional-rational-path-witnesses.json').write_text(json.dumps(witnesses)+'\n')
        emit('rational_path_replay',dict(witnesses=[{k:v for k,v in row.items() if k not in ('vertices','edge_numerators','epsilon_lower')} for row in witnesses],
            exact_edge_checks=sum(len(row['edge_numerators']) for row in witnesses),
            claim='Exact conditional on stated coordinate boxes and on the reach required by the topic'))
        # Both direct short-chord directions use only the fixed hard endpoints.
        direct=[]
        for phase in range(na):
            end=np.roll(lower,-phase,axis=0);d0=cdist(lower,lower);d1=cdist(end,end)
            for reverse in (False,True):
                short,long=(d1,d0) if reverse else (d0,d1)
                mask=(short>1e-8)&(short<.65)
                Uc=2*r*np.arcsin(np.minimum(short,2*r)/(2*r))
                eps=np.divide(long**2-Uc**2,long**2+Uc**2,out=np.full_like(long,-1.),where=mask)
                i,j=np.unravel_index(np.argmax(eps),eps.shape)
                a,b=(end,lower) if reverse else (lower,end)
                uu=arc_upper(distance(a[i],a[j],err,True),rq)
                dl=distance(b[i],b[j],err,False);ee=eps_lower(dl,uu)
                direct.append(dict(shift=phase,reverse=reverse,pair=[int(i),int(j)],epsilon_lower_float=float(ee),
                    epsilon_lower=str(ee),short_arc_upper=str(uu),long_chord_lower=str(dl),
                    analytic_point_boxes_verified=False))
        (out/'conditional-direct-two-way-witnesses.json').write_text(json.dumps(direct)+'\n')
        emit('direct_two_way_screen',dict(worst=sorted(direct,key=lambda q:q['epsilon_lower_float'],reverse=True)[:8],
             endpoint_quarter=[q for q in direct if q['shift']==na//4]))
        book['status']='complete'
        emit('complete',dict(scientific_wall_ns=time.perf_counter_ns()-start,counts=book['counts'],
             files=[record(p) for p in sorted(out.iterdir()) if p.name!='summary.json'],
             continuum_exclusion_claim=False))
    except BaseException as e:
        book['status']='partial';emit('failure',dict(error=repr(e),scientific_wall_ns=time.perf_counter_ns()-start));raise

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    for k in ('config','input','out'):cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();main(args,json.loads(args.config.read_bytes()))
