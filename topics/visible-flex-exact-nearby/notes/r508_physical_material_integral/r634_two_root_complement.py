"""Local loads left by exact elimination of the radial complement at the true turns."""
import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path
import sys
import tempfile
import zipfile

import numpy as np


def upward(x):
    return float(np.nextafter(float(x)*(1+1e-11)+1e-100, np.inf))


def below(x):
    return float(np.nextafter(float(x)*(1-1e-11)-1e-100, -np.inf))



def turn_price(left,right,lo,hi):
    from fractions import Fraction as F
    def constant(x):return (F(x),F(x))
    def add(a,b):return a[0]+b[0],a[1]+b[1]
    def sub(a,b):return a[0]-b[1],a[1]-b[0]
    def mul(a,b):
        v=[x*y for x in a for y in b]
        return min(v),max(v)
    def times(a,p,q=1):return mul(a,constant(F(p,q)))
    ll,rr=F(float.fromhex(left)),F(float.fromhex(right))
    time=F(lo,10**15),F(hi,10**15)
    frac=mul(sub(time,constant(ll)),constant(1/(rr-ll)))
    xx=sub(times(frac,2),constant(1))
    pol=[constant(1),xx]
    for k in range(1,6):
        pol.append(times(sub(times(mul(xx,pol[-1]),2*k+1),times(pol[-2],k)),1,k+1))
    coeff=[frac]+[times(sub(pol[k+1],pol[k-1]),1,2) for k in range(1,6)]
    value=frac
    for k,a in enumerate(coeff):
        value=sub(value,times(mul(a,a),1,2*k+1))
    value=mul(value,constant(rr-ll))
    return [np.nextafter(float(value[0]),-np.inf),np.nextafter(float(value[1]),np.inf)]

def evaluate(base, library, n=512):
    sys.path.insert(0,str(library))
    from r508_material_scalar import Scalar
    from p24_wave_exterior import Angular
    from nonlinear_optical_exterior_mass import field_rows

    envelope=base/'signed-material-potential/full-material-coefficient-budgets.json.gz'
    if hashlib.sha256(envelope.read_bytes()).hexdigest()!='fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec':
        raise ValueError('unexpected material coefficients')
    with gzip.open(envelope,'rt') as f:
        d=json.load(f)
    out=[]
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        with zipfile.ZipFile(base/'core-archive.r607.zip') as parent:
            with zipfile.ZipFile(io.BytesIO(parent.read('16202371315.zip'))) as data:
                for key in ('meta.json','jets.bin'):
                    (tmp/key).write_bytes(data.read(key))
        z=Scalar(tmp/'meta.json',tmp/'jets.bin')
        af=Angular(z,n)
        for e,x,y,lo,hi in ((1216,'0x1.2af6c07780a44p+2','0x1.2afde8baa4b21p+2',4671418214845530,4671418214845720),
                            (3159,'0x1.8ebe7de4d8a2ap+2','0x1.8eccd18a3a685p+2',6230920331076310,6230920331079650)):
            trace=turn_price(x,y,lo,hi)
            kt=(9.08055899e-6 if e==1216 else 2.44740243e-5)
            assert trace[1]<kt and trace[0]>0 and [float.fromhex(x),float.fromhex(y)]==d['nodes'][e:e+2]
            l,r=d['nodes'][e:e+2]
            h=upward(r-l)
            row=d['rows'][e]
            b,g=row['B'],row['G']
            area,peak,_=row['F']
            w=upward(b['w'])
            invw=upward(b['iw'])
            u=upward(b['u'])
            ku=upward(b['K']*w**2)
            Wm=below(b['Wmin'])
            J=upward(b['J'])
            deriv=np.zeros(3)
            ranges=np.r_[l,z.times[(l<z.times)&(z.times<r)],r]
            for lo,hi in zip(ranges[:-1],ranges[1:], strict=True):
                i=int(np.searchsorted(z.times,lo,'right')-1)
                if not z.times[i]<=lo<hi<=z.times[i+1]:
                    raise ValueError('uncovered original reference time')
                # All functions are evaluated at the same physical angle on a
                # complete angular arc and original scalar seam.
                f=field_rows(af,i,float(lo),float(hi))
                from r508_material_scalar import Ball
                read=lambda ti,aj:f[aj][ti].a[0]
                p,aa=read(1,0),read(0,1)
                uw=Ball(0.,u)
                ut=Ball(0.,ku)
                iw2=Ball.endpoints(below(1/w**2),upward(invw**2))
                C=(read(0,2)+uw*p)*iw2-1
                M=(read(1,1)-uw*aa)*iw2
                X=(read(2,0)-uw*p)*iw2-1
                W=2*read(0,0)-(p*p+aa*aa)*iw2
                wl=np.maximum(Wm,(W.c-W.r)*(1-1e-11)-1e-13)
                jb=np.minimum(J,upward(1.)/wl**1.5)
                # Time differences at one physical angle; the angle arcs
                # used by Angular cover the complete real circle.
                Wdot=(-2*(p*X+aa*M)).mag()
                Jdot=1.5*jb*Wdot/wl
                Cdot=((read(1,2)+ut*p+uw*read(2,0))*iw2-2*uw*(C+1)).mag()
                Mdot=((read(2,1)-ut*aa-uw*read(1,1))*iw2-2*uw*M).mag()
                Xdot=((f[0][2].a[1]-ut*p-uw*read(2,0))*iw2-2*uw*(X+1)).mag()
                deriv=np.maximum(deriv,[upward(np.max(Cdot*jb+C.mag()*Jdot)),
                                         upward(np.max(Mdot*jb+M.mag()*Jdot)),
                                         upward(np.max(Xdot*jb+X.mag()*Jdot))])
            A,E,D=g['dA'],g['dE'],g['D0']+g['J']*peak/.242
            V=upward(g['w']**2*g['J']*(2*g['K']+3*peak/max(.612,g['W'])))
            Aosc=upward(A+h*deriv[0]/2)
            Eosc=upward(E+h*deriv[1]/2)
            z0=upward(h/11)
            zm=upward(1062*z0)
            m6=upward(1062*h/(2*np.sqrt(11*13)))
            c=below(g['amin']-2*g['E']*zm-D*zm**2-V*z0**2)
            sup=upward(g['Amax']+2*g['E']*zm+D*zm**2+V*z0**2)
            q5=upward(1062*h/(2*np.sqrt(9*11)))
            if not (l>=4.54 and r<=6.86) or g['shell']:
                raise ValueError('true turn outside the full type cutoff or in the held shell')
            dw,dc,dm=2.001e-6,1.001e-5,1.801e-5
            dj=upward(1.501*dw/min(max(.612,g['W']),max(.612,b['Wmin']))**2.5)
            # R633 full_rates, evaluated with the true pointwise source peak.
            # No inverse inequality for a degree-six trial enters these bounds.
            metricSecond=upward(2502*8.450e-13)*int(g['active'])
            dkk=upward(metricSecond*max(b['w'],g['w'])**2)
            dK=upward((1+g['ds'])*metricSecond+g['ds']*b['K'])
            Ag=min(A,upward(g['J']*dc+b['C']*dj))
            Eg=min(E,upward(g['J']*dm+b['M']*dj))
            Ddelta=min(upward(g['dD']+g['J']*peak/.242),upward(8.206*dj+g['J']/.242*((2*1.475+dm)*dm+(b['K']+dK)*dw+dK*7.278+8.206*dc+1.886e-9)))
            Dosc=upward(Ddelta+h*deriv[2]/2)
            mixed=np.array([Aosc+g['E']*zm+b['E']*m6+b['D']*zm*q5,
                            Eosc+Dosc*zm,V*z0])
            Vbase=upward(2*b['w']**2*b['J']*b['K'])
            Vdelta=min(upward(V+Vbase),upward(2*(g['J']*dkk+(b['w']**2*b['K'])*dj)+3*g['w']**2*g['J']*peak/max(.612,g['W'])))
            deltaZ=upward(Ag+2*Eg*zm+Ddelta*zm**2+Vdelta*z0**2)
            dCross=upward(np.linalg.norm([Ag+Eg*zm,Eg+Ddelta*zm,Vdelta*z0]))
            refFloor=below(b['Amin']-2*b['E']*zm-b['D']*zm**2-Vbase*z0**2)
            deg=upward(np.linalg.norm(mixed))
            # The B scalar field sign is removed in the local coercivity.
            # Changing a common sign has no effect on these norms.
            a0=(sup+c)/2
            rho=upward(max(1-c/a0,sup/a0-1))
            out.append(dict(element=e,traceSquared=trace,referencePieces=len(ranges)-1,
                materialDtA=deriv[0],materialDtE=deriv[1],materialDtD=deriv[2],
                Aosc=Aosc,Eosc=Eosc,Dosc=Dosc,referenceFloor=refFloor,deltaZ=deltaZ,
                deltaTypedD=Ddelta,deltaValue=Vdelta,effectiveFieldModelRadius=upward(np.sqrt(kt)/refFloor*(dCross+deg*deltaZ/c)),
                angularD=upward(D),potential=V,radialFloor=c,radialUpper=sup,
                contraction=rho,crossField=deg,knownTraceCorrection=upward(np.sqrt(kt)*deg/c),
                squaredTraceCost=upward(kt/c),sourceRadiusOrder32=upward(np.sqrt(kt)*rho**33/c)))
    return out


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('base',type=Path)
    parser.add_argument('library',type=Path)
    args=parser.parse_args()
    print(json.dumps(evaluate(args.base,args.library),indent=2))
