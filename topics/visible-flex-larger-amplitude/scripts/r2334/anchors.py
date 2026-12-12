from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2314/pencil.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:18895]
print(prefix+r'''        coef=DCT*arb_mat(nums)
        bnd=[]
        for p,B,r in bins(coef,V,m):
            a,b,c,u,v,w=B
            if not a*c-b*b>0:return ["sign",slab]
            dtdz=arb([1,2,1][slab])/8
            du=(u*c-a*w)/(c*c*dtdz);dv=(b*w-v*c)/(c*c*dtdz)
            bnd.append([out(s) for s in ((a*c-b*b)/c**2,du,dv)])
        g=np.asarray(bnd,dtype=np.int64)
        report.append([g[:,:,0].min(axis=0).tolist(),g[:,:,1].max(axis=0).tolist()])
    a=np.asarray(report)
    print("SLOPES",loc,a[:,0].min(axis=0),a[:,1].max(axis=0),flush=True)
    return report

ctx.prec=352
part=int(os.environ['SECTION'])
cfg,bases,zs=loaded();cf=exact_coefficients([],cfg,bases,zs)
L=[ex(x) for x in zs[0][1]];R=[ex(x) for x in zs[2][1]]
n=3*(25+len(L)+len(R)-2);m=4096
pts=[[(1,.522,.45),(1,.515,.44),(1,.530,.465)],[(0,.154,1.49),(0,.151,1.473),(0,.157,1.5)]][part]
print("DIM",n,pts,flush=True)
weights=[cardinals(i,L,R,n) for i in range(3)]
err=arb("0 +/- 1");DCT=transform(n);V=evaluate(n,m)
ans=[]
for v in pts:
    a=inspect(v)
    ans.append([v,a])
    print("ANCHOR",json.dumps(ans[-1]),flush=True)
np.savez("coupled-state.npz",loc=pts,n=n,m=m)
Path("coupled-report.json").write_text(json.dumps(ans)+'\n')
print("FINISHED_COUPLED",len(ans),hashlib.sha256(Path("coupled-state.npz").read_bytes()).hexdigest(),flush=True)
''',end="")
