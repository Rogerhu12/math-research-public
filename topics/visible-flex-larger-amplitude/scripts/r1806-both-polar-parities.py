"""Apply the exact R1806 source changes to R1802. HIGHER_POWER=0..3.
Pass --source to write the standalone producer to stdout instead of running it.
"""
import pathlib, sys
origin=pathlib.Path(__file__).with_name("r1802-develop-balanced-polar-heights.py")
lines=origin.read_text().split("\n")
for k,previous,actual in [[0,"\"\"\"Polar continuation on the balanced Jacobi inputs. Keep both imported","\"\"\"Odd and even polar corrections on the tilted Jacobi inputs. Keep both imported"],[12,"n,j,na,budget=(18,6,42,45) if i<2 else (30,9,64,62)","n,j,na,budget=(32,12,54,72) if i<2 else (39,16,70,76)"],[14,"end=7.;start=2.;dof=2*j+1","end=8.5;start=2.;dof=2*j+1"],[51,"        nu=2*np.arange(1,j+1)","        nu=np.arange(1,j+1)"],[85,"        weight=self.r/self.r[0]+.004","        weight=(self.r/self.r[0])**(1.65 if i<2 else 2.0)+2.e-8"],[115,"        boundary=np.r_[edges,np.arange(7.125,15.01,.125)]","        boundary=np.r_[edges,np.arange(end+.125,15.01,.125)]"],[158,"            test=((orig[0,...,0]-R.X[-1,:,0].mean())+1j*(orig[0,...,1]-R.X[-1,:,1].mean()))","            test=((orig[0,...,0]-R.X[0,-1,:,0].mean())+1j*(orig[0,...,1]-R.X[0,-1,:,1].mean()))"],[176,"devs=[Development(6,96),Development(10,144)]","devs=[Development(7,112),Development(11,176)]"],[180,"gen=np.random.default_rng(1802);vec=gen.normal(size=w.shape);vec/=np.linalg.norm(vec)","gen=np.random.default_rng(1806);vec=gen.normal(size=w.shape);vec/=np.linalg.norm(vec)"],[195,"            diag=np.maximum(1.e-9,H.diagonal())","            diag=np.maximum(1.e-20,H.diagonal())"],[198,"                dv/=max(1.,abs(dv).max()/.045)","                dv/=max(1.,abs(dv).max()/.11)"],[219,"file=\"balanced-polar-heights.npz\"","file=\"full-polar-harmonics.npz\""]]:
    if lines[k]!=previous:raise ValueError("R1802 source mismatch at line "+str(k+1))
    lines[k]=actual
source="\n".join(lines)
if __name__=="__main__" and "--source" in sys.argv:
    sys.stdout.write(source)
else:
    exec(compile(source,str(origin.with_name("full-polar-harmonics.py")),"exec"),globals())
