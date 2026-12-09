"""A Dirichlet Green estimate for the complete R618 physical pressure in the positive collars."""
import argparse
import gzip
import io
import json
from pathlib import Path
import zipfile

import numpy as np

from material_terminal_all_radial_recovery import (
    STEP_ETA,STEP_KAPPA,UP,flux_recover,unconditioned_traces)
from material_terminal_cut_adjoint_prices import first,load_tube,tube
from material_terminal_layered_cell_cover import blob
from material_terminal_paired_cell_complement import derivative,transforms
from material_terminal_positive_cell_energies import J,M,TRIAL


N=1062
LAMBDA=8.63
SQ=np.sqrt(709)*1.000001
U=(.000026409929,.000145159659)
CUTC=(.000712,.000128)
MEANS=(2.053070e-12,4.225790e-12)
CLOCK=np.finfo(float).eps
PAY=1.000002

def bounds(z,which):
    # An upper bound of the norm of the frozen median is inflated twice.
    c=np.asarray(z['C'])[which]
    radius=(c[2]/3+max(1e-12,2e-6*c[1]))*PAY
    return c[1],radius

def kernels(n,lo,hi,sl,sr,L):
    # t varies in [lo,hi], s in [sl,sr], with physical endpoints 0 and L.
    # Eqs use 1-exp(-u) in the noncancelling expm1 form.
    den=-np.expm1(-2*n*L)
    dist=np.maximum(0.,np.maximum(sl-hi,lo-sr))
    factor=np.exp(-n*dist)/(2*den)
    both=(1+np.exp(-2*n*np.minimum(lo,sl)))*(1+np.exp(-2*n*(L-np.maximum(hi,sr))))
    k=n*factor*both
    right=(1+np.exp(-2*n*lo))*(-np.expm1(-2*n*(L-sl)))
    left=(-np.expm1(-2*n*sr))*(1+np.exp(-2*n*(L-hi)))
    g=factor*np.maximum(np.where(sr>=lo,right,0),np.where(sl<=hi,left,0))
    return np.minimum(k,n/np.tanh(n*L))*PAY+1e-295,np.minimum(g,1.)*PAY+1e-295

def test_weight(v,r0,r1,k):
    # This Cauchy inequality applies to the same field on one complete time cell.
    # The first kernel entry corresponds to the constant Fourier coefficient.
    best=np.sqrt(np.sum((v*J**k)**2/M))*r0
    if r0<=0:return 0.
    if r1>0:
        for frac in (.1,.5,.9,1.):
            den=(1-frac)+frac*(J*r0/r1)**2
            if k==0 and frac==1:continue
            active=np.arange(355)>0 if k else np.full(355,True)
            terms=(v[active]*J[active]**k)**2/(M[active]*den[active])
            best=min(best,r0*np.sqrt(terms.sum()))
    return best*PAY+1e-100

def endpoint(v,l2,side):
    # l2[d] is an independent real height/angle/second-angle mean-square root.
    # At a physical cut the R484 positive-frequency sum also bounds all signs.
    val=test_weight(v,l2[0],l2[1],0)
    n=J[1:]
    val=min(val,v[0]*l2[0]+np.sqrt(np.sum((v[1:]/n**2)**2/M[1:]))*l2[2])
    if side is not None:
        val=min(val,v[0]*MEANS[side]+CUTC[side]*U[side]*
            np.max(v[1:]/(1.01**np.arange(1,355)*n*(n-1.003))))
    return val*PAY

def inputs(root,extra=None,outer_radius=2.4):
    cover=np.load(first(root,'physical-material-jet-cover.npz'),allow_pickle=False)
    geom=json.loads(gzip.decompress(first(root,'full-material-coefficient-budgets.json.gz').read_bytes()))
    nodes=np.array(geom['nodes']);rows=geom['rows']
    if not np.array_equal(cover['nodes'],nodes):raise ValueError('different two-graph clock')
    with np.load(first(root,'true-positive-cell-energy.npz'),allow_pickle=False) as en:
        if not np.array_equal(en['nodes'],nodes):raise ValueError('different positive-field clock')
        energy=en['energy'].copy();pressure=en['pressure'].copy();lower=en['coefficients'][:,0]
    with np.load(first(root,'actual-seven-shape-trial.npz'),allow_pickle=False) as f:
        if not np.array_equal(f['nodes'],nodes):raise ValueError('different trial clock')
        trial=f['l2']
    formed=np.full((4119,8),np.inf);formed[cover['indices']]=cover['physical'][:,0,:]
    if extra is not None:extra(formed,nodes)
    ids=np.flatnonzero((formed.max(axis=1)>=.001)&np.isfinite(formed[:,0]))
    ids=np.array([i for i in ids if nodes[i+1]<=outer_radius or nodes[-1]-nodes[i]<=outer_radius],dtype=int)
    h=np.diff(nodes);fallback,mean,edges=unconditioned_traces(nodes)
    energy=(energy+TRIAL*np.array([1,N]))*PAY
    useful=np.zeros(4119,bool)
    for i in ids:useful[max(0,i-65):min(4119,i+66)]=True
    ledger=json.loads((root/'cover/coverage.json').read_text());partition=json.loads((root/'map/intersections.json').read_text())
    cache=root/'observations';cache.mkdir(exist_ok=True)
    trans=transforms();packets=0;seen=set()
    for part,aid,digest in ledger['source']:
        # The manifest of measured pairs supplies the true target indices.
        meta=partition[part]
        if not np.any(useful[meta['first']:meta['end']]):continue
        archive=blob([aid,'sha256:'+digest],cache);packets+=1
        with zipfile.ZipFile(archive) as z:
            for name in z.namelist():
                if Path(name).name!='local-projected-source.npz':continue
                with np.load(io.BytesIO(z.read(name)),allow_pickle=False) as data:
                    idx=data['indices'];sz=data['projected'];zz=data['zero'];m=data['mean'];ss=data['uniform']
                    if not np.array_equal(data['nodes'],nodes):raise ValueError('changed parent mesh')
                    for n,i in enumerate(idx):
                        if i in seen:raise ValueError('duplicate price')
                        seen.add(i)
                        if not useful[i]:continue
                        mean[i]=np.minimum(mean[i],m[n]);fallback[i]=np.minimum(fallback[i],ss[n])
                        for v,j in enumerate((i,i+1)):
                            k=0 if v==0 else -1
                            edges[j]=np.minimum(edges[j],sz[n,k]+trial[i,k])
                        for k in (0,1):
                            oldproj=derivative(trans@sz[n,:,0,k]*PAY,0,h[i])
                            cal=derivative(trans@trial[i,:,0,k]*PAY,0,h[i])
                            polar=3.91701e-17*N**k if i in (0,4118) else 0.
                            energy[i,k]=min(energy[i,k],(oldproj+zz[n,k]+min(TRIAL*N**k,cal+polar))*PAY)
    hull=load_tube(root,nodes)
    return nodes,rows,ids,formed,energy,pressure,mean,edges,fallback,hull,packets,lower


def local_rows(nodes,rows,ids,energy,mean,hull,lower,outer_radius=2.4):
    selected=set()
    for i in ids:selected.update(range(max(0,i-65),min(4119,i+66)))
    out={}
    for i in sorted(selected):
        t=rows[i];g=t['G'];b=t['B'];n0,n1=nodes[i:i+2];h=n1-n0
        if g['shell'] or g['active'] or g['chi']:continue
        side=0 if n1<=outer_radius else 1 if nodes[-1]-n0<=outer_radius else None
        if side is None:continue
        cs=np.asarray(t['C']);ca,ra=bounds(t,0);cd,rd=bounds(t,2)
        delta=np.asarray([g['dA'],g['dE'],g['dD']])
        if (n1 if side==0 else nodes[-1]-n0)<.51:
            delta=np.minimum(delta,tube(hull,nodes,i,side==0)[:3])
        residual=(cs[:,0]+delta)*PAY
        # The signed weak diagonal is positive on this true positive interval.
        # The sign of each central constant follows by the verified R614 form
        # when its angular/temporal error is smaller than the central magnitude.
        if lower[i]<=0 or min(ca-2*ra-residual[0],cd-2*rd-residual[2])<=0:continue
        er=(2*ra+residual[0])*PAY;dr=(2*rd+residual[2])*PAY
        e=(cs[1,1]+residual[1])*PAY
        ap,ep,dp=(cs[:,2]+2*N*residual)*PAY
        ja=g['J']
        km=g['K'];w=g['w'];wi=g['iw'];u=g['u'];W=g['W']
        # Off the metric shoulder the scaled metric variation is constant.
        gam=STEP_ETA*g['g'];pk=t['F'][1]
        frozen=STEP_KAPPA*min(66.,2*b['w']**2*b['J']*PAY)
        pure=2*gam*w*w*ja*(b['X']+.010301+b['C']+.00001001+2*km*2.23)
        eta=gam*(1+6*2.23/W)
        forcing=(w*w*ja*pk*(1+eta)+pure+frozen)*PAY
        potential=(w*w*ja*(2*km+3*pk/W))*PAY
        finite,rem,q0,tail=t['split']
        # q is the actual base perturbation. Only its known radial derivative
        # occurs after integrating -A q_tt against the Green kernel.
        scale=(1+g['ds'])*PAY;qv=t['jets']
        q1=scale*(w*w*qv[4]+u*w*qv[2]+g['du']*wi*w*w*qv[2])*PAY
        X=b['X']+.010301;C=b['C']+.00001001;M0=b['M']+.00001801
        wt=2*w*(1.54*X+.72*M0)*PAY
        mt=1.475/(.0219184/3)+.0000181/.005
        ct=mt+u*(X+C)+km*w*1.54
        At=(ja*ct+1.5*g['Amax']*wt/W)*PAY
        rest=(w*w*ja*(rem+eta*pk)+pure+frozen+(At+u*g['Amax'])*q0)*PAY
        # Original relation is JF= -A Hss(q) + J rem before projection,
        # including the actual polar tail on the fixed first-cell platforms.
        E0,E1=energy[i];H0,H1,H2=mean[i,0]
        out[i]=dict(a=ca,da=er,d=cd,dd=dr,e=e,ap=ap,ep=ep,dp=dp,H0=H0,H1=H1,H2=H2,
            E0=E0,E1=E1,ja=ja,eta=eta,pure=pure,frozen=frozen,V=potential,
            F=forcing+potential*H0,R=rest+potential*H0,q=q0,q1=q1,tail=tail,
            st=t['split'][0],rem=rem,pk=pk,side=side,rawA=g['Amax'],cap=i in (0,4118),
            supA=(2*LAMBDA*ra+SQ*residual[0])*PAY,supD=(2*LAMBDA*rd+SQ*residual[2])*PAY,
            supE=(LAMBDA*cs[1,1]+SQ*residual[1])*PAY)
    return out

def pressure(nodes,local,i,l,r,edges,previous,additional=None):
    # The temporal test is the genuine Dirichlet Green function, including
    # G_0(t,s)=min(t,s)(L-max(t,s))/L. Its pressure derivative is read
    # after cancelling the delta term in d_t d_s G = delta - K.
    a=local[i]['a'];d=local[i]['d'];L=nodes[r]-nodes[l]
    n=J[1:]*np.sqrt(d/a);den=-np.expm1(-2*n*L)
    widths=np.diff(nodes)[l:r];at=nodes[i]-nodes[l];end=nodes[i+1]-nodes[l]
    if min(widths)<1e-5:raise ValueError('shorter than the enclosed kernel quadrature resolution')
    fractions=np.linspace(0.,1.,5);offsets=at+(end-at)*fractions
    left=np.maximum(0.,nodes[l:r]-nodes[l]-2e-13)
    right=np.minimum(L,nodes[l+1:r+1]-nodes[l]+2e-13)
    # Native endpoints and the interior boundary value are distinct inputs.
    ls=0 if l==0 else None;rs=1 if r==4119 else None
    vout=np.zeros(2)
    for ta,tb in zip(offsets[:-1],offsets[1:]):
        ta=max(0.,ta-2e-13);tb=min(L,tb+2e-13)
        dl=np.r_[1/L,n*np.exp(-n*ta)*(1+np.exp(-2*n*(L-tb)))/den]*PAY
        dr=np.r_[1/L,n*np.exp(-n*(L-tb))*(1+np.exp(-2*n*ta))/den]*PAY
        base=np.array([a*(endpoint(dl*J**k,edges[l,0],ls)+endpoint(dr*J**k,edges[r,0],rs)) for k in (0,1)])
        if additional is not None:
            for k in (0,1):
                base[k]+=a*(endpoint(dl*J**k,additional[l],None)+endpoint(dr*J**k,additional[r],None))
        plain=np.zeros(2);split=np.zeros(2)
        for j,(sl,sr,h) in enumerate(zip(left,right,widths),start=l):
            v=local[j];hh=np.sqrt(h)*PAY
            da=(abs(v['a']-a)+v['da'])*PAY;dd=(abs(v['d']-d)+v['dd'])*PAY
            # Bounds of spatial derivative commutators apply to the two
            # compressed trigonometric parities, so h_t need only have H1 energy.
            rr=da*v['E0']+hh*v['e']*v['H1']
            rr1=da*v['E1']+v['ap']*v['E0']+hh*(v['e']*v['H2']+v['ep']*v['H1'])
            sa=v['e']*v['E0']+hh*dd*v['H1']
            sa1=v['e']*v['E1']+v['ep']*v['E0']+hh*(dd*v['H2']+v['dp']*v['H1'])
            rr+=hh*v.get('extraP',0.);rr1+=hh*N*v.get('extraP',0.)
            sa+=hh*v.get('extraA',0.);sa1+=hh*N*v.get('extraA',0.)
            # Across each source quarter-cell, use an upper rectangular
            # enclosure only on the kernel square. The physical source/field
            # energy is counted once over the full original cell.
            ticks=np.linspace(sl,sr,5)
            K,GT=kernels(n[None,:],ta,tb,ticks[:-1,None],ticks[1:,None],L)
            kk=np.r_[1/L,np.sqrt(np.mean(K**2,axis=0))]*hh
            # G_t is piecewise affine in s for j=0, with a jump at t.
            gt=np.r_[1.,np.sqrt(np.mean(GT**2,axis=0))]*hh
            Aq=(abs(v['a'])+v['da'])*v['q']
            Aq1=abs(v['a'])*v['q1']+N*v['da']*v['q']
            if v['cap']:Aq=v['rawA']*v['q'];Aq1=N*Aq
            for k in (0,1):
                base[k]+=test_weight(kk,rr,rr1,k)+test_weight(gt,sa,sa1,k+1)
                plain[k]+=test_weight(gt,v['F']*hh,0,k)
                split[k]+=test_weight(gt,v['R']*hh,0,k)+test_weight(kk,Aq*hh,Aq1*hh,k)
        # Integration of -A q_tt over the entire frozen interval has no outer
        # G_t endpoint term for interior t. The remaining delta is A(t)q_t.
        v=local[i]
        point=((a+v['da'])*v['q'],a*v['q1']+N*v['da']*v['q'])
        if v['cap']:point=(v['rawA']*v['q'],N*v['rawA']*v['q'])
        split+=SQ*np.array(point)
        vout=np.maximum(vout,(base+np.minimum(plain,split))*PAY)
    return vout

def price(root,out,part,parts):
    nodes,rows,ids,formed,energy,previous,mean,edges,sup,hull,npack,lower=inputs(root)
    windows=(4,12,32,64)
    chosen=np.array_split(ids,parts)[part];loc=local_rows(nodes,rows,chosen,energy,mean,hull,lower)
    charges=[];updated=[]
    for i in chosen:
        p=np.array([np.inf,np.inf]);win=np.full(2,-1)
        for k in windows:
            l=max(0,i-k);r=min(4119,i+1+k)
            if any(j not in loc for j in range(l,r)):continue
            q=pressure(nodes,loc,i,l,r,edges,previous)
            win=np.where(q<p,k,win);p=np.minimum(p,q)
        cur=formed[i].copy()
        if i not in loc or not np.isfinite(p).all():
            charges.append([*win,0.,0.,0.,0.]);updated.append(cur);continue
        t=rows[i];g=t['G'];v=loc[i];iw=g['iw'];u=g['u'];a=v['a']
        U0,U1=previous[i]
        # Keep the valid previously priced pointwise derivatives as a second
        # upper bound on their real angular L2 norms.
        U0=min(U0,cur[1]*g['w']);U1=min(U1,g['w']**2*cur[4]+u*mean[i,0,1])
        u0=(p[0]+SQ*(v['da']*U0+v['e']*v['H1']))/a*PAY
        u1=(p[1]+SQ*(v['da']*U1+v['ap']*U0+v['e']*v['H2']+v['ep']*v['H1']))/a*PAY
        U=min(u0,cur[1]*g['w']);Uang=min(u1,g['w']**2*cur[4]+u*sup[i,0,1])*PAY
        cur[1]=min(cur[1],iw*U*PAY);cur[6]=min(cur[6],iw**2*U*PAY)
        cur[4]=min(cur[4],iw**2*(Uang+u*sup[i,0,1])*PAY)
        cur[5]=min(cur[5],iw**2*(sup[i,0,2]+u*U)*PAY)
        # Compare D to (d/a)A. Only the angularly varying error incurs the
        # Dirichlet projection cost. Finite multiplication by the signed
        # radial coefficient has sup inverse <= 1/(a-Lambda*da).
        eff=a-v['supA']-1e-12
        if eff>0:
            ratio=v['d']/a
            change=v['supD']+ratio*v['supA']
            drift=v['ja']*(2*g['K']+3*v['pk']/g['W'])*(1.54*iw*U+.72*iw*sup[i,0,1]+sup[i,0,0])
            direct=v['ja']*(v['rem']+v['eta']*v['pk'])+(v['pure']+v['frozen'])*iw**2
            body=change*cur[5]+2*v['supE']*cur[4]+LAMBDA*(drift+direct)
            # The residual after isolating the finite polar Hessian is L2.
            cap=SQ*v['rawA']*v['tail']
            cur[3]=min(cur[3],(v['st']+ratio*cur[5]+(body+cap)/eff)*PAY)
        charges.append([*win,*p,U,Uang]);updated.append(cur)
    out.mkdir(exist_ok=True,parents=True)
    values=np.asarray(updated).reshape(-1,8);source=np.asarray(charges).reshape(-1,6)
    if not np.isfinite(values).all() or np.any(values<0):raise ArithmeticError('invalid physical estimate')
    ids=np.asarray(chosen);passed=ids[values.max(axis=1)<.001]
    np.savez_compressed(out/'positive-pressure.npz',nodes=nodes,indices=ids,physical=values,pressure=source)
    print('POSITIVE_GREEN_PHYSICAL',json.dumps(dict(part=part,packets=npack,indices=ids.tolist(),
        passed=passed.tolist(),worst=values.max(axis=0).tolist() if len(ids) else [],
        selected={str(i):q.tolist() for i,q in zip(ids,values) if i in (0,11,4116,4118)})),flush=True)

if __name__=='__main__':
    cli=argparse.ArgumentParser();cli.add_argument('root',type=Path);cli.add_argument('out',type=Path)
    cli.add_argument('--part',type=int,required=True);cli.add_argument('--parts',type=int,required=True)
    a=cli.parse_args();price(a.root,a.out,a.part,a.parts)
