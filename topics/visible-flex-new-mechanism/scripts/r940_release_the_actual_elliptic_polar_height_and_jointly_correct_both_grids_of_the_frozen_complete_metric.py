"""Release the physical polar height and retain actual witness points on both periodic grids."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r940_move_the_full_elliptic_annulus_and_its_two_material_shears_at_one_fixed_curvature_and_flux_screened_metric import (
    Bank,Ellipse,Developed,ShoulderEnd,fixed_target,measurements,metrics,monotone
)
from r940_deform_two_complete_meridians_and_the_whole_nonplanar_annulus_between_an_elliptic_waist_and_a_round_pole import nearworld

MER=np.r_[np.arange(21),np.arange(23,29)]
HEIGHT=20

class Set:
    def __init__(self,E,S,P,old,cc,mm,s,u):
        ss,uu=np.meshgrid(s,u,indexing='ij')
        self.s,self.u=ss.ravel(),uu.ravel()
        parent=Bank(E,S,P,s,u,cc,mm)
        self.base=parent.eval(old).reshape(-1,6,3)
        del parent
        fine_count=2*(cc+4)-4
        fine=Bank(E,S,P,s,u,fine_count,mm)
        self.cols=[]
        base=nearworld(E,self.s,self.u,P)
        for j in MER:
            axis=0 if j<5 or j in (23,24) else 2 if j<10 or j in (25,26) else 1
            # Meridian variables 10..19 and H use vertical world coordinates.
            trial=P.copy();trial[j]+=1.
            self.cols.append((axis,nearworld(E,self.s,self.u,trial)[:,:,axis]-base[:,:,axis]))
        self.cols.extend((axis,col.reshape(-1,6)) for axis,col in fine.cols)
    def world(self,v):
        z=self.base.copy()
        for t,(ax,w) in zip(v,self.cols):
            if t:z[:,:,ax]+=t*w
        return z

class Collection:
    def __init__(self,sets):
        self.sets=sets
        self.s=np.concatenate([s.s for s in sets])
        self.u=np.concatenate([s.u for s in sets])
        self.cuts=np.cumsum([0]+[len(s.s) for s in sets])
    def world(self,v):return np.concatenate([s.world(v) for s in self.sets])
    def directions(self,ids):
        groups=[ids[(ids>=a)&(ids<b)]-a for a,b in zip(self.cuts,self.cuts[1:])]
        for k,(axis,_) in enumerate(self.sets[0].cols):
            yield axis,np.concatenate([s.cols[k][1][j] for s,j in zip(self.sets,groups)])

def samples(values,G,keep):
    ids=[];cell=np.minimum(9,(G.s*10).astype(int))*8+np.floor(G.u*4/np.pi).astype(int)%8
    groups=[np.flatnonzero(cell==i) for i in range(80)]
    for j in range(6):
        val=values[:,j];pieces=[g[np.argmax(val[g])] for g in groups if len(g)]
        for a,b in zip(G.cuts,G.cuts[1:]):
            tail=np.argpartition(val[a:b],-80)[-80:]+a
            pieces.extend(tail)
        ids.append(np.unique(np.r_[pieces,np.fromiter(keep[j],dtype=int)]))
    return ids

def proposal(G,W,V,ids,t,c,km,p,z,A,limit,trust,height):
    ix=np.unique(np.concatenate(ids));sub=[np.searchsorted(ix,a) for a in ids]
    def pick(v):return np.concatenate([v[g,k] for k,g in enumerate(sub)])
    w=W[ix];ss=G.s[ix];uu=G.u[ix];old=pick(V[ix]);h=1.e-6;cols=[]
    for axis,col in G.directions(ix):
        ww=w.copy();ww[:,:,axis]+=h*col
        cols.append((pick(measurements(ww,ss,uu,t,c,km,p,A))-old)/h)
    for j in range(len(p)):
        pp=p.copy();pp[j]+=h
        v=V[ix].copy();v[:,:2]=metrics(w,ss,uu,t,c,km,pp)
        cols.append((pick(v)-old)/h)
    J=np.stack(cols,axis=1)
    nw=len(z);nt=nw+len(p);nm=len(ids[0])+len(ids[1])
    rows=np.c_[J,np.r_[-np.ones(nm),np.zeros(len(old)-nm)],np.zeros(len(old))]
    # One bounded physical height epigraph targets the two-end obstruction at the actual fixed L.
    height_row=np.zeros(nt+2);height_row[HEIGHT]=1.;height_row[-1]=-1.
    rows=np.vstack([rows,height_row])
    rhs=np.r_[-old+np.concatenate([np.zeros(nm)]+[np.full(len(ids[k+2]),u) for k,u in enumerate(limit)]),3.33-height]
    step=np.r_[np.repeat(.095,len(MER)),np.repeat(.025,nw-len(MER)),np.repeat(.030,len(p)//2),np.repeat(.010,len(p)//2)]*trust
    step[HEIGHT]=.16*trust
    bounds=[(-w,w) for w in step]+[(0,None),(0,None)]
    out=linprog(np.r_[np.zeros(nt),1.,.65],A_ub=rows,b_ub=rhs,bounds=bounds,method='highs')
    if not out.success:raise ValueError('two-grid coupled physical cone '+out.message)
    return out.x[:nw],out.x[nw:nt],out.fun

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    sd,wd,td=[np.load(f,allow_pickle=False) for f in sys.argv[2:5]]
    out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    E=Ellipse(sd['shape']);S=ShoulderEnd(E,Developed(sd['meridian_arclength'],sd['angle'],sd['position_radial_jet']))
    P=wd['base_coefficients'];old=wd['physical_coefficients'];cc=int(wd['radial_count']);mm=int(wd['modes']);A=wd['A']
    km=wd['material_knots'];p=wd['shear_controls'].copy()
    t,c=fixed_target(td,E);knots=np.arange(2*(cc+4)+1)/(2*(cc+4))
    s0=np.unique(np.r_[knots,.04,.39,.63,.94,np.linspace(0,1,71)])
    s1=np.unique(np.r_[knots,.04,.39,.63,.94,(.317+np.arange(125))/125])
    G=Collection([Set(E,S,P,old,cc,mm,s0,np.arange(104)*2*np.pi/104),
                  Set(E,S,P,old,cc,mm,s1,(.271+np.arange(144))*2*np.pi/144)])
    z=np.zeros(len(G.sets[0].cols));initial_height=P[HEIGHT]
    def price(zz,pp):
        w=G.world(zz);v=measurements(w,G.s,G.u,t,c,km,pp,A)
        return w,v
    W,V=price(z,p);init=V.max(axis=0)
    if max(init[2:5])>=1 or init[5]>=0:raise ValueError('actual parent on the new banks')
    # Preserve a true focal reserve while the actual point diameter and full pullback are evaluated.
    limit=np.array([max(.9842,(1+max(init[2:4]))*.5)]*2+[max(.99999,(1+init[4])/2),max(-.024,.7*init[5])])
    done=0;records=[];trust=1.;keep=[set() for _ in range(6)]
    def record(a,pred):
        h=initial_height+z[HEIGHT]
        peaks=[V[i:j].max(axis=0).tolist() for i,j in zip(G.cuts,G.cuts[1:])]
        Pfinal=P.copy();Pfinal[MER]+=z[:len(MER)]
        rec=dict(steps=done,height=h,alpha=a,predicted=pred,measured_gram_focal_diameter_negative_support=peaks,
                 axis_marks_lower_distance=np.hypot(4.39-.95,h-.4-.95)+np.pi*.95/2,available_length=t.L+.08,
                 whole_chart_factors=monotone(km,p,t.vs))
        print('REAL_HEIGHT_AND_FULL_FIXED_METRIC',json.dumps(rec),flush=True);records.append(rec)
        np.savez_compressed(out/'actual-moving-polar-height-world-at-the-fixed-realized-radial-metric.npz',
              base_coefficients=Pfinal,coarse_physical=old,fine_physical=z[len(MER):],radial_count=cc,
              fine_radial_count=2*(cc+4)-4,modes=mm,D=9.5,A=A,material_knots=km,shear_controls=p)
        (out/'summary.json').write_text(json.dumps(records,indent=2))
    record(0.,0.)
    def merit(v,z):return float(v[:,:2].max())+.65*max(0.,initial_height+z[HEIGHT]-3.33)
    for it in range(cfg['iterations']):
        baseline=merit(V,z);ids=samples(V,G,keep)
        dz,dp,pred=proposal(G,W,V,ids,t,c,km,p,z,A,limit,trust,initial_height+z[HEIGHT])
        accepted=False
        for a in (1.,.6,.35,.2,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125,.0009765625):
            pp=p+a*dp;zz=z+a*dz
            if min(monotone(km,pp,t.vs))<=.10:continue
            tw,tv=price(zz,pp)
            if np.all(tv.max(axis=0)[2:]<=limit+1e-11) and merit(tv,zz)<baseline-2e-7:
                z=zz;p=pp;W=tw;V=tv;done+=1;accepted=True;record(a,pred);trust=min(1.,trust*1.22);break
            for k in range(6):
                keep[k].update(map(int,np.argpartition(tv[:,k],-4)[-4:]))
        if not accepted:
            trust*=.5
            if trust<.008:break
    # A separate bank is evaluated only once, on the actual final world and comparison.
    valid=Set(E,S,P,old,cc,mm,np.unique(np.r_[knots,.04,.39,.63,.94,(.119+np.arange(173))/173]),
              (.413+np.arange(192))*2*np.pi/192)
    independent=measurements(valid.world(z),valid.s,valid.u,t,c,km,p,A).max(axis=0)
    print('INDEPENDENT_HEIGHT_AND_FULL_FIXED_METRIC',json.dumps(independent.tolist()),flush=True)
    (out/'independent.json').write_text(json.dumps(independent.tolist()))
if __name__=='__main__':main()
