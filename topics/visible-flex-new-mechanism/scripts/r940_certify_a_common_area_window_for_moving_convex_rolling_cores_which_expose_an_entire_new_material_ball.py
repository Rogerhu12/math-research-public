"""Continuous Steiner-area budgets for moving mandatory core feet and a larger genuinely flat marked disk."""
from collections import defaultdict
import json, math, sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.spatial import ConvexHull
from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import ar,Directed,Boundary,load_single,norm


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def face_order(coords, ids, normal):
    omit=int(np.argmax(np.abs(normal)))
    axes=[i for i in range(3) if i!=omit]
    pairs=sorted((int(coords[q,axes[0]]),int(coords[q,axes[1]]),int(q)) for q in ids)
    def turn(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def section(seq):
        h=[]
        for q in seq:
            while len(h)>1 and turn(h[-2],h[-1],q)<=0:h.pop()
            h.append(q)
        return h[:-1]
    return [q[2] for q in section(pairs)+section(reversed(pairs))]


def steiner(cloud,Q,r):
    # Only the suggested facets come from Qhull; every supporting plane and polygon below is checked over integers.
    coords=np.unique(np.asarray(cloud,dtype=np.int64),axis=0)
    assert np.abs(coords).max()<5*Q and 64*(10*Q)**3<2**63
    hh=ConvexHull(coords.astype(float));ns={}
    for tri in hh.simplices:
        a,b,c=([int(v) for v in coords[q]] for q in tri)
        n=cross([b[i]-a[i] for i in range(3)],[c[i]-a[i] for i in range(3)])
        divisor=math.gcd(*n)
        if divisor==0:continue
        n=[v//divisor for v in n];h=dot(a,n)
        # The arithmetic mean of all vertices is strictly internal.
        off=sum(int(coords[:,i].sum())*n[i] for i in range(3))
        if off>h*len(coords):n=[-v for v in n];h=-h
        tag=tuple(n+[h])
        if tag in ns:continue
        sides=coords@np.array(n,dtype=np.int64)-h
        assert sides.max()==0,(int(sides.max()),tag)
        ring=face_order(coords,np.flatnonzero(sides==0),n)
        assert len(ring)>=3
        ns[tag]=ring
    edges=defaultdict(list);sa=arb(0);M2=arb(0);vertices=set()
    for plane,ring in ns.items():
        a=coords[ring[0]]
        for i in range(1,len(ring)-1):
            cr=np.cross(coords[ring[i]]-a,coords[ring[i+1]]-a)
            sa+=arb(sum(int(z)**2 for z in cr)).sqrt()/(2*Q**2)
        for a,b in zip(ring,ring[1:]+ring[:1]):
            edges[tuple(sorted((a,b)))].append(plane[:3])
        vertices.update(ring)
    assert len(vertices)-len(edges)+len(ns)==2
    for (a,b),normals in edges.items():
        assert len(normals)==2
        n,m=normals;cr=cross(n,m)
        angle=arb.atan2(arb(dot(cr,cr)).sqrt(),arb(dot(n,m)))
        d=coords[b]-coords[a];length=arb(sum(int(v)**2 for v in d)).sqrt()/Q
        M2+=angle*length
    return sa+r*M2+4*arb.pi()*r*r,dict(vertices=len(vertices),faces=len(ns),edges=len(edges))


def main():
    ctx.prec=160;cfg=json.loads(Path(sys.argv[1]).read_text());ws=json.loads(Path(sys.argv[2]).read_text())['waists']
    pg=load_single(sys.argv[3]);out=Path(sys.argv[4]);out.mkdir(parents=True,exist_ok=True)
    d=Directed(Boundary(ws[pg['waist']],pg).waist);r=ar('.9');Q=cfg['dyadic_scale'];h=ar('1/512')
    def center(x):
        g,t=d.at(x);t+=arb(0,ar('.000021'))
        return [g[0]-r*t.sin(),g[1]+r*t.cos()]
    table={i:center(arb(i)/512) for i in range(-3330,3000)}
    def near_integer(x):
        return int(round(float(x.mid())))
    def lift(m,t):
        a,b=t.cos(),t.sin()
        x=m[0]*a-m[1]*b;y=m[0]*b+m[1]*a
        i=near_integer(512*x);assert abs(x-arb(i)/512)<h*ar('.501')
        v=table[i]
        pt=[near_integer(Q*z) for z in [v[0],y,v[1]]]
        assert norm([abs(a-arb(b)/Q).upper() for a,b in zip([v[0],y,v[1]],pt)])<ar('.00025')
        return pt
    M=[];maximum=arb(0);verts=[[ar(z)*ar('1.0001') for z in v] for v in cfg['convex_vertices']]
    jump=ar('.05')
    for a,b in zip(verts,verts[1:]+verts[:1]):
        e=[y-x for x,y in zip(a,b)];n=math.ceil(float((norm(e)/jump).upper()))+1
        for j in range(n):M.append([x+z*j/n for x,z in zip(a,e)])
    p=list(map(ar,['-2','3.125']));c=list(map(ar,['-.28','2.47']))
    south=list(map(ar,cfg['southern_ball_center']))
    for center_m,rad in [(p,ar(cfg['flat_radius'])),(south,ar(cfg['flat_radius'])),(list(map(ar,cfg['free_planar_center'])),ar(cfg['free_planar_radius'])),(c,ar(cfg['source_radius']))]:
        for j in range(256):
            th=2*arb.pi()*j/256
            M.append([center_m[0]+rad*th.cos(),center_m[1]+rad*th.sin()])
        assert 2*arb.pi()*rad/256<jump
    Mmax=max(norm(m).upper() for m in M)+jump/2
    assert Mmax<ar('5.25')
    eps=h*ar('.501')+ar('.00025')+jump/2
    ntime=cfg['phases'];tol=eps+d.ph*Mmax/(2*ntime)
    # The smooth spatial convex barrier retains the full mandatory set and adds at most the stated budget.
    add=ar(cfg['buffer'])
    rows=[]
    for j in range(ntime):
        t=d.ph*(2*j+1)/(2*ntime)
        points=[lift(m,t) for m in M]
        val,rec=steiner(points,Q,r+tol+add)
        maximum=max(maximum,val.upper())
        rows.append(dict(phase=float(t),upper=str(val.upper()),**rec))
        if j%8==0:print('HULL',j,float(t),str(val.upper()),flush=True)
    (out/'all-mandatory-core-area-uppers.json').write_text(json.dumps(rows,indent=2))
    print('ALL REQUIRED',str(maximum),flush=True)
    # A subset of the admissible core in the initial reverse phase. Its top/bottom points are certified before rounding.
    O=list(map(ar,pg['core_ball_center_left_frame']));S=ar('3.52')
    v0=[center(x) for x in [-d.l,arb(0),ar('1.9')]]
    C=[sum(v[i] for v in v0)/3 for i in range(2)]
    points=[]
    for j in range(242):
        s=ar('-6.61')+ar('12.49')*j/241
        v=center(s)
        for f in map(ar,['.1','.35','.61','.8','.92','.99','.998']):
            xp=[C[i]+f*(v[i]-C[i]) for i in range(2)]
            rad=(S-ar('.006'))**2-(xp[0]-O[0])**2-(xp[1]-O[2])**2
            if not rad>ar('.001'):continue
            y=rad.sqrt()
            for sign in [-1,1]:
                v3=[xp[0],sign*y,xp[1]];pt=[near_integer(Q*z) for z in v3]
                if norm([abs(a-arb(b)/Q).upper() for a,b in zip(v3,pt)])<ar('.001'):
                    points.append(pt)
    lower,rec=steiner(points,Q,r-ar('.001'))
    # Initial exposure of the additional ball, directly on the actual flat terminal face.
    ball=ar(cfg['flat_radius']);ss=p[0]*d.ph.cos()-p[1]*d.ph.sin();yy=p[0]*d.ph.sin()+p[1]*d.ph.cos()
    assert ss+ball< -d.l+8*d.w-ar('.00002') and ss-ball>ar('-6.6879')
    for s in (ss-ball,ss+ball):
        v=center(s)
        for y in (yy-ball,yy+ball):
            assert norm([v[0]-O[0],y,v[1]-O[2]])<S-ar('.01')
    free=list(map(ar,cfg['free_planar_center']));fr=ar(cfg['free_planar_radius'])
    for j in range(96):
        ph=d.ph*(arb(j)+ar('.5'))/96;sc=free[0]*ph.cos()-free[1]*ph.sin();err=norm(free)*d.ph/192+fr
        assert sc+err< -d.l+8*d.w-ar('.00002') and sc-err>ar('-6.6879')
    for s in [free[0]*d.ph.cos()-free[1]*d.ph.sin()-fr,free[0]*d.ph.cos()-free[1]*d.ph.sin()+fr]:
        v=center(s);yc=free[0]*d.ph.sin()+free[1]*d.ph.cos()
        for y in [yc-fr,yc+fr]:assert norm([v[0]-O[0],y,v[1]-O[2]])<S-ar('.01')
    mx=arb(0)
    for j in range(256):
        th=2*arb.pi()*j/256;m=[south[0]+ball*th.cos(),south[1]+ball*th.sin()]
        sx=m[0]*d.ph.cos()-m[1]*d.ph.sin();y=m[0]*d.ph.sin()+m[1]*d.ph.cos()
        vc=center(sx);mx=max(mx,norm([vc[0]-O[0],y,vc[1]-O[2]]).upper()+ball*arb.pi()/256)
    assert mx<S-ar('.01')
    rep=dict(southern_disk_initial_radius=str(mx.upper()),maximum_required_outer_area=str(maximum),initial_available_area=str(lower.lower()),gap=str((lower-maximum).lower()),
        phase_bins=ntime,continuous_hausdorff_sampling=str(tol.upper()),convex_buffer=str(add),initial_polytope=rec,rows=rows)
    (out/'all-phases-and-available-initial-area.json').write_text(json.dumps(rep,indent=2))
    print('AREA WINDOW',json.dumps({k:v for k,v in rep.items() if k!='rows'}),flush=True)
    assert lower>maximum+ar('.05')

if __name__=='__main__':main()
