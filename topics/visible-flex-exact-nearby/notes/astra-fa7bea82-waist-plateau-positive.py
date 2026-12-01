"""Price the true shifted angular weight on the selected mixed positive graph."""
import argparse
import base64
import bisect
import gzip
import hashlib
import json
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx

ctx.prec=192
ROOT_LO=F(1191984371497,5000000000000)
ROOT_HI=F(2383968743003,10000000000000)
BODY=F(1192029371497,5000000000000)
SHOULDER=F(1,4)
STOP=F(1,2)
M0=6144
GAP=M0-768
SIGMA=F(9,20)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def ball(x):
    v=F(x)
    return arb(v.numerator)/v.denominator


def endpoint(x,d):
    if isinstance(x,str) and x.startswith('['):
        c,r=x.strip('[]').split('+/-')
        return F(c.strip() or 0)+d*F(r)
    return F(x)


def ends(row):
    return endpoint(row['lower'],-1),endpoint(row['upper'],1)


def read_jets(path):
    blob=(path/'original-row-parts-index.json').read_bytes()
    assert sha(blob)=='465a06d8f3b31dbc354b93cd8494bb9d4b549ee41dc05a866959761e9a77f210'
    rows=[]
    for part in json.loads(blob)['parts']:
        raw=(path/part['file']).read_bytes()
        assert len(raw)==part['bytes'] and sha(raw)==part['sha256']
        data=json.loads(gzip.decompress(raw))['rows']
        for row in data:
            l,r=map(F,row['interval'])
            if r<=BODY or l>=STOP: continue
            a=row['intrinsic_whole_third_jets']
            # The whole native enclosure suffices; no interpolation of printed endpoints.
            rows.append((l,r,max(F(1,2000),ends(a['K'])[0]),ends(a['gamma'])[0]*F('1.0679')))
    assert all(x[1]==y[0] for x,y in zip(rows,rows[1:])) and rows[0][0]<=BODY and rows[-1][1]>=STOP
    return rows


def read_caps(path):
    blob=path.read_bytes()
    assert len(blob)==19396957 and sha(blob)=='658db1f0771527ae4f4b5268c0642e31172621114a832509754163ad0b1c34ab'
    rows=[]
    for line in blob.splitlines():
        marker=b' R150_PRIMITIVE_MOMENT '
        if marker not in line:continue
        p=json.loads(line.split(marker,1)[1])
        packet=p['record']
        packed=base64.b64decode(packet['base64'],validate=True)
        assert sha(packed)==packet['gzip_sha256']
        raw=gzip.decompress(packed)
        assert len(raw)==packet['bytes'] and sha(raw)==packet['sha256']
        i,_,_,l,r,_,_,_,_,_,cap=json.loads(raw)
        assert i==p['ordinal']==len(rows)
        rows.append((F(l),F(r),*(F(v,2**112) for v in cap[:3])))
    assert len(rows)==4656 and rows[0][0]==ROOT_LO and rows[-1][1]==F(25,8)
    assert all(x[1]==y[0] for x,y in zip(rows,rows[1:]))
    return rows


def verify_energy(l,r,caps,jets):
    a,D,beta=map(ball,caps)
    tmin=max(F(0),l-ROOT_HI); tmax=r-ROOT_LO
    t,T=ball(tmin),ball(tmax)
    sigma=ball(SIGMA*min(F(1),(STOP-l)/(STOP-SHOULDER)))
    m=arb(GAP); ratio=1+768/m
    ex=(sigma*768/(2*m.sqrt())).exp()
    d1=beta*a*a
    d2=2*beta*a*D
    loc=(ex-1)*(16*beta*a*D/768+2*beta*a*D/(m-384))
    dr=sigma*(d1+(ex-1)*d2/768)
    if jets is None:
        assert r<=BODY
        u,v=ball('1.228'),ball('4.08')
        b=8*T
        dweight=4*T.sqrt()
        rawleft=ball('1.228')*388
        rawright=ball('4.08')
    else:
        assert l>=BODY
        K,eta=map(ball,jets)
        rho=ball(F(1,4096))
        C=ball(F(1,512))
        b=C*T/((rho+T)*(1+16*t))
        db=C*rho/((rho+T)**2*(1+16*T))-16*C*T/((rho+T)*(1+16*t)**2)
        E=beta*(1+3*a*a); ell=beta*a*a/2
        prim=beta*D*(a+D/4)/(2*48)
        p2=2*(1+b)*prim
        O=2*E+b*ell+d1
        u=eta/2-p2/388
        c=eta*(2*K-b*b)
        d=db-b*(2*E+d1)-p2-2*O*O/(eta*388)
        # All modes below the support of any difference retain this raw positive lower.
        rawleft=u*388;rawright=d+388*c
        assert c>0 and rawleft>ball('.0050785') and rawright>ball('.0050785')
        # For high modes d+cM is positive; tmax is then the correct denominator.
        v=(c/T).min((d+c*m)/(1+m*T))
        dweight=b/(2*t.sqrt())
    x=u-2*(1+b)*loc/m
    y=v-2*(1+b)*loc/(1+m*t)-2*dweight*ratio**ball(F(1,4))*dr
    cross=2*(1+ratio.sqrt())*dr/(1+m*t).sqrt()
    if r>SHOULDER:
        cross+=4*ball(SIGMA/(STOP-SHOULDER))/(1+m*t).sqrt()
    g=ball('.0050785')
    assert x-g/m>0 and y-g>0 and (x-g/m)*(y-g)>(cross/2)**2,(str(l),str(r),str(x),str(y),str(cross))
    return float((x-g/m)*(y-g)-(cross/2)**2)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--work',type=Path,required=True)
    parser.add_argument('--primitive',type=Path,required=True)
    opt=parser.parse_args()
    caps=read_caps(opt.primitive)
    jets=read_jets(opt.work/'source')
    cuts={ROOT_LO,ROOT_HI,BODY,SHOULDER,STOP}
    for row in caps+jets:
        cuts.update(z for z in row[:2] if ROOT_LO<z<STOP)
    cuts=sorted(cuts)
    jl=[x[0] for x in jets];cl=[x[0] for x in caps]
    margins=[]
    for l,r in zip(cuts,cuts[1:]):
        co=caps[bisect.bisect_right(cl,l)-1]
        assert co[0]<=l<r<=co[1]
        jo=None
        if l>=BODY:
            jo=jets[bisect.bisect_right(jl,l)-1]
            assert jo[0]<=l<r<=jo[1]
        margins.append(verify_energy(l,r,co[2:],jo and jo[2:]))
    notes=opt.repo/'topics/visible-flex-exact-nearby/notes'
    rb=(notes/'root_natural_negative_window_explicit_constants_ci/run-43792291190-1/actual-scientific-conclusion.json').read_bytes()
    assert len(rb)==57079 and sha(rb)=='579b09aa7164ec4800187436248fdafca85691066afa419ed6fa8b6ab1de3086'
    root=json.loads(rb)
    assert root['complete'] and root['proved'] and root['failure'] is None
    o=root['complete_original_objects_read_verbatim']
    domain,op=o['root_domain'],o['ordered_operator']
    sv=root['complete_saved_scalar_records_read_verbatim']
    def up(records,key):return ball(endpoint(records[key],1))
    sigma=ball(SIGMA);eta=ball(endpoint(domain['eta_low'],-1))
    def jump(B):return (sigma*((arb(M0+4*B)).sqrt()-arb(M0).sqrt())).exp()
    # Both arguments of every nonzero difference lie at M>=GAP, including cross-plateau.
    l0=up(domain,'L0'); dl=385*(jump(192)-1)*l0
    frac=dl*up(domain,'J1')/GAP
    assert frac<ball('.36')
    jl=up(domain,'J1')/(1-frac)
    E2=sum(ball(endpoint(a,1)) for a in sv['amplitude_terms'])*jump(384)
    r0=sum(ball(endpoint(r,1))*jump(B) for r,B in zip(sv['R0_terms'],[192,384,576,192,384,384,0,576],strict=True))
    assert len(sv['R0_terms'])==8
    err=E2+up(sv,'n_minus_two_thirds')/eta*(r0+jl*(l0+dl)*(up(sv,'leading_I')+r0/4))
    stable=(err+up(op,'Ai_A_upper')+up(domain,'lambda_up')*up(op,'Ai_D_upper')/eta)*arb(388)**(-ball(1)/6)
    # The shell lies entirely on the unit plateau. The original R261 joint coefficient per T is <205000.
    fee=stable*205000
    assert fee<ball('1e9'),str(fee)
    qnorm=ball('1.019')
    assert sigma*arb(M0).sqrt()>5
    cut=16384
    m=arb(4*cut)
    far=qnorm*fee*(1+1/m**2)**(ball(2)/3)*m**(ball(5)/2)*(-sigma*(m.sqrt()-arb(M0).sqrt())).exp()
    assert far<ball('3e-14'),str(far)
    l2=fee*arb(M0)**(ball(7)/6)
    assert l2<ball('3e13'),str(l2)
    result={'source':sha(Path(__file__).read_bytes()),'RNEA':sha(rb),'primitive':'658db1f0771527ae4f4b5268c0642e31172621114a832509754163ad0b1c34ab',
        'whole_native_parts_index':'465a06d8f3b31dbc354b93cd8494bb9d4b549ee41dc05a866959761e9a77f210',
        'common_intervals':len(margins),'quarter_cut':cut,'physical_cut':4*cut,'M0':M0,'sigma':'9/20',
        'joint_weight_fee':'1e9','whole_natural_L2_joint':'3e13','joint_after_entire_original_right_on_true_natural_tail':'3e-14'}
    out=(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n').encode()
    (opt.work/'plateau-positive.json').write_bytes(out)
    print(len(out),sha(out))


if __name__=='__main__':
    main()
