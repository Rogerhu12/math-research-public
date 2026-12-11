"""Enclose true positive curvature mass by a continuous polygonal cut of the actual Gauss-map field."""
import json,sys
from pathlib import Path
import numpy as np
from numba import njit
from flint import arb,ctx
import r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie as cert

@njit
def triangle_fraction(a,b,c,level):
    small=min(a,b,c);big=max(a,b,c);middle=a+b+c-small-big
    if level<=small:return 0.
    if level>=big:return 1.
    if level<=middle:return (level-small)**2/((middle-small)*(big-small))
    return 1-(big-level)**2/((big-small)*(big-middle))

@njit
def integral(X,M,h,st,ct,bits):
    n=len(st)-1;area=0.;curve_error=0.;miss=0.;crossed=0;sumabs=0.;count=0;rawmin=100.
    for i in range(n):
        for j in range(2*n):
            raw,x,D1,D2=cert.cell(X,i,j,M,h,True);u0=x[0,0];rawmin=min(rawmin,u0)
            assert u0>.08 and np.max(np.abs(x))<5
            d=cert.det(x)
            if d[0]>5e-9:continue
            count+=1
            vals=np.empty((2,4));td=np.empty(4);di=np.empty(4)
            for k in range(4):
                u,g,v,a,b,c=raw[:,k];w=np.sqrt(u*u+g*g+v*v);dd=w+u;ii=i+k//2
                vals[0,k]=(-v+(-a*v+b*g)/w)/dd
                vals[1,k]=st[ii]*(g+(-b*v+c*g)/w)/dd-ct[ii]
                di[k]=a*c-b*b
                # An explicitly chosen nonzero dyadic nodal value, coherent on every shared edge.
                td[k]=(np.rint(2.**bits*di[k])+.25)/2.**bits
            xx=np.maximum(np.abs(x[:,0]),np.abs(x[:,1]));u,g,v,a,b,c=xx
            sep=np.maximum(0.,np.maximum(x[:3,0],-x[:3,1]));wl=np.sqrt(sum(sep**2))
            d2=D2[3]*c+a*D2[5]+2*b*D2[4]+2*D1[3]*D1[5]+2*D1[4]**2
            de=h*h*d2/4+abs(di[0]+di[3]-di[1]-di[2])/4+2e-8
            # Bound the two pure coordinate second derivatives of both components of the one-form.
            q=np.hypot(g,v);q1=np.hypot(D1[1],D1[2]);q2=np.hypot(D2[1],D2[2])
            f0=np.sqrt(a*a+2*b*b+c*c);f1=np.sqrt(D1[3]**2+2*D1[4]**2+D1[5]**2);f2=np.sqrt(D2[3]**2+2*D2[4]**2+D2[5]**2)
            w1=np.sqrt(sum(D1[:3]**2));w2=np.sqrt(sum(D2[:3]**2))+w1*w1/wl
            prod0=f0*q;prod1=f1*q+f0*q1;prod2=f2*q+2*f1*q1+f0*q2
            N0=q+prod0/wl;N1=q1+prod1/wl+prod0*w1/wl**2
            N2=q2+prod2/wl+2*prod1*w1/wl**2+prod0*(2*w1*w1/wl**3+w2/wl**2)
            dd=wl+u0;d1=w1+D1[0];d2=w2+D2[0]
            v0=N0/dd;v1=N1/dd+N0*d1/dd**2;v2=N2/dd+2*N1*d1/dd**2+N0*(2*d1*d1/dd**3+d2/dd**2)
            err=(2*v2+2*v1+v0+1)*h*h/4+np.abs(vals[:,0]+vals[:,3]-vals[:,1]-vals[:,2]).sum()/4+5e-6
            for k in range(2):
                if k==0:
                    a0,b0,c0=td[0],td[2],td[3];curl=vals[1,2]-vals[1,0]-vals[0,3]+vals[0,2]
                else:
                    a0,b0,c0=td[0],td[3],td[1];curl=vals[1,3]-vals[1,1]-vals[0,1]+vals[0,0]
                frac=triangle_fraction(a0,b0,c0,0.);term=h/2*frac*curl
                area-=term;sumabs+=abs(term)+h*1e-13
                if min(a0,b0,c0)<0<max(a0,b0,c0):curve_error+=h*err;crossed+=1
                band=triangle_fraction(a0,b0,c0,de)-triangle_fraction(a0,b0,c0,-de)
                miss+=h*h/2*max(0.,band+1e-8)*min(1.,max(st[i],st[i+1])+h/2)*de*u/wl**3
    guard=(1+sumabs+curve_error+miss)*(2*n*n*2e-15+1e-8)+1e-6
    # Exact chart edges on the two poles have one-form phi component +1 or -1 and zero error.
    return 4*np.pi+area-curve_error-guard,4*np.pi+area+curve_error+miss+guard,curve_error,miss,rawmin,count,crossed

def main():
    ctx.prec=160;q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda x:np.load(next(root.rglob(x)));src=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    fine=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz');data=get('analytic-reciprocal-sphere-6-0.npz')
    old=json.loads(next(root.rglob('positive-mass-root-time-certificates.json')).read_text())
    new=json.loads(next(root.rglob('joined-positive-mass-root-enclosures.json')).read_text())
    coeff=src['coeff'];v=src['donor'];target=float(src['target']);tmp=cert.build_samples(data['axes'],np.vstack((coeff,v)))
    boxes=[(r[0],r[1],r[2],0.,0.,old['halfwidth'],-r[5],max(-r[6],r[7])) for r in old['proved']]
    boxes += [(r[0],r[1],r[2],r[3],r[4],new['new_halfwidth'],-r[5],r[6]) for r in new['proved']]
    assert len(boxes)==130 and all(row[6]>0 for row in boxes)
    assert 32<=q['bits']<=38;n=q['angular'];I=cert.WorldGrid.axes(None,2*n,False,False);h=np.pi/n
    V=cert.grid(tmp[:,:,-1],I);ss=[arb.pi()*j/n for j in range(n+1)];st=np.array([cert.sm(z.sin()) for z in ss]);ct=np.array([cert.sm(z.cos()) for z in ss])
    st[0]=st[-1]=0;ct[0]=1;ct[-1]=-1;knots=np.arange(65)/4;predict=new['predict'];stations=[];covers=[]
    for j in range(16):
        X=cert.grid(tmp[:,:,j],I);T=cert.grid(tmp[:,:,j+1],I)-X
        segments=[z for z in boxes if z[0]==j];ts=sorted(set(np.arange(q['time_parts']+1)/q['time_parts'])|{x for z in segments for x in z[1:3]})
        rr={}
        for t in ts:
            applicable=[z for z in segments if z[1]<=t<=z[2]]
            def vals(z):return z[3]+z[4]*(t-(z[1]+z[2])/2)
            lo=max(vals(z)-z[5] for z in applicable);hi=min(vals(z)+z[5] for z in applicable)
            assert hi-lo>1e-7;b=np.clip(np.interp(j+t,knots,predict),lo+1e-9,hi-1e-9);Y=X+t*T+b*V;yy=integral(Y,cert.bounds(Y,n),h,st,ct,q['bits'])
            rate=max(z[6] for z in applicable)
            L=max(lo-1e-9,b+min(0,yy[0]-target)/rate-1e-8);H=min(hi+1e-9,b+max(0,yy[1]-target)/rate+1e-8)
            assert L<=H,(j,t,L,H,yy)
            rr[t]=(L,H);stations.append([j,t,b,L,H,*yy])
        for a,b in zip(ts,ts[1:]):
            z=next(z for z in segments if z[1]<=a<b<=z[2]);m=(a+b)/2;cc=z[3]+z[4]*(m-(z[1]+z[2])/2)
            ca=cc-z[4]*(b-a)/2;cb=cc+z[4]*(b-a)/2;sl=z[7]/z[6]
            # Every t is within half the time width of one of these endpoints. Enclose deviation from the same affine center.
            L=max(-z[5],min(rr[a][0]-ca,rr[b][0]-cb)-sl*(b-a)/2-1e-8)
            H=min(z[5],max(rr[a][1]-ca,rr[b][1]-cb)+sl*(b-a)/2+1e-8)
            covers.append([j,a,b,cc,z[4],L,H])
        zz=np.array(stations);ww=np.array(covers);print('GAUSS TRANSGRESSION ROOT SEGMENT',j,'point/interval widths',max(zz[:,4]-zz[:,3]),max(ww[:,6]-ww[:,5]),'min U',min(zz[:,9]),flush=True)
        np.savez_compressed(out/'true-gauss-polygonal-cut-root-values-and-continuum-enclosures.npz',stations=stations,covers=covers)
    print('INTEGRAL ROOT ACTUAL POINT AND TIME COVER',len(stations),len(covers),np.min(zz[:,9]),np.max(zz[:,7]),np.max(zz[:,8]),np.max(zz[:,4]-zz[:,3]),np.max(ww[:,6]-ww[:,5]),flush=True)
if __name__=='__main__':main()
