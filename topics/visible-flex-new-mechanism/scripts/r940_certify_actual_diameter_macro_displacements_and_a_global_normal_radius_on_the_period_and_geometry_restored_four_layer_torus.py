"""Directed initial width, paired terminal distances and a complete weak
normal-radius bound on the fourth-layer, period-matched moving torus."""
import json, math, subprocess
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist, squareform
import r940_certify_the_complete_initial_width_and_both_displacements_after_the_pressure_and_dynamic_radius_updates_on_the_torus as prev
import r940_interval_vector_fields_for_the_rolling_test_on_a_gaussian_deformation_of_a_tube as ar
mark,rep,A,PARENT = prev.mark,prev.rep,prev.A,prev.parent
pi=mark.pi;Q=mark.Q;PQ=10**6;IQ=10**9
def scalar(x):return A(x.numerator)/x.denominator

class Actual:
    def __init__(self,book,field,last,j,model,n):
        self.prev=prev.Actual(book,field,j,model,n)
        self.outer=prev.Third(dict(controls=last['controls'],width=last['widths']),0 if j==0 else -1)
        self.outer.center=[self.prev.marked(F(float(s)),2*pi*mark.r(u)) for s,u in last['sites']]
    def marked(self,s,u):
        return self.outer.point(self.prev.marked(s,u))

def layer_coeff(c,centers,w):
    return [[ar.ai(v) for v in row] for row in c],[[ar.ai(v) for v in row] for row in centers],[ar.ai(v) for v in w]

def apply(x,c,center,width):
    y=[v+sum(x[j]*c[j][i]/4 for j in range(3)) for i,v in enumerate(x)]
    for coeff,p,w in zip(c[3:],center,width):
        v=ar.gauss(ar.ss(ar.sub(x,p))/(2*w.sq()))
        y=[a+b*v for a,b in zip(y,coeff)]
    return y

def bounds(L):
    return np.array([[mark.proof.endpoints(v,IQ) for v in row] for row in L],dtype=np.int64)

def cloud(scene,n,m):
    z=scene.prev.base
    x0,c0=z.b.centers,z.cf
    data=[layer_coeff([c0[i:i+3] for i in range(0,39,3)],x0,[A(21)/10]*10)]
    data.extend(layer_coeff(t.C,t.center,t.scales) for t in (z.layer,scene.prev.layer,scene.outer))
    S=A(20)/7;a=A(3)/10;xyz=[];ee=[];ff=[]
    for i in range(n):
        t=2*pi*i/n
        C=[S*(t.cos()+a*(3*t).cos()),S*(t.sin()-a*(3*t).sin()),2*S*a.sqrt()*(2*t).sin()]
        T=mark.normalized([-t.sin()-3*a*(3*t).sin(),t.cos()-3*a*(3*t).cos(),4*a.sqrt()*(2*t).cos()])
        k=min(range(3),key=lambda d:abs(float(T[d].mid())))
        e=mark.normalized(mark.cross(T,[A(int(d==k)) for d in range(3)]))
        xyz.append(C);ee.append(e);ff.append(mark.cross(T,e))
    X,E,N=map(bounds,(xyz,ee,ff))
    U=bounds([[(2*pi*j/m).cos(),(2*pi*j/m).sin()] for j in range(m)])
    result=[];err=0;scale=ar.ai(z.l)
    for offset in range(0,n,20):
        i=np.repeat(np.arange(offset,min(n,offset+20)),m);j=np.tile(np.arange(m),len(i)//m)
        def take(T,a,b):return ar.quant(T[a,b,0],T[a,b,1],IQ)
        y=[take(X,i,k)+take(E,i,k)*take(U,j,0)+take(N,i,k)*take(U,j,1) for k in range(3)]
        y=ar.mul(apply(y,*data[0]),scale)
        for row in data[1:]:y=apply(y,*row)
        lo=np.stack([np.floor(ar.down(v.l*PQ)).astype(np.int64) for v in y],axis=1)
        hi=np.stack([np.ceil(ar.up(v.u*PQ)).astype(np.int64) for v in y],axis=1)
        mid=(lo+hi)//2;d=np.maximum(mid-lo,hi-mid)
        assert abs(mid).max()<20000000 and d.max()<10**6
        err=max(err,1+math.isqrt(int(np.sum(d*d,axis=1).max())));result.append(mid)
    points=np.vstack(result)
    points.astype('<i8').tofile('true-diameter-representatives.bin')
    ret=subprocess.check_output(['./integer_diameter','true-diameter-representatives.bin',str(len(points))],text=True)
    v,ii,jj,nodes,pairs,tree=map(int,ret.split())
    ds=points[ii]-points[jj];assert int(ds@ds)==v
    rs=[0,1,n*m//2,n*m-1]
    assert all(int((points[ii]-points[k])@(points[ii]-points[k]))<=v for k in rs)
    return v,err,dict(sections=n,circle=m,integer_witness=[ii,jj],squared_integer_width=v,
                      representative_cloud_error=err,visited_integer_box_pairs=nodes,exact_integer_leaf_pairs=pairs,tree_nodes=tree)

def spline_weights(times):
    t=[F(float(x)) for x in times];N=len(t);h=[v-u for u,v in zip(t,t[1:])]
    sys=[[F(0) for _ in range(2*N)] for j in range(N)]
    def sec(row,i,c):
        row[N+i+1]+=c/h[i];row[N+i]-=c/h[i]
    for i in range(1,N-1):
        v=sys[i];a,b=h[i-1],h[i]
        v[i-1],v[i],v[i+1]=b,2*(a+b),a;sec(v,i-1,3*b);sec(v,i,3*a)
    for i,k in ((0,0),(N-1,N-3)):
        v=sys[i];a,b=h[k],h[k+1]
        v[k],v[k+1],v[k+2]=b*b,b*b-a*a,-a*a
        sec(v,k,2*b*b);sec(v,k+1,-2*a*a)
    for i in range(N):
        at=next(j for j in range(i,N) if sys[j][i]);sys[at],sys[i]=sys[i],sys[at]
        d=sys[i][i];sys[i]=[z/d for z in sys[i]]
        for j in range(N):
            if j!=i and sys[j][i]:
                q=sys[j][i];sys[j]=[u-q*v for u,v in zip(sys[j],sys[i])]
    deriv=[row[N:] for row in sys]
    assert all(sum(v)==0 and sum(p*q for p,q in zip(v,t))==1 for v in deriv)
    for i in range(N-1):
        for j,w in ((i,F(0)),(i,h[i]/3),(i+1,-h[i]/3),(i+1,F(0))):
            yield [F(int(k==j))+w*v for k,v in enumerate(deriv[j])]

def entire_reach(book,field,last):
    r=A(237)/250;records=[]
    gs=[];hs=[]
    for i in range(128):
        l=PARENT.Layer(book,mark.bx(i,i+1,128));gs.append(mark.show(l.grad)[1]);hs.append(mark.show(l.hess)[1])
    for typ in range(3):
        if typ:
            gs=[];hs=[]
            if typ==1:
                cs=([mark.r(t) for t in z.ravel()] for z in field['controls']);width=field['width']
            else:
                view=np.asarray(last['controls']).reshape(len(last['time_knots']),-1)
                vals=[[mark.r(x) for x in row] for row in view]
                cs=([sum(s*row[k] for s,row in zip(ws,vals)) for k in range(view.shape[1])]
                    for ws in ([scalar(x) for x in vec] for vec in spline_weights(last['time_knots'])))
                width=last['widths']
            width=[mark.r(w) for w in width]
            for z in cs:
                amp=[PARENT.length(z[k:k+3]) for k in range(9,len(z),3)]
                g=PARENT.length(z[:9])/4+(-A(1)/2).exp()*sum(v/w for v,w in zip(amp,width))
                H=sum(v/w**2 for v,w in zip(amp,width))
                gs.append(mark.show(g)[1]);hs.append(mark.show(H)[1])
        g=A(max(gs))/Q;H=A(max(hs))/Q
        if not g<1:raise ArithmeticError('failed global ambient inverse')
        r=(1-g)**2/((1+g)/r+H);records.append([max(gs),max(hs),mark.show(r)[0]])
    return records

def main():
    rng=np.random.default_rng(129331)
    test=rng.integers(-349900,349900,size=(1437,3),dtype=np.int64)
    test[-13:]=test[0];test.astype('<i8').tofile('diameter-short-self-test.bin')
    rec=subprocess.check_output(['./integer_diameter','diameter-short-self-test.bin',str(len(test))],text=True)
    check=max(int(np.max(np.sum((test[i]-test)**2,axis=1))) for i in range(len(test)))
    if int(rec.split()[0])!=check:raise ArithmeticError('integer diameter did not match exhaustive test')
    def load(n):return np.load(next(Path('.').rglob(n)))
    book=load('repaired-whole-torus-after-strict-localized-world-fields.npz')
    field=load('whole-torus-coupled-period-pressure-and-rolling-update.npz')
    last=load('whole-period-matched-torus-after-physical-margin-restoration.npz')
    assert np.array_equal(book['final'],field['original_world']) and np.array_equal(last['current_parent'],field['controls'])
    P=rep.pa.bsh.prep(384,12288);model=mark.mov.PeriodicMovie([rep.pa.RegularOracle(P,0.,0.,6)],24,12,P[3])
    weak=entire_reach(book,field,last);rows=[]
    xyz=field['six'][-1,:,:,0].reshape(-1,3);ids=ConvexHull(xyz).vertices
    pos=np.unravel_index(squareform(pdist(xyz[ids])).argmax(),(len(ids),len(ids)))
    marks=[[F(float(q)) for q in field['material_coordinates'][ids[i]]] for i in pos]
    for n,m,arc in ((1152,256,16384),(2048,384,32768)):
        initial=Actual(book,field,last,0,model,arc);term=Actual(book,field,last,1,model,arc)
        v,err,report=cloud(initial,n,m)
        b=initial.prev.base;cf=b.cf;amp=sum(PARENT.length(cf[k:k+3]) for k in range(9,39,3));w=A(21)/10
        L=b.l*(1+PARENT.length(cf[:9])/4+(-A(1)/2).exp()*amp/w);H=b.l*amp/w**2
        for layer in (b.layer,initial.prev.layer,initial.outer):
            H=layer.hess*L**2+(1+layer.grad)*H;L=(1+layer.grad)*L
        d2=((1+A(1)/2)*(A(25)/3)*pi/n)**2+(pi/m)**2
        lo=A(v).sqrt()/PQ-2*A(err)/PQ
        hi=A(v).sqrt()/PQ+2*A(err)/PQ+(H+L)*d2
        lengths=[]
        for s in (initial,term):
            p,q=[s.marked(F(i,8),A(0)) for i in (1,5)]
            lengths.append(PARENT.length([u-z for u,z in zip(p,q)]))
        p,q=[term.marked(t,2*pi*scalar(u)) for t,u in marks]
        end=PARENT.length([u-v for u,v in zip(p,q)])
        report.update(initial_bounds=[mark.show(lo)[0],mark.show(hi)[1]],chord_lengths=[mark.show(z) for z in lengths],
                      diameter_hessian_plus_gradient=mark.show(H+L),intrinsic_cell_squared_radius=mark.show(d2),
                      material_lower=mark.show(abs(lengths[1]-lengths[0])/2)[0],
                      terminal_diameter_lower=mark.show(end)[0],image_lower=mark.show((end-hi)/2)[0])
        rows.append(report)
        print('SUPPORT',report,flush=True)
        if hi<A(9487)/1000:break
    result=dict(unit=Q,representative_unit=PQ,records=rows,entire_ambient_grad_hess_reach=weak)
    with open('continuous-bounds-on-the-period-geometry-restored-torus.json','w') as f:json.dump(result,f)
    print('RESULT '+json.dumps(result,separators=(',',':')))
if __name__=='__main__':main()
