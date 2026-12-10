"""Signed spatial orientations of the two full nearest-point collars."""
from pathlib import Path
import numpy as np
import sys

# Intersect the same radial partition with the two certified root boxes.
src=Path(__file__).with_name('r634_original_physical_curvature_slopes.py').read_text()
p=src[:src.index('        Ct=(AAA')]
p=p.replace('    def column(key,side):','''    sel=np.flatnonzero(((nodes[:-1]<=S+2.1e-12)&(nodes[1:]>=S-2.1e-12))|
                      ((nodes[:-1]<=N+2.1e-12)&(nodes[1:]>=N-2.1e-12)))
    vlist=[vlist[i] for i in sel];plist=[plist[i] for i in sel]
    ix=ix[sel]
    def column(key,side):''')
exec(p+'''
        D=V0.sqrt()
        for j,old in enumerate(sel[sl]):
            cut=slice(0,n//2+1)
            def one(z):return z.at((j,cut))
            qi,pi=one(-skin*C/D),one(-skin*M/D)
            out.append((nodes[old],nodes[old+1],skin.at((j,0)),ut.at((j,0)),qi,pi,
                        [one(T/W)+Ball(0.,2.1e-6),one(A/W)+Ball(0.,2.1e-6),-one(D)],angJ.at(cut)))
    return out
''')

def rotation(vel,n):
    # Fourth degree polynomial. Measure the local error by real Duhamel.
    centers=np.array([v.c+np.zeros(n//2+1) for v in vel]).T
    radii=np.array([v.r+np.zeros(n//2+1) for v in vel]).T
    sizes=np.sum(np.abs(centers)+radii,axis=1)
    assert sizes.max()<20 and n>=16384
    frames=[];err=[];r=np.eye(3);e=0.
    for i,((a,b,c),radius) in enumerate(zip(centers,radii)):
        step=2*np.pi/n*(.5 if i in [0,n//2] else 1.)
        g=step*np.array([[0.,-c,b],[c,0.,-a],[-b,a,0.]])
        t=np.eye(3)+g@(.5*np.eye(3)+g@(np.eye(3)/6+g/24))
        frames.append(r)
        err.append(e+step*sizes[i]*1.000001+1e-10)
        r=r+r@(g@t)
        e+=step*sum(radius)*1.000001+2e-11
    assert np.max(np.abs(frames))<1.01 and e<.2
    print('angular placement',e+1e-10,'range',max(err))
    return np.stack(frames),np.array(err),r,e+1e-10

def dot3(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cross3(a,b):return [a[i]*b[j]-a[j]*b[i] for i,j in [(1,2),(2,0),(0,1)]]
def low(x):return x.hull()[0]-1e-12
def high(x):return x.hull()[1]+1e-12
def lo(x):return float(np.min(low(x)))
def hi(x):return float(np.max(high(x)))
def project(rows,x):return [dot3(a,x) for a in rows]

def test(n,l,r,w,u,q,p,z,J):
    s=-1 if l<5.4 else 1
    print('leg',s,l,r)
    f,err,rend,eend=rotation([q/J,-p/J,u/J],n)
    # The unrolled reference is normalized to the identity at angle zero.
    df,dq,dp,dz=(.00018840,.055993,.026661,.00050907) if s<0 else (.00001626,.007641,.001976,.00004430)
    df+=2e-7
    V0=[Ball(t,df) for t in [0.,1.,0.]]
    Vk=[Ball(t,df+eend) for t in rend[:,1]]
    axis=cross3(V0,Vk)
    frame=[[Ball(f[:,i,j],err+df) for j in range(3)] for i in range(3)]
    z=[v+Ball(0.,dz) for v in z]
    q=q+Ball(0.,dq);p=p+Ball(0.,dp)
    print('sector cosine',lo(dot3(V0,Vk)),hi(dot3(V0,Vk)))
    print('axial speed',lo(q),hi(q),'mixed',lo(p),hi(p))
    # Compare the physical traceless shape at the exact root with the rotational disk.
    weight=np.full(n//2+1,2.0)
    weight[0]=weight[-1]=1.
    excess=(q/J*weight).sum(axis=0)*(3/n)-(1-u*u).sqrt()
    print('mean difference',lo(excess),hi(excess))
    real=p*p/q-q+(1-u*u).sqrt()
    axis_u=dot3(axis,[row[0] for row in frame])
    axis_v=dot3(axis,[row[1] for row in frame])
    dg=-2*axis_u*(1+(1-u*u).sqrt()/(p*p/q+q))*p+axis_v*real
    print('phase derivative separation',float(max(np.max(low(dg)),np.max(low(-dg)))),
          'axial tangent',lo(axis_u),hi(axis_u))
    imag=s*2*p
    size2=real*real+imag*imag
    print('twice-relative-radius squared upper',hi(size2),'axial reserve',lo(1-u*u-size2))
    marks=np.stack([low(real),low(imag),low(-real),low(-imag)])
    best=marks.argmax(axis=0)
    best[0]=2;best[-1]=0
    jumps=(np.diff(best)+2)%4-2
    clearance=marks[best,np.arange(len(best))].min()
    print('shape winding',float(clearance),int(np.max(np.abs(jumps))),int(jumps.sum()),3*int(jumps.sum())/2)
    def arc(y,h):
        pos=[z[0]+s*y,z[1],z[2]+h]
        tan=[-h*p,w+s*y*u-h*q,s*y*p]
        x=project(frame,pos);vel=project(frame,tan)
        det=tan[1]*(-pos[2])+tan[2]*pos[1]
        az=dot3(cross3(x,vel),axis)
        nrm=[frame[i][2] for i in range(3)]
        radial=dot3(x,vel)*dot3(cross3(x,nrm),axis)-pos[2]*az
        return [lo(tan[1]),lo(det),lo(s*dot3(x,axis)),lo(az),lo(radial)],x,vel
    for yend in [0.,.127]:
        b=Ball(yend,1e-13)
        out,x,vel=arc(b,Ball(0.,.127000001))
        for v,sign in [(V0,1),(Vk,-1)]:
            d=low(sign*dot3(x,v))[::sign]
            t=low(dot3(vel,v))[::sign]
            m=np.maximum.accumulate(-t)
            out.append(float(np.min(np.maximum(d,-m))))
        h=Ball(0.,.127000001)
        trans=s*((z[0]+s*b)*(w+s*b*u-h*q)+h*p*z[1])
        print('circle',yend,'winding test',out,'vertical sweep',lo(trans),hi(trans))
    print('full skirt',arc(Ball(.0635,.063500001),Ball(0.,.127000001))[0])
    vals=[]
    for a in range(2):
        y=Ball(.03175*(1+2*a),.031750001)
        for b in range(-2,2):
            h=Ball(.03175*(1+2*b),.031750001)
            out,x,vel=arc(y,h)
            for v,sign in [(V0,1),(Vk,-1)]:
                d=low(sign*dot3(x,v))[::sign]
                t=low(dot3(vel,v))[::sign]
                out.append(float(np.min(np.maximum(d,np.minimum.accumulate(t)))))
            out.append(lo(s*((z[0]+s*y)*(w+s*y*u-h*q)+h*p*z[1])))
            b0=Ball(.127,1e-13)
            out.append(lo(s*((z[0]+s*b0)*(w+s*b0*u-h*q)+h*p*z[1])))
            vals.append(out)
    print('subdivided full skirt',np.min(vals,axis=0).tolist())

if __name__=='__main__':
    n=16384
    rows=load_data(Path(sys.argv[1]),Path(sys.argv[2]),n)
    assert min(a[0] for a in rows)<5<max(a[0] for a in rows)
    for row in rows:test(n,*row)
