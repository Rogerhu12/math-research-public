"""Choose a physical height and two positive section weights from the true rim slopes.

For fixed k the scalar comparison equation is h_ZZ=k**2 h. The acceleration cost
is maximized analytically along each whole height interval at each tested angle.
"""
import numpy as np

def mode(length,k,h0,h1):
    if k<1e-9:
        p=(h1-h0)/length
        return p,p,np.zeros_like(p)
    A=k*length;sh=np.sinh(A);ch=np.cosh(A)
    p0=k*(h1-ch*h0)/sh;p1=k*(ch*h1-h0)/sh
    energy=p0**2-(k*h0)**2
    point=np.sqrt(np.maximum(0.,.5*(1+3*energy)))
    values=[]
    for slope in (p0,p1,0*p0,point,-point):
        v=np.clip(slope,p0,p1)
        values.append(k*np.sqrt(np.maximum(0.,v*v-energy))/(1+v*v)**1.5)
    return p0,p1,np.max(values,axis=0)

def fixed(p,options):
    h0,h1=p['left'][0],p['right'][0];true0,true1=p['left'][1],p['right'][1];limit=1/(2*p['r'])
    rows=[]
    for L in options['lengths']:
        for k in options['rates']:
            p0,p1,q=mode(L,k,h0,h1)
            left=(true0-p0);right=(p1-true1)
            e=[float(left.min()),float(right.min()),float((limit-q).min())]
            ids=[int(left.argmin()),int(right.argmin()),int(q.argmax())]
            rows.append(dict(L=L,k=k,clearance=e,angles=p['phi'][ids].tolist(),score=min(e[0],e[1],.35*e[2])))
    return sorted(rows,key=lambda x:-x['score'])

def measure(z,u,zl,zr,k,lower,upper):
    a=lower.section(np.full_like(u,zl),u);b=upper.section(np.full_like(u,zr),u)
    L=zr-zl
    if k>1e-9:
        denom=np.sinh(k*L)
        U=np.sinh(k*(zr-z))/denom;V=np.sinh(k*(z-zl))/denom
        Uz=-k*np.cosh(k*(zr-z))/denom;Vz=k*np.cosh(k*(z-zl))/denom
    else:
        U=(zr-z)/L;V=1-U;Uz=np.full_like(z,-1/L);Vz=-Uz
    h=U*a[0]+V*b[0]
    return np.stack((h,Uz*a[0]+Vz*b[0],k*k*h,U*a[3]+V*b[3],Uz*a[3]+Vz*b[3],U*a[5]+V*b[5]))

def budget(row):
    k,L=row['k'],row['L']
    return dict(endpoint_slopes=row['clearance'][:2],entire_height_q_limit=row['clearance'][2],
                positive_weights=True,dimensionless_rate=k*L)
