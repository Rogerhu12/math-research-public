"""Restore the actual full angular J12 bridge and constrain each original radial element."""
import argparse
import hashlib
import json
import time
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from scipy.interpolate import PPoly
from scipy.sparse.linalg import LinearOperator, lsmr

from r938_fit_the_full_J12_quartic_bridge_and_gnomonic_positive_disk import (
    Inlet, Meridian, clean, digest, dump, spectrum, development)
from r938_restore_the_returned_J12_cap_and_impose_every_hard_physical_rim_trace import (
    PositiveDisk, support_read)
from r938_continue_the_actual_J12_cap_on_a_quartic_cauchy_collar_and_a_complete_angular_bridge import (
    Data, Metric, cubic, waves, radial_nodes, localized)


class Profile:
    def __init__(self,inlet,old,x):
        self.inlet=inlet;self.mer=Meridian(inlet,old['bridge_length'])
        self.pctrl=x;self.d=self.mer.d

    def metric(self,t):
        return self.mer.fields(t/self.d,self.pctrl)


def restore(o,cfg):
    files={name:getattr(o,name) for name in cfg['hashes']}
    for name,file in files.items():
        if digest(file)!=cfg['hashes'][name]:
            raise ValueError('different input '+name)
    kcfg=json.loads(o.parent_config.read_bytes());old=json.loads(o.old_config.read_bytes())
    hcfg=json.loads(o.hard_config.read_bytes());parent=json.loads(o.parent_summary.read_bytes())
    if (parent['source_sha256']!=cfg['parent_source_sha256'] or parent['config_sha256']!=digest(o.parent_config)
          or parent['final_state']['sha256']!=digest(o.final) or parent['cauchy_state']['sha256']!=digest(o.collar)
          or parent['held_field_state']['sha256']!=digest(o.held)):
        raise ValueError('wrong official complete-bridge parent chain')
    inlet=Inlet(o.inlet,digest(o.inlet))
    data=Data.__new__(Data)
    with np.load(o.final,allow_pickle=False) as f,np.load(o.hard_final,allow_pickle=False) as hh:
        if str(f['source_parent'])!=str(hh['model_signature']) or not np.array_equal(f['disk_c'],hh['disk_c']):
            raise ValueError('returned polar disk does not match the original disk state')
        z=hh['parent_coefficients']; pc=f['pctrl']
        if not np.array_equal(z[-4:],pc):
            raise ValueError('returned meridians disagree')
        disk=PositiveDisk(old,z[old['radial_modes']*(1+old['angular_modes']):-4],hcfg)
        disk.c=f['disk_c'].copy()
        data.parent=Profile(inlet,old,pc.copy());data.inlet=inlet;data.d=data.parent.d
        data.metric=Metric(data.parent,kcfg['collar'],kcfg['metric_join'])
        data.j=kcfg['fine_modes'];data.k=2*np.arange(data.j+1);data.k[0]=1
        data.cfg=kcfg;data.collar=kcfg['collar'];data.knots=f['base_knots'].copy()
        data.base=PPoly(f['base_coef'].copy(),data.knots,axis=0)
        data.free_knots=f['free_knots'].copy();data.left=f['left'].copy();data.right=f['right'].copy()
        x=f['x'].copy();parent_signature=str(f['signature'])
    with np.load(o.collar,allow_pickle=False) as cc:
        if cc['l'].shape!=(99,193) or cc['t'][-1]!=data.collar:
            raise ValueError('wrong Cauchy prefix layout')
    nk=len(data.free_knots);vals=np.zeros((nk,2*nk-4));der=np.zeros_like(vals)
    vals[1:-1,:nk-2]=np.eye(nk-2)
    der[1:-1,nk-2:]=np.diag(2/(data.free_knots[2:]-data.free_knots[:-2]))
    data.free=cubic(data.free_knots,vals,der);data.nd=vals.shape[1]
    data.breaks=np.unique(np.r_[data.knots,data.free_knots,kcfg['pulse_start']])
    data.qx,data.qw=np.polynomial.legendre.leggauss(kcfg['gauss_order'])
    if x.shape!=(data.j+1,data.nd):
        raise ValueError('wrong recovered complete coefficient layout')
    return data,disk,x,parent,parent_signature


def spread(edges,weights):
    edges=np.asarray(edges)
    return (edges[:-1,None]+np.diff(edges)[:,None]*np.asarray(weights)).ravel()


def normalize_radial(t):
    h=np.diff(t);out=np.r_[h[0],h[:-1]+h[1:],h[-1]]/(2*(t[-1]-t[0]))
    return out


class Compact:
    """Factor the same Hermite-Codazzi Jacobian into five radial GEMMs and angular FFTs."""
    def __init__(self,data,t,count,shift):
        self.d=data;self.t=t=np.asarray(t);self.count=count;self.shift=shift
        if np.any(np.diff(t)<=0) or count<=2*data.j:
            raise ValueError('invalid radial or angular sampling')
        self.u=np.pi*(np.arange(count)+shift)/count
        self.phase=np.exp(2j*np.pi*shift*np.arange(data.j+1)/count)
        edges=np.unique(np.r_[data.breaks,t]);ix=np.searchsorted(edges,t)
        widths=np.diff(edges)
        # Chunk panel evaluation to avoid materializing all higher tensor derivatives on
        # the audit quadrature grid. Each cumulative matrix uses the same Gauss nodes.
        frows=[[],[],[],[],[]]
        for start in range(0,len(widths),40):
            stop=min(start+40,len(widths)); w=widths[start:stop]
            qq=((edges[start+1:stop+1]+edges[start:stop])[:,None]+w[:,None]*data.qx)/2
            weights=w[:,None]*data.qw/2;s=qq.ravel()
            pq,vq,aq=data.metric(s)
            hh=(pq*aq-vq*vq)/pq**2
            H=data.k[None,:]**2/pq[:,None]**2+hh[:,None]
            phi=localized(s,data.cfg['pulse_start'],data.d)[0]
            ps=phi[:,None]*H/(1+data.k[None,:]**2);H[:,0]=vq;ps[:,0]=phi*vq
            fq=data.free(np.maximum(s,data.collar))
            for rows,val in zip(frows,(fq*vq[:,None],fq/pq[:,None]**2,fq*hh[:,None],
                                        H*data.base(s),H*ps)):
                rows.append((val.reshape(len(w),len(data.qx),-1)*weights[:,:,None]).sum(axis=1))
        def cumulative(rows):
            inc=np.concatenate(rows);return np.concatenate([np.zeros_like(inc[:1]),np.cumsum(inc,axis=0)])
        f0,f1,f2,ib,ij=[cumulative(rows) for rows in frows]
        self.den=ij[-1]
        if self.den.min()<=1e-12:
            raise ArithmeticError('singular normalization moment')
        self.F0,self.F1,self.F2=f0[ix],f1[ix],f2[ix]
        self.norm=(data.k[:,None]**2*f1[-1]+f2[-1])/self.den[:,None]
        self.norm[0]=f0[-1]/self.den[0]
        self.p,self.v,self.acc,_,self.pulse,self.dpulse,b,db,self.q,self.dq=data.pieces(t)
        self.ij=ij[ix];self.g=self.v/self.p
        self.invk=1/(self.p[:,None]*data.k[None,:])
        p,v,_=data.metric(np.array(0.));P,V,_=data.metric(np.array(data.d))
        l,m,n=data.left;L,M,N=data.right
        D=p*l-v*p*m/(1j*data.k);DT=P*L-V*P*M/(1j*data.k)
        target=(DT-D)*data.k/1j;target[0]=P*L[0]-p*l[0]
        amp=(target-ib[-1])/self.den
        b=b+self.pulse*amp;db=db+self.dpulse*amp
        inte=ib[ix]+self.ij*amp
        lb=(D+1j*inte/data.k+(self.g[:,None]*b)/(1j*data.k))/self.p[:,None]
        mb=b/self.p[:,None]**2;nb=db*self.invk/1j
        lb[:,0]=(p*l[0]+inte[:,0])/self.p
        mb[:,0]=p*p*m[0]/self.p**2;nb[:,0]=b[:,0]
        self.base=(lb,mb,nb)

    def shape(self,x,include_base=True):
        k=self.d.k
        moment=(x*self.norm).sum(axis=1)
        b=self.q@x.T-self.pulse*moment
        db=self.dq@x.T-self.dpulse*moment
        total=(self.F1@x.T)*k[None,:]**2+self.F2@x.T-self.ij*moment
        total[:,0]=self.F0@x[0]-self.ij[:,0]*moment[0]
        l=(total-self.g[:,None]*b)*self.invk;m=-1j*b/self.p[:,None]**2;n=-db*self.invk
        l[:,0]=total[:,0]/self.p;m[:,0]=0;n[:,0]=b[:,0]
        z=[l,m,n]
        return [q+a for q,a in zip(z,self.base)] if include_base else z

    def fields(self,x):
        return [waves(a,self.count,self.shift) for a in self.shape(x)]

    def transpose(self,y):
        a,b,c=[(np.fft.rfft(v,axis=1)[:,:self.d.j+1]*np.conj(self.phase*ph)).real
               for v,ph in zip(y,(1.,-1j,1.))]
        ii=a*self.invk
        bb=-self.g[:,None]*ii+b/self.p[:,None]**2
        dd=-c*self.invk
        ii[:,0]=a[:,0]/self.p;bb[:,0]=c[:,0];dd[:,0]=0
        k=self.d.k
        radial=self.F1.T@(ii*k[None,:]**2)+self.F2.T@ii
        radial[:,0]=self.F0.T@ii[:,0]
        cost=-(self.pulse*bb+self.dpulse*dd+self.ij*ii).sum(axis=0)
        return (radial+self.q.T@bb+self.dq.T@dd).T+cost[:,None]*self.norm

    def max_column_scales(self):
        # Pay peak tensor size on every observed polynomial span, including thin spans.
        ans=np.empty_like(self.norm)
        for j,k in enumerate(self.d.k):
            b=self.q-self.pulse[:,j,None]*self.norm[j]
            db=self.dq-self.dpulse[:,j,None]*self.norm[j]
            I=((k*k*self.F1+self.F2) if j else self.F0)-self.ij[:,j,None]*self.norm[j]
            if j:
                l=(I-self.g[:,None]*b)*self.invk[:,j,None]
                m=b/self.p[:,None]**2;n=-db*self.invk[:,j,None]
            else:
                l=I/self.p[:,None];m=0*b;n=b
            ans[j]=1/np.maximum(.01,np.max(abs(l)+abs(m)+abs(n),axis=0))
        return ans

    def read(self,x,keep=False):
        coeff=self.shape(x);n=len(self.t);rms=np.empty(n);peak=np.empty(n);kap=np.empty(n)
        angles=np.empty(n,int); saved=[[],[],[]] if keep else None
        for a in range(0,n,48):
            b=min(a+48,n);l,m,v=[waves(f[a:b],self.count,self.shift) for f in coeff]
            e=l*v-m*m+self.acc[a:b,None]/self.p[a:b,None]
            lo,hi=spectrum(l,m,v)
            rms[a:b]=np.mean(e*e,axis=1)
            angles[a:b]=np.argmax(abs(e),axis=1);peak[a:b]=np.max(abs(e),axis=1)
            kap[a:b]=np.max(np.maximum(abs(lo),abs(hi)),axis=1)
            if keep:
                for h,f in zip(saved,(l,m,v)): h.append(f)
        where=np.argmax(peak);ik=np.argmax(kap);idx=np.searchsorted(self.d.free_knots,self.t,side='right')-1
        idx=np.clip(idx,0,len(self.d.free_knots)-2)
        ma=np.zeros(len(self.d.free_knots)-1);ka=np.zeros_like(ma)
        np.maximum.at(ma,idx,peak);np.maximum.at(ka,idx,kap)
        ans=dict(peak=float(peak[where]),peak_tu=[self.t[where],self.u[angles[where]]],
            rms_radial=np.sqrt(normalize_radial(self.t)@rms),rms_nodes=np.sqrt(rms.mean()),
            kappa=float(kap[ik]),kappa_t=self.t[ik],per_span_peak=ma,per_span_kappa=ka)
        return ans,([np.concatenate(q) for q in saved] if keep else None)

    def linear(self,x,scale,cfg):
        l,m,n=self.fields(x);e=l*n-m*m+self.acc[:,None]/self.p[:,None]
        lo,hi=spectrum(l,m,n);half=(hi-lo)/2
        sa=np.divide((l-n)/4,half,out=np.zeros_like(l),where=half>1e-12)
        sb=np.divide(m,half,out=np.zeros_like(m),where=half>1e-12)
        w=cfg['curvature_weight'];target=cfg['curvature_target']
        plus=w*(hi>target);minus=-w*(lo<-target)
        J=[[n,-2*m,l],[plus*(.5+sa),plus*sb,plus*(.5-sa)],
                        [minus*(.5-sa),-minus*sb,minus*(.5+sa)]]
        radial=normalize_radial(self.t)
        radial=.65*radial+.35/len(radial)
        fac=np.sqrt(radial[:,None]/self.count)*(1+np.minimum(4.,abs(e)))**.5
        wfield=np.sqrt(radial[:,None]/self.count)*cfg['tensor_trust']
        def raw(y):
            a,b,c=y;low,high=spectrum(a,b,c)
            return np.stack((a*c-b*b+self.acc[:,None]/self.p[:,None],w*np.maximum(high-target,0),
                             w*np.maximum(-low-target,0)))*fac
        r=raw((l,m,n));target_rhs=np.concatenate((r.ravel(),np.zeros(r.size)))
        def mat(z):
            f=[waves(a,self.count,self.shift) for a in self.shape(z.reshape(x.shape)*scale,False)]
            d=[sum(entry*v for entry,v in zip(row,f))*fac for row in J]
            return np.concatenate([g.ravel() for g in d+[v*wfield for v in f]])
        def adj(v):
            a,b=np.split(v,2);a=a.reshape(r.shape)*fac;b=b.reshape(r.shape)*wfield
            rows=[sum(J[i][k]*a[i] for i in range(3))+b[k] for k in range(3)]
            return (self.transpose(rows)*scale).ravel()
        return LinearOperator((target_rhs.size,x.size),matvec=mat,rmatvec=adj,dtype=float),target_rhs,raw

def small(row):
    return {k:v for k,v in row.items() if not k.startswith('per_span_')}


def merit(row):
    return float(row['rms_radial']+.07*row['peak']+.09*max(row['kappa']-3.2,0))


def photo(data,disk,x,out,config):
    nr,na,nd=config['physical_grid']
    ts=radial_nodes(data.d,data.collar,data.cfg['blend_end'],nr)
    # Include each free interval midpoint in the two physically independent developments.
    ts=np.unique(np.r_[ts,data.free_knots,spread(data.free_knots,[.5])])
    geom=Compact(data,ts,na//2,.5)
    l,m,n=[np.tile(v,(1,2)) for v in geom.fields(x)]
    u=2*np.pi*(np.arange(na)+.5)/na;rr=np.linspace(0,1,nd)
    dr=disk.evaluate(rr,u)
    b=dict(p=geom.p,v=geom.v,acc=geom.acc,l=l,m=m,n=n)
    prob=SimpleNamespace(b=SimpleNamespace(u=u,x=ts/data.d),mer=SimpleNamespace(d=data.d),
        disk=SimpleNamespace(r=rr),inlet=data.inlet,raw=lambda state:(b,dr))
    return development(prob,x,out),max(np.max(abs(q)) for q in spectrum(*dr))


def area_read(t,u,p,v,acc,fields):
    # Follow the original area identity on a complete 2pi period, not on one half circle.
    u=np.r_[u,u+np.pi]
    l,m,n=[np.tile(a,(1,2)) for a in fields]
    er=np.stack([np.cos(u),np.sin(u)],axis=1);et=np.stack([-np.sin(u),np.cos(u)],axis=1)
    cross=lambda a,b:a[...,0]*b[...,1]-a[...,1]*b[...,0]
    def zero_primitive(a):
        ac=np.fft.rfft(a,axis=1);k=np.arange(ac.shape[1]);ac[:,0]=0
        ac[:,1:]/=(1j*k[1:])[None,:,None]
        return np.fft.irfft(ac,n=len(u),axis=1)
    # Restrict temporaries to small radial blocks even on the high-resolution read.
    total=[];signed=[];err=[]
    for i in range(0,len(t),36):
        sl=slice(i,i+36)
        su=p[sl,None,None]*(l[sl,:,None]*et+v[sl,None,None]*m[sl,:,None]*er)
        V=zero_primitive(m[sl,:,None]*er)
        total.extend(np.pi*(cross(zero_primitive(su),su).mean(axis=1)+v[sl]**2))
        signed.extend(2*np.pi*(1+p[sl]*acc[sl]-v[sl]**2)*cross(V,su).mean(axis=1))
        err.extend(2*np.pi*p[sl]*v[sl]*(l[sl]*n[sl]-m[sl]**2+acc[sl,None]/p[sl,None]).mean(axis=1))
    w=normalize_radial(t)*(t[-1]-t[0]);sa=w@signed;ee=w@err
    return dict(area_end=[total[0],total[-1]],signed_shear=sa,gauss_work=ee,
                finite_quadrature_gap=total[-1]-total[0]-sa-ee)


def solve(o,cfg,report,push,ckpt):
    data,disk,xold,parent,parent_sig=restore(o,cfg)
    fk=data.free_knots;bk=data.breaks
    # Every changed Hermite span gets endpoint and interior work atoms. The guard uses
    # all true baseline/pulse/free breakpoints, with disjoint Gauss interior locations.
    train_t=np.unique(np.r_[bk,spread(fk,[.067,.25,.5,.75,.933])])
    ga=(1+np.polynomial.legendre.leggauss(cfg['guard_points'])[0])/2
    hold_t=np.unique(np.r_[bk,spread(bk,ga)])
    train=Compact(data,train_t,cfg['fit_angles'],.25)
    guard=Compact(data,hold_t,cfg['guard_angles'],.5)
    source_signature=hashlib.sha256((parent_sig+digest(o.final)+digest(o.config)).encode()).hexdigest()
    report['coverage']=dict(free_spans=len(fk)-1,all_spline_spans=len(bk)-1,
        fit_radial=len(train_t),guard_radial=len(hold_t),minimum_free_width=np.diff(fk).min(),
        held_interior_per_all_span=len(ga),fit_interior_per_free_span=5,
        fit_angles=train.count,guard_angles=guard.count)
    # Zero reconstruction checks use the existing actual H coefficients and position-free jets.
    with np.load(o.held,allow_pickle=False) as f:
        t=f['t']-data.inlet.t
        t[0]=0;t[-1]=data.d
        old=Compact(data,t,len(f['u']),.5)
        if str(f['signature'])!=parent_sig or not np.array_equal(f['x'],xold):
            raise ValueError('wrong saved held realization')
        restored=old.fields(xold)
        report['physical_tensor_restore_error']=[np.max(abs(z-f[n])) for z,n in zip(restored,('l','m','n'))]
        if max(report['physical_tensor_restore_error'])>2e-6:
            raise ArithmeticError('restored full Hermite field differs from the paid actual')
        del old, restored
    oread,_=guard.read(xold);zero=np.zeros_like(xold);zread,_=guard.read(zero)
    report['parent_full_span']=oread;report['unchanged_baseline_full_span']=zread
    push('restored',dict(parent=small(oread),zero=small(zread),coverage=report['coverage']))
    bad=(oread['per_span_peak']>np.maximum(1.7*zread['per_span_peak'],3.0))|(
          oread['per_span_kappa']>np.maximum(1.5*zread['per_span_kappa'],5.0))
    report['bad_original_free_spans']=np.flatnonzero(bad)
    best=zero.copy();current=zread
    report['recovery']=[]
    # The entire seven-step vector remains the source. Only implicated nodal value/slope
    # rows are locally attenuated; the true nonlocal Codazzi correction is re-evaluated.
    for pad in (0,1,2):
        affected=np.zeros(len(fk),bool)
        for i in np.flatnonzero(bad):
            affected[max(0,i-pad):min(len(affected),i+2+pad)]=True
        for loss in (1.,.88):
            retain=np.where(affected[1:-1],1-loss,1.0)
            for gain in (1.,.5):
                xx=xold*np.tile(retain,2)*gain
                row,_=guard.read(xx)
                report['recovery'].append(dict(pad=pad,loss=loss,gain=gain,**small(row)))
                if merit(row)<merit(current) and row['kappa']<=max(1.25*zread['kappa'],7.):
                    best=xx.copy();current=row
    if o.resume:
        if digest(o.resume)!=o.resume_sha256:
            raise ValueError('broken resume hash')
        with np.load(o.resume,allow_pickle=False) as f:
            if str(f['signature'])!=source_signature or f['x'].shape!=best.shape:
                raise ValueError('different continued problem')
            best=f['x'].copy()
        current,_=guard.read(best)
    report['selected_recovery']=dict(**small(current),retained_nonzero=int(np.count_nonzero(best)),
        source_nonzero=int(np.count_nonzero(xold)),norm_from_original=np.linalg.norm(best-xold))
    report['selected_state']=ckpt('restored-and-localized',best,source_signature)
    push('selected-recovery',report['selected_recovery'])
    scale=train.max_column_scales()
    op,r,raw=train.linear(best,scale,cfg)
    rng=np.random.default_rng(6332);z=rng.normal(size=best.size);z/=np.linalg.norm(z)
    y=rng.normal(size=op.shape[0]);y/=np.linalg.norm(y)
    jv=op@z;dv=scale*z.reshape(best.shape)
    h=2e-5
    dif=(raw(train.fields(best+h*dv))-raw(train.fields(best-h*dv))).ravel()/(2*h)
    report['jacobian']=dict(dot=abs(jv@y-z@op.rmatvec(y)),relative=
        np.linalg.norm(jv[:len(dif)]-dif)/max(1e-12,np.linalg.norm(dif)))
    if max(report['jacobian'].values())>2e-5:
        raise ArithmeticError('compact complete-grid derivative failed')
    del op,r,raw
    report['steps']=[]
    for i in range(cfg['steps']):
        op,r,raw=train.linear(best,scale,cfg);oldnorm=np.linalg.norm(r)
        ls=lsmr(op,-r,damp=cfg['damping'],atol=1e-7,btol=1e-7,maxiter=cfg['lsmr_iterations'])
        dx=scale*ls[0].reshape(best.shape)
        chosen=None;trials=[]
        for n in range(cfg['line_search']):
            h=2.**(-n);xx=best+h*dx;rt=np.linalg.norm(raw(train.fields(xx)))
            if rt>=oldnorm*(1-1e-8):
                trials.append([h,rt,None,None,None]);continue
            row,_=guard.read(xx)
            trials.append([h,rt,row['rms_radial'],row['peak'],row['kappa']])
            if (row['kappa']<=max(3.25,1.045*current['kappa']) and
                row['peak']<=max(.03,1.025*current['peak']) and merit(row)<merit(current)*(1-1e-7)):
                chosen=row;best=xx;break
        rec=dict(iteration=i,lsmr_flag=ls[1],lsmr_iters=ls[2],initial_loss=oldnorm,
                 trials=trials,accepted=chosen is not None)
        report['steps'].append(rec)
        if chosen is not None:
            current=chosen
        report['last_state']=ckpt('conforming-step-'+str(i),best,source_signature)
        push('step',rec)
        if chosen is None: break
        del op,raw,r
    # A third grid accepts no steps, includes all critical base breakpoints and exact ends.
    g2=(1+np.polynomial.legendre.leggauss(cfg['audit_points'])[0])/2
    audit_t=np.unique(np.r_[bk,spread(bk,g2)])
    del guard
    audit=Compact(data,audit_t,cfg['audit_angles'],.375)
    final,fields=audit.read(best,True)
    report['unseen_audit']=final
    sample0=waves(data.left,audit.count,audit.shift);sample1=waves(data.right,audit.count,audit.shift)
    report['seam_max']=[[np.max(abs(q[0]-p)) for q,p in zip(fields,sample0)],
                         [np.max(abs(q[-1]-p)) for q,p in zip(fields,sample1)]]
    report['area']=area_read(audit_t,audit.u,audit.p,audit.v,audit.acc,fields)
    report['final_state']=ckpt('complete-conforming-final',best,source_signature)
    # Physical control/root data are inherited from the fixed parent; only new x is needed.
    q=o.out/'audit-shape.npz'
    ss=audit.shape(best)
    np.savez_compressed(q,t=audit_t,u=audit.u,shape_x=best,signature=source_signature,
        radial_peak=final['per_span_peak'],radial_kappa=final['per_span_kappa'],
        # Compact co-rotating Fourier tensor stores every angle without huge dense stacks.
        l=ss[0],m=ss[1],n=ss[2])
    report['audit_fields']=dict(file=q.name,bytes=q.stat().st_size,sha256=digest(q))
    push('audit',dict(**small(final),area=report['area'],seam=report['seam_max']))
    del fields,train,audit,ss
    report['development'],kd=photo(data,disk,best,o.out,cfg)
    f=o.out/'registered-development.npz'
    report['world_state']=dict(file=f.name,bytes=f.stat().st_size,sha256=digest(f))
    report['physical_support']=support_read(f,max(kd,final['kappa']))
    report['status']='completed every-span recovery; see unseen audit, development and normal readings'
    report['scope']='All actual radius grids are finite. No smooth embedding, continuous interval curvature or common-metric solution is inferred.'


def main():
    parser=argparse.ArgumentParser()
    for name in ['config','parent-config','old-config','hard-config','parent-summary','final','collar','held','hard-final','inlet','out']:
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    o=parser.parse_args();o.out.mkdir(exist_ok=True,parents=True)
    cfg=json.loads(o.config.read_bytes());start=time.perf_counter_ns()
    report=dict(status='started',source_sha256=digest(Path(__file__)),config_sha256=digest(o.config),
        old_33_fit_repeated=0,old_24_fit_repeated=0,old_7_fits_repeated=0,old_cauchy_repeated=0,old_disk_solved=0)
    def push(stage,row):
        report['science_ns']=time.perf_counter_ns()-start;dump(o.out/'summary.json',report)
        print('GLOBAL_SPAN_STAGE',stage,json.dumps(clean(row),allow_nan=False,separators=(',',':')),flush=True)
    def ckpt(name,x,sig):
        f=o.out/(name+'.npz')
        np.savez_compressed(f,x=x,signature=sig,parent_final=digest(o.final))
        return dict(file=f.name,bytes=f.stat().st_size,sha256=digest(f))
    try:
        solve(o,cfg,report,push,ckpt)
        push('complete',report['physical_support'])
        print('GLOBAL_SPAN_RETURN',json.dumps(clean(report),allow_nan=False,separators=(',',':')),flush=True)
    except Exception as e:
        report.update(status='failed; prior checkpoints retained',error=repr(e));push('error',repr(e));raise


if __name__=='__main__':
    main()
