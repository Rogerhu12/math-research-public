"""Upward-definite Gaussian area and capacity for a downward excursion of the actual Hu cap."""
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
import sys,json
import numpy as np

def module(path,k):
    s=spec_from_file_location(k,path);m=module_from_spec(s);s.loader.exec_module(m);return m
def integral(F,rad,c,n,na):
    # Beyond these knots the actual cap is a rigid copy of a radial graph whose upward angular II is nonpositive.
    breaks=sorted(set([rad.a,rad.b,.69,*rad.breaks,*np.linspace(rad.a,rad.b,21)]))
    breaks=[x for x in breaks if rad.a<=x<=rad.b];zz,ww=np.polynomial.legendre.leggauss(n)
    u=2*np.pi*(np.arange(na)+.349)/na;budget=np.zeros(4);peak=-1.;witness=None;minproj=1.;weights=[];stations=[]
    for lo,hi in zip(breaks[:-1],breaks[1:]):
        rr=(lo+hi)/2+(hi-lo)/2*zz
        if len(rr)==0:continue
        z=F.Fields(rad,rr,u,25,8).world(c,False);z[:,:,2]*=-1.;z[0,:,2]+=.315
        X,R,T,RR,RT,TT=z
        A=np.cross(R,T);norm=np.linalg.norm(A,axis=1);N=A/norm[:,None];minproj=min(minproj,N[:,2].min())
        II=np.array([(N*RR).sum(1),(N*RT).sum(1),(N*TT).sum(1)])
        sq=II[0]*II[2]-II[1]**2;kd=sq/norm
        W=np.repeat((hi-lo)/2*ww,na)*2*np.pi/na
        plus=(sq>0)&(II[0]>0);minus=(sq>0)&(II[0]<0)
        mass=np.where(plus,kd,0.);budget+=np.array([W@mass,W@np.where(minus,kd,0.),W@np.minimum(kd,0.),W@norm])
        j=np.argmax(mass)
        if mass[j]>peak:peak=mass[j];witness=[float(rr[j//na]),float(u[j%na]),float(mass[j]),float(N[j,2])]
        weights.extend((W*mass).tolist());stations.extend(np.c_[np.repeat(rr,na),np.tile(u,n)].tolist())
    floor=[.27,.278,0.]
    req=[float(2*np.pi*(1-1.06/np.hypot(1.06,.315-h))) for h in floor]
    P=budget[0];drop=None if P>=2*np.pi else 1.06*np.sqrt(1/(1-P/(2*np.pi))**2-1)
    indices=np.argsort(weights)[-16:]
    return dict(degree=n,angles=na,positive_definite_area=float(P),negative_definite_area=float(budget[1]),negative_K=float(budget[2]),
           surface_area_between_knots=float(budget[3]),minimum_oriented_projection=float(minproj),heights=floor,
           necessary_upward_areas=req,estimated_downward_excursion=None if drop is None else float(drop),
           positive_density_witness=witness,largest_weighted_cells=[[*stations[i],float(weights[i])] for i in indices])
def main(argv):
    fs,ps,cs,bs,ds,ch,initial,radial,out=map(Path,argv)
    F,P,C,B,D,H=[module(x,n) for x,n in zip((fs,ps,cs,bs,ds,ch),'FPCBDH')]
    rad=D.reference(F,P,C,B,radial);ref=next(initial.rglob('attained-chiral-hu-caps-and-the-full-registered-mean-metric.json'))
    c=np.load(ref.parent/('complete-chiral-hu-cap-and-metric-%02d.npz'%len(json.loads(ref.read_text())['records'])))['coefficient']
    out.mkdir(parents=True,exist_ok=True);rows=[]
    for n,m in ((7,101),(13,199),(21,309)):
        z=integral(H.instrument(F),rad,c,n,m);rows.append(z)
        print('UPWARD DEFINITE GAUSSIAN AREA ON THE ORIGINAL PHYSICAL CAP',z,flush=True)
        (out/'upward-definite-area-and-support-slope-demand-on-the-actual-hu-initial-disk.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main(sys.argv[1:])
