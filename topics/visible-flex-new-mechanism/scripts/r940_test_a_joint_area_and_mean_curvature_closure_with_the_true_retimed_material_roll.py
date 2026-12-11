"""Whole physical two-moment closure and independent re-clocking of the rolling patch."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.linalg import lstsq
from scipy.spatial import ConvexHull,HalfspaceIntersection
from scipy.optimize import linprog
from r940_enclose_the_literal_entropy_core_area_parameters_and_mean_widths_by_polar_polyhedra import normal_bank
from r940_certify_the_moving_long_return_and_all_cylindrical_winding_chords_of_the_two_ended_roll import ClosedCarrier
from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import load_single


def hull_planes(pts):
    return ConvexHull(pts).equations


def integral(planes):
    nn=planes[:,:3];hd=-planes[:,3];l=np.linalg.norm(nn,axis=1)
    nn=nn/l[:,None];hd=hd/l
    sol=linprog([0,0,0,-1.],A_ub=np.c_[nn,np.ones(len(nn))],b_ub=hd,bounds=[(None,None)]*4)
    assert sol.success and sol.x[3]>.003
    verts=HalfspaceIntersection(np.c_[nn,-hd],sol.x[:3]).intersections
    verts=np.unique(np.round(verts,10),axis=0);h=ConvexHull(verts)
    T=h.simplices;edges=np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),axis=1)
    parents=np.tile(np.arange(len(T)),3);order=np.lexsort((edges[:,1],edges[:,0]));edges=edges[order];parents=parents[order]
    e=edges[::2];assert np.array_equal(e,edges[1::2])
    a,b=h.equations[parents[::2],:3],h.equations[parents[1::2],:3]
    angle=np.arctan2(np.linalg.norm(np.cross(a,b),axis=1),np.sum(a*b,axis=1))
    M=.5*np.sum(angle*np.linalg.norm(verts[e[:,0]]-verts[e[:,1]],axis=1))
    return h.area,M


def bank_material(cfg):
    v=1.0001*np.array(cfg['convex_vertices'],float);chunk=[]
    for a,b in zip(v,np.roll(v,-1,axis=0)):
        count=int(np.ceil(np.linalg.norm(b-a)/.05))+1
        chunk.append(a+(b-a)*np.arange(count)[:,None]/count)
    t=2*np.pi*np.arange(256)/256;circle=np.column_stack((np.cos(t),np.sin(t)))
    for c,r in [([-2.,3.125],1.34),([2.05,-3.2],1.34),([-.28,2.47],.71),([-3.62,2.55],.52)]:
        chunk.append(c+r*circle)
    return np.concatenate(chunk),v


def rotate(p,t):
    c,s=np.cos(t),np.sin(t)
    return np.column_stack((p[:,0]*c-p[:,1]*s,p[:,0]*s+p[:,1]*c))


class Price:
    def __init__(self,base,material,n,ph,scale):
        pr=rotate(material,ph);xz=base.base(pr[:,0])[0];P=np.column_stack((xz[:,0],pr[:,1],xz[:,1]))
        t=np.linspace(0.,base.period,3000,endpoint=False);cross=base.contour(t)[0]
        m=np.linspace(0.,2*np.pi,300,endpoint=False);a=np.column_stack((np.cos(m),np.sin(m)))
        self.cyl=np.c_[a[:,0],np.zeros(len(a)),a[:,1],-np.max(cross@a.T,axis=0)-.0003]
        self.ns=n;self.hp=np.max(P@n.T,axis=0);self.S=scale+5.4*(.86-ph)
        self.sphere=n@base.O+self.S;self.pr=pr;self.xz=xz
    def moments(self,h,y):
        n=self.ns;d=np.sqrt(h*h*(n[:,0]**2+n[:,2]**2)+y*y*n[:,1]**2)
        planes=np.vstack((self.cyl,np.c_[n,-np.minimum(self.sphere,self.hp+d)]))
        A,M=integral(planes)
        return A,M,M*M-4*np.pi*A


def mark_rows(base,pg):
    s=np.linspace(base.lo+.0002,base.hi-.0002,12001);cg,T,_=base.base(s);theta=np.unwrap(np.arctan2(T[:,1],T[:,0]))
    # The original outer curve is gamma, the new outer curve is scale*gamma + (R-scale*r)*n.
    n=np.column_stack((T[:,1],-T[:,0]));gam=cg+base.r*n
    cases=[]
    for key,sg in [('positive',1),('negative',-1)]:
        st=np.asarray(pg[key]);cases.append((np.column_stack((pg['l']*st[:,0]*np.cos(st[:,1]),pg['l']*st[:,0]*np.sin(st[:,1]))),st[:,2]/sum(st[:,2]),sg))
    def roll(m,t,scale,R,k):
        uv=rotate(m,t);g=scale*s+(R-scale*base.r)*theta+k
        assert np.all(np.diff(g)>0)
        foot=np.interp(uv[:,0],g,s);p=scale*gam+(R-scale*base.r)*n
        x=np.column_stack((np.interp(foot,s,p[:,0]),uv[:,1],np.interp(foot,s,p[:,1])))
        return x,np.column_stack((foot,uv[:,1]/scale)),min(uv[:,0].min()-g[0],g[-1]-uv[:,0].max())
    return roll,cases


def signed(a,b,w,sg):
    x=a-np.sum(w[:,None]*a,axis=0);y=b-np.sum(w[:,None]*b,axis=0)
    C=(x*w[:,None]).T@y;d=np.linalg.svd(C,compute_uv=False)
    if sg*np.linalg.det(C)<0:d[-1]*=-1.
    return float(np.sqrt(max(0.,np.sum(w*np.sum(x*x+y*y,axis=1))-2*d.sum())))


def main():
    q=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text())
    ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4]);out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    points,poly=bank_material(geo);rr=q['base_radius'];pg['r']=rr;pg['rolling_background']={'left':[q['lo']]*2,'right':[q['hi']]*2,'corner':[.00008,.00008]}
    B=ClosedCarrier(ws[pg['waist']],pg,0.);roll,cases=mark_rows(B,pg)
    n=normal_bank(q['directions']).astype(float);n/=np.linalg.norm(n,axis=1)[:,None]
    forms=np.array(q['semiaxes']);phis=np.linspace(.86,0,q['phases']);data=[];objs=[]
    for phi in phis:
        P=Price(B,points,n,phi,q['initial_sphere']);objs.append(P)
        data.append([P.moments(*row) for row in forms])
    data=np.array(data);rows=[];best=None
    # Choose the common two moments from the genuine initial model. Normalize scale there to one and offset to rr.
    for i,(a0,m0,e0) in enumerate(data[0]):
        if e0<=0:continue
        M0=m0+4*np.pi*rr;seq=[]
        for j,ph in enumerate(phis):
            if j==0:
                seq.append((i,1.,rr));continue
            options=[]
            for k,(a,m,e) in enumerate(data[j]):
                if e<=0:continue
                scale=np.sqrt(e0/e);R=(M0-scale*m)/(4*np.pi)
                if R>0:
                    cost=abs(np.log(scale))+.8*abs(R/rr-1)
                    options.append((cost,k,scale,R))
            assert options
            _,k,sc,R=min(options);seq.append((k,sc,R))
        k,sc,R=seq[-1]
        for th0 in [.86]:
            for th1 in np.linspace(-.65,.35,41):
                for bias in np.linspace(-.8,1.8,40):
                    marks=[];clear=99.;required=[]
                    for m,w,sg in cases:
                        x0,c0,w0=roll(m,th0,1.,rr,0.);x1,c1,w1=roll(m,th1,sc,R,bias)
                        marks.append(signed(x0,x1,w,sg));clear=min(clear,w0,w1);required.append(c1)
                    if clear<=0:continue
                    co=np.vstack(required)
                    # Signed distance to the actually mandatory material union is separately recorded;
                    # points outside it require a fresh material exposure certificate.
                    phi=phis[-1];mat=rotate(co,-phi)
                    eq=ConvexHull(poly).equations;dist=np.max(mat@eq[:,:2].T+eq[:,2],axis=1)
                    for c,w in [([-2,3.125],1.34),([2.05,-3.2],1.34),([-.28,2.47],.71),([-3.62,2.55],.52)]:
                        dist=np.minimum(dist,np.linalg.norm(mat-np.array(c),axis=1)-w)
                    score=min(marks)-max(0.,dist.max())*.7
                    res=dict(initial_form=i,final_form=k,theta_final=th1,bias=bias,scale=sc,offset=R,whole_min_offset=min(z[2] for z in seq),
                             marks=marks,axial_range=float(np.ptp(co[:,1])),
                             transverse_clear=clear,uncovered=max(0.,dist.max()),score=score,sequence=seq)
                    if best is None or best['score']<score:best=res
        A0=a0+2*rr*m0+4*np.pi*rr**2;rows.append({'initial_form':i,'area':A0,'mean':M0,'sequence':seq})
    (out/'physical-moments-and-restored-arclength.json').write_text(json.dumps({'row':rows,'best':best,'phases':phis.tolist(),'forms':forms.tolist(),'core_moments':data.tolist()},indent=2))
    print('TWO MOMENTS',json.dumps(best),flush=True)
    print('INITIAL MOMENTS',json.dumps([[r['area'],r['mean']] for r in rows]),flush=True)
if __name__=='__main__':main()
