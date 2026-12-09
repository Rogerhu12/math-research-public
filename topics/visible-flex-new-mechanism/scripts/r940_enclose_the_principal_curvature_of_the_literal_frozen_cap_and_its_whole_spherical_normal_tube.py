"""Quantitative normal tube of the same complete centered cap already defined by its frozen coefficients."""
import json,sys,time
from pathlib import Path
import numpy as np
from flint import arb,ctx
from r940_enclose_all_three_Gram_entries_of_the_literally_closed_frozen_cap_on_every_Fourier_and_Hermite_material_point import I,ex,out,low,lookup,angular,evaluate,midpoint,decode,det,bil,upward,tiny,material_layout

def weights2(v,step):
    rows=((1,0,0,-10,15,-6),(0,0,0,10,-15,6),(0,1,0,-6,8,-3),(0,0,0,-4,7,-3),(0,0,.5,-1.5,1.5,-.5),(0,0,0,.5,-1,.5))
    ans=[]
    for p,k in zip(rows,(0,0,1,1,2,2)):
        a=arb(0)
        for i in range(5,1,-1):a=a*v+ex(p[i])*i*(i-1)
        ans.append(a*step**(k-2))
    return ans

def second_lookup(values,P):
    rows=[[midpoint(w) for w in weights2(x,arb(1)/P)] for x in values]
    return np.array([[t for t,e in a] for a in rows]),np.array([[e for t,e in a] for a in rows])

def derivative_coefficients(c,P):
    # Special end coefficient for Chebyshev T_0 in the first-kind expansion.
    n=len(c)-1;out0=[arb(0) for _ in range(n+2)]
    for j in range(n,0,-1):
        out0[j-1]=out0[j+1]+2*j*ex(c[j])
    out0[0]/=2
    return [t*2*P for t in out0[:n]]

def mass(values,grid,err):
    n=len(values);v=[midpoint(t) for t in values];ss=np.zeros(len(grid))
    for k,(q,e) in enumerate(v):ss+=q*grid[:,k]
    e=out(sum(ex(z) for _,z in v)+sum(abs(t) for t in values)*ex(1e-13)+ex(err))
    return I(ss[:,None],e)

def centered_upper(x,fac):
    # Subtract a constant before applying the polynomial norm inequality. The constant itself is exact binary64.
    c=float(.5*np.max(x.a)+.5*np.min(x.a))
    return abs(ex(c))+fac*ex((x-c).absmax())

def certify(path,split,parts,checkpoint,metric_error=1e-6):
    z=np.load(path);H=z['H'];Z=z['Z'];co=z['mass'];modes=z['horizontal_modes'];P=len(co)
    mass_record=json.loads((path.parent/'certified-frozen-mass.json').read_text());P,K,gdeg,sdeg,nt=material_layout(path,z,mass_record)
    em=mass_record['complete_mass_absolute_error']
    deg=40;radius=arb(1)/160;half=arb(1)/(2*P);q=half/radius;large=ex(mass_record.get('disk_absolute_mass_upper',1e15))
    tay=large*q**(deg+1)/(1-q)
    tprime=large/radius*q**deg*((deg+1)-deg*q)/(1-q)**2
    emp=out(tprime+deg**2/half*(tay+ex(em)))
    nr=384;cs,si=lookup(nt);e=(I(cs[None,:],3e-16),I(si[None,:],3e-16));et=(-e[1],e[0])
    def four(c,k,table,ord,sgn=1):
        if ord==0:return angular(c,k,table,nt)
        if ord==1:return angular(c,k,table,nt,sgn)
        w=-(k*k);c1=c*w
        v,er=angular(c1,k,table,nt)
        er=er+1.e-14*(np.sum(abs(c1),axis=-1,keepdims=True)+tiny)
        return v,er*(1+1e-14)+tiny
    j2=2*np.arange(1,K+1)
    hh=(four(H,modes,cs,0),four(H,modes,si,0))
    ht=(four(H,modes,si,1,-1),four(H,modes,cs,1,1))
    htt=(four(H,modes,cs,2),four(H,modes,si,2))
    bb=four(Z[:,:,1:],j2,cs,0);bt=four(Z[:,:,1:],j2,si,1,-1);btt=four(Z[:,:,1:],j2,cs,2)
    v0=(Z[:,:,:1],np.zeros_like(Z[:,:,:1]))
    M,Mr,uu,mc=decode(P,nr,40);v2,er2=second_lookup(uu,P);M.append(v2);Mr.append(er2)
    # E11, E12 and E22 have degree at most 160 in y and 210 in theta for every constant choice of both error parameters.
    fac=1/((1-(arb.pi()*160/(2*nr))**2/2)*(1-(arb.pi()*int(sdeg)/nt)**2/2))
    if not 0<=metric_error<1:raise ValueError("a verified relative lower metric eigenvalue is required")
    gs=arb(1)-ex(metric_error);start,stop=P*split//parts,P*(split+1)//parts;rows=[];t0=time.perf_counter()
    for j in range(start,stop):
        yl=arb(j)/P;yu=arb(j+1)/P;masslo=ex(co[j,0])-sum(abs(ex(v)) for v in co[j,1:])-ex(em)
        if not masslo>0:raise ArithmeticError(("mass",j))
        dlo=yl**6+(1-yu**4)*masslo**2
        yp=[midpoint((j+t)/P) for t in uu]
        y=I(np.asarray([a for a,e0 in yp])[:,None],np.asarray([e0 for a,e0 in yp])[:,None]);y2=y*y;y3=y*y2;y4=y2*y2;y5=y2*y3;y6=y3*y3;y7=y6*y;y10=y4*y6;s=1-y4;sy=-4*y3
        m=mass([ex(a) for a in co[j]],mc,em);my=mass(derivative_coefficients(co[j],P),mc,emp)
        d=y6+s*m*m;dp=6*y5+sy*m*m+2*s*m*my
        ev=lambda stack,ord=0:evaluate(stack,j,M[ord],Mr[ord])
        h=tuple(ev(x) for x in hh);hy=tuple(ev(x,1) for x in hh);hyy=tuple(ev(x,2) for x in hh)
        at=tuple(t+ev(x) for t,x in zip(et,ht));aty=tuple(ev(x,1) for x in ht)
        a=tuple(t+v for t,v in zip(e,h));htt0=tuple(ev(x) for x in htt)
        l=tuple(-y3*aa+s*.5*bp for aa,bp in zip(a,hy))
        ly=tuple(-3*y2*aa-3*y3*bb1+s*.5*bb2 for aa,bb1,bb2 in zip(a,hy,hyy))
        b=ev(bb);by=ev(bb,1);bz=ev(v0)+s*b;bzy=ev(v0,1)+sy*b+s*by
        bzyy=ev(v0,2)-12*y2*b+2*sy*by+s*ev(bb,2);uu0=7*bz+y*bzy;uuy=8*bzy+y*bzyy
        bth=ev(bt);bthy=ev(bt,1)
        w=m+.5*y6*uu0;wy=my+3*y5*uu0+.5*y6*uuy
        nh=(w*at[1]-y7*bth*l[1], -w*at[0]+y7*bth*l[0]);nz=det(at,l)
        e11=s*bil(nh,tuple(2*d*v-dp*v0 for v,v0 in zip(ly,l)))+nz*(2*d*(-2*y3*w+s*wy)-s*w*dp)
        e12=s*bil(nh,aty)+nz*(-2*y10*bth+s*(7*y6*bth+y7*bthy))
        e22=bil(nh,tuple(d*(v+q0)-s*(m*m*aa+.5*y3*ay) for v,q0,aa,ay in zip(htt0,h,a,hy)))+nz*(d*y7*ev(btt)-y3*w)
        b1=centered_upper(e11,fac)/(4*dlo**2*dlo.sqrt());b2=centered_upper(e12,fac)/(2*dlo);b3=centered_upper(e22,fac)/(dlo*dlo.sqrt())
        kap=out((max(b1,b3)+b2)/gs**2)
        if not np.isfinite(kap):raise ArithmeticError(("curvature",j))
        rows.append([j,kap,out(b1),out(b2),out(b3)])
        if j%8==7:
            checkpoint.write_text(json.dumps(rows,separators=(',',':'),allow_nan=False));print("CERTIFIED CAP CURVATURE CELL",j,max(v[1] for v in rows),flush=True)
    return dict(cells=[start,stop],count=len(rows),max_abs_principal_curvature=max(v[1] for v in rows),maximum_cell=max(rows,key=lambda a:a[1])[0],first_metric_error_required=metric_error,mass_error=em,mass_derivative_error=emp,degree=[160,int(sdeg)],sample=[nr+1,nt],norm_factor=out(fac),elapsed=time.perf_counter()-t0),rows

if __name__=='__main__':
    base,outdir=map(Path,sys.argv[1:3]);part,parts=map(int,sys.argv[3:5]);outdir.mkdir(exist_ok=True)
    p,=base.rglob('frozen-closed-polynomial-cap-and-mass.npz')
    st,rows=certify(p,part,parts,outdir/('curvature-prefix-'+str(part)+'.json'))
    (outdir/('full-cap-curvature-'+str(part)+'.json')).write_text(json.dumps(dict(summary=st,rows=rows),separators=(',',':'),allow_nan=False))
    print('WHOLE LITERAL CAP CURVATURE',json.dumps(st,separators=(',',':')),flush=True)