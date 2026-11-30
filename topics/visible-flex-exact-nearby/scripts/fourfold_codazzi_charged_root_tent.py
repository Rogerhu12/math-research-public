"""New root trace test using the old complete matrix and true raw body coefficients."""
import base64
import gzip
import hashlib
import json
import math
import os
import subprocess
import tempfile
from fractions import Fraction as F
from pathlib import Path
from unittest.mock import patch

import ijson
import fourfold_codazzi_finite_global_mean_exact_audit as audit
import fourfold_codazzi_finite_signed_unbounded_positive_energy as original
import fourfold_codazzi_free_root_mean_gram as charged

TOP = Path("topics/visible-flex-exact-nearby")
S = 1 << 40
BODY = F(1192029371497,5000000000000)
ROOT_LO = F(1191984371497,5000000000000)
ROOT_HI = F(2383968743003,10000000000000)
BANDS = [(1,96),(1,1),(2,2),(3,4),(5,8),(9,16),(17,32),(33,64),(65,96)]
LENGTHS = [F(n,1 << k) for k in range(4,14) for n in (1, F(3,2))]
OBS = [('u',-2,3),('u',0,1),('u',1,6),('u',1,3),('v',0,1)]
DUAL = F('4.70032')


def ceiling(x):
    return -((-x.numerator)//x.denominator)


def outward(x):
    return F(ceiling(x*S),S)


def root_upper(x,order=2):
    assert x>=0 and order>=1
    n=ceiling(x*(S**order))
    if order==2:
        q=math.isqrt(n)
        return F(q+int(q*q<n),S)
    hi=1
    while hi**order<n:
        hi*=2
    lo=0
    while hi-lo>1:
        m=(hi+lo)//2
        if m**order>=n:
            hi=m
        else:
            lo=m
    return F(hi,S)


def weight(j,p,q):
    return root_upper(F(1+(4*j)**2)**p,2*q)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def checked_rules(event):
    paths=['README.md',str(TOP/'README.md'),str(TOP/'scripts'/Path(__file__).name),
           str(TOP/'scripts'/Path(charged.__file__).name),
           str(TOP/'scripts'/Path(audit.__file__).name),
           str(TOP/'scripts'/Path(original.__file__).name),
           '.github/workflows/visible-exact-r156-root-trace.yml']
    subprocess.run(['git','pull','--rebase','origin','main'],check=True)
    subprocess.run(['git','diff','--quiet',event,'HEAD','--',*paths],check=True)
    assert sha(Path(charged.__file__).read_bytes())=='4f49fe8ee8b24265adfe1dfce2f79523c59e40b2acc18e830b518b38ef75b8a6'
    assert sha(Path(audit.__file__).read_bytes())=='a75ffd2b99c0e25c45e69e74a2badf8ad3ef52951afc8c6dc8f66a88b4fd3eaf'
    head=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
    print('R156_RULE_HEAD',head,flush=True)
    return head


def restore_grams(dest):
    rp=dest/'rows.jsonl'
    mp=dest/'mask.json'
    original_api=audit.api
    def capture(path):
        data=original_api(path)
        if not path.endswith('/logs'):
            return data
        # JSON object integer keys can reorder on a fresh sorted serialization.
        # Copy the original compressed-group byte payloads, in their actual order.
        groups={}
        tag=' R150_MATRIX_GRAM_CHUNK '
        for line in data.decode('utf-8-sig').splitlines():
            if tag not in line:
                continue
            sh,l,h,hr,hg,idx,total,tok=line.split(tag,1)[1].split()
            key=(int(l),int(h),hr,hg,int(total))
            chunks=groups.setdefault(key,{})
            i=int(idx)
            assert i not in chunks or chunks[i]==tok
            chunks[i]=tok
        for (l,h,hr,hg,total),chunks in sorted(groups.items()):
            assert list(sorted(chunks))==list(range(total))
            packed=base64.b64decode(''.join(chunks[i] for i in range(total)),validate=True)
            raw=gzip.decompress(packed)
            assert sha(packed)==hg and sha(raw)==hr and raw.count(b'\n')==h-l
            actual.write(raw)
        return data
    with rp.open('wb') as actual, patch.object(audit,'api',capture):
        rows=audit.read_all(audit.PARAMETERS)
    js=('const t=('+audit.CARRIER_JS+');const fs=require("node:fs");'
        'const r=JSON.parse(fs.readFileSync(0));const x=t.solve(r,1,12,0,"collar32");'
        'process.stdout.write(JSON.stringify(x.mask)+"\\n");')
    with mp.open('wb') as fp:
        subprocess.run(['node','-e',js],input=json.dumps(rows).encode(),stdout=fp,check=True)
    rows,mask=charged.read_inputs(rp,mp)
    # This recovers the immutable R156 certificate as coefficients for the new test.
    card,receipt=charged.envelope(rows,mask)
    assert receipt['mask_chain']=='49c32a5297388b21821854e978135db2b2688c37c63681a6c5f9d0ab68d6a4a9'
    return rows,card


def upper(record):
    return outward(max(F(0),original.interval(record)[1]))


def body_chart(native,grams,card):
    # Each entry is [lo,hi,C_low,C_high,C_all_nonmean,C_raw,C_mean,
    #                  speed,K,drift,drift_phi,B_odd,B_even,mean_rank].
    # The two B rows exclude both principal terms, true scalar drift and mean rank.
    raw=[]
    inv=root_upper(F(1)/F('.83'))
    raw.append((ROOT_LO,BODY,inv,inv,inv,inv,root_upper(F(1,27)),
                F('1.254'),F('.002'),F('.022'),F('.083969'),
                F('1.592128'),F('1.592128'),F('2.929323')))
    cnt=0
    with gzip.GzipFile(fileobj=native) as dec:
        for i,row in enumerate(ijson.items(dec,'inflated_rows.item')):
            assert row['index']==grams[i][0]==i and row['interval']==grams[i][1:3]
            a,b=map(F,row['interval'])
            cnt+=1
            if a>=BODY+max(LENGTHS):
                continue
            w,sig,g,V,h=card[i]
            cm=root_upper(1/w)
            CL=root_upper((1+V)/(g*w))
            CH=root_upper(1/(h*w))
            CX=root_upper(1/(sig*w))
            r=row['complete_delta_bounds']
            K=upper(row['original_intrinsic_enclosure']['K'])
            speed=upper(r['radial_speed'])
            d=upper(r['drift_A0'])
            dp=upper(r['drift_phi_A0'])
            # The local matrix is (A, K B; C, E), with |B|,|C|<=local_b_sup.
            A=upper(r['local_a_sup'])
            E=upper(r['local_e_sup'])
            L=upper(r['local_b_sup'])
            prim=upper(r['primitive_raw_L2'])
            rank=upper(r['mean_rank_raw_L2'])
            raw.append((a,b,CL,CH,max(CL,CH),CX,cm,speed,K,d,dp,
                        outward(A+K*L+prim),outward(E+L+prim),rank))
    assert cnt==len(grams)==4650 and raw[-1][1]>=BODY+max(LENGTHS)
    return raw


def kernel(obs,band,table):
    c,p,q=obs
    j,k=band
    w0=weight(j if p<0 else k,p,q)
    w1=4*k*weight(k,p,q)
    assert p+q>0
    rows=[]
    for a,b,cl,ch,cn,cx,cm,speed,K,d,dp,bu,bv,rank in table:
        cp=ch if j>=65 else cl if k<=64 else cn
        principal=speed*(K if c=='u' else 1)
        br=bu if c=='u' else bv
        # Rank acts only on the true scalar mean. Other local/primitive terms
        # act on the whole input. Drift annihilates the input mean.
        vcoef=outward(w1*principal*cp+w1*d*cn+w0*dp*cn+w0*(br*cx+rank*cm))
        rows.append((a,b,outward(w0*cp),vcoef))
    return w0,rows


def slope_against_rows(w0,rows,length):
    end=BODY+length
    denom=end-ROOT_HI
    e2=f2=F(0)
    for a,b,p0,deriv in rows:
        if a>=end:
            break
        dt=min(end,b)-a
        assert dt>0
        omega=min(F(1),(end-a)/denom)
        v=outward(p0/denom+omega*deriv)
        e2+=outward(dt*v*v)
        f2+=outward(dt*(w0*omega)**2)
    return root_upper(e2),root_upper(f2)


def calculate(table):
    report={}
    for obs in OBS:
        options=[]
        for band in BANDS:
            w0,rows=kernel(obs,band,table)
            cases=[]
            for length in LENGTHS:
                e,f=slope_against_rows(w0,rows,length)
                cases.append((e,2*DUAL*e+f,length,f))
            options.append(cases)
        # A homogeneous choice and a choice for a nonzero volume are complete
        # trace tests in their own units. The second uses E<=2J at fixed height.
        best=[]
        choices=[]
        for index in (0,1):
            one=[min(cases,key=lambda v:v[index]) for cases in options]
            split=root_upper(sum(row[index]**2 for row in one[1:]))
            if one[0][index]<=split:
                best.append(one[0][index])
                choices.append([('all',str(one[0][2]))])
            else:
                best.append(split)
                choices.append([(str(band),str(row[2])) for band,row in zip(BANDS[1:],one[1:])])
        report[str(obs)]=(best,choices)
    hom=lambda o:report[str(o)][0][0]
    force=lambda o:report[str(o)][0][1]
    wu=force(('u',-2,3))
    # Zero incoming low even plus stable high: unseen high and separate mean
    # have joint weak norm <= sqrt(2)*J by the R156 root charge.
    weak=root_upper(wu**2+2*DUAL**2)
    cu=hom(('u',0,1))
    cv=hom(('v',0,1))
    strong=hom(('u',1,3))
    # Retain .999 E^2 after the homogeneous actual selected return.
    summarize=lambda f:str(F(ceiling(f*10**6),10**6))
    return dict(fixedheight_raw_to_weak_root=summarize(weak),
                fixedheight_raw_to_WPL=summarize(F('7.83')*weak),
                fixedheight_raw_to_joint=summarize(F('15.85')*weak),
                selected_root96_DtN_upper=summarize(2*cu**2/F('.999')),
                selected_root96_DtN_Hthird_upper=summarize(2*strong*cu/F('.999')),
                selected_root96_coercive_inverse_upper=summarize(2*cv**2/F('.999')),
                values={o:dict(homogeneous_E=summarize(v[0][0]),fixedheight_raw=summarize(v[0][1]),
                               complete_radial_choices=v[1]) for o,v in report.items()})


def main():
    assert os.environ.get('GITHUB_REPOSITORY')=='Rogerhu12/math-research-public' and os.environ.get('GITHUB_ACTIONS')=='true'
    event=os.environ['GITHUB_SHA']
    checked_rules(event)
    with tempfile.TemporaryDirectory() as d:
        rows,card=restore_grams(Path(d))
        with tempfile.TemporaryFile() as native:
            original.restore(native)
            table=body_chart(native,rows,card)
        result=calculate(table)
    latest=checked_rules(event)
    result.update(event=event,latest_rule_checked_head=latest,kind='R156_new_charged_root_tent',complete=True,
                  native=original.WHOLE,source=sha(Path(__file__).read_bytes()),
                  original_scientific_producer_calls=0)
    out=(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n').encode()
    print('R156_ROOT_TENT_ACTUAL',out.decode().strip(),flush=True)
    print('R156_ROOT_TENT_SHA256',sha(out),flush=True)


if __name__=='__main__':
    main()
