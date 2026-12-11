"""Select and check signed material measures using entire time boxes of the true Steiner controls."""
import json,sys,math
from pathlib import Path
from fractions import Fraction
import numpy as np
from flint import arb,ctx
from r940_select_signed_material_measures_inside_the_exposed_part_of_the_two_moment_rolling_closure import witnesses
from r940_test_a_joint_area_and_mean_curvature_closure_with_the_true_retimed_material_roll import bank_material,rotate,ClosedCarrier,load_single
from r940_enclose_the_actual_anisotropic_steiner_controls_on_finite_rolling_phase_intervals import ar,front,Directed,Boundary,material_sites,enc,norm
from r940_build_an_asymmetric_flat_u_disk_with_a_true_open_center_and_two_signed_mark_certificates import pd,det,multiply


def axis_knots(ts,q):
    knots=np.array(q['knots']);x=np.linspace(0,1,len(knots))
    return np.array([np.exp(np.interp(ts,x,np.log(knots[:,i]))) for i in range(2)])


def phase_data(q,B,cloud,ts,slabs):
    table=[];r=float(B.r);v=np.linspace(B.lo+.0003,B.hi-.0003,6001)
    V,T,k=B.base(v);theta=np.unwrap(np.arctan2(T[:,1],T[:,0]))
    for row,(a,b) in zip(slabs,ts):
        t=(a+b)/2;C0,C1=row['scale'];M0,M1=row['M'];RL,RH=row['R'];m0,m1=q['m0'];rr=r+q['parallel']
        k1=v-r*theta;thmin=np.maximum(0.,theta-3e-5);thmax=theta+3e-5
        # Both independent interval formulae contain the same strictly increasing arclength.
        raw=np.array([c*k1+R*theta for c in [C0,C1] for R in [RL,RH]])
        paired=np.array([c*(k1-m*theta/(4*np.pi))+(rr+z/(4*np.pi))*theta
                         for c in [C0,C1] for m in [M0,M1] for z in [m0,m1]])
        low=np.maximum(raw.min(axis=0),paired.min(axis=0))-.00008
        high=np.minimum(raw.max(axis=0),paired.max(axis=0))+.00008
        assert np.min(np.diff(high))>0 and np.min(np.diff(low))>0
        c=rotate(cloud,.86*(1-t));order=np.argsort(c[:,0]);c=c[order]
        ax=axis_knots([a,b]+[k for k in np.linspace(0,1,9) if a<k<b],q).min(axis=1)
        table.append((a,b,t,low,high,c,ax,3.77+5.4*.86*a,C0,C1))
    return v,V,theta,table


def filter_time(data,marks,clock,m0,rr):
    from scipy.spatial import ConvexHull
    v,V,_,table=data;selected=np.arange(len(marks));th,bias=clock
    jj=np.arange(288);z=1-2*(jj+.5)/288;az=np.pi*(3-np.sqrt(5))*jj
    normals=np.vstack((np.column_stack((np.sqrt(1-z*z)*np.cos(az),np.sqrt(1-z*z)*np.sin(az),z)),np.eye(3),-np.eye(3)))
    for a,b,t,low,high,P,axes,S,C0,C1 in table:
        m=marks[selected];uv=rotate(m,.86*(1-t)+th*t);dt=(b-a)/2
        tracking=np.linalg.norm(m,axis=1)*abs(th-.86)*dt+.00001
        ix=uv[:,0]-bias*t;du=tracking+abs(bias)*dt
        vl=np.interp(ix-du,high,v)-.0001;vh=np.interp(ix+du,low,v)+.0001
        ok=(ix-du>high[0]+.0005)&(ix+du<low[-1]-.0005)
        sy=np.vstack(((uv[:,1]-tracking)/C0,(uv[:,1]-tracking)/C1,(uv[:,1]+tracking)/C0,(uv[:,1]+tracking)/C1))
        yl=sy.min(axis=0);yh=sy.max(axis=0);sv=(vl+vh)/2
        h,y=axes;daxis=np.array([h,y,h]);ex=.86*5.25*dt+.0011
        point=np.column_stack((np.interp(P[:,0],v,V[:,0]),P[:,1],np.interp(P[:,0],v,V[:,1])))/daxis
        # Each support point is inside the actual normalized entropy hull, including phase drift.
        chosen=point[np.argmax(point@normals.T,axis=0)]
        pts=np.vstack((point,chosen+(1-ex/min(h,y)-.008)*normals))
        hull=ConvexHull(pts);eq=np.unique(np.round(hull.equations,9),axis=0)
        # Max of the signed support tests needs only two y endpoints.
        # Split transverse intervals; directrix tangent swing at most its parameter width.
        # Hence distance to the chord <= width^2/2, independent of fast curvature transitions.
        yn=np.where(eq[:,1]>=0,yh[:,None],yl[:,None])/y
        uy=yn*eq[None,:,1]+eq[None,:,3]
        delta=(vh-vl)/4
        penalty=(delta*delta/2+.0011)/h
        for j in range(5):
            s=vl+j*delta
            xx=np.interp(s,v,V[:,0]);zz=np.interp(s,v,V[:,1])
            inside=np.max((xx[:,None]/h)*eq[None,:,0]+(zz[:,None]/h)*eq[None,:,2]+uy,axis=1)
            ok&=inside+penalty<-.00003
            ok&=np.hypot(np.hypot(xx-.67,zz-.91)+delta*delta/2+.0001,np.maximum(abs(yl),abs(yh)))<S-.0004
        selected=selected[ok]
        if not len(selected):break
    return selected


def bounded(d,x,e=0):
    # Evaluate a smooth front jet at a point, then extend by the exact Lipschitz bounds.
    gm,a=d.at(x);a+=arb(0,ar('.000021'));er=arb(0,e) if e!=0 else arb(0)
    return [q+er for q in gm],a+er


def br(lo,hi):return ar(str(lo)).union(ar(str(hi)))


def geom_end(d,q,marks,t,clock,s,M,m0):
    r=ar('.955');R0=r+ar(str(q.get('parallel',.24)));R=R0+(m0-s*M)/(4*arb.pi()) if t else R0
    phi=ar(str(clock[0]))*t+ar('.86')*(1-t);bias=ar(str(clock[1]))*t
    def pos(u):
        lo=ar(str(q.get('lo',-5.92)))+ar('.0001');hi=ar(str(q.get('hi',5.18)))-ar('.0001')
        edges=[]
        for sign in [1,-1]:
            a,b=lo,hi
            for _ in range(38):
                x=(a+b)/2;g,angle=bounded(d,x)
                direct=s*x+(R-s*r)*angle
                # At a fixed x the three endpoints of the scalar rectangle are correlated.
                if t:
                    k=[c*(x-(r+m/(4*arb.pi()))*angle)+(R0+z/(4*arb.pi()))*angle
                       for c in (s.lower(),s.upper()) for m in (M.lower(),M.upper()) for z in (m0.lower(),m0.upper())]
                    direct=brarb(max(direct.lower(),min(v.lower() for v in k)),min(direct.upper(),max(v.upper() for v in k)))
                if sign==1:
                    if direct<u:a=x
                    else:b=x
                else:
                    if direct>u:b=x
                    else:a=x
            edges.append(a if sign==1 else b)
        assert lo<edges[0] and edges[1]<hi
        x=(edges[0]+edges[1])/2;gr,angle=bounded(d,x);N=[angle.sin(),-angle.cos()]
        # At fixed model parameters |dF/dv|=s(1-r*k)+R*k <= max(s,R/r) since r*k<=1.
        err=arb(0,((edges[1]-edges[0])/2*max(s.upper(),(R/r).upper())).upper())
        return [s*g+(R-s*r)*n+err for g,n in zip(gr,N)]
    ans=[]
    for x,y in marks:
        x=ar(str(x));y=ar(str(y));v=x*phi.cos()-y*phi.sin()-bias
        h=x*phi.sin()+y*phi.cos();X,Z=pos(v)
        ans.append([X,h,Z])
    return ans


def brarb(x,y):return x.union(y)


def signed_enclosure(a,b,weights,sg):
    # Center on individual midpoints, then subtract the weighted RMS box radii.
    w=list(map(lambda v:ar(str(v)),weights));W=sum(w);w=[v/W for v in w]
    e=sum(q*norm([z.rad() for z in row])**2 for q,row in zip(w,b)).sqrt()
    e+=sum(q*norm([z.rad() for z in row])**2 for q,row in zip(w,a)).sqrt()
    def ctr(a):
        a=[[v.mid() for v in x] for x in a];c=[sum(v*z[i] for v,z in zip(w,a)) for i in range(3)]
        return [[v-y for v,y in zip(x,c)] for x in a]
    a,b=ctr(a),ctr(b);C=[[sum(x[i]*y[j]*v for x,y,v in zip(a,b,w)) for j in range(3)] for i in range(3)]
    E=sum(v*sum(z*z for z in x+y) for x,y,v in zip(a,b,w))
    c=np.array([[float(z.mid()) for z in row] for row in C]);_,sv,V=np.linalg.svd(c)
    Q=V.T@np.diag(sv+2e-8)@V;P=[[ar(format((Q[i,j]+Q[j,i])/2,'.16g')) for j in range(3)] for i in range(3)]
    assert pd(P)
    inv=[[((P[(j+1)%3][(i+1)%3]*P[(j+2)%3][(i+2)%3]-P[(j+2)%3][(i+1)%3]*P[(j+1)%3][(i+2)%3])/det(P)) for j in range(3)] for i in range(3)]
    G=multiply(list(zip(*C)),C);tr=lambda z:sum(z[j][j] for j in range(3))
    U=(tr(P)+tr(multiply(inv,G)))/2
    if sg*det(C)<0 and sv[-1]>1e-10:
        low=ar(format(sv[-1]*(1-1e-6),'.16g'))
        if pd([[G[i][j]-(low*low if j==i else 0) for j in range(3)] for i in range(3)]):U-=2*low
    return ((E-2*U).sqrt()-e).lower()


def main():
    ctx.prec=144;q=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text())
    ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4])
    out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    pg['r']=q['base_radius'];pg['rolling_background']={'left':[q['lo']]*2,'right':[q['hi']]*2,'corner':[.00008,.00008]}
    B=ClosedCarrier(ws[pg['waist']],pg,0.);d=Directed(Boundary(ws[pg['waist']],pg).waist)
    cloud,poly=bank_material(geo);rows=json.loads(Path(q['cover']).read_text())
    ts=[tuple(float(Fraction(x)) for x in t['t']) for t in rows];data=phase_data(q,B,cloud,ts,rows)
    x,y=np.meshgrid(np.arange(-4.65,4.52,.095),np.arange(-4.6,4.65,.095),indexing='ij')
    marks=np.unique(np.round(np.vstack((np.column_stack((x.ravel(),y.ravel())),poly,cloud[::4])),12),axis=0)
    best=None;info=[]
    for clock in q['clocks']:
        pick=filter_time(data,marks,clock,q['m0'],q['base_radius'])
        if not len(pick):print('NO MARKS',clock,flush=True);continue
        m=marks[pick]
        def p(t):
            s=1 if not t else np.mean(q['end']['scale']);R=1.195 if not t else 1.195+(np.mean(q['m0'])-s*np.mean(q['end']['M']))/(4*np.pi)
            v,V,th,_=data;uv=rotate(m,clock[0]*t+.86*(1-t));foot=np.interp(uv[:,0]-clock[1]*t,s*v+(R-.955*s)*th,v)
            XX=s*V+R*np.column_stack((np.sin(th),-np.cos(th)))
            return np.column_stack((np.interp(foot,v,XX[:,0]),uv[:,1],np.interp(foot,v,XX[:,1])))
        a,b=p(0),p(1);sol=[]
        for sg in [1,-1]:
            w,tr=witnesses(a,b,sg,q['iterations']);sel=np.flatnonzero(w>1e-11);sol.append(dict(sign=sg,mat=m[sel].tolist(),weights=w[sel].tolist(),finite=tr[-1]))
        lower=min(z['finite'][0] for z in sol);print('FULL SLAB SCREEN',clock,len(pick),[z['finite'] for z in sol],flush=True)
        if best is None or best['lower']<lower:best=dict(clock=clock,sol=sol,lower=lower,num=len(pick))
    assert best
    (out/'selected.json').write_text(json.dumps(best))
    print('SELECTED ACTUAL MARK CENTERS',json.dumps(best),flush=True)
    for row in best['sol']:
        m=row['mat'];w=row['weights'];clock=best['clock']
        X=geom_end(d,q,m,0,clock,arb(1),arb(0),arb(0))
        vals=[]
        for s0,s1 in zip(np.linspace(*q['end']['scale'],5),np.linspace(*q['end']['scale'],5)[1:]):
            for m0,m1 in zip(np.linspace(*q['end']['M'],3),np.linspace(*q['end']['M'],3)[1:]):
                for z0,z1 in zip(np.linspace(*q['m0'],3),np.linspace(*q['m0'],3)[1:]):
                    Y=geom_end(d,q,m,1,clock,br(s0,s1),br(m0,m1),br(z0,z1))
                    vals.append(signed_enclosure(X,Y,w,row['sign']))
        row['directed_endpoint']=str(min(vals));print('DIRECTED ENDPOINT',row['sign'],str(min(vals)),flush=True)
        (out/'selected.json').write_text(json.dumps(best,indent=2))
if __name__=='__main__':main()
