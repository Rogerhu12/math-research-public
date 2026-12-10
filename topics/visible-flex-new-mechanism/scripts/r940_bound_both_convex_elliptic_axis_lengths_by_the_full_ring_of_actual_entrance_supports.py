"""Use every retained tangent support plane to bound both convex symmetry meridians; vary the pole height and the actual centered radius in simultaneous interval bins."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np

def clip(poly, normal, bound):
    if len(poly) == 0:
        return poly
    ds=poly@normal-bound
    take=ds<=0
    if take.all():
        return poly
    if not take.any():
        return poly[:0]
    end=np.roll(poly,-1,axis=0)
    sd=np.roll(ds,-1)
    crosses=take!=np.roll(take,-1)
    # Emit the entering/leaving intersection in traversal order.
    keep=np.stack((take,crosses),axis=1)
    both=np.repeat(poly[:,None,:],2,axis=1)
    both[crosses,1]=poly[crosses]+(ds[crosses]/(ds[crosses]-sd[crosses]))[:,None]*(end[crosses]-poly[crosses])
    return both[keep]

def perimeter(P):
    if len(P)<2:
        return 0.
    return np.linalg.norm(P-np.roll(P,1,axis=0),axis=1).sum()

class Arc:
    def __init__(self,F,N,i,maxB,r,ncir,pad):
        self.r,self.pad=r,pad
        q=len(F)//4*i
        A,z=F[q,i],F[q,2]
        cs,sn=N[q,i],-N[q,2]
        norm=np.hypot(cs,sn);cs/=norm;sn/=norm
        beta=np.arctan2(sn,cs)
        self.z0=np.array([A-r*cs,z+r*sn]);self.theta=np.pi/2+beta
        dirs=np.arange(ncir)*2*np.pi/ncir+np.pi/ncir
        P=(maxB-r+pad)/np.cos(np.pi/ncir)*np.stack((np.cos(dirs),np.sin(dirs)),axis=1)
        P=clip(P,np.array([-1.,0.]),pad)
        P=clip(P,np.array([cs,-sn]),self.z0@np.array([cs,-sn])+pad)
        self.box=P.copy()
        w=N[:,[i,2]];lens=np.linalg.norm(w,axis=1)
        good=(lens>1e-8)&(np.arctan2(w[:,1],w[:,0])>-beta+1e-8)&(np.arctan2(w[:,1],w[:,0])<np.pi/2-1e-8)
        self.w=w[good];self.d=np.einsum('ij,ij->i',F,N)[good]-r*lens[good]+pad
        self.n=len(self.w);self.m=0
        for k in range(self.n):
            if len(P) and np.max(P@self.w[k])>self.d[k]:
                P=clip(P,self.w[k],self.d[k]);self.m+=1
        self.all=P
        self.rim_violation=np.max(self.w@self.z0-self.d,initial=-1e20)
        mask=self.w[:,1]>1e-10
        self.pole_max=r+np.min(self.d[mask]/self.w[mask,1],initial=1e100)
    def bounds(self,H0,H1,all_faces):
        zlo=H0-self.r
        zhi=H1-self.r
        start=self.z0
        low=self.r*self.theta+np.hypot(start[0],max(0,zlo-start[1]))
        if all_faces and (self.rim_violation>self.pad or H0>self.pole_max+self.pad):
            return low,-1e5
        P=self.all if all_faces else self.box
        P=clip(P,np.array([0.,1.]),zhi+self.pad)
        # The extremal arc lies on or above the chord. The lower height makes
        # that chord lower at every x>=0 up to x=start[0]. The meridian can
        # bulge to x>start[0]; there the upper height gives the weaker cut.
        d0=zlo-start[1];d1=zhi-start[1]
        n0=np.array([-d0,-start[0]])
        # One outward relaxed halfplane contains both endpoint-height cuts
        # even past the initial tangent's rightward bulge.
        xmax=max(start[0],np.max(P[:,0],initial=start[0]))
        slack=(d1-d0)*max(0,xmax-start[0])
        P=clip(P,n0,n0@start+slack+self.pad)
        high=self.r*self.theta+perimeter(P)-(low-self.r*self.theta)
        return low,high

def evaluate(F,N,Blo,Bhi,ncir,nh,pad):
    r=Blo/5
    arcs=[Arc(F,N,i,Bhi,r,ncir,pad) for i in range(2)]
    H0=max(a.z0[1]+r for a in arcs);grid=np.linspace(H0,Bhi,nh+1)
    def best(all_planes):
        rows=[]
        for v,w in zip(grid,grid[1:]):
            z=[a.bounds(v,w,all_planes) for a in arcs]
            gap=min(a[1] for a in z)-max(a[0] for a in z)
            rows.append((gap,v,w,z))
        return max(rows,key=lambda q:q[0])
    full,old=best(True),best(False)
    return dict(B=[Blo,Bhi],r_floor=r,full=full,unrestricted=old,rim_violation=[a.rim_violation for a in arcs],axis_planes=[a.n for a in arcs],active_cuts=[a.m for a in arcs])
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    s=json.loads(next(inp.rglob('stronger-elliptic-belt-and-global-meridian-budget.json')).read_text())
    actual={row['member']:row for row in json.loads(next(inp.rglob('true-meridian-arclengths-and-curvature-constrained-physical-support-controls.json')).read_text())['rows']}
    done=set();results=[]
    for name,sha in s['members']:
        fp=next(inp.rglob(name));assert hashlib.sha256(fp.read_bytes()).hexdigest()==sha
        data=np.load(fp);eps,mu,L,power,B0=data['parameters']
        if eps in done:continue
        done.add(eps);Y=data['world'];F=Y[:,2:5];v=Y[:,8:11]
        freq=np.fft.rfftfreq(len(F),1/len(F));fu=np.fft.irfft(np.fft.rfft(F,axis=0)*(1j*freq[:,None]),n=len(F),axis=0)
        N=np.cross(fu,v);N/=np.linalg.norm(N,axis=1)[:,None]
        blo=max(cfg['nominal_waist_A'],np.linalg.norm(F,axis=1).max()-cfg['pad']);bhi=cfg['nominal_witness']/.6+cfg['pad']
        pieces=np.linspace(blo,bhi,cfg['Bbins']+1)
        rows=[evaluate(F,N,p,q,cfg['circle'],cfg['Hbins'],cfg['pad']) for p,q in zip(pieces,pieces[1:])]
        best=max(rows,key=lambda k:k['full'][0]);old=max(rows,key=lambda k:k['unrestricted'][0])
        tan_cos=np.sqrt(max(0,1-N[0,0]**2));alpha=np.arccos(min(1.,tan_cos));rmin=blo/5
        opposite_chord_bound=2*(F[0,0]+rmin*(alpha-np.sin(alpha)))
        prices=[]
        if sha in actual:
            a=actual[sha]
            for state,dist in [('original',a['base_actual_lengths'][1]),('changed',a['fit']['result_length'][1])]:
                short=2*dist
                prices.append([state,opposite_chord_bound,short,(opposite_chord_bound**2-short**2)/(opposite_chord_bound**2+short**2)])
        row=dict(opposite_pair=prices,eps=eps,mu=mu,power=power,world_sha=sha,radius_range=[blo,bhi],worst_completion_gap=best['full'][0],best_full=best,old_best_gap=old['unrestricted'][0],radius_rows=rows);results.append(row)
        print(json.dumps({k:v for k,v in row.items() if k!='radius_rows'}),flush=True)
    (out/'all-terminal-plane-meridian-envelopes.json').write_text(json.dumps(results))
if __name__=='__main__':main()
