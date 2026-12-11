from pathlib import Path
import subprocess,sys
source=subprocess.check_output([sys.executable,str(Path(__file__).resolve().parents[1]/"r2158/positive.py")]).decode()
for a,b in [('nw=6*K','nw=8*K'),('d<6 && n+d<N','d<8 && n+d<N'),('(((long)n*6+d)','(((long)n*8+d)'),('np.arange(6)[None,:]','np.arange(8)[None,:]'),('np.repeat(np.arange(self.N),6)','np.repeat(np.arange(self.N),8)'),('np.zeros((self.n,18*L))','np.zeros((self.n,24*L))'),('six subdiagonals','eight block diagonals including rim fill')]:
    assert source.count(a)==1
    source=source.replace(a,b)
marker='    print("RANGE",'
assert source.count(marker)==1
print(source.replace(marker,r'''    assert np.max(abs(ca-C[:,0]))<1.e-6
    assert np.max(abs(ray+proj[:,:,:,0]-a))<1.e-6
    assert abs(np.linalg.norm(a)**2-C[:,0]@xb-np.sum((a-ray)**2)-penalty@(xb**2)) < 1.e-5*np.linalg.norm(a)**2
'''+marker),end="")
