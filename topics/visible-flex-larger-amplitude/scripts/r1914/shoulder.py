"""Positive outward principal direction on the actual northern shoulder."""
from pathlib import Path
import os,json,math
import actual_endpoints as p
import directed_geometry as g
A=g.A;one=A(1);zero=A(0);sq=g.square
b=g.ar('.004');d=g.hull(g.ar('.00000176'),g.ar('.00000668'))
s=(1+sq(b)).sqrt();c=(1+sq(b)+sq(d)).sqrt()
def test(data,q):
    r,rp,rpp,a,ap,app,z,zp,zpp,h,hp,hpp=data
    C=q.cos();S=q.sin();co=(2*q).cos();si=(2*q).sin()
    def vector(u,v,w,x,y,t):
        R=u+x;T=v+y;Z=w+t;M=w-t
        px=C*R-S*T;mx=C*(u-x)-S*(v-y)
        X=c*px+d*mx
        delta=((c-s)*px+d*mx-2*b*t)/s
        return R+C*delta,T-S*delta,(b*X+sq(b)*M+Z)/s
    e=g.e
    P=vector(r,zero,h,e*a*co,-e*a*si/2,e*z*co)
    U=vector(rp,zero,hp,e*ap*co,-e*ap*si/2,e*zp*co)
    V=vector(zero,r,zero,-3*e*a*si/2,zero,-2*e*z*si)
    UU=vector(rpp,zero,hpp,e*app*co,-e*app*si/2,e*zpp*co)
    UV=vector(zero,rp,zero,-3*e*ap*si/2,zero,-2*e*zp*si)
    VV=vector(-r,zero,zero,-3*e*a*co,-3*e*a*si/2,-4*e*z*co)
    N=g.cross(V,U)
    a,m,z=[-g.dot(N,X) for X in (UU,UV,VV)]
    return (a,z,sq(m)-a*z,g.dot(N,P),a*g.norm2(V)+z*g.norm2(U)-2*m*g.dot(U,V))
def main():
    i0=int(os.environ['SECTION'])
    left=512*i0;right=left+512
    step=one/640;st=(one,zero,zero)
    minima=[A(100)]*5
    counts=[0]*3;bad=[];radial=0
    def angles(data,l,h,dep):
        out=test(data,g.hull(l,h))
        for index in (1,0,2):
            if out[index]>0:
                counts[index]+=1
                minima[index]=min(minima[index],g.lo(out[index]))
                for j in (3,4):minima[j]=min(minima[j],g.lo(out[j]))
                return True
        if dep>=10:return False
        m=(l+h)/2
        return angles(data,l,m,dep+1) and angles(data,m,h,dep+1)
    def cover(st,x,step,dep):
        nonlocal radial
        radial+=1
        nxt,cell=g.march(*st,x,step)
        data=g.cap_fields(cell)[0]
        if angles(data,zero,A.pi(),0):return nxt
        if dep==5:
            sample=[test(data,j*A.pi()/128) for j in range(129)]
            j=min(range(129),key=lambda i:max(g.hi(v) for v in sample[i][:3]))
            bad.append([str(x),j,list(map(str,sample[j]))])
            print('UNRESOLVED_K',bad[-1],flush=True)
            return nxt
        mid=cover(st,x,step/2,dep+1)
        if bad:return nxt
        return cover(mid,x+step/2,step/2,dep+1)
    for i in range(right):
        if i<left:st=g.march(*st,i*step,step)[0]
        else:st=cover(st,i*step,step,0)
        if bad:break
    report=dict(start=left,last=i+1,passage=not bad,counts=counts,radial=radial,minima=list(map(str,minima)),failures=bad)
    print('OUTWARD_SIGN',json.dumps(report),flush=True)
    Path('coupled-report.json').write_text(json.dumps(report)+'\n')
if __name__=='__main__':main()
