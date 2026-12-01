"""A complete finite ground/cubic/fifth selection on each nonzero meridian shape."""
import numpy as np
from r935_threefold_ground_and_fifth_meridian_equations_on_a_new_even_sextic import ground,FixedInverse


def scan(cfg,pay,record,save):
    choices=[];models={};cached={}
    def one(a):
        a=float(a)
        if a in cached:return cached[a]
        mod=pay('new threefold finite ground and its bracket',lambda:ground(a,cfg))
        inv=pay('meridian inverse on this actual sextic',lambda:FixedInverse(mod,cfg['projection']))
        def cubic(P):
            return pay('actual second equation and independent cubic work at the chosen secular test',
                       lambda:inv.series(P,3,False)[1][3][0])
        hh=cubic((1,0,0));zz=cubic((0,0,1));hz=cubic((1,0,1))-hh-zz;ee=cubic((0,1,0))
        row=dict(a=a,calibration=mod,cubic=[hh,hz,zz,ee],samples=[])
        record.append(row);models[a]=mod;save()
        def probe(s,sign):
            s=float(s);v=-(hh*s*s+hz*s+zz)/ee if abs(ee)>1e-13 else -1.
            exact=v>0 and np.sqrt(v)<s
            # A fallback remains an explicitly uncalibrated physical seed if all candidate
            # measured curves lose positivity. Keep its true cubic work in the ranking.
            q=sign*(np.sqrt(v) if exact else min(.055,.18*s))
            P=(s,float(q),1.)
            fields,work,defects=pay('unsquared signed cubic and fifth work on this new physical ellipse',
                    lambda:inv.series(P,5,False))
            loss=abs(work[5][0])+cfg['cubic_penalty']*abs(work[3][0])
            item=dict(a=a,s=s,q=float(q),cubic_curve_positive=bool(exact),signed=work[5],cubic=work[3],
                      loss=float(loss),projection_defects={k:max(x[2] for x in d) for k,d in defects.items()})
            row['samples'].append(item);choices.append(item)
            return item
        cached[a]=(probe,row);return cached[a]
    for a in cfg['shape_parameters']:
        try:
            probe,row=one(a)
            for sign in (-1,1):
                line=[probe(s,sign) for s in cfg['means']]
                for left,right in zip(line,line[1:]):
                    if not (left['cubic_curve_positive'] and right['cubic_curve_positive']):continue
                    if left['signed'][0]*right['signed'][0]>=0:continue
                    for _ in range(cfg['refine_crossing']):
                        c=probe((left['s']+right['s'])/2,sign)
                        if c['signed'][0]*left['signed'][0]<=0:right=c
                        else:left=c
            save()
        except (ValueError,np.linalg.LinAlgError) as ex:
            record.append(dict(a=a,error=repr(ex)));save()
    if not choices:raise ValueError('all new meridian profiles lacked finite proposals')
    # Also interpolate across the independent shape parameter when its signed work changes.
    for s in cfg['means']:
        for sign in (-1,1):
            rows=sorted((c for c in choices if c['s']==s and np.sign(c['q'])==sign and c['cubic_curve_positive']),key=lambda c:c['a'])
            for left,right in zip(rows,rows[1:]):
                if left['signed'][0]*right['signed'][0]>=0:continue
                x=(left['a']+right['a'])/2
                if abs(x)<1e-7:x=.65*left['a']+.35*right['a']
                if abs(x)>1e-7:one(x)[0](s,sign)
    # The paper supplies a local exact family without stipulating a computable width in h.
    # For actual profiles each listed certificate and finite work is attached independently.
    finalists=[]
    for c in sorted(choices,key=lambda r:r['loss']):
        if any(c['a']==d['a'] and np.sign(c['q'])==np.sign(d['q']) for d in finalists):continue
        finalists.append(c)
        if len(finalists)>=cfg['finalists']:break
    return models,finalists
