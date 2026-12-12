from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2162/full-band.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:10643]
print(prefix+r'''from fractions import Fraction as Rat
def jets(part):
    def encode(x):
        y=np.ldexp(x,bits)
        assert np.isfinite(y).all() and np.all(np.rint(y)==y)
        return np.frompyfunc(int,1,1)(y)
    bits=200
    R=1<<bits
    rx,rxx=encode(seam)
    X1=Rat(float(xk[-1]));R1=Rat(float(yk[-1]))
    assert X1>1 and R1>Rat(1,100)
    print("CHART",X1,R1,d,m,k,Do,Mo,Ko,flush=True)
    maxima=[[0]*4 for u in range(2)]
    order=np.arange(26,dtype=object)
    coef=[6+0*order,2*order,order**2+3,order*(11+order**2)]
    mask=np.arange(78)[part::3]
    for i in mask:
        for ch,(xs,jets) in enumerate([(xk,U0),(yk,V0)]):
            h=np.diff(encode(xs))[:,None,None]
            U=encode(jets[i//26,i%26])
            if ch==1:
                for j,allow in enumerate([(0,),(1,),(0,2)]):
                    assert all(not U[0,j,u].any() for u in range(26) if u not in allow)
            U*=R**2
            if ch==0:
                v=encode(V0[i//26,i%26,-1])
                U[-1,0]=v[0]*R**2;U[-1,1]=v[1]*rx*R
                U[-1,2]=v[2]*rx**2+v[1]*rxx*R
            a,b,c=U[:-1].transpose(1,0,2,3)
            e,f,g=U[1:].transpose(1,0,2,3)
            A=20*R**2*a;B=A+4*R*h*b;C=2*B-A+h*h*c
            F=20*R**2*e;E=F-4*R*h*f;D=2*E-F+h*h*g
            P=np.stack([A,B,C,D,E,F])
            H=np.full(len(h),20*R**5,dtype=object)
            for j in range(4):
                if j:
                    P=np.diff(P,axis=0)*((6-j)*R)
                    H*=h[:,0,0]
                if ch==1 and j!=3:continue
                Z=abs(P).max(axis=0).sum(axis=-1)
                for u in (range(4) if ch else [3-j]):
                    weights=coef[u] if ch else order**u
                    num=Z@weights;den=H*(6 if ch else 1)
                    bound=int(max((num+den-1)//den))
                    maxima[ch][u]=max(maxima[ch][u],bound)
        if i%9==part:print('ROW',i,maxima,flush=True)
    print("THIRD",part,maxima,flush=True)
    np.savez('coupled-state.npz',maxima=maxima)
    Path('coupled-report.json').write_text(json.dumps(maxima)+'\n')
    print('FINISHED_COUPLED',len(mask),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=="__main__":
    xk,yk,U0,V0,wt,seam=loadbody()
    jets(int(os.environ['SECTION']))
''',end="")
