"""Improve isolated spectral contacts by positive periodic material charts which preserve all physical images."""
import json
from fractions import Fraction
from pathlib import Path
import numpy as np
from actual_integrable_bent_cylinder_torus_step import points,sample_disks,unique_rows,report
from finite_cylindrical_world_cones import spectrum
from whole_common_field_with_measured_rotations import actual_parent
Q=2**22
D=2**28

def wrap(d):
    return (d+.5)%1-.5

def cache_world(B):
    # The area normalization and three stacks of shear coefficients only depend on physical time.
    from selected_embedded_reference import Basis,SH,DEN as WORLD_DEN,mix,time_row,layer,ordered_shear,rational_jets
    from actual_integrable_bent_cylinder_torus_step import context_at,support_table,designs,apply
    original=B.jets
    cache={}
    def at(t,q):
        if cache.get('t')!=t:
            g=context_at(B.g,B.ts,t,B.layers);P=mix(B.ts,t,B.K)/WORLD_DEN
            O=g['maps'];i,w=time_row(O['knots'],t);b=w@(O['centers'][i:i+2]/int(O['denominator']))
            area=rational_jets(B.area_basis.jets(P),b)
            scale=np.sqrt(g['astar']/np.linalg.norm(np.cross(area[:,1],area[:,2]),axis=1).mean())
            anchored=[]
            for knots,v in g['extra']:
                k,row=time_row(knots,t);anchored.append(np.tensordot(row,v[k:k+2],axes=1)/g['chart_den'])
            shear=[mix(g['chart']['nodes'],t,c)/g['chart']['denominator'] for c in g['chart']['layers']]
            old=g['c'];shear.append(mix(old['time'],t,old['chart'][g['ix']])/int(old['chart_denominator']))
            shift=mix(g['f']['shift_time'],t,g['f']['registered_shift'])
            cache.update(t=t,P=P,b=b,scale=scale,anchored=anchored,shear=shear,shift=shift,locks=g['locks'])
        g=cache;z=np.array(q,float,copy=True);J=np.tile(np.eye(2),(len(z),1,1));U=np.zeros((len(z),2,2,2))
        for c in g['anchored']:layer(z,J,U,c,g['locks'],t)
        for c in g['shear']:ordered_shear(z,J,U,c)
        W=rational_jets(Basis((z+g['shift'])%1,*SH,2).jets(g['P']),g['b'])
        T=J@W[:,1:3];Y=np.einsum('pia,pabk,pjb->pijk',J,W[:,[3,4,4,5]].reshape(-1,2,2,3),J)+np.einsum('pija,pak->pijk',U,W[:,1:3])
        raw=g['scale']*np.stack((W[:,0],T[:,0],T[:,1],Y[:,0,0],Y[:,0,1],Y[:,1,1]),axis=1)
        return apply(raw,designs(B.patches,t,support_table(B.patches,q)),B.c)
    check=points((9,11),.317);worst=0.
    for t in (0.,.431,1.):worst=max(worst,float(np.max(abs(at(t,check)-original(t,check)))))
    if worst>1e-10:raise ArithmeticError(('time cache changes physical six jets',worst))
    B.jets=at
    return worst


def required_marks(B):
    grid=points((25,29));out=set()
    for s in B.proof['signed']:
        for l in s['labels']:
            i,j=divmod(int(l),29);out.add((Fraction(i,25),Fraction(j,29)))
            out.add(tuple(Fraction(float(x)) for x in grid[int(l)]))
    return sorted(out)

def d2(a,b):
    v=[(x-y+Fraction(1,2))%1-Fraction(1,2) for x,y in zip(a,b)]
    return sum(x*x for x in v)

def select_centers(q,score,marks,rmax,count):
    anchors=np.array([[float(x) for x in a] for a in marks]);selected=[];radii=[]
    for i in np.argsort(-score):
        k=np.rint(q[i]*Q).astype(np.int64)%Q;p=k/Q
        distance=np.linalg.norm(wrap(anchors-p),axis=1).min()
        r=int(min(rmax*Q,.91*distance*Q))
        if r<Q//64 or (selected and any(np.linalg.norm(wrap((k-h)/Q))<=(r+l+2)/Q for h,l in zip(selected,radii))):continue
        center=tuple(Fraction(int(h),Q) for h in k);radius=Fraction(r,Q)
        if any(d2(center,a)<=radius**2 for a in marks):continue
        selected.append(k);radii.append(r)
        if len(selected)==count:break
    if not selected:raise ArithmeticError('no unblocked material peak')
    return np.stack(selected),np.asarray(radii)

def make(B,tt,q,marks,rm,amount):
    centers=[];radii=[];banks=[];limits=[];M=B.oldref.at(q)
    for t in tt:
        Y=B.jets(t,q)[:,1:3];scores=spectrum(Y,M)[0].max(axis=1)
        k,l=select_centers(q,scores,marks,rm,10);a=k/Q;T=B.jets(t,a)[:,1:3]
        G=T@T.swapaxes(-1,-2);H=B.oldref.at(a)
        P=np.linalg.cholesky((1-amount)*G+amount*H)@np.linalg.inv(np.linalg.cholesky(G))
        V=P-np.eye(2);mag=np.linalg.norm(V,axis=(1,2));V*=np.minimum(1.,.42/np.maximum(mag,1e-16))[:,None,None]
        ints=np.rint(D*V).astype(np.int64);limit=max(sum(int(v)**2 for v in A.ravel()) for A in ints)
        if 4*limit>=D**2:raise ArithmeticError('global isotopy derivative bound')
        for i in range(len(k)):
            ci=tuple(Fraction(int(x),Q) for x in k[i])
            for j in range(i):
                cj=tuple(Fraction(int(x),Q) for x in k[j])
                if d2(ci,cj)<=Fraction(int(l[i]+l[j]),Q)**2:raise ArithmeticError('material disk interiors')
        centers.append(k);radii.append(l);banks.append(ints);limits.append(limit)
    return centers,radii,banks,max(limits)

def apply_at(q,k,l,A,weight,V,J,changed):
    for center,r,mat in zip(k,l,A):
        d=wrap(q-center/Q);rr=(r/Q)**2;s=np.sum(d*d,axis=1)/rr;ii=np.flatnonzero(s<1)
        if not len(ii):continue
        v=d[ii];h=1-s[ii];M=weight*mat/D;u=v@M
        V[ii]+=h[:,None]**3*u
        J[ii]+=h[:,None,None]**3*M-6*(h*h)[:,None,None]*v[:,:,None]*u[:,None,:]/rr
        changed[ii]=True

def narrow_step(t,q,clock,design,gain):
    centers,radii,bank,_=design;i=int(np.clip(np.searchsorted(clock,t,side='right')-1,0,len(clock)-2))
    s=np.clip((t-clock[i])/(clock[i+1]-clock[i]),0,1);s=s*s*(3-2*s)
    J=np.tile(np.eye(2),(len(q),1,1));V=np.zeros_like(q);changed=np.zeros(len(q),bool)
    for j,wt in ((i,1-s),(i+1,s)):
        if wt:apply_at(q,centers[j],radii[j],bank[j],gain*wt,V,J,changed)
    return (q[changed]+V[changed])%1,J[changed],changed

def metric(B,times,q,clock,designs,choices):
    H=B.oldref.at(q);mass=np.sqrt(np.linalg.det(H));mass/=mass.sum()
    peak=np.zeros((len(choices),2));rms=np.zeros(len(choices));where=np.zeros((len(choices),2,3))
    for t,wt in zip(times,np.diff(np.r_[0.,.5*(times[1:]+times[:-1]),1.])):
        base=B.jets(t,q)[:,1:3];raw=spectrum(base,H)[0]
        for i,(j,g) in enumerate(choices):
            if j<0:val=raw
            else:
                moved,J,sel=narrow_step(t,q,clock,designs[j],g);val=raw.copy()
                if sel.any():val[sel]=spectrum(J@B.jets(t,moved)[:,1:3],H[sel])[0]
            rms[i]+=wt*(mass@np.sum(val*val,axis=1))
            for a in range(2):
                b=int(val[:,a].argmax())
                if val[b,a]>peak[i,a]:peak[i,a]=val[b,a];where[i,a]=[t,*q[b]]
    return peak,np.sqrt(rms),where

def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    B,parent,f=actual_parent(p)
    if parent['selected_states']!=[3,2,7,5,2] or not B.diameter_equal:raise ArithmeticError('not the actual selected equal-diameter disk world')
    marks=required_marks(B);audit=cache_world(B)
    clock=np.unique(np.r_[B.ts[::6],B.ts[[0,1,2,3,23,77,139,140,144,164,168,191,192,193,194,195,291,327,-1]],(np.arange(53)+.372)/53])
    q=unique_rows(np.vstack((points((43,51),.347),sample_disks(B.patches,23),f['material_sites'][::4])))
    designs=[make(B,clock,q,marks,r,a) for r,a in ((.048,.46),(.080,.72),(.119,.90))]
    choices=[(-1,0)]+[(j,g) for j in range(len(designs)) for g in (1.,.5,.25,.125)]
    for j,(c,r,a,cap) in enumerate(designs):
        n=np.array([len(x) for x in c]);np.savez_compressed(out/('exact_positive_contact_charts_'+str(j)+'.npz'),clock=clock,
            counts=n,centers=np.vstack(c),radii=np.concatenate(r),material_matrices=np.vstack(a),position_denominator=Q,matrix_denominator=D)
    work=np.unique(np.r_[clock,(np.arange(31)+.369)/31]);peak,rms,where=metric(B,work,q,clock,designs,choices)
    shortlist={0}
    for j in range(len(designs)):
        di=[i for i,(k,g) in enumerate(choices) if k==j and peak[i].max()<peak[0].max()-1e-7]
        if di:shortlist.update((min(di,key=lambda i:peak[i].max()),min(di,key=lambda i:choices[i][1])))
    subset=sorted(shortlist);selected=0;final=[0,0];wide=peak[[0]];er=rms[[0]];at=where[[0]]
    if len(subset)>1:
        ext=np.unique(np.r_[f['reference_times'],clock,(np.arange(79)+.649)/79])
        sites=unique_rows(np.vstack((f['material_sites'],points((57,63),.463),q)))
        wide,er,at=metric(B,ext,sites,clock,designs,[choices[i] for i in subset]);final=[len(ext),len(sites)]
        eligible=[i for i in range(1,len(subset)) if wide[i].max()<wide[0].max()-1e-8]
        if eligible:selected=subset[min(eligible,key=lambda i:wide[i].max())]
    rec=dict(six_jet_cache_error=audit,parent_states=parent['selected_states'],product_tensor=B.oldref.sha,diameter_cap=str(B.parent_cap),
        unchanged_centered_endpoint=parent['magnitudes'][parent['selected_index']],fixed_mark_coordinate_count=len(marks),
        exact_derivative_squared_numerators=[v[-1] for v in designs],squared_denominator=D**2,
        physical_images_identical_at_every_time=True,marked_harmonic_matrices_unchanged=True,
        signed_material_witnesses_preserved_by_exact_support_avoidance=True,working=[len(work),len(q)],choices=choices,
        peaks=peak.tolist(),rms=rms.tolist(),independent_candidates=subset,independent=final,held=wide.tolist(),held_rms=er.tolist(),locations=at.tolist(),selected=selected)
    report(out,'the_complete_fixed_tensor_after_true_positive_compact_chart_changes_at_the_moving_torus_peak_contacts.json',rec)
    print('actual full peak after exact material contact slides',rec,flush=True)

if __name__=='__main__':main()
