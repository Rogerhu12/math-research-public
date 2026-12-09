"""Test arbitrary marking changes at the endpoints of the newly completed
208-piece thick rational torus. Recover Dirichlet trial forms from the
actual endpoint splines and integrate them with outward error on every cell.
Also locate the moving Hodge load on the physically distinct parallel body."""
from fractions import Fraction as F
from pathlib import Path
import json,subprocess
import numpy as np
from scipy.ndimage import spline_filter
from flint import arb,ctx
import spline
from directed_hodge import SOURCE
from geometry import Basis
from harm_world import Periods
from compact_world_parallel_repair import covariant,bump
from constant_area_parallel_repair import Shape,scalar_jets
from positive_product_common_tensor import unpack
from scipy.interpolate import PchipInterpolator
def matrix(row):
 z=[arb(float(s)) for s in row];v=[z[2*i].union(z[2*i+1]) for i in range(3)]
 return np.array([[v[0],v[1]],[v[1],v[2]]],object)
def val(M,u,v):
 return u*u*M[0,0]+2*u*v*M[0,1]+v*v*M[1,1]
def receipt(M):
 det=[z[0,0]*z[1,1]-z[0,1]**2 for z in M];cap=arb(6)/5
 tr=M[1][0,0]+M[1][1,1];lims=[int(float((cap*tr*M[0][j,j]).sqrt().upper()))+1 for j in (0,1)]
 v=[[(a,b) for a in range(-z,z+1) for b in range(-z,z+1)] for z in lims];worst=cap.lower();bestI=0;members=0
 dirs=[(i,j) for i in range(0,24) for j in range(-23,24) if np.gcd(i,abs(j))==1]
 results=[]
 for a,b in v[0]:
    if (a*a+b*b)>cap*tr*M[0][0,0]:continue
    for c,d in v[1]:
        if abs(a*d-b*c)!=1 or (c*c+d*d)>cap*tr*M[0][1,1]:continue
        best=arb(0);who=None
        for i,j in dirs:
            r0=val(M[0],i,j);r1=val(M[1],a*i+c*j,b*i+d*j)
            if not r0>0 or not r1>0:continue
            for k,rat in enumerate([r1/(det[1]*r0),r0/(det[0]*r1)]):
                if rat.lower()>best:best=rat.lower();who=[i,j,k]
        worst=min(worst,best);members+=1
        if (a,b,c,d)==(1,0,0,1):bestI=best
        results.append(dict(columns=[a,b,c,d],ratio_lower=str(best),direction=who))
 if not bestI or not members:raise RuntimeError('unexamined marking')
 return dict(all_markings=len(results),ordinary_epsilon_lower=str(((worst-1)/(worst+1)).lower()),
    identity_ordinary_lower=str(((bestI-1)/(bestI+1)).lower()),min_ratio=str(worst),witnesses=results)
def periodic(qf,n,m):
 p=Periods(qf.reshape(n,m,2,3));q=np.stack(np.meshgrid(np.arange(n)/n+.125,np.arange(m)/m,indexing='ij'),axis=-1)
 r=p.U-q;h=np.zeros((n,m,3));h[:,:,:2]=np.stack([spline_filter(r[:,:,j],order=5,mode='grid-wrap') for j in (0,1)],axis=-1)
 return p.H,h,p.stats
def contrast(A,B):
 q=np.linalg.inv(np.linalg.cholesky(B));s=np.linalg.eigvalsh(q@A@q.T);return float(max(abs(np.log(s))))
def main():
 p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);ctx.prec=176
 k=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz');den=int(k['denominator'])
 C=k['controls'][[0,-1]];n,m=C.shape[1:3];q=np.indices((n,m)).reshape(2,-1).T/np.array([n,m]);b=Basis(q,n,m,1);CC=C.astype(float)/den
 curves=[];eu=[]
 for c in CC:
    T=b.jets(c)[:,1:3];H,U,st=periodic(T,n,m);curves.append(U);eu.append(dict(matrix=H.tolist(),solver=st))
 np.array(curves,dtype='float64').tofile(out/'registered-chart-spline-sites.bin');CC.tofile(out/'world-time-spline-sites.bin')
 base=spline.CPP.replace('constexpr int n=81,m=73;',f'constexpr int n={n},m={m};').replace('int main(int argc,char**argv){','int old_entry(int argc,char**argv){')
 src=SOURCE.replace('q*64','q');Path('true-raw-endpoint-hodge.cpp').write_text(base+src)
 subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','true-raw-endpoint-hodge.cpp','-o','hodge-end'],check=True);subprocess.run(['./hodge-end'],check=True)
 for name in ('registered-chart-spline-sites.bin','world-time-spline-sites.bin'):(out/name).unlink()
 M=[matrix(row.split()[2:8]) for row in (out/'actual-directed-endpoint-marked-energies.txt').read_text().splitlines() if row.startswith('phase ')]
 if len(M)!=2:raise ArithmeticError('both endpoint energy certificates')
 gl=receipt(M);ans=dict(endpoint_numeric=eu,trial_matrices=[[[str(u) for u in row] for row in z] for z in M],**gl)
 (out/'global-marking-gate-for-the-fully-thick-208-piece-torus.json').write_text(json.dumps(ans))
 print('all-marking-gate-original-208-true', {k:v for k,v in ans.items() if k!='witnesses'},flush=True)
 # World-only response across phases on a new, distinct body. A positive
 # material chart and any common scalar normalization leave H unchanged.
 c=np.load(p/'time_localized_ambient_second_jet_controls_on_the_actual_area_normalized_parallel_torus.npz')
 f=Shape(p);f.setup({'control':c['reference']});f.measure(0.);spec=unpack(c['spec']);interp=PchipInterpolator(c['time'],c['offset'])
 ts=np.unique(np.r_[np.arange(49)/48, c['held'][::21,1,0],1.]);hm=[]
 for n,m in ((37,45),(55,63)):
    q=np.indices((n,m)).reshape(2,-1).T/np.array([n,m]);outdata=[]
    for t in ts:
        W=covariant(f,t,q,float(interp(t)));T=W[:,1:3].copy()
        for cc,(ct,h,x,v,d,kind,r) in zip(c['control'],spec):
            a=cc*bump(t,ct,h)
            if a==0:continue
            ii=np.flatnonzero(np.sum((W[:,0]-x)**2,axis=1)<r*r)
            if len(ii):T[ii]+=a*scalar_jets(W[ii],kind,x,v,r)[:,1:3,None]*d
        z=Periods(T.reshape(n,m,2,3));outdata.append(z.H)
    hm.append(np.array(outdata))
 v=hm[-1];ds=np.array([[contrast(a,b) for b in v] for a in v]);idx=np.unravel_index(ds.argmax(),ds.shape)
 np.savez_compressed(out/'true_harmonic_period_peaks_of_the_compactly_repaired_parallel_world.npz',time=ts,matrices=hm,largest_time_indices=idx)
 print('separate-compact-world-two-harmonic-periods',len(ts),ts[list(idx)],ds[idx],contrast(v[0],v[-1]),np.max(abs(hm[1]-hm[0])),flush=True)
if __name__=='__main__':main()
