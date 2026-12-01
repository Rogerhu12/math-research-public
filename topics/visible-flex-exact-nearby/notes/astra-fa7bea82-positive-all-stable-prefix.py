"""Receive all 32 physical positive graph-error columns on the actual four natural right directions."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt
import gzip,json,sys

def sha(b):return sha256(b).hexdigest()
def checked(p,h):
    b=p.read_bytes();assert sha(b)==h;return b
def root(x):
    s=1<<130;v=x.numerator*s*s;q=x.denominator;i=isqrt(v//q)
    return F(i+int(i*i*q<v),s)
def canonical(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
w,p=map(Path,sys.argv[1:3])
hist=checked(w/'grid-37-prices.json','6a404b557781fa4f1bf506578447c28fa75021f4a7088b13ae7260a8237447e4')
h=json.loads(hist);assert h['cells']==[166912,105213] and h['denominator']==1<<112
prev=json.loads(checked(w/'grid-25-prices.json',h['previous']))
admissions=prev['admissions']|h['admissions']
seen=set()
def add(s,e,a,b):
    assert a>=0 and b<=128 and a<b
    for i in range(s,e):
        for l in range(max(a,96),b):
            assert (i,l) not in seen;seen.add((i,l))
for name,digest in admissions.items():
    adm=json.loads(checked(w/name,digest))
    for q in adm['jobs'].values():
        if q['side']=='positive_state_192':
            t=q['terminal']
            assert t['run']=='46647515267' and t['attempt']=='1'
            for g in t['groups']:add(*g['range'],*g['columns'])
add(256,288,96,128);add(63,64,125,128)
assert seen=={(i,l) for i in range(32,864) for l in range(96,128)}
ramp=json.loads(checked(w/'positive-ramp.json','2931c84e93b2f7117ae2a3904b077a048c43fcbea199a4cc51fed69ef6da3796'))
assert ramp['fixed_height_return']==208 and ramp['original_proposal_log_sha256']=='9639a88473373dd1e670fa2541af7a1d0bf2c29f5ff769ef14864ebcdd425eac'
cuts=ramp['selected_positive_cuts'];assert len(cuts)==128 and min(cuts[96:])>=1152
jobs=[
(142642590769,'ee501accbb9954c4c823ce7014e300c6ef6d37863b61579dae6ce4c231003e63'),
(142642590621,'89c13331d718cdbda4e330efa5aafa7124e67e50f6612d745764d6284546514b'),
(142642590619,'aa3ae401846ed8484f059a79645a190f68672539bcc8cc3e3fac3d81dcf9e4a5'),
(142642590526,'537f200c6b1b95332746c81eaefb1ce30f56947865f2ae394cd8c2c1939d7a90'),
(142642590995,'3ac1399767ca05940239595c781d717c4ae562bca69961599fd4b2c38677afba'),
(142642590982,'1ae4ce5dd9132e6c71960843071292f8a59a301471c99b8ea1ae1d367fe6d06a'),
(142642590741,'efcabb6fe8a527aa284ade9e3eaacb3588c1452ef6ed8d0182bcf687aa370ef7'),
(142642591249,'f6bb6995c732cdf521d9aa688bce33520de576695677e907678ad2eede0111aa')]
deposits=[[F(0) for j in range(32)] for k in range(3)]
for job,hh in jobs:
    raw=gzip.decompress((w/'grid-logs'/(str(job)+'.log.gz')).read_bytes());assert sha(raw)==hh
    groups=[];t=[]
    for line in raw.splitlines():
        for mark,receiver in ((b' WAIST_POSGRID_GROUP ',groups),(b' WAIST_POSGRID_TERMINAL ',t)):
            if mark in line:receiver.append(json.loads(line.split(mark,1)[1]))
    assert len(t)==1 and (t[0]['run'],t[0]['attempt'],t[0]['event'])==('46647515267','1','12479506d591ce4ef08139a7d710cd668818a088')
    assert [{k:v for k,v in g.items() if k!='receipt'} for g in groups]==t[0]['groups']
    for g in groups:
        rec=g['receipt'];assert sha(canonical(rec))==g['sha256'] and len(canonical(rec))==g['bytes']
        a,b=g['columns'];s,e=g['range']
        assert rec['range']==[s,e] and rec['columns']==[a,b]
        add(s,e,a,b)
        for nr,key in enumerate(('dual_square','direct','ordinary_square')):
            col=list(map(F,rec['individual'][key]));assert len(col)==b-a and min(col)>=0
            for l in range(max(96,a),b):deposits[nr][l-96]+=col[l-a]
assert seen=={(i,l) for l in range(96,128) for i in range(32,cuts[l])}
prec=[]
for l in range(96,128):
    i=l-96;J,D,O=[d[i] for d in deposits]
    W=min(F('3.877496')*root(J)+D,F('19.464492')*root(O))
    old=F(h['channels']['weak'][l],h['denominator'])
    tail=F('19.464492')*F(ramp['per_column_upper'][l])/208
    prec.append(W+old+tail)
S=F('.000005625435221')*F('.73524916')/F('7.83')+F('4.759415492e-8')
stable=json.loads(checked(p/'r288-complete-root.json','cfb04e8352dbf6ea44f1509f594b2dbfd7e76f66fb7e70624d7d928164e1854d'))
# Exact overestimates of (1+16*j*j)^(2/3), of error below 2^-96.
def right(j):
    y=(1+16*j*j)**2;s=1<<96;lo=0;hi=3000*s
    while hi-lo>1:
        mid=(hi+lo)//2
        if mid**3>=y*s**3:hi=mid
        else:lo=mid
    assert hi**3>=y*s**3;return F(hi,s)
def receive(retained):
    cols=[]
    for j in range(97,101):
        ts=stable[str(j)]['t97_192'][:32];cols.append([max(abs(F(a)),abs(F(b)))*right(j) if l>retained else F(0) for l,(a,b) in enumerate(ts,97)])
    hs=root(sum(x*x for row in cols for x in row))
    schur=root(max(sum(row) for row in cols)*max(sum(row[l] for row in cols) for l in range(32)))
    indiv=[sum(a*b for a,b in zip(prec,row)) for row in cols]
    complete=F('1.019')*(S*min(hs,schur)+root(sum(x*x for x in indiv)))
    return {k:str(complete*v) for k,v in [('weak',1),('joint',F('15.85')),('WPL',F('7.83')),('each_mean',F('8.120197')),('raw_Iu',F('7.83')/F('.73524916'))]}
ans={str(cut):receive(cut) for cut in (96,97,98,99,100,101,102,103,104,105,106,107,108)}
for cut,vals in ans.items():print(cut,{k:float(F(z)) for k,z in vals.items()})
out=canonical({'source':sha(Path(__file__).read_bytes()),'new_jobs':jobs,'ordinary_column_cells_post32':len(seen),'full':ans})
(p/'r308-whole-physical-positive.json').write_bytes(out);print('whole',len(out),sha(out))
