from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2210/price.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:16493]
print(prefix+r'''    return (E,F,G,a,b,c)
def cross(a,b):
    return [a[j]*b[k]-a[k]*b[j] for j,k in [(1,2),(2,0),(0,1)]]
def price():
    import itertools
    ctx.prec=320
    witness=src.get_file(16571119148,"f1fa86a661b0670d54d1d260be5174878c15ddc4a0de0ba521d74a5cf37db87c").read("convex-hull-witness.json")
    assert hashlib.sha256(witness).hexdigest()=="1eff74d4032a5a4ff01607ac57fc690a09096da64dedd9fc5f7a37e6ffc54ba6"
    trials=json.loads(witness)
    ts=[0.,5/256,.015225383132953851,1.,.5,.25,.75]
    cfg,bases,zs=loaded()
    X=exact_coefficients(ts,cfg,bases,zs)
    data=[]
    def val(V,x,z):
        a,b,c=V[:3]
        return a*x*x+2*b*x*z+c*z*z
    for j,tr in enumerate(trials):
        for k,co in enumerate(tr["contacts"]):
            x,q=co[:2]
            A=[forms(t,x,q,z) for t,z in zip(ts,X)]
            e,f,g=A[0][:3]
            for i,t in enumerate(ts[1:],1):
                E,F,G,a,b,c=A[i]
                d=E*G-F*F
                D=b*b-a*c
                T=(a*G+c*E-2*b*F)/(2*d)
                K=abs(T)+(T*T+D/d).sqrt()
                us=[(arb(1),arb(0)),(arb(0),arb(1))]
                if D>0:
                    for sig in [-1,1]:
                        if abs(a)>abs(c):u,v=-b+sig*D.sqrt(),a
                        else:u,v=c,-b+sig*D.sqrt()
                        uu=f*u+g*v;vv=-e*u-f*v
                        assert val(A[0],uu,vv)>0 and val(A[i][3:],u,v).contains(0)
                        us.append((uu,vv))
                z=[val(A[i],u,v)/val(A[0],u,v)-1 for u,v in us]
                signed=[int(float(h)*1.e16) for h in z]
                upper=int(float(K)*1.e6)+1
                assert all(arb(m-1)/10**16<h and h<arb(m+1)/10**16 for m,h in zip(signed,z))
                assert arb(upper)/10**6>K
                print("CHARGE",j,k,i,upper,signed,flush=True)
                data.append(dict(x=x,q=q,t=t,upper=upper,initial=list(map(str,A[0])),moving=list(map(str,A[i])),signed=signed,exact=list(map(str,z))))
    Path("coupled-report.json").write_text(json.dumps(data)+"\n")
    np.savez("coupled-state.npz",bound=[u["upper"] for u in data])
    print("FINISHED_COUPLED",len(data),hashlib.sha256(Path("coupled-state.npz").read_bytes()).hexdigest(),flush=True)
price()
''',end="")
