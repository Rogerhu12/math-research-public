"""Write the exact refined radial producer from the common source."""
import json
from pathlib import Path
import sys

root=Path(__file__).resolve().parent
source=json.loads((root/'radial-amplitudes-source.json').read_text())['directed_radial_amplitudes.py'].split('\n')
changes=json.loads("[[\"old\",0,76],[\"new\",[\"\",\"# High-order propagation of precisely G,G' for the chosen polynomial. I is not used by any amplitude.\",\"vpol=g.add(g.scale(g.mul(g.phi,g.phi),g.Bf**2),g.scale(g.spatial(g.phi),-g.Bf/2))\",\"vjets=[]\",\"for k in range(12):\",\"    vjets.append(g.table(g.scale(vpol,Fraction(1,factorial(k)))))\",\"    vpol=g.spatial(vpol)\",\"def gco(G,Gp,t,N):\",\"    z=[G,Gp];V=[g.val(row,t) for row in vjets[:N-1]]\",\"    for j in range(N-1):\",\"        z.append(sum((V[k]*z[j-k] for k in range(j+1)),A(0))/((j+1)*(j+2)))\",\"    return z\",\"def march(G,Gp,unused,x,h):\",\"    ta=x.tanh();tb=ta.union((x+h).tanh());V=g.val(vjets[0],tb);vv=hi(V)\",\"    M=(hi(G)+h*hi(Gp))/(1-h*h*vv/2);tau=A(0).union(h)\",\"    gc=G+tau*Gp+(-M*vv).union(M*vv)*h*h/2\",\"    gpc=Gp+tau*V*gc\",\"    z=gco(G,Gp,ta,10);rest=gco(gc,gpc,tb,11)\",\"    g1=sum((z[k]*h**k for k in range(10)),A(0))+rest[10]*h**10\",\"    gp1=sum((k*z[k]*h**(k-1) for k in range(1,11)),A(0))+11*rest[11]*h**10\",\"    return (g1,gp1,A(0)),(gc,gpc,A(0),tb,x.union(x+h))\",\"g.march=march\",\"\"]],[\"old\",76,77],[\"new\",[\"    nseg=24;degree=18;cf=make(nseg,degree+1)\"]],[\"old\",78,90],[\"new\",[\"    dmax=[[[sum((hi(a)*(A(j)*A(\\\"1.06\\\").acosh()).cosh() for j,a in enumerate(row)),A(0)) for row in slab] for slab in dc] for dc in ders]\"]],[\"old\",91,94],[\"new\",[\"    R=1/st[0];case=int(os.environ['SECTION'])\",\"    bounds=[(1024,1280,2560),(1280,2048,2560),(2048,4096,640),(4096,12800,640)]\",\"    lo0,up0,den=bounds[case];part=(lo0,up0,den)\",\"    for i in range(1024,lo0):st,_=g.march(*st,A(i)/320,step)\",\"    lo,up=lo0*(den//320),up0*(den//320);step=A(1)/den\"]],[\"old\",97,105],[\"new\",[\"            st,cell=g.march(*st,A(i)/den,step);parts.append((i,old,cell));old=st\"]],[\"old\",106,120],[\"new\",[\"            x=A(i)/den;t=x.tanh();y,js=physical(*states(x,M[0],M[1],t),1);y=y/R\"]],[\"old\",121,141],[\"new\",[\"                extension=A(1)\"]],[\"old\",142,169],[\"new\",[\"    print('TRUE_RADIAL_AMPLITUDES',case,part,out['rigorousUpper'],out['maxNode'],tailerr,flush=True)\"]],[\"old\",170,172]]")
lines=[]
for record in changes:
    if record[0]=='old':
        lines.extend(source[record[1]:record[2]])
    else:
        lines.extend(record[1])
sys.stdout.write('\n'.join(lines))
