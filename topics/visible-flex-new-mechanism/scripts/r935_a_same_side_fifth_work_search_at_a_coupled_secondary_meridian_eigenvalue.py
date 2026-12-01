"""Follow one regular side of an archived signed eigenvalue crossing while correcting the full fifth work."""
import numpy as np
from numpy.polynomial.legendre import Legendre,leggauss
from r935_a_secondary_signed_polar_mode_on_a_new_threefold_static_meridian import primary,eigen,coupling
from r935_the_full_radial_projection_in_the_regular_secondary_meridian_inverse import Resolvent


def inherited_edges(old):
    spectra={}
    previous=[]
    visited=set()
    for r in old['shape_scans']:
        if 'shape' in r:
            visited.add(tuple(r['shape']))
            if 'spectra' in r:
                spectra[tuple(r['shape'])]={int(k):v for k,v in r['spectra'].items()}
        previous.extend(r.get('ellipses',[]))
    edges=[]
    for a in sorted(set(x for x,d in spectra)):
        ds=sorted(d for x,d in spectra if x==a)
        for left,right in zip(ds,ds[1:]):
            A,B=spectra[a,left],spectra[a,right]
            for k in sorted(A.keys()&B.keys()):
                for j,(l,r) in enumerate(zip(A[k],B[k])):
                    if l*r>=0:continue
                    donors=[v for v in previous if v['k']==k and v['index']==j and v['cubic_curve_positive'] and v['residue']>1e-21]
                    if not donors:continue
                    center=(left+right)/2
                    best=min(donors,key=lambda v:(v['a']!=a,abs(v['d']-center)+abs(v['a']-a),-v['residue']))
                    edges.append((best['a']!=a,k!=9,abs(best['a']-a),abs(best['d']-center),right-left,a,k,j,left,right,best))
    chosen=old['secondary_record']
    return spectra,visited,sorted(edges,key=lambda e:(e[5]!=chosen['a'] or (e[6],e[7])!=(chosen['k'],chosen['index']),*e[:10]))


def choose(old,cfg,pay,record,save):
    archive,visited,edges=inherited_edges(old)
    record.append(dict(archived_shape_count=len(visited),archived_coupled_crossings=[
        dict(a=v[5],k=v[6],index=v[7],ends=list(v[8:10]),donor_a=v[10]['a'],donor_d=v[10]['d'],
             donor_couplings=v[10]['two_couplings']) for v in edges]))
    save()
    print('INHERITED_COUPLED_SIGN_CELLS',record[-1]['archived_coupled_crossings'],flush=True)
    if not edges:
        return {},[]
    z,w=leggauss(cfg['ground_nodes'])
    models={};eigens={};new_rows=[];used=set()
    def eig(a,d,k):
        key=(a,float(d))
        if key in archive:return np.asarray(archive[key][k]),None
        if key in visited and key not in models:
            raise ValueError('the paid incomplete shape is reserved')
        if key not in models:
            models[key]=pay('new primary ground on an unvisited shape',lambda:primary(*key,cfg,z,w))
        if (key,k) not in eigens:
            eigens[(key,k)]=pay('one new secondary spectrum at the selected harmonic',lambda:eigen(models[key],k,z,w,cfg))
            record.append(dict(new_shape=key,k=k,b=models[key]['b'],spectrum=eigens[(key,k)][0].tolist()));save()
        return eigens[(key,k)]
    def new_between(a,l,r,ratio):
        d=l+(r-l)*float(np.clip(ratio,.04,.96))
        for shift in (.497,.413,.581,.367,.643):
            if (a,d) not in visited:return d
            d=l+(r-l)*shift
        if (a,d) in visited:raise ValueError('no new point in the stored mesh cell')
        return d
    checked={}
    for e in edges:
        same,_,_,_,_,a,k,j,left,right,donor=e
        if (a,k,j) in used:continue
        used.add((a,k,j))
        if len(used)>cfg['new_crossings']:break
        spectrum={d:float(v[k][j]) for (x,d),v in archive.items() if x==a and left<=d<=right}
        def locate(target):
            for _ in range(cfg['target_iterations']):
                ds=sorted(spectrum)
                spans=[(u,v) for u,v in zip(ds,ds[1:]) if (spectrum[u]-target)*(spectrum[v]-target)<=0]
                if not spans:return None
                l,r=min(spans,key=lambda z:z[1]-z[0])
                den=spectrum[r]-spectrum[l]
                d=new_between(a,l,r,(target-spectrum[l])/den if den else .5)
                val=float(eig(a,d,k)[0][j]);spectrum[d]=val
                if val*target>0 and abs(val-target)<.07*abs(target):return d
            ds=[d for d,x in spectrum.items() if (a,d) in models and x*target>0 and .4<abs(x/target)<2.]
            return min(ds,key=lambda d:abs(spectrum[d]-target)) if ds else None
        plan_key=None;plan=None;coefficients=None
        def evaluate(d,sig,axis_sign):
            nonlocal plan_key,plan,coefficients
            tag=(a,d,k,j,sig,axis_sign)
            if tag in checked:return checked[tag]
            vals,vec=eig(a,d,k)
            if vec is None:raise ValueError('an old scientific grid point was requested again')
            lam=float(vals[j])
            if abs(lam)<cfg['minimum_sampled_gap']:return None
            co=np.zeros(2*len(vec)-1);co[::2]=vec[:,j]
            if Legendre(co)(0)<0:co=-co
            model=models[(a,d)]
            if plan_key!=d:
                plan=pay('projected physical meridian inverse at a new regular parameter',lambda:Resolvent(model,cfg['projection'],k,co,lam))
                def cubic(P):return plan.series(P,3,False)[1][3][0]
                coefficients=pay('the complete cubic branch for this one new static parameter',
                                 lambda:[cubic(P) for P in [(1,0,0),(0,0,1),(1,0,1),(0,1,0)]])
                plan_key=d
            inv=plan;hh,zz,uv,ee=coefficients
            q2=-(hh*sig*sig+(uv-hh-zz)*sig+zz)/ee if abs(ee)>1e-14 else -1.
            if not 0<q2<sig*sig:return None
            q=float(axis_sign*np.sqrt(q2));P=(sig,q,1.)
            fields,work,debt=pay('constrained full third field, regular fourth terms and unsquared fifth work',
                                 lambda:inv.series(P,5,False))
            J=pay('actual normalized eigenfunction coupling in both quadratures',
                  lambda:coupling(model,k,co,inv,P,fields[0]))
            sizes=pay('full metric-normalized first derivatives of both lower fields on independent nodes',
                      lambda:inv.derivative_sizes(fields))
            residue=3*(9/8)*((k*k-1)/(k*k))*sum(y*y for y in J)
            y=float(work[5][0]);pole=residue/lam
            gap=min((abs(lam-x) for i,x in enumerate(vals) if i!=j),default=float('inf'))
            error=max(u[2] for b in debt.values() for u in b)
            quality=(abs(y)+cfg['cubic_penalty']*np.linalg.norm(work[3])+cfg['response_weight']*np.log1p(sizes[1])
                     +cfg['three_rows_weight']*np.log1p(error))
            row=dict(key=[a,d],a=a,d=d,s=sig,q=q,index=j,k=k,secondary_eigenvalue=lam,secondary_legendre=co.tolist(),
                     two_couplings=J,residue=float(residue),predicted_singular_term=float(pole),regular_remainder=y-pole,
                     cubic_curve_positive=True,cubic=work[3],fifth=work[5],cost=float(quality),normalized_field_derivatives=sizes,
                     maximum_lower_strain_residual=error,projection_check=inv.projection_audit,neighboring_eigenvalue_distance=float(gap))
            checked[tag]=row;new_rows.append(row);record.append(dict(new_regular_work=row));save()
            return row
        # The saved fifth signs and true coupling choose the side and an initial scale.
        rem=donor['fifth'][0]-donor['predicted_singular_term']
        predicted=-donor['residue']/rem if rem else .05
        maxgap=max(spectrum.values()) if predicted>=0 else -min(spectrum.values())
        if maxgap<=0:continue
        base=float(np.clip(abs(predicted),cfg['minimum_target'],.65*maxgap))
        side=1 if predicted>=0 else -1
        scales=[.28,1.,2.5,.07]
        means=list(dict.fromkeys([float(donor['s']),*cfg['nearby_means']]))
        signs=[1 if donor['q']>0 else -1,-1 if donor['q']>0 else 1]
        batches=[]
        for factor in scales:
            target=side*max(cfg['minimum_sampled_gap']*2,min(.89*maxgap,base*factor))
            try:d=locate(target)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                record.append(dict(failed_target=target,error=repr(err)));save();continue
            if d is None:continue
            for sig in means:
                for axis_sign in signs:
                    try:row=evaluate(d,sig,axis_sign)
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                        record.append(dict(failed_work=[a,d,k,j,sig,axis_sign],error=repr(err)));save();continue
                    if row is not None:batches.append(row)
        # Endpoints share the same primary ground choice, active harmonic, positive-definite
        # cubic ellipse, axis sign and secondary side. No sweep through the pole counts.
        for sig in means:
            for sign in signs:
                seq=sorted({v['d']:v for v in batches if v['s']==sig and sign*v['q']>0}.values(),key=lambda v:v['d'])
                for lo,hi in zip(seq,seq[1:]):
                    if lo['fifth'][0]*hi['fifth'][0]>=0:continue
                    if any(x*side<cfg['minimum_sampled_gap'] for d,x in spectrum.items() if lo['d']<=d<=hi['d']):continue
                    for it in range(cfg['regular_refinements']):
                        xl,xr=lo['fifth'][0],hi['fifth'][0]
                        d=new_between(a,lo['d'],hi['d'],-xl/(xr-xl))
                        try:
                            if float(eig(a,d,k)[0][j])*side<cfg['minimum_sampled_gap']:break
                            row=evaluate(d,sig,sign)
                        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
                            record.append(dict(failed_refinement=[a,d,k,j,sig,sign],error=repr(err)));save();break
                        if row is None:break
                        row['same_side_sampled_fifth_bracket']=[lo['d'],hi['d'],xl,xr,lo['secondary_eigenvalue'],hi['secondary_eigenvalue']]
                        row['bracket_primary_bs']=[models[(a,lo['d'])]['b'],models[(a,hi['d'])]['b']]
                        if row['fifth'][0]*xl>0:lo=row
                        else:hi=row
                    record.append(dict(regular_sampled_bracket=[lo,hi],continuum_root_certified=False));save()
    final=[];seen=set()
    for row in sorted(new_rows,key=lambda r:('same_side_sampled_fifth_bracket' not in r,r['cost'])):
        key=(tuple(row['key']),np.sign(row['q']))
        if key in seen:continue
        seen.add(key);final.append(row)
        if len(final)>=cfg['finalists']:break
    return models,final
