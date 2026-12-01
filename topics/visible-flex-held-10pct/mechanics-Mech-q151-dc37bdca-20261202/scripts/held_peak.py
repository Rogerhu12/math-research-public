"""Independent, clamp-focused pointwise strain audit of a saved held-path state."""
import argparse
import json
import re
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from q151_geometry import Q151Geometry
from q151_ritz import Basis,D,L,DC,HALF,T,E,NU,partitions,c2_mask,mul_jets,forms


def check(geom,path,width,nbody,ncollar,nt,knots=False,order=0):
    with np.load(path) as f:
        x=f['x'];coeff=f['coeff']
        K=int(f['globalK']) if 'globalK' in f else coeff.shape[1]
        local_edges=f['edgeKnotsD'] if 'edgeKnotsD' in f else None
        audit_edges=f['auditEdgeKnotsD'] if 'auditEdgeKnotsD' in f else local_edges
    a=x[0];M=(coeff.shape[0]-1)//2
    u=np.arange(nt)*2*np.pi/nt
    lo=DC+L-.1*D-width*D;hi=DC+L-.1*D
    # Include the entire shoulder, both collar boundaries, a collar's worth
    # on either side, and the individual resolved turning segments.
    edge=np.unique(np.clip(np.r_[np.linspace(0,L,nbody+1),
                      np.linspace(lo,hi,ncollar+1),np.linspace(lo-width*D,lo,ncollar//2+1),
                      np.linspace(hi,L,ncollar//8+1)],0,L))
    match=re.search(r'-s(\d+)-u',Path(path).name)
    if match:
        native,_=partitions(0,L,int(match[1]),[lo,hi])
        edge=np.unique(np.r_[edge,native])
    if knots:
        native=np.asarray(geom.data['knots']).ravel()
        edge=np.unique(np.clip(np.r_[edge,native,(native[1:]+native[:-1])/2],0,L))
    cut_points=np.empty(0)
    trace={}
    if audit_edges is not None:
        cut_points=hi-D*audit_edges
        edge=np.unique(np.r_[edge,cut_points,hi-D*1.e-10,hi+D*1.e-10])
    qweight=np.zeros(len(edge))
    if order:
        breaks=np.unique(np.clip(np.r_[0.,L,lo,hi,cut_points,np.asarray(geom.data['knots']).ravel()],0,L))
        z,ww=np.polynomial.legendre.leggauss(order);h=np.diff(breaks)/2
        gauss=((breaks[:-1]+h)[:,None]+h[:,None]*z).ravel()
        weights=(h[:,None]*ww).ravel()
        edge=np.unique(np.r_[edge,gauss])
        qweight=np.zeros(len(edge));np.add.at(qweight,np.searchsorted(edge,gauss),weights)
    energy=np.zeros(2)
    faces={f:dict(strainMin=0.,strainMax=0.,vmMaxMPa=0.,collarStrainMin=0.,collarStrainMax=0.,collarVmMaxMPa=0.) for f in ['exterior','interior']}
    loHit={'strain':0.};hiHit={'strain':0.};collarMin=0.;collarMax=0.;vmHit={'MPa':0.};collarVM=0.;midMin=0.;midMax=0.
    for side in [1,-1]:
        d0=DC+L-edge;dq0=-np.ones_like(edge);dd0=np.zeros_like(edge)
        fac=side*np.pi/(2*HALF)
        for start in range(0,len(edge),12):
            local=start%120
            if not local:
                iq=slice(start,start+120)
                bulk=SimpleNamespace(q=edge[iq],u=u,polar=np.pi/2+fac*(d0[iq]-HALF),polq=fac*dq0[iq],polqq=dd0[iq])
                basis=Basis(bulk,c2_mask(d0[iq],dq0[iq],dd0[iq],width*D),K,M)
                if local_edges is not None:
                    from clamped_edge_modes import enrich
                    bulk.d,bulk.dq,bulk.dqq=d0[iq],dq0[iq],dd0[iq]
                    bulk.side=np.full_like(bulk.d,side)
                    enrich(basis,bulk,local_edges)
            q=edge[start:start+12];d=DC+L-q;dq=-np.ones_like(q);dd=np.zeros_like(q)
            m=c2_mask(d,dq,dd,width*D)
            size=150/geom.height
            y0=np.array(geom.jets('shoulder',q,u,side=side))*size
            rev=np.array(geom.jets('shoulder',q,u,side=side,reference='revolution'))*size
            phase=np.array(geom.jets('shoulder',q,u,a,side=side))*size
            block=Basis.__new__(Basis)
            block.H=basis.H;block.B=[v[local:local+12] for v in basis.B]
            block.shape=basis.shape;block.size=basis.size;block.extra=[]
            y=y0+mul_jets(phase-y0,m)+x[1]*mul_jets(phase-rev,m)+block.apply(x[2:])
            ac,bc,_,_=forms(y);a0,b0,_,jac=forms(y0)
            deti=1/jac**2;ai=(a0[2]*deti,-a0[1]*deti,a0[0]*deti)
            e=np.array([(i-j)/2 for i,j in zip(ac,a0)])
            b=np.array([i-j for i,j in zip(bc,b0)])
            if order:
                area=jac*(2*np.pi/nt)*qweight[start:start+12,None]
                for idx,delta,C in [(0,e,E*T/(2*(1-NU**2))),(1,b,E*T**3/(24*(1-NU**2)))]:
                    xx,xy,yy=delta
                    tr=ai[0]*xx+2*ai[1]*xy+ai[2]*yy
                    energy[idx]+=np.sum(area*C*(tr**2-2*(1-NU)*deti*(xx*yy-xy**2)))
            for label,h in [('middle',0.),('exterior',side*T/2),('interior',-side*T/2)]:
                xx,xy,yy=e+h*b;t=(ai[0]*xx+2*ai[1]*xy+ai[2]*yy)/2
                disc=np.sqrt(np.maximum(t*t-deti*(xx*yy-xy*xy),0))
                l,v=t-disc,t+disc
                if label=='middle':
                    midMin=min(midMin,float(l.min()));midMax=max(midMax,float(v.max()))
                    continue
                incl=(d>=.1*D-1e-12)&(d<=D*(.1+width)+1e-12)
                sigma1=E/(1-NU**2)*(l+NU*v);sigma2=E/(1-NU**2)*(v+NU*l)
                vm=np.sqrt(np.maximum(0,sigma1*sigma1-sigma1*sigma2+sigma2*sigma2))
                if audit_edges is not None:
                    for trace_side,point in [('fixed',hi+D*1.e-10),('free',hi-D*1.e-10)]:
                        hits=np.flatnonzero(q==point)
                        if len(hits):
                            j0=hits[0]
                            trace[f'{side}/{label}/{trace_side}']=dict(strainMin=float(l[j0].min()),
                                strainMax=float(v[j0].max()),vmMaxMPa=float(vm[j0].max()))
                iu,ju=np.unravel_index(np.argmax(vm),vm.shape)
                if vm[iu,ju]>vmHit['MPa']:
                    vmHit=dict(MPa=float(vm[iu,ju]),face=label,side=side,materialQ=float(q[iu]),
                               geodesicPoleD=float(d[iu]/D),uDeg=float(np.rad2deg(u[ju])))
                face=faces[label]
                face['strainMin']=min(face['strainMin'],float(l.min()))
                face['strainMax']=max(face['strainMax'],float(v.max()))
                face['vmMaxMPa']=max(face['vmMaxMPa'],float(vm.max()))
                if np.any(incl):
                    face['collarStrainMin']=min(face['collarStrainMin'],float(l[incl].min()))
                    face['collarStrainMax']=max(face['collarStrainMax'],float(v[incl].max()))
                    face['collarVmMaxMPa']=max(face['collarVmMaxMPa'],float(vm[incl].max()))
                    collarVM=max(collarVM,float(vm[incl].max()))
                    collarMin=min(collarMin,float(l[incl].min()))
                    collarMax=max(collarMax,float(v[incl].max()))
                for A,obs,which in [(l,loHit,'min'),(v,hiHit,'max')]:
                    i,j=np.unravel_index(np.argmin(A) if which=='min' else np.argmax(A),A.shape)
                    z=float(A[i,j])
                    if (which=='min' and z<obs['strain']) or (which=='max' and z>obs['strain']):
                        obs.update(strain=z,face=label,side=side,materialQ=float(q[i]),geodesicPoleD=float(d[i]/D),
                                   uDeg=float(np.rad2deg(u[j])),collarFraction=float((d[i]-.1*D)/(width*D)))
    result=dict(input=Path(path).name,widthD=width,bodyDivisions=nbody,collarDivisions=ncollar,
                azimuths=nt,reintegrationGaussOrder=order,UmembraneNmm=float(energy[0]) if order else None,UbendingNmm=float(energy[1]) if order else None,UNmm=float(sum(energy)) if order else None,chartedRadialSamples=len(edge),includedSourceKnots=knots,byPhysicalFace=faces,faceVmMax=vmHit,collarVmMaxMPa=collarVM,collarFaceMin=collarMin,collarFaceMax=collarMax,faceMin=loHit,faceMax=hiHit,midMin=midMin,midMax=midMax)
    if audit_edges is not None:
        result.update(oneSidedClampTraces=trace,traceOffsetD=1.e-10,
                      localElements=(len(local_edges)-1 if local_edges is not None else 0),
                      commonLocalIntegrationElements=len(audit_edges)-1)
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--cache',required=True)
    p.add_argument('--integrate-order',type=int,default=0);p.add_argument('--source-knots',action='store_true');p.add_argument('--inputs',nargs='+',required=True);p.add_argument('--out',required=True)
    p.add_argument('--width',type=float,default=.05);p.add_argument('--grid',default='192,64,192')
    args=p.parse_args();nbody,ncollar,nt=map(int,args.grid.split(','))
    geom=Q151Geometry.from_cache(args.cache)
    rec=[]
    for path in args.inputs:
        r=check(geom,path,args.width,nbody,ncollar,nt,args.source_knots,args.integrate_order);rec.append(r)
        Path(args.out).write_text(json.dumps(rec,indent=2)+'\n');print(r,flush=True)
