"""Prepare an R809 public successor from one completed R799 recorded endpoint and native R792 material.

The run coordinator transports and authenticates the two previous receipts
before this module is called. Scientific work starts only in the public job.
"""
from hashlib import sha256
import io
import json
import numpy as np

from r785_actual_nonlinear_cap_continuation_20261128 import authenticated
from r785_actual_matched_pose_search import arrays
from r792_fourier_body_and_anchored_pose import restricted_master
from scipy.interpolate import BPoly
from r809_paid_rational_rings_and_two_true_seams import TrueRing
from r809_true_parent_frame_fields import Base,transfer_row
from r792_true_registered_deep_cap import worldwide


def member(root,identity):
    content=authenticated(root/identity['name'],identity['bytes'],identity['sha256'])
    return content


def npz(raw):
    with np.load(io.BytesIO(raw),allow_pickle=False) as v:
        return {k:v[k] for k in v.files}


def once_ledger(raw,fp):
    result={}
    for line in raw.splitlines():
        item=json.loads(line)
        if item['fingerprint']!=fp or item['key'] in result:
            raise ValueError('Invalid or duplicated parent scientific identity.')
        result[item['key']]=item
    return result


def receive(book,root,pins,transfer_count):
    """Read the selected terminal or accepted state on its actual independent material grid."""
    source=pins['r799'];files=source['members']
    final=json.loads(member(root,files['final']))
    cfg=json.loads(member(root,files['config']))
    ledger=once_ledger(member(root,files['units']),final['fingerprint'])
    if final['fingerprint']!=source['fingerprint'] or len(ledger)!=final['retained_units']:
        raise ValueError('Incorrect completed R799 ancestor.')
    old2=npz(member(root,pins['r792']['members']['master']))
    if final['kind']=='paid_partial':
        from r809_accepted_partial_six import load_accepted
        prior_cfg=json.loads(member(root,pins['r792']['members']['config']))
        def native(key):
            rec=ledger[key]['data']
            if rec.get('kind')!='npz' or rec['name']!='a_'+sha256(key.encode()).hexdigest()+'.npz':
                raise ValueError('Original journal has no immutable native object at '+key)
            return npz(member(root,rec))
        x,stage,theta,saved,meta=load_accepted(book,source,final,ledger,pins['r792'],old2,cfg,prior_cfg,native)
    else:
        actual=final.get('actual')
        if final['kind']!='terminal' or final['next'] is not None or not actual or not actual.get('actual_x'):
            raise ValueError('No selected, saved material state in this source.')
        x=np.asarray(actual['actual_x'],dtype='<f8')
        if sha256(x.tobytes()).hexdigest()!=source['x_sha256'] or len(x)!=source['dimension']:
            raise ValueError('Wrong complete physical source parameter vector.')
        stage=len(actual['history'])-1;theta=float(actual['theta'])
        if stage!=len(cfg['stages'])-1 or actual['history'][stage]['dimension']!=len(x):
            raise ValueError('Missing completed full-space physical stage.')
        key=f'r799_s{stage}_last_actual_geometry_1';rec=ledger[key]['data'];meta=files['independent_six']
        if (rec['name'],rec['sha256'],rec['bytes'])!=(meta['name'],meta['sha256'],meta['bytes']):
            raise ValueError('Wrong native full-angle geometry member.')
        saved=npz(member(root,meta))
        if not bool(saved['regular']):raise ValueError('No independent full physical six jets in source.')
    lv=1 if stage==0 else 2
    mat=restricted_master(old2,lv)
    r=mat['r'];degree=2*cfg['stages'][stage]['half_frequency_pairs']-1
    if len(r)!=len(saved['physical_J']) or saved['six'].shape[1:3]!=saved['physical_J'].shape:
        raise ValueError('Original fully paid physical and material labels differ.')
    ix=np.arange(1,len(r)-1)
    edges=[]
    if transfer_count%2==0 or transfer_count<2*degree+1:
        raise ValueError('The new positive ordinary transfer needs its actual full angular lattice.')
    phi=2*np.pi*np.arange(transfer_count)/transfer_count
    src=[];old_six=[]
    for i in ix:
        edge=i in (1,len(r)-2)
        z=arrays(book,f'r809_true_source_two_vectors_r_{i}',lambda i=i,edge=edge:transfer_row(saved,i,r[i],degree,phi,
                       np.sqrt(mat['E'][i]),mat['Ep'][i]/(2*np.sqrt(mat['E'][i])),edge))
        src.append(z['raw']);old_six.append(z['original_paid_true_six'])
        if edge:
            ring=TrueRing.__new__(TrueRing)
            ring.h=z['native_map'];ring.num=z['native_fraction_numerators'];ring.j=z['native_j']
            ring.r=r[i];ring.j_lower=float(z['native_lower'])
            ring.f=np.fft.fftfreq(len(ring.h),1/len(ring.h))
            ring.node=2*np.pi*np.arange(len(ring.h))/len(ring.h)
            edges.append(ring)
    def fit():
        b=Base(r[ix],np.stack(src))
        return dict(c=b.spline.c,x=b.spline.x,freq=b.freq,angular_gap=np.array(b.angular_jet_transfer_gap))
    fitted=arrays(book,'r809_once_fit_whole_periodic_two_vector_source',fit)
    base=Base.__new__(Base);base.r=r[ix];base.freq=fitted['freq']
    base.spline=BPoly.construct_fast(fitted['c'],fitted['x'],extrapolate=False)
    base.angular_jet_transfer_gap=float(fitted['angular_gap'])
    report=json.loads(bytes(saved['summary']))
    sectors=[ledger[f'new_actual_positive_attachment_{s}']['data'] for s in (-1,1)]
    # Journal.once keeps ordinary JSON values; arrays have kind=npz.
    if any(not isinstance(v,dict) or 'available' not in v for v in sectors):
        raise ValueError('The two complete real cap enclosures were not retained.')
    old_caps=report['cap_sectors'];old_center=np.asarray(report['true_center'],dtype='<f8')
    if [int(z.get('side',0)) for z in old_caps]!=[-1,1]:
        raise ValueError('The retained R799 independent observer lacks its two actual posed cap envelopes.')
    old_theta=theta
    def caps(theta,C):
        if float(theta)!=float(old_theta):
            raise ValueError('The true parent tilt changed inside the fixed-pose calculation.')
        c=np.asarray(C,dtype='<f8')
        if np.array_equal(c,old_center):
            return old_caps
        token=sha256(c.tobytes()).hexdigest()
        inner=book.once('r809_changed_inner_world_cap_'+token,lambda:worldwide(-1,theta,c,sectors[0]))
        return [inner,old_caps[1]]
    original=dict(fingerprint=final['fingerprint'],natural_terminal=source['natural_terminal'],
                  retained_units=final['retained_units'],new_units=final['new_units'],
                  real_accepts=final['real_accepts'],complete_columns=final['complete_columns'],
                  complete_svd=final['complete_svd'],exclusive_science_seconds=final['exclusive_science_seconds'],
                  allocation_wall=final['allocation_wall'],all_original_x=x.tolist(),recorded_input=final['prior'],
                  last_true_independent_read=report,selected_six_source=meta,source_kind=final['kind'],source_next=final['next'],angular_transfer_count=transfer_count)
    return dict(base=base,mat=mat,edges=edges,caps=caps,report=report,prior=original,theta=old_theta,
                ordinary_r=r[ix],ordinary_E=mat['E'][ix],ordinary_Ep=mat['Ep'][ix],
                original_six=np.stack(old_six,axis=1),transfer_phi=phi,
                center=np.asarray(report['true_center']),spin=report['actual_primary_cap_twist'],
                physical_length=float(old2['target_length']),zerr=float(old2['zerr']))


class PositiveSeed:
    """Measured rigid-frame seed when the donor's chart is singular; keeps the original m and actual angle.

    An interpolation is performed on the two world vectors before a true
    Gram-Schmidt operation. No sign at a bad donor point is silently reversed.
    """
    def __init__(self,source,fraction):
        self.source=source;self.base=source['base'];self.weight=float(fraction)
        if not 0.<=fraction<=1.:
            raise ValueError('Invalid actual seed deformation.')

    def frame(self,r,psi):
        if self.weight==0.:
            return self.base.frame(r,psi)
        from r809_one_frame_world_surface import smooth_r
        from r809_true_parent_frame_fields import normalize_frame
        q,qr,qrr=smooth_r(r,self.base.r[0],self.base.r[-1])
        theta=self.source['theta'];angle=(1-q)*theta;dr=-qr*theta;drr=-qrr*theta
        co,si=np.cos(angle),np.sin(angle)
        er=np.stack((np.cos(psi),np.sin(psi),0.*psi),axis=-1)
        et=np.stack((-np.sin(psi),np.cos(psi),0.*psi),axis=-1)
        b=np.stack((er,et),axis=-1)
        bp=np.stack((et,-er),axis=-1)
        one=np.ones_like(angle);zero=0*angle
        Q=np.stack((co,zero,si,zero,one,zero,-si,zero,co),axis=-1).reshape(-1,3,3)
        S=np.array([[0.,0.,1.],[0.,0.,0.],[-1.,0.,0.]])
        R=Q[:,None]@b[None];Rr=(dr[:,None,None]*(Q@S))[:,None]@b[None]
        Rp=Q[:,None]@bp[None]
        Rrr=((drr[:,None,None])*(Q@S)+(dr**2)[:,None,None]*(Q@S@S))[:,None]@b[None]
        new=(R,Rr,Rp,Rrr)
        if self.weight==1.:
            return normalize_frame(new)
        old=self.base.frame(r,psi)
        return normalize_frame([(1-self.weight)*a[...,:2]+self.weight*v for a,v in zip(old,new,strict=True)])
