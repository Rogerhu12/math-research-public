"""Bind the signed energy gaps and the three coefficient intervals to the chosen real elliptic mean."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as Q
from pathlib import Path
from r935_directed_meridian_polynomials_and_a_ground_state_comparison import Box, DEN
from r935_signed_meridian_energy_gaps_by_two_oriented_sturm_counts import spectrum
from r935_three_centered_cubic_coefficients_on_the_exact_regular_threefold_ground import whole


def run(cfg, parent, geometry, out):
    t0=time.monotonic_ns();io_ns=0
    def io(fn):
        nonlocal io_ns
        t=time.monotonic_ns()
        try:return fn()
        finally:io_ns+=time.monotonic_ns()-t
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    doc=dict(identity=cfg['identity'],archives=cfg['archives'],spectra={},coefficients={},progress={},
             qualified=False,whole_fifth_order_work_certified=False)
    def save():
        doc['exclusive_science_ns']=time.monotonic_ns()-t0-io_ns
        def write():
            tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,separators=(',',':'),allow_nan=False)+'\n')
            tmp.replace(out/'summary.json')
        io(write)
    save()
    try:
        old=io(lambda:json.loads(parent.read_text()));choice=io(lambda:json.loads(geometry.read_text()))
        if old['accepted']!=7 or old['fixed_metric_sha256']!=cfg['archives']['ground']['metric']:
            raise ValueError('wrong saved true-ground source')
        d=choice['descriptor']
        sha=hashlib.sha256(json.dumps(d,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        if (choice['fixed_metric_sha256']!=sha or sha!=cfg['archives']['chosen']['metric']
                or [row['accepted'] for row in choice['branches']]!=cfg['parent_counts']):
            raise ValueError('incorrect actual static choice')
        iso=old['exact_root_and_gaps'];l,r=map(Q,iso['bracket'])
        if not iso['complete'] or not all(iso['strict_positive_codimension_one'].values()) or not Q(1,4)<l<r<Q(1,2):
            raise ValueError('original calibrated ground spectrum unavailable')
        b=Box.bounds(l,r);sigma=Q.from_float(float(d['selected_sigma']))
        doc.update(true_ground_bracket=[str(l),str(r)],selected_binary_metric=sha,
                   selected_mean_as_exact_rational=str(sigma),selected_binary_q=d['selected_q'],original_counts=cfg['parent_counts'])
        save()
        gaps={};spec=cfg['spectrum']
        def attempts(k,rows):
            doc['progress']['current_spectrum']={'k':k,'attempts':rows};save()
        for k in spec['harmonics']:
            gaps[k]=spectrum(b,k,spec,attempts);doc['spectra'][k]=gaps[k];doc['progress'].pop('current_spectrum',None);save()
            print('SIGNED_ENERGY_GAP',k,gaps[k]['proved'],gaps[k].get('inverse_norm_upper'),
                  [(x['delta'],x['left'].get('zeros'),x['right'].get('zeros')) for x in gaps[k]['attempts']],flush=True)
        outputs=[]
        for label,source in [('vertical',(0,0,1)),('horizontal_and_vertical',(1,0,1)),('horizontal_traceless',(0,1,0))]:
            doc['progress'][label]=[]
            def record(row):
                doc['progress'][label].append(row);save()
            result=whole(old,tuple(map(Q,source)),cfg['cubic'],gaps,record)
            doc['coefficients'][label]=result;outputs.append(Box.bounds(*map(Q,result['whole'])));save()
            print('TRUE_CUBIC_COEFFICIENT',label,result['cells'],[float(Q(x)) for x in result['whole']],flush=True)
        zz,mix,anis=outputs
        for sig in (sigma,Q(21,25)):
            zero=sig*mix+(1-sig)*zz
            item=dict(mean=str(sig),isotropic_cubic=zero.serialized(),traceless_coefficient=anis.serialized())
            if anis.a>0 and zero.b<0:
                root=(-zero/anis).sqrt()
                item['root_interval']=root.serialized()
                qhi=Q(root.b,DEN)
                if sig>qhi:
                    bound=Q(299,2000)*min(sig-qhi,1)/max(sig+qhi,1)
                    item['true_middle_thickness_ratio_lower']=str(bound)
            doc.setdefault('true_parameter_choices',[]).append(item)
            print('CALIBRATED_REAL_MEAN',item,flush=True)
        doc['status']='returned the true energy gap attempts and continuum elliptic coefficient bounds';save()
        print('COMPLETE_SPECTRAL_AND_CUBIC',doc['exclusive_science_ns'],flush=True)
    except Exception as ex:
        doc.update(status='interrupted',exception=repr(ex));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('config','parent','geometry','output'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),a.parent,a.geometry,a.output)
