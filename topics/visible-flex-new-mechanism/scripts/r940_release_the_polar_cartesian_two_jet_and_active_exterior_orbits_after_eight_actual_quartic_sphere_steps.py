"""Restore the eight real world steps, release the polar Cartesian two-jet and exchange physical exterior contacts."""
import sys,json
from pathlib import Path
import numpy as np
from joined_material import member
from whole_ray_connector import Ring
from new_quartic_world import OldWorld,CompleteWorld
from outer_angular_physics import PositionShoulder,Design,grid,whole,direction


def cardinal(x):
    t=np.maximum(0.,1-x*x)
    return t**4,-8*x*t**3,-8*t**3+48*x*x*t**2


class Rich(Design):
    def __init__(self,old,sites):
        super().__init__(old);self.sites=sites;self.count+=6+len(sites)
    def evaluate(self,t,u):
        base=super().evaluate(t,u)
        B=np.zeros((6,len(u),6+len(self.sites)))
        if t>self.old.ring.w:
            r,dr,dd=self.old.radius(t);a=.49
            if 0<r<a:
                v=1-r*r/a**2;g=v**4;dg=-8*r*v**3/a**2;d2g=-8*v**3/a**2+48*r*r*v**2/a**4
                k=np.array([0,1,1,2,2,2]);fun=r**k*g
                df=k*r**(k-1)*g+r**k*dg
                ddf=k*(k-1)*r**(k-2)*g+2*k*r**(k-1)*dg+r**k*d2g
                one=np.ones_like(u);zero=np.zeros_like(u);c=np.cos(u);s=np.sin(u);cc=np.cos(2*u);ss=np.sin(2*u)
                Y=np.stack([one,c,s,cc,ss,one],axis=1)
                Yd=np.stack([zero,-s,c,-2*ss,2*cc,zero],axis=1)
                Ydd=np.stack([zero,-c,-s,-4*cc,-4*ss,zero],axis=1)
                B[:,:,:6]=np.stack((Y*fun,Yd*fun,Y*df*dr,Ydd*fun,Yd*df*dr,Y*(ddf*dr*dr+df*dd)))
        if len(self.sites):
            t0,u0,tw,uw=self.sites.T;u0=u0[None,:];uw=uw[None,:]
            dp=np.arctan2(np.sin(u[:,None]-u0),np.cos(u[:,None]-u0))/uw
            A,At,Att=cardinal((t-t0)/tw);C,Cu,Cuu=cardinal(dp)
            At/=tw;Att/=tw**2;Cu/=uw;Cuu/=uw**2
            B[:,:,6:]=np.stack((A*C,A*Cu,At*C,A*Cuu,At*Cu,Att*C))
        return np.concatenate((base,B),axis=2)


def contact_sites(rows,c,pole):
    entries=[[],[]]
    for row in rows:
        row.evaluate(c,True);n=len(row.V[-1])
        for k,field in enumerate((abs(row.V[-2]),row.V[-1])):
            z=field.max(axis=1)
            for i in np.argsort(z)[-18:]:
                t=row.t;dist=min(t-.43,pole-t)
                if dist<=.002:continue
                width=min(max(.055,.15*max(1.,t)),.77*dist)
                width_u=.30 if t<1.3 else .48
                entries[k].append((z[i],t,2*np.pi*i/n,width,width_u))
    points=[]
    for bank in entries:
        count=0
        for v,t,u,tw,uw in sorted(bank,reverse=True):
            if any(((t-ti)/(.7*max(wi,tw)))**2+(np.arctan2(np.sin(u-ui),np.cos(u-ui))/(.7*max(uw,au)))**2<1
                   for ti,ui,wi,au in points):continue
            points.append((t,u,tw,uw));count+=1
            if count==24:break
    return np.asarray(points)


def norms(work,D):
    size=np.zeros(D.count)
    for row in work:
        X,U,V,UU,UV,VV=row.F;P=row.B;G=np.einsum('aij,bij->iab',row.F[1:3],row.F[1:3]);iG=np.linalg.inv(G)
        for f2,y2,a,b in ((UU,P[3],0,0),(UV,P[4],0,1),(VV,P[5],1,1)):
            m=(iG@np.stack(((U*f2).sum(1),(V*f2).sum(1)),axis=1)[:,:,None])[:,:,0]
            cov=y2-m[:,0,None]*P[1]-m[:,1,None]*P[2]
            size=np.maximum(size,(abs(cov)*np.sqrt(iG[:,a,a]*iG[:,b,b])[:,None]).max(axis=0))
    return .26/np.maximum(size,.7)


def ranks(rows,c):
    vals=[row.evaluate(c,True) for row in rows]
    out={}
    for k,field in ((0,-2),(1,-1)):
        h=int(np.argmax([v[k] for v in vals]));row=rows[h];ar=abs(row.V[field])
        i,j=np.unravel_index(ar.argmax(),ar.shape)
        out['metric' if k==0 else 'focal']=[row.t,2*np.pi*i/len(ar),float(ar[i,j]),int(j)]
    return out


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(inp/str(cfg['parent_archive']),cfg['parent_member'])) as f:z={k:f[k] for k in f}
    with np.load(member(inp/str(cfg['eight_steps']),'actual-world-coefficients-on-the-quartic-shoulder-exterior-and-the-interior-cap.npz')) as f:
        parent=f['coefficients'];oldheld=f['held_values']
    base=Ring(z,inp,4096);base.initialize_chart(inp);old=OldWorld(base);S=CompleteWorld(old,PositionShoulder(inp/str(cfg['quartic_archive']),base),.43,.60,0.)
    crude=Design(old);earlier=grid(base,S,old,crude,128,109)
    recovered=whole(earlier,parent)
    if abs(recovered-oldheld).max()>2e-10:raise ArithmeticError(('raw eight-step recovery',recovered-oldheld))
    sites=contact_sites(earlier,parent,old.coord(0.));D=Rich(old,sites);del earlier
    c=np.zeros((D.count,3));c[:len(parent)]=parent
    work=grid(base,S,old,D,96,64);held=grid(base,S,old,D,256,144)
    scale=norms(work,D);hm=whole(held,c);initial=hm.copy()
    print('EIGHT_ORIGINAL_STEPS_RECOVERED_AND_INDEPENDENT_DENSER_FULL_CIRCLES_REPRICED',
          json.dumps(dict(old=recovered.tolist(),new=hm.tolist(),columns=c.size,localized_modes=len(sites),worst=ranks(held,c))),flush=True)
    threshold=9.55;hist=[];exchanges=0;attempt=0
    while len(hist)<cfg['iterations'] and exchanges<=5:
        attempt+=1;wm=whole(work,c,True);trials=[];feedback=set()
        for imp in (.65,1.4,4.,12.):
            dc=direction(work,c,wm,scale,imp)
            for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                nc=c+a*dc;v=whole(work,nc)
                if v[2]>=threshold or v[3]<.006:continue
                if v[0]<wm[0] and v[1]<wm[1]:
                    trials.append((0,v[0]/wm[0]+v[1]/wm[1],a,imp,nc));break
                if wm[1]>1.002 and v[1]<wm[1]-.0008 and v[0]<min(initial[0]+.003,wm[0]+.001):
                    trials.append((1,v[1],a,imp,nc));break
        accepted=False
        for priority,_,a,imp,nc in sorted(trials,key=lambda z:z[:2]):
            h=whole(held,nc,True)
            ok=(h[0]<hm[0]-1e-9 and h[1]<hm[1]-1e-9) if priority==0 else (
                hm[1]>1.002 and h[1]<hm[1]-.0003 and h[0]<min(initial[0]+.003,hm[0]+.001))
            if h[2]>=threshold or h[3]<.006 or not ok:
                for k in (-1,-2):feedback.update(np.argsort([abs(row.V[k]).max() for row in held])[-11:].tolist())
                continue
            c=nc;hm=h;accepted=True
            item=dict(step=8+len(hist)+1,priority=priority,alpha=a,weight=imp,held=h.tolist(),worst=ranks(held,c));hist.append(item)
            print('TRUE_NEW_WHOLE_SHAPE_AFTER_OPENING_THE_POLAR_JET_AND_THE_WORST_ORBITS',json.dumps(item),flush=True)
            np.savez_compressed(out/'actual-whole-quartic-polar-world-with-free-polar-jet-and-contact-coefficients.npz',coefficients=c,
                                sites=sites,scales=scale,held_values=h,parent_count=len(parent))
            break
        if accepted:continue
        if not feedback:
            whole(held,c,True)
            for k in (-1,-2):feedback.update(np.argsort([abs(row.V[k]).max() for row in held])[-14:].tolist())
        extra=[held[i] for i in sorted(feedback) if held[i] not in work]
        print('NEW_ACTUAL_CONTACTS_AT_THE_SAME_UNCHANGED_WORLD',attempt,len(extra),flush=True)
        if not extra:break
        work.extend(extra);exchanges+=1
    (out/'material-circles-and-physical-focal-after-free-polar-two-jet.json').write_text(json.dumps(dict(initial=initial.tolist(),steps=hist)))


if __name__=='__main__':main()
