from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2162/full-band.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:19472]
print(prefix+r'''        assert rel<1.e-10
        diag=np.maximum(H[0],1.e-6)
        H[0]+=mu*diag
        chol=cholesky_banded(H,lower=True,overwrite_ab=True,check_finite=False)
        def inv(z):return cho_solve_banded((chol,True),z,check_finite=False)
        s=inv(self.b)
        def project(x):return x-s*((self.b@x)/(self.b@s))
        return lambda r:project(inv(-self.adj(np.einsum('ijr,ijrhl->ijhl',r,V))))

def stats(r):
    a,b,c=r.transpose(2,0,1)
    z=.5*(abs(a+c)+np.hypot(a-c,np.sqrt(2)*b))
    ix=np.unravel_index(z.argmax(),z.shape)
    return [float(z.max()),float(np.sqrt(np.mean(dot(r,r)))),int(ix[0]),int(ix[1])]

def solve_path(A,B):
    O=A.O
    specs=[(2,1.,4.e-12),(2,1.,2.e-13),(3,.8,1.6e-13),(4,.59,2.5e-13),(6,.38,4.e-13),(9,.21,8.e-13)]
    z=np.zeros(A.n)
    for p,h,mu in specs:
        U=B+A.real(z)
        r,J=O.residual(U,True)
        w=dot(r,r);s=w.mean()+1.e-25
        beta=np.minimum(3.e3,(1.+w/s)**(.25*p-.5))
        solve=A.solve(J*beta[:,:,None,None,None],mu)
        y=solve(r*beta[:,:,None])
        d=A.real(y)
        linear=np.einsum('ijrhl,ijlh->ijr',J,d[:,:,1:3])
        q=O.residual(U+d)-r-linear
        u=solve(q*beta[:,:,None])
        del solve
        z+=h*y+h*h*u
    assert abs(z@A.b)<1.e-10
    return z,stats(O.residual(B+A.real(z)))
def phase_grid(k):
    ends=(0.,.25,.75,1.)
    v=[0.]
    for i,n in enumerate((16,24,16)):
        n*=2**k
        t=ends[i]+(ends[i+1]-ends[i])*.5*(1-np.cos(np.pi*np.arange(1,n+1)/n))
        t[-1]=ends[i+1]
        v.extend(t)
    return np.asarray(v)
arc_cfg=[(88,58,34),(124,79,46),(164,106,58)]
def sample_sections(k,part,count):
    start=time.monotonic()
    ts=phase_grid(k);cfg=arc_cfg[k]
    A=Band(cfg,new_grid(*cfg,4,.5))
    O=A.O
    items=[];ids=[];records=[]
    for j in range(part,len(ts),count):
        t=float(ts[j]);b=O.baseline(t)
        if t:
            z,r=solve_path(A,b)
        else:z,r=np.zeros(A.n),stats(O.residual(b))
        ids.append(j);items.append(z);records.append(r)
        print("ARC_STEP",k,j,t,*r[:2],time.monotonic()-start,flush=True)
        np.savez_compressed('coupled-state.npz',cfg=cfg,level=k,ts=ts,ids=ids,Z=items)
        Path('coupled-progress.json').write_text(json.dumps(records)+'\n')
    del A,O,b
    P=Band(cfg,new_grid(168,112,64,6,.311))
    O=P.O;out=[]
    for j,z in zip(ids,items):
        t=float(ts[j])
        b=O.baseline(t)
        note=O.inspect(b+P.real(z,True),b)
        note.update(t=t,j=j)
        print("ARC_PHYSICAL",json.dumps(note),flush=True)
        out.append(note)
    Path('coupled-report.json').write_text(json.dumps(dict(train=records,audit=out))+'\n')
    print('FINISHED_COUPLED',len(ids),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
if __name__=="__main__":
    j=int(os.environ["SECTION"])
    level=0 if j<2 else 1 if j<7 else 2
    start=[0,2,7][level];count=[2,5,13][level]
    sample_sections(level,j-start,count)
''',end="")
