"""Compare the necessary curvature at every remaining material midpoint with
the certified time-dependent area envelope. Attribute loss to area versus
jet/box spread before subdividing, retaining per-piece and worst-cell data."""
from pathlib import Path
import json
import numpy as np
from flint import arb
from scipy.special import roots_legendre
from remaining_true_physical_diagnostics import principal,decodef
from continuous_rational_high_points import Piece
from positive_aligned_rational_pairs import World
from canonical_joint_normal import material
def jet_at(aa,bb,ee,uu):
    # The pointwise scale u has to act on the jet slots as a scalar.
    w=uu*(1+ee[:,0])/(1+uu*ee[:,0]);g=uu*(1-uu)/(1+uu*ee[:,0])**2
    wx=g*ee[:,1];wy=g*ee[:,2];dg=-2*uu*g/(1+uu*ee[:,0]);h=bb-aa;W=aa+w[:,None,None]*h
    W[:,1]+=wx[:,None]*h[:,0];W[:,2]+=wy[:,None]*h[:,0]
    W[:,3]+=2*wx[:,None]*h[:,1]+(g*ee[:,3]+dg*ee[:,1]**2)[:,None]*h[:,0]
    W[:,4]+=wx[:,None]*h[:,2]+wy[:,None]*h[:,1]+(g*ee[:,4]+dg*ee[:,1]*ee[:,2])[:,None]*h[:,0]
    W[:,5]+=2*wy[:,None]*h[:,2]+(g*ee[:,5]+dg*ee[:,2]**2)[:,None]*h[:,0];return W

def main():
 p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);f=World(p);n,m=f.shape
 aa=json.loads((p/'all_true_raw_area_bounds_on_the_208_unbowed_material_rational_pairs.json').read_text())
 kt=json.loads((p/'complete-tight-areas-of-the-incident-actual-rational-focal-knots.json').read_text())
 g=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
 A0=float(arb(g['initial_area'][0]).lower());cap=2.63241983/10
 floor=f.cap/10*np.sqrt(float(arb(aa['raw_area_range'][0]).lower())/float(arb(g['initial_area'][1]).upper()))
 boxes={};total=0
 with (p/'remaining-focal-cells-at-the-required-stationary-diameter.txt').open() as fh:
    for line in fh:
       row=line.split();assert len(row)==6
       row[4]=(row[4].replace('-','')+row[5].replace('-','')) or '-'
       i,r=decodef(row,n,m);boxes.setdefault(i,[]).append(r);total+=1
 assert total==448850
 # Independent numerical area, evaluated on a mesh finer than the knot grid.
 grid=material((139,157),.331);records=[]
 for i,l in sorted(boxes.items()):
    P=Piece(f,i//4,i%4,grid);bd=np.array(l)
    a,b=map(lambda j:float(arb(kt[str(j)][1]).upper()),(i,i+1))
    S=float(arb(aa['time_bounds'][i]['upper_time_quadratic_coefficient']).upper())
    maxima=[(-1.,[]) for _ in range(4)];nb=[0,0,0];worst={}
    for chunk in np.array_split(bd,1+len(bd)//5000):
       cen=chunk.mean(axis=2);u=cen[:,0];k,_=principal(jet_at(*P.fields(cen[:,1:]),u));lo,hi=chunk[:,0].T
       au=lambda x:a+x*(b-a)+S*x*(1-x)
       ur=np.clip(.5*(1+(b-a)/max(1e-300,S)),lo,hi)
       av=P.area(u);actual=k*cap*np.sqrt(av/A0);r0=k*np.maximum(floor,cap*np.sqrt(au(u)/A0))
       r1=k*np.maximum(floor,cap*np.sqrt(au(ur)/A0))
       nw=np.maximum(lo*(1-lo),hi*(1-hi));nw[(lo<=.5)&(hi>=.5)]=.25
       old=k*np.maximum(floor,cap*np.sqrt((np.maximum(a+lo*(b-a),a+hi*(b-a))+S*nw)/A0))
       sc=[actual,r0,r1,old]
       for j,v in enumerate(sc):
          ix=int(v.argmax())
          if v[ix]>maxima[j][0]:
             maxima[j]=(float(v[ix]),[cen[ix].tolist(),chunk[ix].tolist(),*[float(z[ix]) for z in sc],float(av[ix]),float(au(u[ix])),float(k[ix])])
       nb[0]+=int(np.sum(actual>=1));nb[1]+=int(np.sum(r0>=1));nb[2]+=int(np.sum(old>=1))
    records.append(dict(piece=i,count=len(l),area_fit_residual=P.area_check,above_one=nb,maxima=maxima,curvature_penalty=S))
 rr=dict(remaining=total,num_pieces=len(boxes),piece=records,counts=np.sum([r['above_one'] for r in records],axis=0).tolist())
 (out/'source_of_loss_in_the_remaining_actual_rational_curvature_enclosures.json').write_text(json.dumps(rr))
 print('actual-versus-certified-midpoint-focal',rr['remaining'],rr['num_pieces'],rr['counts'],flush=True)
 for j in range(4):
    r=max(records,key=lambda r:r['maxima'][j][0]);print('extremum',j,r['piece'],r['maxima'][j],flush=True)
if __name__=='__main__':main()
