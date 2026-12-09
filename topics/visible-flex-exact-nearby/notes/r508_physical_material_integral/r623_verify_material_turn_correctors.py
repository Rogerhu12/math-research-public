"""Enclose the continuous material complement of two true turning traces after singular correction."""
import argparse
import ctypes
import math
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import legvander
from r607_south_physical_dtn import CollarBank,digest
from r607_negative_gauss_time import base_angles
from r607_negative_wave_reference_residual import gauss
from r623_adaptive_reference_residual import Synthesis
from r623_corrected_positive_row import cosgrid
from r623_remote_equilibrated_residuals import analyse
from r623_remote_positive_ports import real_geometry
from r623_original_material_turn_correctors import affine_basis,sample,load_ports
from r623_two_material_responses import PORT,TURN,MASS
from r623_negative_material_loads import original_shapes
UP=1.0000003
TINY=1.e-100
GN='2108bec3c8b78f75db7dc8752d241a73500ddc6a8ff1c4a7482c33875f6afe9a'
N=355
JS=3*np.arange(N)

def gaps(side,l,r,bank,hdr,geom,positive,tape):
    # Both root elements belong to the complete compact-chi annulus. Retain
    # the correct operator on each side of the genuine turning latitude.
    if not 4.29<float(l)<float(r)<7.11:raise ValueError('wrong material root element')
    lo,hi=TURN[side=='north'];extra=.00000002
    delta=np.full(4,np.inf)
    if (side=='south' and r<=Q(lo)) or (side=='north' and l>=Q(hi)):
        delta=np.minimum(delta,positive)
    idx=np.searchsorted(tape['left'],float(l),'right')-1
    if idx>=0 and Q(float(tape['left'][idx]))>l:idx-=1
    if idx>=0 and Q(float(tape['left'][idx]))<=l<r<=Q(float(tape['right'][idx])):
        vals=tape['terms'][0,idx]
        x,m,c,_,_,_=base_angles(0.)
        dX=min(.0103,vals[0]/c*UP+1e-9);dC=min(.000010,vals[1]/x*UP+1e-9)
        dM=min(.000018,vals[2]/(2*m)*UP+1e-9);dW=.000002
        f=1.885e-9+vals.sum()*UP+extra;J=.612**(-1.5);dj=1.5*dW/.612**2.5
        delta=np.minimum(delta,np.array([J*dC+12.251*dj,J*dM+1.475*dj,
             J*(dX+f/.242)+8.206*dj,2*(14.64*dj+3.1e-7*J)+3*1.726**2*f*J/.612])*UP)
    else:
        if not((side=='south' and r<=Q(lo)) or (side=='north' and l>=Q(hi))):
            raise ValueError('missing actual negative coefficient comparison')
    # The original multiplication error in the P355 field form acts on the
    # product, before material projection, for each of the four channels.
    return (delta+np.array(hdr[2:6]))*UP+TINY

def quadrature():
    x,w=gauss(12);L=legvander(2*x-1,12);P=np.empty((12,12));P[:,0]=x
    for j in range(1,12):P[:,j]=(L[:,j+1]-L[:,j-1])/(4*j+2)
    ant=(P*(2*np.arange(12)+1))@(L[:,:12].T*w)
    if np.max(np.sum(abs(ant),axis=1))>4.:raise ValueError('unstable Gauss antiderivative')
    return x,w,ant

def verify(side,models,rootfile,sources,geometry,library,src,out):
    import bisect
    nodes,ports=load_ports(sources);t=Q(TURN[side=='north'][side=='south'])
    e=nodes.searchsorted(float(t),'right')-1;a,b=map(Q,nodes[e:e+2]);h=float(b-a)
    X,L,S,T=affine_basis(a,t,b);pin=ports[side]
    with np.load(src,allow_pickle=False) as z:
        if (str(z['side'])!=side or e!=int(z['element']) or not np.array_equal(z['signedPorts'],pin)
            or not np.array_equal(z['nodes'],nodes[e:e+2]) or list(z['first'])!=[str(s) for s in X]):
            raise ValueError('unrecognized singular trial')
        V=z['parameters']
    if V.shape!=(len(T),N,2) or not np.isfinite(V).all():raise ValueError('wrong trial coefficients')
    if digest(rootfile)!=GN:raise ValueError('changed real Gauss time price')
    with np.load(rootfile,allow_pickle=False) as f:tape={name:f[name] for name in ('left','right','terms')}
    positive=real_geometry(geometry,side);bank=CollarBank(models,float(a),float(b))
    from r623_adaptive_cap_wave import BANK_SHA
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('unrecognized angular model')
    native=[Q(float(k)) for k in bank.starts if a<Q(float(k))<b]
    extra=[Q(float(k)) for key in ('left','right') for k in tape[key] if a<Q(float(k))<b]
    cuts=sorted(set(X)|set(native)|set(extra)|set(map(Q,TURN[side=='north'])))
    if cuts[0]!=a or cuts[-1]!=b:raise ValueError('a true shoulder left the selected element')
    x,w,ant=quadrature();fft=Synthesis(ctypes.CDLL(str(library.resolve())),4096)
    fields=[];changes=[];P6=[];P6fee=[];E=[];R=[];spectra=[];modeH=[]
    for col in range(2):
        state=V[:,:,col];mom=np.zeros((7,N));rm=np.zeros((7,N));u2=np.zeros(3)
        native_projection=np.zeros((6,N));acc=np.zeros(N);erracc=np.zeros(N)
        parts=[];regional=[];dtot=np.zeros(3);hm=np.zeros((3,N))
        for l,r in zip(cuts,cuts[1:]):
            seg=bisect.bisect_right(X,l)-1
            j=bank.starts.searchsorted(float(l),'right')-1
            if j>=0 and Q(bank.rows[j][0][0])>l:j-=1
            if j<0:raise ValueError('missing physical row')
            hdr=bank.rows[j][0];ba,bb=map(Q,hdr[:2])
            if not ba<=l<r<=bb:raise ValueError('crossed a physical row')
            dx=float(r-l);T0,H=sample(X,L,S,seg,l,r,x)
            ht=T0@state;hh=H@state;ha=-hh*JS
            # Direct positive products enclose all coordinate and synthesis
            # roundoff without relying on cancellation in a chosen trial.
            vh=np.sum(abs(S[seg]),axis=1)@abs(state);vt=np.sum(abs(L[seg]),axis=1)@abs(state)
            va=JS*vh;vb=np.linalg.norm(vh)*UP;tb=np.linalg.norm(vt)*UP;ab=np.linalg.norm(va)*UP
            raw=bank.coeff(j)[:,:,:709];c=raw.copy();c[:,:,1:]*=2;cr=2*np.sum(abs(raw),axis=(1,2))*UP
            z0=float((2*l-ba-bb)/(bb-ba))+float(2*(r-l)/(bb-ba))*x
            pow=np.polynomial.polynomial.polyvander(z0,3)
            D,St,G,K=np.einsum('qt,ctn->cqn',pow,fft.grid(c,[[0]*4,[1]*4,[0]*4,[0]*4]))
            HT=cosgrid(fft,ht);HA=cosgrid(fft,ha,True);HH=cosgrid(fft,hh)
            P=analyse(fft,-D*HT-St*HA,N,False)
            QA=analyse(fft,-St*HT-G*HA,N,True);Q0=analyse(fft,-K*HH,N,False)
            Qd=Q0-QA*JS;absP=1.415*(cr[0]*np.sum(vt)+cr[1]*np.sum(va))
            absQ=1.415*(cr[3]*np.sum(vh)+JS*(cr[1]*np.sum(vt)+cr[2]*np.sum(va)))
            epsP=3e-10*absP+TINY;epsQ=3e-10*absQ+TINY
            coords=float((2*l-a-b)/(b-a))+float(2*(r-l)/(b-a))*x
            phi,dphi=original_shapes(coords,h);leg=legvander(coords,5)
            mom-=dx*((dphi.T*w)@P+(phi.T*w)@Qd)*np.sqrt(MASS)
            rm+=dx*np.sqrt(MASS)*(np.max(abs(dphi),axis=0)[:,None]*epsP+epsQ+2e-10*(2*absP/h+absQ))
            Praw=(pin[:,col] if r<=t else 0.)-P+acc+dx*(ant@Qd)
            preg=erracc+epsP+dx*5*epsQ+4e-14*(abs(acc)+abs(pin[:,col]))+TINY
            parts.append((dx,leg,Praw,preg))
            acc+=dx*(w@Qd);erracc=(erracc+dx*epsQ+3e-14*abs(acc))*UP+TINY
            native_projection+=dx*((leg.T*w)@Praw)/h
            dd,ds,dg,dv=gaps(side,l,r,bank,hdr,geometry,positive,tape)
            dr=dd*tb+ds*ab;da=ds*tb+dg*ab;val=dv*vb
            dtot+=dx*np.array([dr*dr,da*da,val*val])
            u2+=dx*np.array([w@np.sum(hh*hh,axis=1)+(5e-10*vb)**2+2e-8*vb**2,
                w@np.sum(ht*ht,axis=1)+2e-8*tb**2,w@np.sum(ha*ha,axis=1)+2e-8*ab**2])
            hm+=dx*np.stack((w@(hh**2)+2e-8*vh**2,w@(ht**2)+2e-8*vt**2,w@(ha**2)+2e-8*va**2))
            regional.append([float(l),float(r),dr,da,val])
        multip=np.arange(1,12,2)[:,None]*native_projection
        n2=0.;mode=np.zeros(N)
        for dx,leg,p,err in parts:
            rem=p-leg@multip
            fee=np.linalg.norm(err+4e-13*np.sum(abs(multip),axis=0))*UP+TINY
            mode+=dx*((np.sqrt(w@(rem*rem))+err+4e-13*np.sum(abs(multip),axis=0))*UP+TINY)**2
            n2+=dx*(math.sqrt(w@np.sum(rem*rem,axis=1))*UP+fee)**2
        dz=np.sqrt(dtot)*UP
        # Derivatives of zero-node tests are orthogonal to Legendre 0..5;
        # their values have norm at most h/11 times their derivative norm.
        # All three coefficient transfer components refer to the same witness.
        ze=(math.sqrt(n2)+dz[0]+min(1.,1062*h/11)*dz[1]+h*dz[2]/11)*UP+TINY
        retained=np.linalg.norm(dz)*UP+TINY
        print('VERIFIED_SINGULAR_TURN',side,col,e,'continuous',ze,'reference',math.sqrt(n2),
              'geometry',dz.tolist(),'whole-transfer',retained,'H1',math.sqrt(u2.sum())*UP,flush=True)
        spectra.append(mode*UP+TINY);modeH.append(hm*UP+TINY)
        fields.append(u2);changes.append(dz);P6.append(mom);P6fee.append(rm*UP+TINY);E.append(ze);R.append(regional)
    out.mkdir(parents=True,exist_ok=True);dest=out/(side+'-continuous-turn-residuals.npz')
    np.savez_compressed(dest,side=side,element=e,weakMomentChange=np.stack(P6,axis=-1),
        weakMomentArithmetic=np.stack(P6fee,axis=-1),continuousUpper=E,coefficientTransfer=changes,
        regionCharges=np.asarray(R),fieldSquares=fields,continuousModelModeSquares=spectra,fieldModeSquares=modeH,trialSHA=digest(src),ports=pin,rootTrace=np.einsum('k,kjp->jp',T,V))
    print('EXACT_ROOT_CORRECTION_RECEIPT',side,digest(dest),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('side',choices=('south','north'))
    for k in ('models','rootfile','sources','geometry','library','src','out'):p.add_argument(k,type=Path)
    verify(**vars(p.parse_args()))
