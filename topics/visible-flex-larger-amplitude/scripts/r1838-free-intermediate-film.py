"""Restore each exact R1838 source from its already published common prefix.
Place r1834-actual-common-metric-film.py alongside this loader.
No completed optimization is rerun by importing this module.
"""
from pathlib import Path
import hashlib,os
def restored_source(case):
    base=Path(__file__).with_name("r1834-actual-common-metric-film.py").read_bytes()
    assert hashlib.sha256(base).hexdigest()=="bf9822c1854dd0d8ab0988aaadab98c36d2fe94b98c0607f17aabe3fc0cc2737"
    prefix=base.decode().split("exec(compile(src,")[0]
    prefix=prefix.replace("from pathlib import Path\nimport os,hashlib",
        'from pathlib import Path\nimport os,hashlib\ntrial_word=int(os.environ["HIGHER_POWER"])')
    suffix=r'''src=src.replace("self.kscale=.10","self.kscale=.16")
src=src.replace("self.sscale=.15","self.sscale=.25")
src=src.replace("self.rscale=.5","self.rscale=2.")
needle="""            chord,Jc=R.length(a)
            penalties.append(np.array([chord]))"""
assert src.count(needle)==1
src=src.replace(needle,"""            chord,Jc=R.length(a)
            if ti in (0,len(clock)-1):
                chord*=5.;Jc*=5.
            else:
                chord=0.;Jc*=0.
            penalties.append(np.array([chord]))""")
src=src.replace("ar=rad>self.radius","ar=(rad>self.radius)&(ti==0)")
src=src.replace("self.rscale*np.maximum(rad-self.radius,0)","self.rscale*np.maximum(rad-self.radius,0)*(ti==0)")
_r1838_class=src[src.index("class Coupled:"):src.index("\ndef actual")]
if trial_word<2:
    os.environ["HIGHER_POWER"]=str(trial_word)
    exec(compile(src,"unrestricted-intermediate-definitions.py","exec"))
    p=Path("../continued/actual-common-metric-film.npz")
    expected=["4757402f661856d2ad4641ebd41bf46a5f98af8edc3e91d318ed3be5227c0173",
              "73559d2a02b14dae9916866ebb033f2cd7df5c286100e0d84a33521c7ab99088"][trial_word]
else:
    polar=Path("../continued/source.py").read_bytes()
    assert hashlib.sha256(polar).hexdigest()=="16247c71a99ed36c87290b6a7778132aa6b8e49069945bb21a56ba70722ffc4a"
    os.environ["HIGHER_POWER"]=str(trial_word-2)
    exec(polar.decode().split("\nfit=Coupled")[0])
    exec(compile(_r1838_class,"unrestricted-polar-metric-objective.py","exec"))
    p=Path("../continued/rank-one-polar-film.npz")
    expected=["b06f7348d8d1f5b33975686ebc8bd39122e5748a1976bba2b4729877d8c0dbf2",
              "d9cece39fa39c548d39b55337198e896a4e44cfaf15ab884b08b344fad0377df"][trial_word-2]
assert hashlib.sha256(p.read_bytes()).hexdigest()==expected
seed=np.load(p)
assert np.max(abs(seed["knots"]-knots))<1.e-13
assert np.max(abs(seed["tknots"]-tkn))<1.e-13
v=seed["controls"].copy()
check=Coupled(np.array([0.,.11,.28,.63,1.17,1.8,2.3,3.5,5.2]),32)
gen=np.random.default_rng(1838)
u=gen.normal(size=v.shape);u/=np.linalg.norm(u)
loss,grad,H=check.evaluate(v,True)
eps0=2.e-6
observed=(check.evaluate(v+eps0*u)-check.evaluate(v-eps0*u))/(2*eps0)
predicted=2*u.ravel()@grad
print("SEED_DERIVATIVE",trial_word,observed,predicted,abs(observed-predicted),flush=True)
assert abs(observed-predicted)<3.e-5*max(1.,abs(predicted))
fit=Coupled(rows(3),48)
def physical_step(dv):
    R=fit.R;dv=dv.reshape(v.shape);point=tangent=0.
    for k,t in enumerate(clock):
        R.set(t)
        Z=R.xyz((dv@W[k]).reshape(M,3,dof))-R.ref
        point=max(point,np.sqrt(dot(Z[0],Z[0])).max())
        a,b=Z[1:3]
        tr=(R.g3*dot(a,a)+R.g1*dot(b,b)-2*R.g2*dot(a,b))/R.det
        tangent=max(tangent,np.sqrt(np.maximum(tr,0)).max())
    return point,tangent
history=[]
lam=.02
for step in range(64):
    loss,grad,H=fit.evaluate(v,True)
    a=positive_band(H)
    diag=np.maximum(a[0],1.e-13);initial=a[0].copy()
    for trial in range(18):
        a[0]=initial+lam*diag
        try:dv=solveh_banded(a,-grad,lower=True,check_finite=False)
        except np.linalg.LinAlgError:lam*=5;continue
        rawmax=abs(dv).max()
        pos,der=physical_step(dv)
        fraction=max(1.,pos/.15,der/.25)
        dv/=fraction
        vn=v+dv.reshape(v.shape)
        new=fit.evaluate(vn)
        rate=(loss-new)/max(1.e-30,-2*grad@dv-dv@(H@dv))
        if np.isfinite(new) and rate>1.e-4:
            row=[step,trial,loss,new,lam,rawmax,pos,der,fraction]
            history.append(row);v=vn
            print("STEP",trial_word,*row,flush=True)
            lam=max(2.e-12,lam*(.28 if rate>.72 else 2.3 if rate<.27 else .98))
            break
        lam*=4
    else:
        print("STALLED",trial_word,step,loss,lam,flush=True);break
    if loss-new<max(1.e-25,loss*1.e-11):break
testy=np.r_[rows(7),np.linspace(8.54,14.98,44)]
times=(1-np.cos(np.arange(49)*np.pi/48))/2
grid=actual(v,testy,160,times)
for row in grid:print("FILM",trial_word,*row,flush=True)
file="free-intermediate-film.npz"
np.savez_compressed(file,case=trial_word,knots=knots,tknots=tkn,controls=v,history=history,readings=grid,y=testy,times=times)
raw=open(file,"rb").read()
print("DIGEST",len(raw),hashlib.sha256(raw).hexdigest(),flush=True)
'''
    source=prefix+suffix
    if case<2:
        source=source.replace("_r1838_class=src[src.index(\"class Coupled:\"):src.index(\"\\ndef actual\")]\n","").replace("    exec(compile(_r1838_class,\"unrestricted-polar-metric-objective.py\",\"exec\"))","    begin=src.index(\"class Coupled:\")\n    end0=src.index(\"\\ndef actual\",begin)\n    exec(compile(src[begin:end0],\"unrestricted-polar-metric-objective.py\",\"exec\"))")
    expected=["2b1290b3a7fae5b547376caf904a97d65ab79c008c15989acfab72dfd6403e4e",
              "9ba834aaf5f9c37b97fde9fc08095ce5bcc066487f157108712301895a3eee89"][case>=2]
    assert hashlib.sha256(source.encode()).hexdigest()==expected
    return source
if __name__=="__main__":
    exec(compile(restored_source(int(os.environ["HIGHER_POWER"])),__file__,"exec"))
