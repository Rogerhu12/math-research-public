"""An attached material sector with a transversely crossing saddle on the new gated sphere."""
from pathlib import Path
import json,sys,hashlib
import numpy as np
from flint import arb,ctx
from r940_certify_the_moving_long_return_and_all_cylindrical_winding_chords_of_the_two_ended_roll import (ar,Directed,Boundary,ClosedCarrier,center,norm,sub,prove,second_graph,exact_rectangle,transfer,windings,cross_phase_paths,true_rim)

def load_single(path):
    path=Path(path);spec=json.loads(path.read_text());raw=(path.parent/spec['base_file']).read_bytes()
    if hashlib.sha1(b'blob '+str(len(raw)).encode()+bytes([0])+raw).hexdigest()!=spec['base_git_object']:raise ValueError('unexpected base geometry')
    pg=json.loads(raw)['polygons'][spec['base_polygon']];pg.update(spec['overrides']);return pg

def physical(X,N,t):
    x=X[:,0]-3.88;y=X[:,1];R=np.hypot(x,y);s=np.angle(-(x+1j*y)*np.exp(-.86j*t))
    def step(v):
        u=np.clip(v,0.,1.);return u**3*(10+u*(-15+6*u))
    f=2.**-28*np.maximum(0.,1-((R-4.285)/.025)**2)**4*(1+(s+.43)**2/4)*step((s+.924)/.004)*step((.064-s)/.004)
    return X-(f*(N[:,2]<-.999999))[:,None]*N

def sector(d,pg):
    a=pg['rotating_saddle'];R=ar(a['radius']);w=ar(a['radial_halfwidth']);alpha=ar(a['height']);ri=ar(a['inner_material_radius']);ro=R+w
    clip=pg['lateral_planes'];gate=ar(clip['gate_X']);b=ar(clip['width']);k=ar(clip['slope']);cfg=pg['rolling_background'];S=ar(pg['core_ball_radius']);O=list(map(ar,pg['core_ball_center_left_frame']))
    floor=ar(100);angle_bound=ar(1)
    for j in range(128):
        t=(ar(2*j+1)+arb(0,1))/256
        lo,hi=[ar(cfg[q][0])+(ar(cfg[q][1])-ar(cfg[q][0]))*t for q in ('left','right')]
        L=[d.l+lo,d.r];p,u=center(d,d.l,d.r);P=[p[0]+(hi-d.l)*u.cos(),p[1]+(hi-d.l)*u.sin()];e=sub(L,P)
        turn=min((u.cos()*e[1]-u.sin()*e[0]).lower(),(-e[1]).lower());angle_bound=min(angle_bound,turn)
        assert turn>ar('.001') and norm(e)>4*ar(cfg['corner'][0])
        for Z in (L,P):assert norm([Z[0]-O[0],Z[1]-O[2]])<S-ar('.001') and b+k*(Z[0]-gate)>ar('.1')
        floor=min(floor,(hi-lo+norm(e)+d.r*(2*arb.pi()-u)-4*ar(cfg['corner'][0])).lower())
    assert floor>ar(pg['winding_floor'])
    for j in range(768):
        dx=ar('8.40')/768;C,_=center(d,ar('-4.34')+(ar(j)+ar('.5'))*dx,d.r)
        assert C[0]-dx/2-ar('.00005')>ar('-.96')
    assert b+k*(ar('-.96')-ar('.5')-gate)>ar('4.25')+ar('.5')+ar('.001')
    angle=ar('.924');xa=-ri*angle.cos()
    assert xa<-d.l+8*d.w-ar('.0001') and -ro>-d.l-ar('2.80')
    rect=max(norm([d.l-O[0]-rr*angle.cos(),rr*angle.sin(),d.r-O[2]]) for rr in (ri,ro))
    assert rect<S-ar('.002') and R*ar('.06').sin()>b+ar('.01')
    assert b+k*(d.l-ro-gate)>ro+ar('.5')
    q=ar('1.1');qp=ar('.3')+q*ar('1.875')/ar('.004')
    qpp=ar('.5')+2*ar('.3')*ar('1.875')/ar('.004')+q*6/ar('.004')**2
    bp=8/w*(ar(1)/7).sqrt()*(ar(6)/7)**3;rp=alpha*bp*q;tp=alpha*qp/(R-w)
    grad=norm([rp,tp]);rr=8*alpha*q/w**2;cross=alpha*bp*qp/(R-w)+tp/(R-w);tt=alpha*qpp/(R-w)**2+rp/(R-w)
    hess=max(rr+cross,tt+cross);shadow=d.r*grad+(2*d.r*alpha*q+(d.r*grad)**2).sqrt()
    assert shadow<ar('.0002') and 2*alpha*q<ar('.000001') and hess<ar('.005') and R-w-ar('4.25')>2*shadow
    assert rect+shadow+ar('.00001')<S-ar('.0001')
    inner,_=center(d,ar(0),d.r);left=ar('-2.8');right=8*d.w-ar('.0001')
    assert inner[1]>d.r+ar('.1') and inner[0]>right
    assert d.l-ro-shadow>left+(inner[0]-left)/(inner[1]-d.r)*ar('.000001') and d.l+xa+shadow<right
    p=[ar('-3.70'),ar(0)];P=[list(map(ar,z)) for z in pg['material_vertices_ccw']]
    for i,A in enumerate(P):
        e=sub(P[(i+1)%len(P)],A);v=sub(p,A);assert e[0]*v[1]-e[1]*v[0]>ar('.03')*norm(e)
    assert ri<ar('3.67') and ar('.03')/ar('3.67')<ar('.06')
    return dict(period=str(floor),corner=str(angle_bound),sphere=str(rect.upper()),hessian=str(hess.upper()),shadow=str(shadow.upper()),transverse=str((R*ar('.06').sin()).lower()))

def clock_pair(d,pg):
    def xy(x):
        X,t=d.at(x);t+=arb(0,ar('.000021'))
        return [X[0]-d.r*t.sin(),X[1]+d.r*t.cos()]
    P0=[xy(-d.l),xy(ar(0)),xy(ar('1.9'))];P=[sum(z[0] for z in P0)/3,ar(0),sum(z[1] for z in P0)/3]
    O=list(map(ar,pg['core_ball_center_left_frame']));SS=ar(pg['core_ball_radius']);v=sub(P,O)
    scalar=lambda a,b:sum(x*y for x,y in zip(a,b))
    def point(x,y,last):
        x=ar(x);y=ar(y);rad=norm([x,y]);z=(ar('5.79')-rad)/ar('1.47')
        assert 0<z<1 and rad>ar('5')
        angle=d.ph*z**3*(10+z*(-15+6*z)) if last else ar(0)
        u=x*angle.cos()-y*angle.sin();h=x*angle.sin()+y*angle.cos();p=xy(u)
        D=sub([p[0],h,p[1]],P);dn=scalar(D,D);b=scalar(v,D);ss=(-b+(b*b+dn*(SS**2-scalar(v,v))).sqrt())/dn
        if last:assert ss>1+ar('.04');scale=ar(1)
        else:assert ar('.60')<ss<ar('.85');scale=ss
        X=[a+scale*b for a,b in zip(P,D)];gate=ar('0.24')+4*(X[0]+ar('2.795'))
        assert gate>abs(X[1])+ar('.01')
        if last:
            assert u<-d.l+8*d.w-ar('.001')
            return [d.l+u,h,ar(0)]
        return [o+(q-o)*(1+d.r/SS) for o,q in zip(O,X)]
    ds=[norm(sub(point('-2.14','4.56',t),point('-2.10','4.59',t))) for t in [False,True]]
    r=ar('.885');L=2*r*(ds[0]/(2*r)).asin();eps=(ds[1]**2-L**2)/(ds[1]**2+L**2)
    assert ds[0]<ar('.00235') and ds[1]>ar('.106') and eps>ar('.9989')
    return dict(initial_chord=str(ds[0].upper()),terminal_chord=str(ds[1].lower()),metric_error_lower=str(eps.lower()))

def main():
    ctx.prec=160;data=json.loads(Path(sys.argv[1]).read_text())['waists'];pg=load_single(sys.argv[2]);w=data[pg['waist']]
    c=Boundary(w,pg);d=Directed(c.waist);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    if sys.argv[4]=='paths':
        s=np.linspace(-.924,.064,45);marks=np.vstack([np.stack([-r*np.cos(s),-r*np.sin(s)],axis=-1) for r in [3.66,3.92,4.26,4.285,4.31]])
        cross_phase_paths(w,pg,out,physical,marks);return
    report={'connected_sector':sector(d,pg),'full_material_pair':clock_pair(d,pg)};print(json.dumps(report),flush=True)
    if sys.argv[4]=='wind':
        report['winding']=windings(d,pg);print(json.dumps(report),flush=True);(out/'winding.json').write_text(json.dumps(report));return
    one=dict(pg);del one['bour_side_index'];report['base']=prove(w,one);ctx.prec=160
    report['right_dent']=second_graph(d,pg,c.waist);L,_=exact_rectangle(c.waist,pg)
    report['tube']=transfer(L,ar(pg['core_ball_radius']),'.90','.885','.00010')
    report['marks']=[str(d.mark(pg[key],sign)-ar('.0288')) for key,sign in [('positive',1),('negative',-1)]]
    j=np.arange(4096);z=1-(2*j+1)/len(j);h=np.sqrt(1-z*z);ang=j*np.pi*(3-np.sqrt(5));V=np.vstack([np.eye(3),-np.eye(3),np.stack([h*np.cos(ang),z,h*np.sin(ang)],axis=-1)])
    for t in (0.,.5,1.):
        shell=ClosedCarrier(w,pg,t);X,N,k=shell.ray(V)
        assert np.max(abs(np.linalg.norm(N,axis=-1)-1))<1e-13 and np.min(k)>-1e-7 and np.max(k)<1/shell.r+1e-10
        np.savez_compressed(out/('sector-reference-%g.npz'%t),world=physical(X,N,t),reference_N=N,reference_curvature=k)
        np.savez_compressed(out/('true-primary-rim-%g.npz'%t),**true_rim(c,pg,np.arange(4096)/4096,c.phase*t))
    (out/'geometry.json').write_text(json.dumps(report));print(json.dumps(report),flush=True)

if __name__=='__main__':main()
