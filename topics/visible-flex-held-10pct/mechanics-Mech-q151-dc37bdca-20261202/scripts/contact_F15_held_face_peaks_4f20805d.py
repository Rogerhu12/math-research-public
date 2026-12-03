"""Read full-shell principal strain envelopes and plane-stress von Mises peaks for the held fixture.

The archived contact reader supplies its unchanged material quadrature, seam/pole/waist
samples and two hotspot searches. Both Ritz fields use that same grid and their actual
finger footprints. No hard-clamp collar is part of this mean-pose fixture.
"""
from unittest.mock import patch

import numpy as np


def read_level(shell, states, nr, nt):
    import contact_readback_4f20805d as reader
    from q151_ritz import E, NU, forms

    class PhysicalSample(reader.Sample):
        def evaluate(self, shell, x, output, label, area=None):
            a, b, _, _ = forms(self.field.jets(x))
            e = np.asarray(self.components([(curr-ref)/2 for curr,ref in zip(a,self.a)]))
            k = np.asarray(self.components([curr-ref for curr,ref in zip(b,self.b)]))
            if area is not None:
                for tensor,mod,key in ((e,shell.Cm,'membrane_J'),(k,shell.Cb,'bending_J')):
                    p,s,t = tensor
                    square = (1-NU)*(p*p+2*s*s+t*t)+NU*(p+t)**2
                    output[key] += float(np.sum(area*mod*square)/1000)
            extrema = output['extrema']
            regional = label != 'quadrature' and not label.startswith('hotspot zoom')
            for face,tensor in zip(reader.FACES,(e,e-self.offset*k,e+self.offset*k)):
                p,s,t = tensor
                middle = (p+t)/2
                radius = np.hypot((p-t)/2,s)
                lo,hi = middle-radius,middle+radius
                fields = [(face+'_min',lo,False),(face+'_max',hi,True)]
                if face in ('exterior','interior'):
                    s1 = E*(lo+NU*hi)/(1-NU**2)
                    s2 = E*(hi+NU*lo)/(1-NU**2)
                    vm = np.sqrt(np.maximum(0.,s1*s1+s2*s2-s1*s2))
                    fields.append((face+'_vm_MPa',vm,True))
                for key,values,maximum in fields:
                    n = np.argmax(values) if maximum else np.argmin(values)
                    i,j = np.unravel_index(n,values.shape)
                    val = float(values[i,j])
                    if regional:
                        rr = output['regional_strains'].setdefault(label,{})
                        if key not in rr or (val>rr[key] if maximum else val<rr[key]):
                            rr[key]=val
                    if key not in extrema or (val>extrema[key]['strain'] if maximum else val<extrema[key]['strain']):
                        # The archived driver rechecks all extrema coordinates, including these VM seeds.
                        extrema[key] = dict(strain=val,chart=self.chart,side=self.side,q=float(self.q[i]),
                                            u_rad=float(self.u[j]%(2*np.pi)),sample=label)
    with patch.object(reader,'Sample',PhysicalSample):
        _, measurements=reader.audit_level(shell,states,nr,nt,4,False,2,2)
    for m in measurements:
        m['von_mises_MPa']={}
        m['regional_von_mises_MPa']={}
        for face in ('exterior','interior'):
            key=face+'_vm_MPa'
            h=m['extrema'].pop(key)
            h['MPa']=h.pop('strain')
            m['von_mises_MPa'][face]=h
            for name,reg in m['regional_strains'].items():
                m['regional_von_mises_MPa'].setdefault(name,{})[face]=reg.pop(key)
    return measurements


def envelope(record):
    vals={name:record[name] for name in ('membrane_J','bending_J','shell_J')}
    peaks={name:hit['strain'] for name,hit in record['extrema'].items()}
    for face in ('middle','exterior','interior'):
        vals[face+'_max_abs_strain']=max(abs(peaks[face+'_min']),abs(peaks[face+'_max']))
    vals['surface_most_compressive_strain']=min(peaks[f+'_min'] for f in ('exterior','interior'))
    vals['surface_most_tensile_strain']=max(peaks[f+'_max'] for f in ('exterior','interior'))
    for face,hit in record['von_mises_MPa'].items():
        vals[face+'_von_mises_MPa']=hit['MPa']
    vals['surface_von_mises_MPa']=max(record['von_mises_MPa'][f]['MPa'] for f in ('exterior','interior'))
    return vals


def compare_envelopes(coarse,fine):
    a,b=envelope(coarse),envelope(fine)
    result={}
    for k,f in b.items():
        diff=abs(a[k]-f)
        rel=diff/abs(f) if f else None
        result[k]=dict(coarse=a[k],fine=f,abs_difference=diff,relative_to_fine=rel,
                       within_two_percent=rel is not None and rel<=.02)
    return dict(items=result,passes=all(r['within_two_percent'] for r in result.values()),
                failed=[k for k,r in result.items() if not r['within_two_percent']])
