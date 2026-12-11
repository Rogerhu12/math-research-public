"""Enclose the actual convex area parameter with rational inner/outer polar polytopes."""
import json, math, sys
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull,HalfspaceIntersection
from scipy.optimize import linprog
from flint import arb,ctx
from r940_certify_a_common_area_window_for_moving_convex_rolling_cores_which_expose_an_entire_new_material_ball import face_order,cross,dot
from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import ar,Directed,Boundary,load_single,norm

Q=8192
EPS=F(1,3000)
def face_data(array):
    z=np.unique(np.asarray(array,dtype=np.int64),axis=0)
    shape=ConvexHull(z);best=int(np.abs(z).max());fac={}
    mean=[int(z[:,i].sum()) for i in range(3)]
    for tri in shape.simplices:
        a,b,c=([int(x) for x in z[k]] for k in tri)
        n=cross([v-w for v,w in zip(b,a)],[v-w for v,w in zip(c,a)])
        g=math.gcd(*n)
        if not g:continue
        n=[v//g for v in n];h=dot(a,n)
        if dot(n,mean)>h*len(z):n=[-v for v in n];h=-h
        tag=tuple(n+[h])
        if tag in fac:continue
        if best*sum(map(abs,n))+abs(h)<2**62:v=z@np.array(n,dtype=np.int64)-h
        else:v=z.astype(object)@np.array(n,dtype=object)-h
        if v.max()!=0:continue
        ring=face_order(z,np.flatnonzero(v==0),n)
        if len(ring)>=3:fac[tag]=ring
    ed=defaultdict(list);used=set()
    for f,ring in fac.items():
        used.update(ring)
        for i,j in zip(ring,ring[1:]+ring[:1]):ed[tuple(sorted((i,j)))].append(f)
    assert len(used)-len(ed)+len(fac)==2 and all(len(v)==2 for v in ed.values())
    return z,fac,ed


def pfaces(z):
    z,faces,_=face_data(z)
    return [(n[:3],F(n[3],Q)) for n in faces]


def enc(x):
    return arb(x.numerator)/x.denominator


def outer_plane(n,b):
    # Normalize to a convenient rational scale without rounding inward.
    h=F(math.ceil(float(b.upper())*2**24)+1,2**24)
    assert enc(h)>b
    return tuple(int(t) for t in n),h


def normal_bank(N):
    j=np.arange(N);z=1-2*(j+.5)/N;t=np.pi*(3-np.sqrt(5))*j
    v=np.column_stack((np.sqrt(1-z*z)*np.cos(t),np.sqrt(1-z*z)*np.sin(t),z))
    return np.unique(np.vstack((np.rint(1024*v).astype(int),1024*np.eye(3,dtype=int),-1024*np.eye(3,dtype=int))),axis=0)


def material_sites(cfg):
    V=[[ar(s)*ar('1.0001') for s in t] for t in cfg['convex_vertices']];M=[]
    for x,y in zip(V,V[1:]+V[:1]):
        e=[j-i for i,j in zip(x,y)]
        n=math.ceil(float((norm(e)/ar('.05')).upper()))+1
        for k in range(n):M.append([i+k*j/n for i,j in zip(x,e)])
    for c,r in [(['-2','3.125'],'1.34'),(cfg['southern_ball_center'],'1.34'),(cfg['free_planar_center'],'.52'),(['-.28','2.47'],'.71')]:
        x,y=map(ar,c);R=ar(r)
        for j in range(256):
            ang=2*arb.pi()*j/256;M.append([x+R*ang.cos(),y+R*ang.sin()])
    assert len(M)<3000
    return M


def rounded(vals):
    ints=[int(round(float(v.mid())*Q)) for v in vals]
    assert norm([abs(v-arb(i)/Q).upper() for v,i in zip(vals,ints)])<enc(EPS)
    return ints


def inner_position(d,s):
    g,a=d.at(s);a+=arb(0,ar('.000021'));r=ar('.90')
    return [g[0]-r*a.sin(),g[1]+r*a.cos()]


def cylinder(d,count=3072):
    lo,hi=ar('-6.688')+ar('.00009'),ar('5.945')-ar('.00009')
    v=np.unique(np.array([rounded(inner_position(d,lo+(hi-lo)*i/count)) for i in range(count+1)]),axis=0)
    hull=ConvexHull(v);v=v[hull.vertices];c=np.array([8000,9700])
    # Every point comes from the untouched front, clear of the two rounded corners.
    # The other front positions are within .0021; the return chord and the joins add <.0004.
    assert (hi-lo)/(2*count)+ar('.0004')+enc(EPS)<ar('.003')
    normals=[]
    for a,b in zip(v,np.roll(v,-1,axis=0)):
        dx,dz=[int(k) for k in b-a];n=(dz,-dx);k=int(n[0]*int(a[0])+n[1]*int(a[1]))
        assert (k-int(n@c))**2>Q**2*(n[0]**2+n[1]**2)/25 and k>int(n@c)
        normals.append((n,k))
    # Contract by 1% about c, paying 2e-3 of inward support >= all position and gauge errors.
    ins=[];outs=[]
    for (a,b),h in normals:
        n=(a,0,b);p=a*int(c[0])+b*int(c[1])
        ins.append((n,F(99*h+p,100*Q)))
        outs.append(outer_plane(n,arb(h)/Q+ar('.003')*arb(a*a+b*b).sqrt()))
    return ins,outs


def prepare(d,M,phase,bank,cy):
    t=ar(phase);P=[]
    for x,y in M:
        s=x*t.cos()-y*t.sin();v=inner_position(d,s)
        P.append(rounded([v[0],x*t.sin()+y*t.cos(),v[1]]))
    P=np.array(P,dtype=int)
    O=np.array([.67,0,.91]);S=3.52+5.4*(.86-float(phase))
    unit=bank/np.linalg.norm(bank,axis=1)[:,None]
    chosen=P[np.argmax(P@bank.T,axis=0)]
    sphere=np.rint(Q*(O+(S-.002)*unit)).astype(int)
    radius=F('3.52')+F('5.4')*(F('.86')-F(phase))
    for v in sphere:
        assert sum((F(int(x),Q)-y)**2 for x,y in zip(v,[F('.67'),F(0),F('.91')]))<(radius-F('.001'))**2
    base_low=cy[0]+pfaces(sphere);base_hi=list(cy[1]);pr=[]
    for n,v in zip(bank,chosen):
        n=tuple(map(int,n));ln=arb(dot(n,n)).sqrt()
        base_hi.append(outer_plane(n,ar('.67')*n[0]+ar('.91')*n[2]+enc(radius)*ln))
        pr.append((n,F(dot(n,list(map(int,v))),Q),ln))
    def tables(lam):
        lam=F(lam);G=np.rint(chosen+Q*(float(lam)-.003)*unit).astype(int)
        for x,y in zip(G,chosen):
            assert sum(F(int(z),Q)**2 for z in x-y)<(lam-F('.0025'))**2
        # After paying coordinate error and entropy, every lower cloud point is strictly inside V.
        assert (lam-F('.0025')+EPS)**2/2+F('.0000041')<lam**2/2-F('.000002')
        lo=base_low+pfaces(np.vstack((P,G)))
        hi=base_hi+[outer_plane(n,enc(h)+(enc(lam)+enc(EPS))*ln) for n,h,ln in pr]
        return lo,hi
    return tables


def dual(planes,side,verified,precision=8192,margin=F(".003")):
    Q=precision
    assert 3*20**2<(2*Q*margin)**2
    normals=np.asarray([n for n,b in planes],dtype=float);cut=np.asarray([float(b) for n,b in planes])
    lengths=np.linalg.norm(normals,axis=1);NN=normals/lengths[:,None];bb=cut/lengths
    sol=linprog([0.,0.,0.,-1.],A_ub=np.c_[NN,np.ones(len(bb))],b_ub=bb,bounds=[(None,None)]*4,method='highs')
    assert sol.success and sol.x[3]>.03
    cc=[F(int(round(x*Q)),Q) for x in sol.x[:3]]
    # Applicable outer body lies within distance 20 of cc by the genuine sphere.
    assert np.linalg.norm(sol.x[:3])+9.4<20
    shift=1+margin if side=='lo' else 1-margin;zz=[]
    for n,b in planes:
        h=b-dot(n,cc);assert h>0
        zz.append([int(round(Q*shift*int(x)/h)) for x in n])
    # dyadic rounding times |X-C| <= sqrt(3)*20/(2*8192)<.003.
    if not verified:
        zz=np.unique(zz,axis=0);du=ConvexHull(zz)
        v=-Q*du.equations[:,:3]/du.equations[:,3,None]
        v=np.unique(np.round(v,11),axis=0);h=ConvexHull(v);edges={}
        for j,tri in enumerate(h.simplices):
            for a,b in zip(tri,np.roll(tri,-1)):
                ed=tuple(sorted((a,b)))
                if ed in edges:
                    k=edges[ed];u=h.equations[k,:3];w=h.equations[j,:3]
                    edges[ed]=np.linalg.norm(v[a]-v[b])*np.arctan2(np.linalg.norm(np.cross(u,w)),u@w)
                else:edges[ed]=j
        return h.area+.9*sum(edges.values())+4*np.pi*.9**2,None
    z,fac,edges=face_data(zz);v={}
    for n in fac:
        assert n[3]>0
        v[n]=[arb(Q*int(a))/int(n[3]) for a in n[:3]]
        assert norm(v[n])<20
    adjacency=defaultdict(list);twoM=arb(0)
    for (i,j),(f,g) in edges.items():
        n=list(map(int,z[i]));m=list(map(int,z[j]));cr=cross(n,m)
        phi=arb.atan2(arb(dot(cr,cr)).sqrt(),arb(dot(n,m)))
        twoM+=norm([a-b for a,b in zip(v[f],v[g])])*phi
        adjacency[i].append((f,g));adjacency[j].append((f,g))
    area=arb(0)
    for i,links in adjacency.items():
        adj=defaultdict(list)
        for f,g in links:adj[f].append(g);adj[g].append(f)
        assert all(len(a)==2 for a in adj.values())
        first=next(iter(adj));old=None;k=first;ring=[]
        while k not in ring:
            ring.append(k);m=next(x for x in adj[k] if x!=old);old,k=k,m
        assert k==first and len(ring)==len(adj)
        S=[arb(0),arb(0),arb(0)]
        for f,g in zip(ring,ring[1:]+ring[:1]):
            cr=cross(v[f],v[g]);S=[x+y for x,y in zip(S,cr)]
        n=list(map(int,z[i]));area+=abs(dot(S,n))/(2*arb(dot(n,n)).sqrt())
    return area+ar('.9')*twoM+4*arb.pi()*ar('.9')**2,twoM/2+4*arb.pi()*ar('.9')


def main():
    ctx.prec=160;q=json.loads(Path(sys.argv[1]).read_text());base=json.loads(Path(sys.argv[2]).read_text())
    ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4])
    out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    d=Directed(Boundary(ws[pg['waist']],pg).waist);M=material_sites(base);cy=cylinder(d);bank=normal_bank(q['directions'])
    record=[]
    for phase in q['phases']:
        calc=prepare(d,M,phase,bank,cy);cache={}
        def data(z):
            k=round(z,5)
            if k not in cache:cache[k]=calc(str(k))
            return cache[k]
        row={'phase':phase}
        for key,which,idx,target in [('lambda_lo','hi',1,123.999998),('lambda_hi','lo',0,124.)]:
            lo=.03;hi=12.
            for j in range(q['bisections']):
                mid=(lo+hi)/2;terms=data(mid)[idx]
                val,_=dual(terms,which,False)
                if val<target:lo=mid
                else:hi=mid
            at=round(lo if idx==1 else hi,5)
            A,H=dual(data(at)[idx],which,True)
            assert (A<ar('123.999998') if idx else A>ar('124.0')),(phase,which,at,A)
            row[key]=at;row['area_at_'+key]=str(A)
            # For the actual mean of the real lambda(t), bracket by the opposite body at each parameter end.
            opp='lo' if idx else 'hi';Aw,Hw=dual(data(at)[1-idx],opp,True)
            row['integral_mean_'+key]=str(Hw)
        record.append(row)
        (out/'area-coordinate-and-integral-mean.json').write_text(json.dumps(record,indent=2))
        print('ACTUAL AREA COORDINATE',json.dumps(row),flush=True)

if __name__=='__main__':main()
