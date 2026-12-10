"""Price both true sides against the initial metric induced by the same positive graph mixture."""
import hashlib,json
from pathlib import Path
import numpy as np
from flint import arb,ctx

from returned_coordinate_hull_torus import Source,ID
from initial_material_disk_graph import InitialDisk,polar
from initial_hull_graph_fields import GraphFields
from joint_hull_graph_fit import Slice,fit
from full_normal_chord_prices import chords
from physical_conormal_world import focal
from finite_cylindrical_world_cones import spectrum
from joint_period_physical_torus_step import points,unique_rows,distances,report
from affine_conformal_rows import Periods

DEN=2**39
OUTPUT='the_full_torus_tensor_against_its_own_changed_initial_graph_mixture_and_signed_normal_feet.json'
COEFF='the_induced_initial_torus_graph_hull_coefficients_and_the_whole_physical_movie.npz'


class World:
    def __init__(self,A):
        self.A=A;self.p=A.peak.copy();self.r0=.2585
        if arb(str(A.A.A.Dlo))<=10*arb('.2585'):raise ArithmeticError('initial graph radius lacks its directed lower bound')
        self.initial=InitialDisk(lambda q:A.frame(0.,q,True),self.p)
        v=np.stack((np.cos(np.arange(4)*np.pi/4),np.sin(np.arange(4)*np.pi/4)),axis=1)
        self.M=[np.eye(2)+sign*.4*np.outer(d,d) for d in v for sign in (1.,-1.)]
        self.bound=[]
        other=np.linalg.norm((A.protected-self.p+.5)%1.-.5,axis=1)>0
        for t in (0.,1.):
            X=A.frame(t,np.vstack((self.p,A.protected)),True)[0];d=np.linalg.norm(X[1:][other]-X[0],axis=1)
            self.bound.append(np.inf if not len(d) else .45*d.min())

    def field(self,t,q,width,registered=True):
        c,T,n,N=self.A.frame(t,self.p[None,:],True);E,axis=polar(T[0],n[0])
        # Endpoint distances define the exact supports; intermediate weights need only be continuous.
        r=width*self.r0
        a=(1-t)**8;b=t**8
        radius=(1.-a-b)*r+a*min(r,self.bound[0])+b*min(r,self.bound[1])
        raw=self.A.frame(t,q,registered)
        return GraphFields(*raw,c[0],E,axis,self.initial,radius,self.M)


def blend(clock,tick,t):
    j=np.clip(np.searchsorted(clock,t,side='right')-1,0,len(clock)-2)
    u=(t-clock[j])/(clock[j+1]-clock[j]);return ((1-u)*tick[j]+u*tick[j+1])/DEN


def price(W,width,clock,bank,times,q,feet):
    initial=W.field(0.,q,width);G=[]
    for t in bank:
        u=initial.shape(t[0]/DEN)[1];G.append(u@u.swapaxes(1,2))
    vals=np.zeros((len(bank),5));sites=np.zeros((len(bank),5,3))
    for t in times:
        src=W.field(t,q,width);srcg=W.field(t,feet,width,False) if feet is not None else None
        for j,k in enumerate(bank):
            a=blend(clock,k,t);F,T,n,N=src.shape(a)
            ev=spectrum(T,G[j])[0];v=ev.max(0);ii=ev.argmax(0);ff,i=focal(T,N,limit=1);f=W.A.r*np.sqrt(ff[0]);p=q[i[0]]
            if srcg:
                F,T,n,N=srcg.shape(a);gf,i=focal(T,N,limit=1)
                if W.A.r*np.sqrt(gf[0])>f:f=W.A.r*np.sqrt(gf[0]);p=feet[i[0]]
                valp,kp=chords(F,n,W.A.r);qp=feet[kp[:,0]]
            else:valp=np.zeros(3);qp=np.zeros((2,2))
            values=np.r_[v,f,valp[:2]];xy=np.vstack((q[ii],p,qp))
            for m in np.flatnonzero(values>vals[j]):
                vals[j,m]=values[m];sites[j,m]=[t,*xy[m]]
    return vals,sites


def true_audit(W,width,bank,clock):
    q=np.vstack((W.p,W.p+np.array([.002,.001]),W.p+np.array([-.002,.001])))
    ans=[];h=2**-19
    for t in (0.,.473,1.):
        a=blend(clock,bank,t);raw=W.field(t,q,width)
        Y,U,n,N=raw.shape(a);ss=[]
        for k in range(2):
            e=np.eye(2)[k]*h;test=[]
            for sign in (-1,1):
                out=W.field(t,(q+sign*e)%1.,width).shape(a)
                test.append((out[0],out[2]))
            ss+=[float(abs((test[1][0]-test[0][0])/(2*h)-U[:,k]).max()),
                 float(abs((test[1][1]-test[0][1])/(2*h)-N[:,k]).max())]
        if max(ss)>.004:raise ArithmeticError(('true moving graph mixture or conormal derivative',t,ss))
        ans.append([t,ss])
    return ans


def main():
    ctx.prec=192;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    A=Source(p);W=World(A);clock=np.unique(np.r_[0.,1.,A.hot_times,A.clock[::4],A.ts[::16],(np.arange(23)+.412)/23])
    work=unique_rows(np.vstack((A.required[::14],A.hot,W.p[None,:],points((27,29),.377))))
    original=A.frame(0.,work,True)[1];target=original@original.swapaxes(1,2)
    wt=np.unique(np.r_[clock,A.ts[::6],(np.arange(43)+.841)/43])
    widths=(.2,.52);banks=[];records=[];rough=[]
    hwork=unique_rows(np.vstack((work,A.required[::6],points((37,41),.633))))
    for width in widths:
        ss=[Slice(W.field(t,work,width),target,A.r) for t in wt]
        rows=[np.zeros((len(clock),len(W.M)))];info=[]
        for epsilon in (.84,.80):
            x,m=fit(wt,clock,ss,epsilon);info.append(m)
            if x is not None:
                x=np.maximum(0.,x)
                x=x/np.maximum(1.,x.sum(1)/.095)[:,None]
                for a in (1.,.5,.25):rows.append(a*x)
        ticks=np.floor(np.stack(rows)*DEN).astype(np.int64)
        _,inds=np.unique(ticks.reshape(len(ticks),-1),axis=0,return_index=True)
        ticks=ticks[np.sort(inds)]
        if ticks.min()<0 or ticks.sum(2).max()>.095*DEN:raise ArithmeticError('hull weight budget violated')
        banks.append(ticks);records.append(info);rough.append(price(W,width,clock,ticks,wt,hwork,None))
    q=unique_rows(np.vstack((hwork,A.required,*[ww.reshape(-1,3)[:,1:] for _,ww in rough],points((51,53),.293))))
    tt=np.unique(np.r_[wt,A.ts,A.clock,(clock[1:]+clock[:-1])/2,(np.arange(89)+.663)/89])
    fg=unique_rows(np.vstack((A.hot,A.A.A.g['BG'].x[::4],points((39,43),.589))))
    q=unique_rows(np.vstack((q,fg)))
    base,ww=price(W,widths[0],clock,banks[0][:1],tt,q,fg)
    budget=max(base[0,:2]);best=None;measured=[]
    for j,(width,bank,(values,_)) in enumerate(zip(widths,banks,rough)):
        ids=[i for i in range(1,len(bank)) if max(values[i,:2])<budget and values[i,2]<1.]
        if not ids:measured.append(dict(ids=[],values=[],sites=[]));continue
        pv,sw=price(W,width,clock,bank[ids],tt,q,fg);measured.append(dict(ids=ids,values=pv.tolist(),sites=sw.tolist()))
        for ii,ix in enumerate(ids):
            value=max(pv[ii,:2])
            if value<budget and max(pv[ii,2:])<1. and (best is None or best[0]>value):best=(value,j,ix)
    j=best[1] if best else 0;ix=best[2] if best else 0;width=widths[j];bank=banks[j][ix];rmax=arb(str(width))*arb('.2585')
    # With |M|<=1.4 and width<=.52, the exact graph slope gives |P-x|<3.05R and |dV|<9.15.
    end=sum(arb(int(z))/DEN for z in bank[0])+sum(arb(int(z))/DEN for z in bank[-1])
    loss=(arb('3.05')*rmax*end).upper();image=(A.image-loss).lower()
    if image<=0:raise ArithmeticError('diameter-preserving initial variation lost unmarked reserve')
    hq=points((31,35));ph=[]
    for t in wt:
        obj=W.field(t,hq,width,False);ph.append([Periods(obj.raw[1].reshape(31,35,2,3)),Periods(obj.shape(blend(clock,bank,t))[1].reshape(31,35,2,3))])
    integrals=[]
    for k in (0,1):
        H0=ph[0][k].H;area=ph[0][k].density.mean()
        integrals.append([max(distances(v[k].H[None],H0)[0] for v in ph),max(abs(np.log(v[k].density.mean()/area)) for v in ph)])
    audits=true_audit(W,width,bank if ix else banks[j][-1],clock)
    sha=hashlib.sha256(A.world.encode()+W.p.tobytes()+np.asarray([width]).tobytes()+clock.tobytes()+bank.tobytes()).hexdigest() if ix else A.world
    data=dict(parent=ID,source=A.world,new_world=sha,selection=[j,ix],source_diameter_upper=str(A.D),marks=list(map(str,A.mark)),
              absolute_image_lower=str(image),endpoint_motion_loss=str(loss),grid=[len(tt),len(q),len(fg)],
              base=base[0].tolist(),working=[a.tolist() for a,_ in rough],retained=measured,integrals=integrals,models=records,jet_audits=audits)
    report(out,OUTPUT,data)
    np.savez_compressed(out/COEFF,clock=clock,widths=widths,selected=np.array([j,ix]),denominator=DEN,anchor=W.p,**{'bank'+str(k):b for k,b in enumerate(banks)})
    print('the initial convex-hull graph mixture against its own induced metric',dict(selection=[j,ix],peak=best,base=data['base'],
              grid=data['grid'],marks=data['marks'],image=str(image),integrals=integrals,held=measured),flush=True)


if __name__=='__main__':main()
