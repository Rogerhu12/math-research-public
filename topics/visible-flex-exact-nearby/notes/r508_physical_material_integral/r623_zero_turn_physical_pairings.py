"""Signed primal/adjoint measurements of the original physical G1, 16eta and kappa on both wings."""
import argparse
import ctypes
import json
import math
from pathlib import Path
import numpy as np
from r607_south_conormal_witness import polynomial_radii
from r607_south_physical_dtn import digest
from r623_corrected_positive_row import quadrature,source_grid
from r623_remote_positive_trials import CAP,FACE,CUT
from r623_remote_positive_ports import PADS,CUT_ERROR
from r623_remote_equilibrated_residuals import read_trial,bound_coeff,analyse
from r623_remote_radial_bubbles import loop_rows,value
from r623_local_potential_witness import SPECS
from r623_zero_turn_observation_trials import Sources,TARGETS
from r623_zero_turn_observation_residual import tested
UP=1.0000001
TINY=1e-100
METRIC_CUT=.000034432437
REMOTE={'south':(.00002999759,'111f8d52300d327a946df806aa70007ce6e135efe31617865bfe3d3060192c0f'),
        'north':(.00003489798,'0d37c8f2cacd205e0d148ec69a1eaeb1584af8844c08c37cea7d10416f5bf862')}
INCIDENT={'south':.004608234,'north':.036499158}
LAM=math.sqrt(1+9*355**2)

class Primal:
    def __init__(self,side,local,models,geometry,base,extra):
        self.side,self.local,self.cached=side,local,None
        if local:
            if digest(extra)!=SPECS[side][1]:raise ValueError('wrong incident P4')
            with np.load(extra,allow_pickle=False) as f:
                self.coord=f['nodes'];self.radial=f['local'];self.modes=f['modes'];self.field=f['trial']
                if side=='north':self.field=self.field[:,:,:,8:9]
                if self.field.shape!=(len(self.coord)-1,len(self.radial),len(self.modes),1):
                    raise ValueError('wrong physical launch shape')
            ids=self.modes;self.count=int(ids[-1])+1
            self.root=np.zeros(self.count);self.root[355]=1/LAM
            if np.any(self.field[0,0]) or not np.array_equal(self.field[-1,-1,:,0],(ids==355).astype(float)):
                raise ValueError('fixed-turn or zero-support datum failed')
            self.nodes=self.coord if side=='south' else -self.coord[::-1]
            if abs(self.nodes[-1 if side=='south' else 0]-FACE[side])>3e-12:raise ValueError('unpriced turn gap')
            self.cut=np.zeros(self.count);self.energy=INCIDENT[side]/LAM
        else:
            side0,self.nodes,self.st,self.ct,self.field,self.root,self.cut,_,_=read_trial(models,base,geometry)
            if side!=side0 or digest(extra)!=REMOTE[side][1]:raise ValueError('wrong remote P2')
            with np.load(extra,allow_pickle=False) as b:
                if not np.array_equal(self.nodes,b['nodes']):raise ValueError('earlier field mesh')
                self.off=b['offsets'];self.bb=b['bubbles']
                if 'updatedField' in b:self.field=b['updatedField']
                if not np.array_equal(np.diff(self.off),np.maximum(self.ct[:-1],self.ct[1:])):
                    raise ValueError('bad radial bubbles')
            i=0 if side=='south' else len(self.ct)-1
            self.cut=self.field[self.st[i]:self.st[i+1]];i=len(self.ct)-1-i
            if not np.array_equal(self.root,self.field[self.st[i]:self.st[i+1]]):raise ValueError('inconsistent root')
            self.energy=REMOTE[side][0]

    def evaluate(self,l,r,x):
        if self.local and (l>=self.nodes[-1] or r<=self.nodes[0]):
            inpad=(self.side=='south' and l>=self.nodes[-1]) or (self.side=='north' and r<=self.nodes[0])
            if not inpad:return None
            f=np.broadcast_to(self.root,(len(x),len(self.root)));p=np.zeros_like(f)
            return f,p,abs(self.root),np.zeros_like(self.root),np.zeros_like(self.root),np.zeros_like(self.root)
        i=self.nodes.searchsorted(l,'right')-1;a,b=self.nodes[i:i+2];h=b-a
        if not a<=l<r<=b:raise ValueError('overlapping primal breakpoints')
        u=((l-a)+(r-l)*x)/h
        if self.local:
            sign=1 if self.side=='south' else -1;j=i if sign==1 else len(self.coord)-2-i
            # Evaluate north in its original x=-tau polynomial coordinate.
            if sign<0:u=((b-r)+(r-l)*(1-x))/h
            if self.cached!=j:
                co,er,ep=polynomial_radii(self.field[j],self.radial,h)
                self.poly=(co[:,:,0]/LAM,er[:,0]/LAM,ep[:,0]/LAM);self.cached=j
            C,eh,ep=self.poly;deg=np.arange(len(C))
            f=np.zeros((len(x),self.count));p=np.zeros_like(f)
            f[:,self.modes]=(u[:,None]**deg)@C
            p[:,self.modes]=sign*((u[:,None]**deg[:-1])@(deg[1:,None]*C[1:]))/h
            vmax=np.zeros(self.count);pmax=vmax.copy();fe=vmax.copy();pe=vmax.copy()
            fe[self.modes]=eh;pe[self.modes]=ep
            vmax[self.modes]=abs(C).sum(axis=0)+eh;pmax[self.modes]=(deg@abs(C))/h+ep
            return f,p,vmax*UP,pmax*UP,fe*UP,pe*UP
        n=max(self.ct[i],self.ct[i+1]);g=np.zeros((2,n))
        for j in range(2):g[j,:self.ct[i+j]]=self.field[self.st[i+j]:self.st[i+j+1]]
        bubble=self.bb[self.off[i]:self.off[i+1]];c=u[:,None]
        f=(1-c)*g[0]+c*g[1]+4*c*(1-c)*bubble
        p=(g[1]-g[0]+4*(1-2*c)*bubble)/h
        vmax=np.maximum(abs(g[0]),abs(g[1]))+abs(bubble);pmax=(abs(g[1]-g[0])+4*abs(bubble))/h
        fe=2e-12*vmax+TINY;pe=(5e-12*(abs(g[1])+abs(g[0])+4*abs(bubble))/h)+TINY
        return f,p,(vmax+fe)*UP,(pmax+pe)*UP,fe,pe

def measure(side,key,local,models,geometry,chosen,certfile,base,extra,library,out):
    lib=ctypes.CDLL(str(library.resolve()));z,zc,bank=tested(side,key,models,geometry,chosen,lib)
    src=Sources(models,side,geometry);pr=Primal(side,local,models,geometry,base,extra)
    rec=json.loads(certfile.read_text())
    if rec['trialSHA']!=digest(chosen) or rec['side']!=side or rec['key']!=key:raise ValueError('mismatched residual')
    x,w,_=quadrature();values=np.zeros(2);errors=np.zeros(3);steps=0
    opp=np.unique(np.r_[pr.nodes,src.breaks,FACE[side]+(-1 if side=='south' else 1)*.06249])
    for i,(a,b) in enumerate(zip(z.nodes,z.nodes[1:])):
        fft,k,m,H,Ha,up,_=z.get(i);z0,zt,za=up[:3]
        for l,r,j in loop_rows(bank,a,b,opp):
            d=pr.evaluate(l,r,x)
            if d is None:continue
            f,t,vmax,pmax,fe,pe=d;nv=f.shape[1];hz=3*np.arange(nv)
            v0=np.linalg.norm(vmax)*UP;vt=np.linalg.norm(pmax)*UP;va=np.linalg.norm(hz*vmax)*UP
            e0=np.linalg.norm(fe)*UP;et=np.linalg.norm(pe)*UP;ea=np.linalg.norm(hz*fe)*UP
            raw,_,grid=value(bank,j,l,r,x,fft);hdr=bank.rows[j][0]
            pp,aa,qq=source_grid(fft,H,Ha,a,b,l,r,x,grid,1)
            u=min(m,nv);p=analyse(fft,pp,u,False);v=analyse(fft,qq,u,False);ag=analyse(fft,aa,u,True)
            P,V,E=src.at(key,l,r,x,max(709,nv));fp,fv,_,tail,first,sourceMag=E
            Q=(P[:,:nv]*t+V[:,:nv]*f).sum(axis=1)
            A=(p*t[:,:u]+(v-ag*hz[:u])*f[:,:u]).sum(axis=1)
            dx=r-l;values+=dx*np.array([w@Q,w@A])
            near=max(abs(FACE[side]-l),abs(FACE[side]-r))+PADS[side]<.06249
            dd,ds,dg,dv=bound_coeff(raw,hdr,l,r,near,side,src.transfer)[0]
            errors[0]+=dx*(fp*vt+fv*v0+tail*np.linalg.norm(vmax[first:]))
            errors[1]+=dx*(dd*zt*vt+ds*(zt*va+za*vt)+dg*za*va+dv*z0*v0)
            cr=2*np.sum(abs(raw),axis=(1,2))*UP+TINY
            pr0,pa0,pv0=cr[0]*zt+cr[1]*za,cr[1]*zt+cr[2]*za,cr[3]*z0
            errors[2]+=dx*(et*pr0+ea*pa0+e0*pv0+(et+e0)*sourceMag
                +5e-10*(pr0*vt+pa0*va+pv0*v0+sourceMag*(vt+v0)))+TINY
            steps+=1
    n=min(len(zc),len(pr.cut));hz=3*np.arange(n)
    values[1]+=CAP[side]*np.dot(zc[:n]*hz,pr.cut[:n])
    if key=='mean':values[0]+=pr.cut[0]
    def halfnorm(c):
        return math.sqrt(np.dot(c*c,np.sqrt(1+(3*np.arange(len(c)))**2)))*UP
    cutfee=((CUT_ERROR[side]+2e-13)*halfnorm(zc)+(METRIC_CUT if side=='north' and key=='scaledMetric' else 0))*halfnorm(pr.cut)
    pad=PADS[side]*(188.511489 if key=='scaledMetric' else 66. if key=='frozenCurvature' else 0.)*np.linalg.norm(pr.root)*UP
    dual=rec['energyError']*pr.energy*UP
    center=values[0]-values[1];rad=(sum(errors)+cutfee+pad+dual+2e-12*sum(abs(values)))*UP+TINY
    result=dict(side=side,key=key,field='incident' if local else 'remote',signed=float(center),radius=float(rad),
                lower=float(center-rad-2e-13*abs(center)),upper=float(center+rad+2e-13*abs(center)),
                sourceCenter=float(values[0]),bilinearCenter=float(values[1]),sourceAndFormErrors=errors.tolist(),
                cut=float(cutfee),pad=float(pad),dualProduct=float(dual),adjointEnergy=rec['energyError'],
                primalEnergy=pr.energy,elements=steps,primalSHA=digest(extra),adjointSHA=digest(chosen))
    out.mkdir(exist_ok=True,parents=True);dest=out/(side+'-'+result['field']+'-'+key+'.json')
    dest.write_text(json.dumps(result,sort_keys=True)+'\n')
    print('ORIGINAL_PHYSICAL_WING_OBSERVATION',json.dumps(result,sort_keys=True),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('side',choices=('south','north'));p.add_argument('key',choices=TARGETS)
    p.add_argument('kind',choices=('incident','remote'))
    for n in ('models','geometry','chosen','certfile','base','extra','library','out'):p.add_argument(n,type=Path)
    v=vars(p.parse_args());v['local']=v.pop('kind')=='incident';measure(**v)
