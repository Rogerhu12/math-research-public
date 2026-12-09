"""Use local ellipticity and its angular derivative to price the exact R618 field."""
import argparse
import gzip
import json
from pathlib import Path

import numpy as np

from material_terminal_all_radial_recovery import (
    N, add_shell, eight_from_riesz, flux_recover, held_jets, transport_pressure,
    unconditioned_traces)
from material_terminal_cut_adjoint_prices import YETA, YH, YKAP, first, subset
from material_terminal_local_cut_energy import FULL_SOURCE, multiplier_bounds
from material_two_turn_meridian_center import inputs

UP=1.0000005
J=3*np.arange(355)
M=np.where(J,.5,1.)
STRIPS=(0.,.0009,.00225,.005)
WIDTHS=(1,2,4,8,16,32,64,128)
TRIAL=1.66907e-13


def positive_coefficients(bank,l,r,row):
    """Bounds on both angular parities of the same physical compression."""
    b,g,force=row['B'],row['G'],row['F'][1]
    change=np.array([g['dA'],g['dE'],g['dD']+g['chi']*g['J']*force/.242])
    lam=np.inf;amax=0.;diff=np.zeros(3)
    modes=3*np.arange(709)
    for k in subset(bank.starts,l,r):
        c,rad=multiplier_bounds(bank,k)
        loA=-c[0]-rad[0]-change[0];loD=-c[2]-rad[2]-change[2]
        e=abs(c[1])+rad[1]+change[1]
        guard=1e-11*(1+abs(loA)+abs(loD)+abs(e))
        small=.5*(loA+loD-np.hypot(loA-loD,2*e))-guard
        lam=min(lam,small);amax=max(amax,-c[0]+rad[0]+change[0]+guard)
        model=bank.data(k)[:,:3,1:]
        derr=2*np.sum(abs(model)*modes[None,None,1:],axis=(0,2))
        # The omitted finite multiplication Q contributes at most 2N||Q||
        # to its angular commutator, including the two physical parities.
        bud=np.asarray(bank.rows[k][0][2:5])+2e-13
        diff=np.maximum(diff,derr*UP+2*N*(bud+change)*UP)
    m1=max(diff[0]+diff[1],diff[1]+diff[2])*UP
    V=g['w']**2*g['J']*(2*g['K']+3*force/g['W'])*UP
    gp=24.2*g['active']/16;gamma=g['g']/16
    w,iw,ja=g['w'],g['iw'],g['J']
    a1=gp/np.sqrt(g['W'])
    a0=(gp*ja*w*(1.54*(b['C']+.00001001)+.72*(b['M']+.00001801))
        +2*gamma*w*w*ja*(b['X']+.010301+b['C']+.00001001+2*g['K']*2.23)
        +w*w*ja*force*(gamma*(1+6*2.23/g['W'])+
                g['chi']*(2*gamma*(1+1/.242)+gp*iw*1.54/.242)))
    kap=min(66.,2.0001*b['w']**2*b['J'])
    return [lam,amax*UP,V,m1,YETA*a1*UP,(YETA*a0+YKAP*kap)*UP]


def boundary_cost(direct,south):
    a,b=direct[0,:2]
    sq=a*np.hypot(a,b)*UP
    eps=.00015 if south else .00012
    return (eps*sq+(0 if south else YETA*.000034432437*a))*UP+1e-100


def localized(nodes,coeff,obs,cap):
    n=len(coeff);h=np.diff(nodes)
    energy=np.tile([YH,N*YH],(n,1))
    count=np.zeros(n,int)
    for i in range(n):
        if coeff[i,0]<=0:continue
        for width in WIDTHS:
            l=max(0,i-width);r=min(n,i+1+width)
            A=coeff[l:r];lam=A[:,0].min()
            if lam<=0:break
            # chi equals one on the target cell, and tapers to zero toward
            # each end of the support unless the target abuts a physical cut.
            t=nodes[l:r+1];x=np.ones(r-l);s=np.zeros(r-l)
            if l<i:
                d=nodes[i]-nodes[l];s[:i-l]=1/(d*(1-1e-10))
                x[:i-l]=np.minimum(1,(t[1:i-l+1]-nodes[l])*s[:i-l]+1e-10)
            if r>i+1:
                d=nodes[r]-nodes[i+1];s[i-l+1:]=1/(d*(1-1e-10))
                x[i-l+1:]=np.minimum(1,(nodes[r]-t[i-l+1:-1])*s[i-l+1:]+1e-10)
            dx=h[l:r]*UP;z=obs[l:r]
            cap0=cap[0] if i==0 else cap[1] if i==n-1 else 0.
            prev=0.
            for k in range(2):
                u=z[:,k]
                dd=np.sqrt(dx@((s*u)**2))*UP;hv=np.sqrt(dx@((x*u)**2))*UP
                par=np.sqrt(dx@((x*A[:,4])**2))*N**k*UP
                R=FULL_SOURCE*N**k+par
                cost=dx@(A[:,1]*(s*u)**2+A[:,2]*(x*u)**2+A[:,5]*N**k*x*x*u)
                cost+=cap0*N**(2*k)+FULL_SOURCE*N**k*(hv+dd)+par*dd
                comm=0.
                if k:
                    comm=A[:,3].max()*prev*UP
                    cost+=comm*dd+dx@(2*N*A[:,2]*x*x*z[:,0]*u)
                R=(R+comm)*UP
                L=(R+np.sqrt(R**2+4*lam*(cost*UP+1e-100)))/(2*lam)*UP
                energy[i,k]=min(energy[i,k],L)
                # The commutator uses the norm on this entire weighted support.
                prev=min(YH,L+dd)*UP
            count[i]+=1
    return energy*UP,count


def kernel(h,b,k):
    f=J[1:];trace=1/(f*np.tanh(h*f))
    return np.sqrt(np.sum(f**(2*k)*np.cosh(f*b)**2*trace/M[1:]))*UP


def calculate(root,out):
    record=json.loads(gzip.decompress(first(root,'full-material-coefficient-budgets.json.gz').read_bytes()))
    nodes=np.array(record['nodes']);items=record['rows'];proper,bank=inputs(root)
    if not np.array_equal(proper,nodes) or len(items)!=4119:raise ValueError('wrong material domain')
    sup,l2,edges=unconditioned_traces(nodes)
    calibrated=list(root.rglob('calibrated-angular-prices.npz'))
    if len(calibrated)>1:raise ValueError('ambiguous calibrated cover')
    if calibrated:
        with np.load(calibrated[0],allow_pickle=False) as a:
            if not np.array_equal(a['nodes'],nodes):raise ValueError('different calibrated time mesh')
            sup=np.minimum(sup,a['sup']);l2=np.minimum(l2,a['l2']);edges=np.minimum(edges,a['edges'])
    # The calibrated field includes the source and control trials, both
    # cut-mean corrections and the projected polar lift. Its complete H1 price
    # converts height observations on the full field into observations on y.
    w=np.hypot(1,J)
    trial_trace=TRIAL*np.sqrt(np.max(J[None,:]**(2*np.arange(3)[:,None])/
                                    (w*np.tanh(11.9*w)),axis=1))*UP
    y=(l2[:,0,:]+trial_trace)*UP
    cap=[];cuts=[];direct=json.loads(first(root,'natural-cut-radii.json').read_text())
    for side,name in enumerate(('south','north')):
        with np.load(first(root/'prices'/name,'actual-error-by-cell.npz'),allow_pickle=False) as z:
            e=z['cells'];y[e,:2]=np.minimum(y[e,:2],z['model'][:,5:7])
        p=json.loads(first(root/'energies'/name,'energy.json').read_text())
        if p['side']!=name:raise ValueError('different localized true cut')
        cuts.append(p['wholeCandidate']);cap.append(boundary_cost(np.array(direct[side]['meanL2']),side==0))
    coeff=np.array([positive_coefficients(bank,l,r,t) for l,r,t in zip(nodes,nodes[1:],items)])
    energy,counts=localized(nodes,coeff,y,cap)
    full=np.zeros((len(items),4,8));angular=sup.copy();pressure=np.zeros((len(items),2))
    for i,(l,r,t) in enumerate(zip(nodes,nodes[1:],items)):
        h=r-l;g=t['G'];b=t['B'];cc=np.array(t['C'])
        E=(energy[i]+TRIAL*np.array([1.,N]))*UP
        held=held_jets(0,g);E+=np.sqrt(h)*(held[1]+held[2])*g['w']*np.array([1.,9.])*UP
        H,le,ri=add_shell(np.minimum(sup[i],l2[i]),edges[i],edges[i+1],g)
        sh,_,_=add_shell(sup[i],edges[i],edges[i+1],g)
        v=flux_recover(b,g,cc,t['F'],h,H,le[0],ri[0],t['split'],return_terms=True)
        # Each L2 energy has its own material point below the rms. Transport
        # the continuous flux and its angular derivative from those points.
        shh=np.sqrt(h)
        rp=(v['A']*E[0]/shh+2*v['g0']+h*v['r0']+v['iv']+N*v['de']*shh*E[0])*UP
        u0=min(v['U0'],rp/v['amin']*UP)
        zp=(v['A']*E[1]/shh+2*(v['g10']+v['a1']*u0)+h*v['r10']+
                           N*v['iv']+N*N*v['de']*shh*E[0])*UP
        u1=min(v['U1'],zp/v['amin']*UP)
        pressure[i]=[u0,u1]
        for a,strip in enumerate(STRIPS):
            sh[a,1]=min(sh[a,1],kernel(h,strip,1)*E[0],kernel(h,strip,0)*E[1])
            sh[a,2]=min(sh[a,2],kernel(h,strip,2)*E[0],kernel(h,strip,1)*E[1])
        angular[i]=sh
    carry=np.minimum(pressure,transport_pressure(nodes,items,sup,l2,edges,cuts))*UP
    for i,t in enumerate(items):
        h=nodes[i+1]-nodes[i];g=t['G'];cc=np.array(t['C'])
        H,le,ri=add_shell(np.minimum(sup[i],l2[i]),edges[i],edges[i+1],g)
        rad,_,extra=flux_recover(t['B'],g,cc,t['F'],h,H,le[0],ri[0],t['split'],carried=carry[i])
        u,v,ss,st,tt=rad
        for j,strip in enumerate(STRIPS):
            slots=eight_from_riesz(u,v,ss,st,tt,angular[i,j],strip,g['w'],g['iw'],g['u'])
            if t['split'] is not None:
                term,rest,_,tail=t['split'];other,fixed,amp,aux=extra
                q=g['J']*rest+(fixed+aux)*g['iw']**2+g['J']*amp*t['F'][1]+g['Amax']*tail
                k=np.sqrt(355+np.cosh(2*J[1:]*strip).sum())*UP
                slots[3]=min(slots[3],UP*(np.exp(N*strip)*term+k*(other+q)/g['amin']))
            full[i,j]=(slots+held_jets(strip,g))*UP
    if not np.isfinite(full).all():raise ArithmeticError('unpriced physical component')
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'true-positive-cell-energy.npz',nodes=nodes,energy=energy,
        widths=counts,coefficients=coeff,angular=angular,pressure=carry,physical=full)
    passed=np.max(full[:,0,:],axis=1)<.001
    result={'cover':[int(np.count_nonzero(counts)),int(passed.sum())],
        'positiveEnergyRows':[int(np.sum(energy[:,k]<[YH,N*YH][k])) for k in range(2)],
        'wholeReal':full[:,0,:].max(axis=0).tolist(),'worst':full[:,0,:].argmax(axis=0).tolist(),
        'realNegative':full[(nodes[:-1]>=4.67142)&(nodes[1:]<=6.23092),0,:].max(axis=0).tolist(),
        'physicalCut':[x['weightedHeight'] for x in cuts],
        'firstLastOpenCells':[full[0,0].tolist(),full[-1,0].tolist()]}
    (out/'cell-prices.json').write_text(json.dumps(result,indent=2)+'\n')
    print('TRUE_WHOLE_MERIDIAN_ENERGY',json.dumps(result),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();calculate(args.root,args.out)
