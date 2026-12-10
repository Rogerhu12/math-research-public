"""Read the saved H040 force vector and the last three accepted TOTAL secants."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path, PurePosixPath

NAME='H040_saved_projected_force_blocks_and_recent_TOTAL_secants.json'


def require(test,message):
    if not test:
        raise ValueError(message)


def summarize(out,actual,restore,receipt_ref,restore_ref):
    import numpy as np
    point=actual['current_point']
    hist=actual['accepted_updates']
    n=len(hist)
    require(actual['restorable'] and actual['archive']==restore['archive'] and n>=1 and
            [hist[-1]['x'],hist[-1]['d']]==point and
            actual['restore_receipt']['sha256']==restore_ref[1], 'Different accepted field registration')
    def member(name):
        path=PurePosixPath(name)
        require(not path.is_absolute() and '..' not in path.parts and path.as_posix()==name,
                'Unexpected force or direction member')
        ref=restore['members'][name]
        body=(out/path).read_bytes()
        require(0<len(body)<5000000 and len(body)==ref['bytes'] and
                sha256(body).hexdigest()==ref['sha256'],'Different saved numerical member')
        return body,[name,len(body),ref['sha256']]
    def raw(arr):
        return sha256(np.ascontiguousarray(arr).tobytes()).hexdigest()
    def groups(v):
        rows={}
        for label,a,b in [('retained_shell',0,2445),('six_curvature',2445,2451),('two_fingers',2451,2453)]:
            seg=v[a:b]
            k=int(np.argmax(np.abs(seg)))
            rows[label]=dict(first=a,stop=b,index=a+k,component=float(seg[k]),inf=float(abs(seg[k])))
        return rows
    def force(pair):
        x,d=pair
        stem='fields/'+x+'_'+d+'/g5t4096/'
        body,obsref=member(stem+'observed.json')
        doc=json.loads(body)
        obs=doc['actual']
        ref=doc['arrays']['projected_total']
        require(doc['rule']==obs['source_rule']=='g5t4096' and
                [obs['x_sha256'],obs['d_sha256']]==pair and
                obs['operator_identity']==actual['reported_current']['operator_identity'] and
                ref['path']=='reference_arrays/projected_total.npz' and ref['shape']==[2453],
                'Different actual point or model')
        data,gref=member(stem+ref['path'])
        require(gref[2]==ref['npz_sha256'],'Different force container')
        with np.load(BytesIO(data),allow_pickle=False) as z:
            g=z['values'].copy()
        require(g.shape==(2453,) and g.dtype.str=='<f8' and np.isfinite(g).all() and
                raw(g)==ref['raw_sha256'] and float(np.max(np.abs(g)))==obs['projected_inf'],
                'Different original projected force')
        return g,obs,[obsref,gref]
    current,obs,registered=force(point)
    require(registered[1][2]==actual['current_sources']['g5t4096']['projected'][2] and
            raw(current)==actual['current_sources']['g5t4096']['projected'][3],
            'Different current force from original readback')
    result=dict(received=receipt_ref,restored=restore_ref,point=point,accepted_steps=n,
                operator=obs['operator_identity'],current_force=registered,current_blocks=groups(current),
                recent_accepted=[],material_integrations=0,contact_evaluations=0)
    def save():
        data=(json.dumps(result,separators=(',',':'),allow_nan=False)+'\n').encode()
        require(len(data)<16000,'Oversized force block readout')
        path=out/NAME
        temporary=path.with_suffix('.partial')
        temporary.write_bytes(data)
        temporary.replace(path)
    save()
    rows=result['recent_accepted']
    table={v['i']:v for v in actual['directions']}
    for accepted in hist[max(0,n-3):]:
        i=accepted['i']
        r=table[i]
        end=[accepted['x'],accepted['d']]
        alpha=accepted['alpha']
        require(any(t['point']==end and t['alpha']==alpha for t in r['trials']),
                'Different original accepted trial')
        data,dref=member(r['member'][0])
        require(dref==r['member'],'Different original direction container')
        g0,p0,ref0=force(r['parent'])
        g1,p1,ref1=force(end)
        with np.load(BytesIO(data),allow_pickle=False) as bank:
            step=bank['delta'].copy()
            require(step.shape==(2453,) and step.dtype.str=='<f8' and np.isfinite(step).all() and
                    raw(step)==r['delta'] and raw(bank['g'])==r['gradient']==raw(g0) and
                    [raw(bank['x']),raw(bank['d'])]==r['parent'],'Different saved direction owner')
        s=alpha*step
        y=g1-g0
        rows.append(dict(i=i,alpha=alpha,direction=dref,parent_force=ref0[1],accepted_force=ref1[1],
                         s_dot_y=float(s@y),s_dot_g_parent=float(s@g0),norm_s=float(np.linalg.norm(s)),
                         norm_y=float(np.linalg.norm(y)),secant_blocks=groups(y),accepted_blocks=groups(g1),
                         ordinary_delta_Nmm=1000.*p1['total_potential_J']-1000.*p0['total_potential_J']))
        save()
    return result
