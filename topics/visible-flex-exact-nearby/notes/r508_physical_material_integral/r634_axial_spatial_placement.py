"""Spatial heights and meridian directions at the four axial feet of one closed body."""
from pathlib import Path
import hashlib,json,math,sys
import numpy as np
from r508_material_scalar import Ball,Scalar,root_table,dot_matrix
from r508_material_field import bubble_primitives
from r634_two_actual_axis_entries import prefix

MID=5.45176731631273
ENDS=[4.671418214845624,6.230920331077978]
PI=Ball.endpoints(3.1415926535897927,3.141592653589794)
def rounded(b):
    l,h=b.hull()
    return [float(l-1e-12),float(h+1e-12)]
def vector_ball(c,r):return Ball(np.asarray(c),np.asarray(r))
def cross(a,b):
    z=[a.at(1)*b.at(2)-a.at(2)*b.at(1),a.at(2)*b.at(0)-a.at(0)*b.at(2),a.at(0)*b.at(1)-a.at(1)*b.at(0)]
    return vector_ball([x.c for x in z],[x.r for x in z])
def dot(a,b):return (a*b).sum()
def trig(b):
    # Outward Taylor at interval input, on |b|<8. No correctness assumption about libm sine.
    assert b.mag()<8
    cs=Ball(0.);sn=Ball(0.);term=Ball(1.)
    for i in range(65):
        if i%4==0:cs=cs+term
        if i%4==1:sn=sn+term
        if i%4==2:cs=cs-term
        if i%4==3:sn=sn-term
        term=term*b/(i+1)
    # The absolute Taylor truncation tails are each below 2*8^65/65!.
    return cs+Ball(0.,1e-30),sn+Ball(0.,1e-30)

def mid_frame(ref,clock,n=8192):
    Z=Scalar(ref/'meta.json',ref/'jets.bin')
    i=Z.times.searchsorted(MID,'right')-1
    v,p,h,cs=Z.data(i);x=Ball(MID)-Ball(Z.times[i]);y=x/h
    ps=Ball(0.);vs=Ball(0.)
    for j in reversed(range(len(cs))):
        ps=ps*y+cs[j]/(j+1);vs=vs*y+cs[j]/((j+1)*(j+2))
    v=v+x*(p+x*vs);p=p+x*ps
    for coef,(pa,va) in zip([Z.ca,Z.cb],bubble_primitives(MID,MID,'inside')):
        p=p+pa.rng()*coef;v=v+va.rng()*coef
    c,s=root_table(2*n);ii=2*np.arange(n//2)+1;orders=np.arange(len(v.c))[:,None];ix=(orders*ii)%(2*n)
    def arc(b,scale):
        return Ball(b.c,b.r+3.141592653589794/n*scale*(1+1e-12)+1e-15)
    co=arc(c.at(ix),orders);si=arc(s.at(ix),orders)
    a=Ball(.43);J=3*(1+a*a+2*a*arc(c.at(ii),1))/(1-a*a)
    Jy=-6*a*arc(s.at(ii),1)/(1-a*a)
    def apply(f,b):
        return dot_matrix(Ball(f.c[None,:],f.r[None,:]),b).at(0)
    f,t,ft,tt,za=(apply(v,co),apply(p,co),apply(v,-si*orders*J),
                   apply(p,-si*orders*J),apply(v,-co*orders**2*J*J-si*orders*Jy*J))
    d=[r for r in clock if r['l']<=MID<=r['r']]
    def bounds(key):return Ball.endpoints(max(r[key][0] for r in d),min(r[key][1] for r in d))
    u,w=bounds('u'),bounds('w');W=2*f-(t*t+ft*ft)/(w*w)
    C=(za+u*t)/(w*w)-1;M=(tt-u*ft)/(w*w)
    # Full true corrected launch vs original scalar on the same metric.
    Q=-w*C/W.sqrt()+Ball(0.,1e-6);P=-w*M/W.sqrt()+Ball(0.,1e-6)
    h=2*PI/n
    Om=[h*Q/J,-h*P/J,h*u/J]
    R=np.eye(3);err=0.
    for j in range(n//2):
        x,y,z=[o.c[j] for o in Om]
        B=np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])
        b=(math.sqrt(x*x+y*y+z*z)+1e-14)*(1+1e-14)
        assert b<.01
        rad=(sum(o.r[j]**2 for o in Om)**.5+1e-14)*(1+1e-13)
        # Compare each literal quadratic with the exactly orthogonal true flow:
        # Duhamel for the time-dependent skew, exponential series for its center.
        local=(rad+b**3/(6*(1-b)) + 3e-14)*(1+1e-12)
        R=R@(np.eye(3)+B+.5*(B@B))
        err=(err+(1+err)*local+2e-13)*(1+1e-14)
        assert err<.2
    return R,err

# Reuse the complete original time cell integration and exact reflection cosines.
src=prefix+'''
        starC=hull((AA+ut.at(sl)*T)/(skin*skin)-1,-7.527,-.3858)
        starW=hull(2*V-(T*T+A*A)/(skin*skin),.629,4.4271)
        d=-starW.sqrt()/(skin*starC)
        p1=T/skin
        sigma=-starW.sqrt()
        kin=Ball.endpoints(k0[sl],k1[sl])
        rate=-kin*d
        out.append(np.column_stack([nodes[:-1][sl],nodes[1:][sl]]+[v for c in (rate,p1,sigma,d) for v in c.hull()]))
    return np.concatenate(out)
'''
scope={}
exec(src,scope)
def axial_data(ref,clock):return scope['load_data'](ref,clock,2)

def run(root):
    def find(s):
        k=list(root.rglob(s));assert len(k)==1,(s,k);return k[0]
    ref=find('meta.json').parent;clockfile=find('r607-wave-clock.json')
    clock=json.loads(clockfile.read_bytes())
    br=find('legs.json').read_bytes()
    assert hashlib.sha256(br).hexdigest()=='270bf4827f653844d7655c792e2a0c9d4452dcc181e39e24afb1fbca0511f70b'
    body=json.loads(br);assert [r['leg'] for r in body]==[-1,1]
    R,err=mid_frame(ref,clock)
    axis_frames=[(Ball(np.eye(3)[:,0]),Ball(np.eye(3)[:,1]),Ball(np.eye(3)[:,2])),
                 tuple(Ball(R[:,i],np.full(3,err)) for i in range(3))]
    # Orient the axis by this ordered cross product. Reflection forces the exact norm sqrt(3)/2.
    axis=cross(axis_frames[0][1],axis_frames[1][1])/(Ball(3.).sqrt()*.5)
    arr=axial_data(ref,clockfile)
    assert arr.shape==(3484,18)
    ret=[]
    for side,(end,leg) in enumerate(zip(ENDS,body)):
        endbox=Ball(end,2.1e-12)
        el,eu=rounded(endbox);near=arr[(arr[:,0]<=eu)&(el<=arr[:,1])]
        E=leg['speedAgainstOriginal']+1e-15;Z=leg['supportFrameAgainstOriginal']+1e-15
        for ax,(U,V,N) in enumerate(axis_frames):
            angle=Ball(0.)
            for row in arr:
                l,r=row[:2]
                if side==0:
                    if r<=el or l>=MID:continue
                    width=Ball.endpoints(max(0.,min(r,MID)-max(l,eu)),max(0.,min(r,MID)-max(l,el)))+Ball(0.,3e-14)
                    width=-width
                else:
                    if l>=eu or r<=MID:continue
                    width=Ball.endpoints(max(0.,min(r,el)-max(l,MID)),max(0.,min(r,eu)-max(l,MID)))+Ball(0.,3e-14)
                # -k(d-d*) is bounded by sqrt(k) E. The integral holds to the actual root.
                angle=angle+width*(Ball.endpoints(row[2+ax],row[4+ax])+Ball(0.,4.0*E+1e-13))
            cs,sn=trig(angle)
            u=cs*U+sn*N;normal=-sn*U+cs*N
            z1=Ball.endpoints(np.min(near[:,6+ax]),np.max(near[:,8+ax]))+Ball(0.,Z)
            s=Ball.endpoints(np.min(near[:,10+ax]),np.max(near[:,12+ax]))+Ball(0.,Z)
            x=z1*u+s*normal
            # b=a cross V is the signed horizontal basis on the corresponding reflection plane.
            horizontal=cross(axis,V)
            ret.append(dict(side=['S','N'][side],theta=['0','pi/3'][ax],angle=rounded(angle),
                height=rounded(dot(axis,x)),signedRadius=rounded(dot(horizontal,x)),
                meridianVertical=rounded(dot(axis,u)),normalVertical=rounded(dot(axis,normal)),
                position=[rounded(x.at(l)) for l in range(3)]))
    print(json.dumps({'frameRadius':err,'axis':[rounded(axis.at(l)) for l in range(3)],'feet':ret},indent=2))
if __name__=='__main__':run(Path(sys.argv[1]))
