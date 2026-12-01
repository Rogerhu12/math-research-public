"""The finite signed Taylor polynomial on the actual adjacent negative cubic; both endpoints and both waves."""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
from types import SimpleNamespace
from hashlib import sha256
import ast,gzip,json,sys
from flint import arb,acb
top,original,adjacent,p271_path,p281_path,p286_path,r297=map(Path,sys.argv[1:8])
sys.argv[:]=[sys.argv[0],str(original),str(p271_path),str(p281_path),str(p286_path)]
r290=top/'notes/astra-fa7bea82-physical-free-collar-body.py'
src=r290.read_bytes();assert sha256(src).hexdigest()=='fc3c22fafcb40a4374d8d0a9c6fb653fea6108b757064f8c14235267db6e39f4'
wrapped=r297.read_bytes();assert sha256(wrapped).hexdigest()=='5b93f91a8da409d0d95fb3bf6443bf797fe2ea0e28f2992bcfea4d8ef83f2a0f'
m=ast.parse(wrapped)
packed=[n.args[1].value for n in ast.walk(m) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name)
    and n.func.id=='change' and n.args[0].value=='ctx.prec,ctx.cap=256,9'][0]
src=src.decode().split('length=F(O.ROOT[1])')[0].replace('ctx.prec,ctx.cap=256,9',packed)
ns={'__file__':str(r290.resolve()),'__name__':'adjacent_R300_original_input'}
exec(compile(src,str(r290),'exec'),ns);globals().update({k:v for k,v in ns.items() if not k.startswith('_')})
from fourfold_codazzi_true_characteristic_root_input import cauchy_tail
import fourfold_codazzi_adjacent_piece_correlated_Airy_algebra as A
assert sha256(Path(A.__file__).read_bytes()).hexdigest()=='071065fcdad85536af613d0d198b0034f27ee575b6b2a1c31752cb6ea4a9bc0b'
def stage(stem,digest):
    name=stem+'-2548';raw=(adjacent/('fa7bea82-'+name+'.json.gz')).read_bytes()
    assert sha256(raw).hexdigest()==digest
    obj=json.loads(gzip.decompress(raw));assert obj['complete'] and obj['name']==obj['stage']==name
    return obj['payload']
aa=stage('complete-correlated-phase-forcing-and-w1','1622d39f6f7591d8b1c661b134744961590938a5c530772c205add5ac5a6bd35')
phase=aa['phase'];bgjet=aa['complete_background_difference_jets']
left,right=map(Q,aa['interval'])
assert aa['side']=='negative' and aa['piece']==2548 and Q(aa['exact_entry_seam'])==right
assert Q(aa['exact_characteristic_widths']['final'])>O.WIDTH
def delta(v,i=0,j=0):return A.J.restore(v).get(i,j,'delta')
def oldjet(v,i=0,j=0):return A.J.restore(v).get(i,j)
zero=Field.scalar(0)
class Jet:
    """Signed physical partial_r and partial_phi of the same field."""
    def __init__(self,v,r,p):self.v,self.r,self.p=v,r,p
    def __add__(self,o):return Jet(self.v+o.v,self.r+o.r,self.p+o.p)
    def __mul__(self,o):return Jet(self.v*o.v,self.r*o.v+self.v*o.r,self.p*o.v+self.v*o.p)
    def scale(self,s):return Jet(self.v.scale(s),self.r.scale(s),self.p.scale(s))
def circle(a,b):
    rho=exact(Q(O.ROOT[0])-b).union(exact(Q(O.ROOT[1])-a))
    assert 0<rho and rho<exact(Q(1,6000))
    @lru_cache(None)
    def field(k,r=0,p=0,polynomial=False):
        obj=radial_laurent(arr[k],rho,r).theta(p)
        if r%2:obj=-obj
        M,R,S=major[k]
        e=0 if polynomial else cauchy_tail((M,R,S-O.WIDTH),rho.upper(),len(arr[k]),r,p)
        return Field(obj.lo,obj.c,e)
    rows=dict(Xp=phase['x'],T=phase['T'],Q=phase['Q'],a0=phase['w0'][0],b0=phase['w0'][1],chi=phase['X'])
    def actual(k,r=0,p=0):return field(k,r,p).inflate(delta(rows[k],r,p))
    def jet(f,k,p=0):return Jet(f(k,0,p),f(k,1,p),f(k,0,p+1))
    def poly(k,r=0,p=0):return field(k,r,p,True)
    bg=O.physical_background(c,bounds,rho)
    for key,(name,r,p) in dict(u=('u',0,0),v=('v',0,0),d=('d',0,0),u_phi=('u',0,1),
        v_phi=('v',0,1),d_phi=('d',0,1),u_phiphi=('u',0,2),v_phiphi=('v',0,2),
        u_r=('u',1,0),v_r=('v',1,0),v_rphi=('v',1,1)).items():
        bg[key]=bg[key].inflate(delta(bgjet[name],r,p))
    for k,i in [('eta',0),('eta_r',1)]:bg[k]+=arb(0,delta(bgjet['eta'],i,0))
    base=O.Backend(97,97,1)
    words=O.Words(base,**bg,m=base.real_ball(base.coeff_Pi(bg['v'])))
    d=bg['d'];dr=O.field(c,bounds,'d',rho,1,0).inflate(delta(bgjet['d'],1,0))
    kappa=bg['eta']**2*bg['K']
    true={k:jet(actual,k) for k in ('T','Xp','Q','a0','b0')}
    true['y']=jet(actual,'T',1)
    def D(z):return z.r-d*z.p
    pp=[jet(poly,k) for k in ('w1a','w1b')]
    def ang(z):return C.Angular(z.v,z.p)
    g={k:ang(z) for k,z in true.items()}
    g.update(w1a=ang(pp[0]),w1b=ang(pp[1]),chi=actual('chi'),D={})
    g['D'].update({k:D(true[k]) for k in ('a0','b0')})
    g['D'].update({k:D(z) for k,z in zip(('w1a','w1b'),pp)})
    t,x,q,y=[true[k] for k in ('T','Xp','Q','y')]
    vq=(words.rQ.scale(1/bg['eta'])-(bg['v']*bg['v_phi']).scale(2*bg['beta']*bg['K']))*q.v
    c2=d*d+Field.scalar(kappa);c1=-dr+d*bg['d_phi']+words.T0*d
    ii=acb(0,1);local=[]
    for j,key in enumerate(('w1a','w1b')):
        s=poly(key,2)-(d*poly(key,1,1)).scale(2)+c2*poly(key,0,2)
        s=s+c1*pp[j].p-words.T0*pp[j].r+words.V0*pp[j].v
        local.append(s+(vq*(t.v*pp[1].v if j==0 else pp[0].v)).scale(ii))
    H=[[x.scale(ii),y*t],[y,x.scale(ii)]]
    hd=(q*t*y).scale(-ii);off=q*x;HD=[[hd,off*t],[off,hd]]
    trans=[]
    for j in range(2):
        s=zero
        for l in range(2):
            s=s+(HD[j][l].v*D(pp[l])+(H[j][l].v*pp[l].p).scale(kappa)).scale(2)
            s=s+(D(HD[j][l])+H[j][l].p.scale(kappa)-words.T0*HD[j][l].v)*pp[l].v
        trans.append(s)
    bT,bx,bq,by,ba,bb,bfb,bfa=[field(k,0,t) for k,t in [('T',0),('Xp',0),('Q',0),('T',1),
        ('a0',0),('b0',0),('fb',0),('fa',0)]]
    mu=bq*bq*(bx*bx+bT*by*by)
    force=[-mu*(ba*bfb+bT*bb*bfa),-mu*(bb*bfb+ba*bfa)]
    balance=[(s+f).inflate(oldjet(z)) for s,f,z in zip(trans,force,aa['forcing']['complete_unnormalized_leading_difference'])]
    def diff(k,j,r,ph,at_inner):
        M,R,S=major[k]
        e=cauchy_tail((M,R,S-O.WIDTH),rho.upper(),len(arr[k]),r,ph)
        if not at_inner:e+=delta(aa['correction']['w'][j],r,ph)
        return zero.inflate(e)
    def fluctuations(at_inner):
        v={**g,'a0':ang(Jet(zero,zero,zero)),'b0':ang(Jet(zero,zero,zero)),'D':dict(g['D'])}
        for j,k in enumerate(('w1a','w1b')):
            h=jet(lambda _,r,p:diff(k,j,r,p,at_inner),k)
            v[k]=ang(h);v['D'][k]=D(h)
        v['D']['a0']=v['D']['b0']=zero
        return v
    # Inward interface compares the 2549 trace to p directly, while the actual 2548 correction supplies the infinity.
    cut=fluctuations(a==b==right);dc=fluctuations(False)
    trueg={**g,'D':dict(g['D'])}
    for k in ('w1a','w1b'):
        trueg[k]=g[k]+dc[k];trueg['D'][k]=g['D'][k]+dc['D'][k]
    return SimpleNamespace(g=g,bg=bg,words=words,base=base,local=local,balance=balance,
        cut=cut,trueg=trueg,rho=rho,phase=g['chi'].separated_mean()[1],u=actual('T').cap(),a=a,b=b)
def summary(v):
    return dict(local=[up(x.cap()) for x in v.local],balance=[up(x.cap()) for x in v.balance],
        balance_radii=[up(x.error) for x in v.balance],cut=[up(v.cut[k].value.cap()) for k in ('w1a','w1b')],
        cut_D=[up(v.cut['D'][k].cap()) for k in ('w1a','w1b')],Tu=up(v.u))
if __name__=='__main__':
    for name,a,b in [('inner',right,right),('outer',left,left),('body',left,right)]:
        print(json.dumps([name,summary(circle(a,b))]),flush=True)

