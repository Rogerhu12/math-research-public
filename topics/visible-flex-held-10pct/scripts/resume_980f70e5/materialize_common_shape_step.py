"""Apply a recorded common raw/polar step once and store its exact binary64 words."""
import argparse
import copy
import hashlib
import json
import math
from pathlib import Path


def read(p):
    return json.loads(p.read_bytes())


def encode(x):
    return (json.dumps(x,separators=(',',':'))+'\n').encode()


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ['raw','shared','cap','model','out']:
        p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--candidate',type=int,default=1)
    p.add_argument('--fraction',type=float,default=1.)
    a=p.parse_args()
    baseline,shared,cap,model=map(read,[a.raw,a.shared,a.cap,a.model])
    assert sha(a.raw.read_bytes())==shared['inputs']['raw']==cap['base_raw']
    raw=copy.deepcopy(baseline)
    for side,words in shared['words'].items():
        modes=raw['even'] if side=='z_even_cos_hex' else raw['odd']
        for m,w in words.items():raw[side][modes.index(int(m))]=w
    signature=lambda q:[q['R_hex'],q['W_hex'],q['z_mean_hex'],q['odd'],q['even'],q['x_odd_cos_hex'],q['y_odd_sin_hex'],q['z_even_cos_hex']]
    assert sha(encode(signature(raw)))==shared['canonical_sha256']==cap['complete_cartesian_words_sha256']
    if 'raw' in model:
        assert model['raw']==shared['canonical_sha256'], 'Linear model belongs to another original curve'
    row=model['candidates'][a.candidate]
    x=[a.fraction*z for z in row['coordinates']]
    columns,units=model['mode_order'],model['units']
    assert len(x)==len(columns)+6
    delta={s:[[] for _ in raw[s]] for s in ['x_odd_cos_hex','y_odd_sin_hex','z_even_cos_hex']}
    for name,u,z in zip(columns,units,x[6:]):
        m=int(name[1:]);v=u*z
        if name[0]=='z':delta['z_even_cos_hex'][raw['even'].index(m)].append(v)
        else:
            assert name[0]=='p'
            for k,sign in [(m-1,-1),(m+1,1)]:
                i=raw['odd'].index(k);delta['x_odd_cos_hex'][i].append(v/2);delta['y_odd_sin_hex'][i].append(sign*v/2)
    for side,rows in delta.items():
        for i,terms in enumerate(rows):
            if terms:raw[side][i]=(float.fromhex(raw[side][i])+math.fsum(terms)).hex()
    identity=sha(encode(signature(raw)))
    ns=copy.deepcopy(shared)
    ns['parent_canonical_sha256']=shared['canonical_sha256']
    ns['canonical_sha256']=identity
    ns['direction']={'origin':'recorded common raw and polar direction at '+shared['canonical_sha256'],
                     'model_sha256':sha(a.model.read_bytes()),'candidate':a.candidate,'fraction':a.fraction,
                     'modes':columns,'units':units,'coordinates':x[6:],'polar_coordinates':x[:6],
                     'status':'trial words; require actual original nonlinear returns on both sides'}
    ns['words']={side:{str(m):w for m,w in zip(raw['even'] if side=='z_even_cos_hex' else raw['odd'],raw[side])} for side in delta}
    nc=copy.deepcopy(cap)
    pu=[2e-5,5e-5,5e-5,5e-5,5e-5,1e-8]
    nc['polar_delta_hex']=[(float.fromhex(w)+u*z).hex() for w,u,z in zip(cap['polar_delta_hex'],pu,x[:6])]
    nc['complete_cartesian_words_sha256']=identity
    sc=a.out/'keep-shared-shoulder'/'joint-full72-axis-return.json'
    cc=a.out/'keep-shared-cap'/'joint-full72-axis-return-cap.json'
    sc.parent.mkdir(parents=True,exist_ok=True);cc.parent.mkdir(parents=True,exist_ok=True)
    sc.write_text(json.dumps(ns,indent=2)+'\n')
    nc['shared_definition']={'file':'../keep-shared-shoulder/'+sc.name,'sha256':sha(sc.read_bytes())}
    cc.write_text(json.dumps(nc,indent=2)+'\n')
    print(json.dumps({'raw':identity,'shared':str(sc),'shared_sha256':sha(sc.read_bytes()),'cap':str(cc),'cap_sha256':sha(cc.read_bytes()),'fraction':a.fraction}))


if __name__=='__main__':
    main()
