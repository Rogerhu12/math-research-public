from pathlib import Path
import subprocess,sys
source=subprocess.check_output([sys.executable,str(Path(__file__).resolve().parents[1]/"r2154/band.py")]).decode()
for a,b in [('nw=6*K','nw=8*K'),('d<6 && n+d<N','d<8 && n+d<N'),('(((long)n*6+d)','(((long)n*8+d)'),('np.arange(6)[None,:]','np.arange(8)[None,:]'),('np.repeat(np.arange(self.N),6)','np.repeat(np.arange(self.N),8)'),('np.zeros((self.n,18*L))','np.zeros((self.n,24*L))'),('six subdiagonals','eight block diagonals including rim fill')]:
    assert source.count(a)==1
    source=source.replace(a,b)
print(source[:source.index("        diag=np.maximum(H[0],1.e-6)")]+r'''        from scipy.linalg.blas import dsbmv
        y=np.random.default_rng(842).standard_normal(self.n)
        field=self.real(y)
        w=np.einsum('ijrhl,ijlh->ijr',V,field[:,:,1:3])
        e=self.adj(np.einsum('ijr,ijrhl->ijhl',w,V))
        h=dsbmv(H.shape[0]-1,1.,H,y,lower=1)
        rel=np.linalg.norm(h-e)/np.linalg.norm(e)
        print("ASSEMBLY_ERROR",rel,flush=True)
        assert rel<1.e-10
'''+source[source.index("        diag=np.maximum(H[0],1.e-6)"):],end="")
