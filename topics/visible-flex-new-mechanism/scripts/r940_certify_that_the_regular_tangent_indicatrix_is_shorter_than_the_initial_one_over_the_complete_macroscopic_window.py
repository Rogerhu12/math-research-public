"""Certify the spherical arc length inequality needed for the closed spatial
corrugation, using the exact analytic h derivative at the initial endpoint."""
from flint import arb,ctx
import json
ctx.prec=104
A=arb;R=A('0 +/- 1');pi=A.pi()
def tab(n):
    d=pi/(4*n);out=[]
    for j in range(n):
        t=(A(j)+A(1)/2+R/2)*d
        out.append((t.sin(),t.cos(),(2*t).sin(),(2*t).cos(),(3*t).sin(),(3*t).cos(),(6*t).sin(),(6*t).cos()))
    return out
def dot(v,w):return sum(x*y for x,y in zip(v,w))
def cross(v,w):return (v[1]*w[2]-v[2]*w[1],v[2]*w[0]-v[0]*w[2],v[0]*w[1]-v[1]*w[0])
def value(table,h,diff):
    a=(A(3)/10)*(1-h);v0=4*(A(3)/10).sqrt();z=v0*(1-h);b=-A(99)*h/200;tot=A(0)
    for sn,cs,s2,c2,s3,c3,s6,c6 in table:
        w=(-sn-3*a*s3,cs-3*a*c3,z*c2+b*c6);v=(-cs-9*a*c3,-sn+9*a*s3,-2*z*s2-6*b*s6)
        p=cross(w,v);nn=dot(w,w);pn=dot(p,p).sqrt();sp=pn/nn
        if diff:
            dh=(A(9)*s3/10,A(9)*c3/10,-v0*c2-A(99)*c6/200)
            dv=(A(27)*c3/10,-A(27)*s3/10,2*v0*s2+A(297)*s6/100)
            da=cross(dh,v);db=cross(w,dv)
            sp=(dot(p,da)+dot(p,db))/(pn*nn)-2*sp*dot(w,dh)/nn
        tot+=sp
    return tot*(2*pi/len(table))
def main():
    tree={};out=[]
    for n in (512,1536,4096):
        table=tab(n);initial=value(table,A(0),False)
        boxes=[(j,32) for j in range(32)] if not tree else list(tree.keys());tree={}
        for j,den in boxes:
            h=(A(j)+A(1)/2+R/2)*7/(10*den)
            ah=A(7*j)/(10*den);bh=A(7*(j+1))/(10*den)
            top=value(table,h,False)
            if top<initial:out.append([j,den,n,'value',str((top/initial).upper())]);continue
            slope=value(table,h,True)
            if (slope<0 and (j==0 or value(table,ah,False)<initial)) or (slope>0 and value(table,bh,False)<initial):
                out.append([j,den,n,'derivative and endpoint',str(slope)]);continue
            tree[(2*j,den*2)]=True;tree[(2*j+1,den*2)]=True
        if not tree:break
    from fractions import Fraction as F
    assert sum((F(1,b[1]) for b in out),F())+sum((F(1,b[1]) for b in tree),F())==1
    report=dict(certified=out,remaining=list(tree),initial=str(initial))
    with open('directed-spherical-shortness-under-the-regular-torus-clock.json','w') as f:json.dump(report,f)
    print('RESULT '+json.dumps(dict(certified=len(out),remaining=list(tree),initial=str(initial),
         initial_box=next((b for b in out if b[0]==0),None)),separators=(',',':')))
if __name__=='__main__':main()
