"""Directed transport through a spherical-gated tensor product of quartic-differentiable radial controls and periodic cubic angular controls."""
import numpy as np
from fractions import Fraction as Q
from flint import arb
import r939_enclose_the_actual_upper_free_spindle_bridge_at_all_normal_angles_using_its_shared_radial_curves_and_homogeneous_support_hessians as p
import r939_propagate_the_two_tangent_columns_and_actual_second_fundamental_form_through_the_spindle_radial_gauges_with_directed_intervals as transform
I=p.I
one=I(1)


def midpoint_arc(X,Y,c,s):
    """Locate the angular support of the true physical point with verified bounding directions."""
    n=len(c.l);ang=np.arctan2(Y.mid(),X.mid())/(2*np.pi)
    corners=np.stack([np.arctan2(y,x)/(2*np.pi) for x in (X.l,X.h) for y in (Y.l,Y.h)])
    lifted=ang+(corners-ang+.5)%1-.5
    left=np.floor(n*lifted.min(axis=0)).astype(int);right=np.floor(n*lifted.max(axis=0)).astype(int)
    for _ in range(8):
        a=left%n;b=(right+1)%n
        L=c[a]*Y-s[a]*X;R=X*s[b]-Y*c[b];cross=c[a]*s[b]-s[a]*c[b]
        if np.any(right-left+1>=n//2):raise ValueError('Angular pencil wraps a half circle')
        if np.all((L.l>=0)&(R.l>=0)&(cross.l>0)):break
        left-=(L.l<0)|(cross.l<=0);right+=(R.l<0)|(cross.l<=0)
    else:raise ArithmeticError('The ambient field did not obtain a validated angular cell bracket')
    return np.minimum(left[:,None]+np.arange((right-left).max()+1),right[:,None])%n


def clip_cubic_weights(div):
    out=[]
    for i in range(div):
        rows=[]
        for order in range(3):
            columns=[]
            for j in range(4):
                control=[Q(k==j) for k in range(4)]
                for _ in range(order):control=p.coeff.cert.derivative(control,Q(1))
                columns.append(p.clip(control,Q(i,div),Q(i+1,div)))
            rows.append(np.asarray(columns,dtype=object).T)
        out.append(rows)
    return out


class Tensor:
    def __init__(self,knots,control,div=8):
        self.lo,self.hi=p.q(knots[5]),p.q(knots[-6])
        self.knots=[p.q(x) for x in knots];self.angular=control.shape[1]
        raw=[[p.q(v) for v in row.ravel()] for row in control];br=sorted(set(self.knots))
        self.breaks=br
        pol=[p.coeff.spline_cell_controls(self.knots,raw,a,b) for a,b in zip(br,br[1:])]
        self.zcontrols=[[np.asarray(z,dtype=object).reshape(-1,self.angular,3) for z in pol]]
        for k in range(2):
            self.zcontrols.append([np.diff(c,axis=0)*(len(c)-1)/(b-a) for c,a,b in zip(self.zcontrols[-1],self.breaks,self.breaks[1:])])
        self.div=div;self.weights=clip_cubic_weights(div)
        self.factor=p.arf(arb(self.angular)/(2*arb.pi()))
        ph=[2*arb.pi()*i/(self.angular*div) for i in range(self.angular*div)]
        self.c=p.join([p.arf(t.cos()) for t in ph]);self.s=p.join([p.arf(t.sin()) for t in ph])

    def radial(self,a,b):
        idx=max(0,min(len(self.breaks)-2,np.searchsorted(self.breaks,(a+b)/2,side='right')-1))
        l,r=self.breaks[idx:idx+2]
        if not l<=a<=b<=r:raise ArithmeticError('Ambient height crosses a nonretained radial cell')
        vals=[]
        for C in self.zcontrols:
            original=C[idx];cut=np.asarray(p.clip(list(original),(a-l)/(r-l),(b-l)/(r-l)),dtype=object)
            lo=cut.min(axis=0);hi=cut.max(axis=0)
            vals.append(I(p.DOWN(np.asarray(lo,dtype=float)),p.UP(np.asarray(hi,dtype=float))))
        return vals

    def angular_tables(self,raw):
        results=[]
        for k,control in enumerate(raw):
            nodes=np.arange(self.angular)
            a,b,c,d=[control[(nodes+j)%self.angular] for j in (-1,0,1,2)]
            bern=[(a+4*b+c)/6,(2*b+c)/3,(b+2*c)/3,(b+4*c+d)/6]
            for order in range(3-k):
                lows=[];highs=[]
                for div in range(self.div):
                    row=[]
                    for w in self.weights[div][order]:
                        v=sum((p.bound(y)*x for x,y in zip(bern,w) if y),I(0))
                        for _ in range(order):v=v*self.factor
                        row.append(v)
                    lows.append(np.minimum.reduce([w.l for w in row]));highs.append(np.maximum.reduce([w.h for w in row]))
                results.append(I(np.stack(lows,axis=1).reshape(-1,3),np.stack(highs,axis=1).reshape(-1,3)))
        return results

    def read(self,X,a,b):
        arcs=midpoint_arc(X[:,0],X[:,1],self.c,self.s)
        idx=max(0,min(len(self.breaks)-2,np.searchsorted(self.breaks,(a+b)/2,side='right')-1))
        l,r=self.breaks[idx:idx+2]
        if not l<=a<=b<=r:raise ArithmeticError('A tensor interval crosses its spline knot')
        if not hasattr(self,'subcontrols'):
            self.subcontrols={};self.arc_weights={}
        values=[]
        for k in range(3):
            for order in range(3-k):
                key=(idx,k,order)
                if key not in self.subcontrols:
                    raw=self.zcontrols[k][idx]
                    aa,bb,cc,dd=(np.roll(raw,-j,axis=1) for j in (-1,0,1,2))
                    if order==0:B=[(aa+4*bb+cc)/6,(2*bb+cc)/3,(bb+2*cc)/3,(bb+4*cc+dd)/6]
                    elif order==1:B=[(cc-aa)/2,cc-bb,(dd-bb)/2]
                    else:B=[aa-2*bb+cc,bb-2*cc+dd]
                    self.subcontrols[key]=np.stack(B,axis=1)
                cut=np.asarray(p.clip(list(self.subcontrols[key]),(a-l)/(r-l),(b-l)/(r-l)),dtype=object)
                B=I(p.DOWN(np.asarray(cut.min(axis=0),float)),p.UP(np.asarray(cut.max(axis=0),float)))
                if order not in self.arc_weights:
                    deg=3-order
                    self.arc_weights[order]=[np.array([p.clip([Q(i==j) for i in range(deg+1)],Q(el,self.div),Q(el+1,self.div)) for j in range(deg+1)],object).T for el in range(self.div)]
                lower=[];upper=[]
                for A in self.arc_weights[order]:
                    row=[sum((p.bound(v)*B[i] for i,v in enumerate(w) if v),I(0)) for w in A]
                    lower.append(np.minimum.reduce([q.l for q in row]));upper.append(np.maximum.reduce([q.h for q in row]))
                table=I(np.stack(lower,axis=1).reshape(-1,3),np.stack(upper,axis=1).reshape(-1,3))
                for _ in range(order):table=table*self.factor
                values.append(I(table.l[arcs].min(axis=1),table.h[arcs].max(axis=1)))
        return values


def bounded_displacement(state,components,budget,width,gram,square,dots):
    X,P,N,II=state
    C,Cb,Cbb,Cz,Czb,Czz=components
    R=(X[:,0].sq()+X[:,1].sq()).sqrt();er=transform.vector(X[:,0]/R,X[:,1]/R,0);et=transform.vector(-er[:,1],er[:,0],0)
    rho=square.sqrt();n=X/rho[:,None]
    t=(budget-rho)/width;t=I(np.clip(t.l,0,1),np.clip(t.h,0,1))
    gate=t.sq()*t*(10+t*(-15+6*t));gate=I(np.maximum(0,gate.l),np.minimum(1,gate.h))
    gp=-30*t.sq()*(one-t).sq()/width;gpp=60*t*(one-t)*(one-2*t)/width.sq()
    def entries(V):
        return V[:,2],transform.dot(et,V)/R,transform.dot(er,V),transform.dot(n,V)
    def DC(V,parts):
        z,a,_,_=parts;return Cz*z[:,None]+Cb*a[:,None]
    def D(V):
        ps=entries(V)
        return V+gate[:,None]*DC(V,ps)+(gp*ps[3])[:,None]*C
    def H(V,W):
        pv,pw=entries(V),entries(W);z,a,ur,sv=pv;w,b,wr,sw=pw
        h=Czz*(z*w)[:,None]+Czb*(z*b+a*w)[:,None]+Cbb*(a*b)[:,None]-Cb*((ur*b+wr*a)/R)[:,None]
        vR=(transform.dot(V,W)-sv*sw)/rho
        return gate[:,None]*h+gp[:,None]*(sv[:,None]*DC(W,pw)+sw[:,None]*DC(V,pv))+(gpp*sv*sw+gp*vR)[:,None]*C
    # Separate the identity from dPhi. Cofactors of I+d are the sum of identity, its first variation, and cof(d).
    def E(V):
        w=entries(V)
        return gate[:,None]*DC(V,w)+(gp*w[3])[:,None]*C
    point_count=len(X.l)
    axes=[I(np.broadcast_to(v,(point_count,3))) for v in np.eye(3)]
    d0,d1,d2=[E(v) for v in axes]
    tr=d0[:,0]+d1[:,1]+d2[:,2]
    crosses=[transform.cross(d1,d2),transform.cross(d2,d0),transform.cross(d0,d1)]
    second=sum((v[:,None]*u for v,u in zip((N[:,0],N[:,1],N[:,2]),crosses)),I(0))
    transposed=transform.vector(transform.dot(N,d0),transform.dot(N,d1),transform.dot(N,d2))
    diff=tr[:,None]*N-transposed+second
    l2=one+2*transform.dot(N,diff)+diff[:,0].sq()+diff[:,1].sq()+diff[:,2].sq()
    length=l2.sqrt()
    det=one+tr+crosses[0][:,0]+crosses[1][:,1]+crosses[2][:,2]+transform.dot(d0,crosses[0])
    if np.any(det.l<=0):raise ArithmeticError('Nonpositive interval cofactor determinant')
    NN=(N+diff)/length[:,None];gamma=det/length
    dz=[E(v) for v in P];PP=[a+b for a,b in zip(P,dz)];G=[];K=[]
    for i,(j,k) in enumerate(((0,0),(0,1),(1,1))):
        G.append(gram[i]+transform.dot(P[j],dz[k])+transform.dot(P[k],dz[j])+transform.dot(dz[j],dz[k]))
        K.append(gamma*II[i]-transform.dot(NN,H(P[j],P[k])))
    offset=gate[:,None]*C;Y=X+offset
    square=square+2*transform.dot(X,offset)+sum((offset[:,i].sq() for i in range(3)),I(0))
    mixed=[d+transform.dot(v,offset)+transform.dot(delta,Y) for v,delta,d in zip(P,dz,dots[:2])]
    mixed.append((dots[2]+transform.dot(N,offset)+transform.dot(diff,Y))/length)
    return (Y,PP,NN,K),G,square,mixed

def radial_frame(state,start,width,slope,upper=None,gram=None,square=None,dots=None):
    """Exact positive radial differential and normal curvature transfer on any regular tangent frame."""
    X,P,N,II=state;R=square.sqrt() if square is not None else transform.magnitude(X)
    if upper is not None:R=I(R.l,np.minimum(R.h,upper.h))
    if np.any(R.l>R.h):raise ArithmeticError('Independent radius enclosures disagree')
    if np.all(R.h<=start.l):return state,gram
    def law(x):
        t=(x-start)/width;t=I(np.clip(t.l,0,1),np.clip(t.h,0,1))
        # This is the integral of the quintic smoothstep followed by its constant value beyond the switch.
        d=(x-start-width)/width;positive=I(np.maximum(0,d.l),np.maximum(0,d.h))
        f=x-(one-slope)*width*(t.sq().sq()*(I(5)/2-3*t+t.sq())+positive)
        l=one-(one-slope)*t*t.sq()*(10+t*(-15+6*t))
        return f/x,l
    ml,ll=law(I(R.l));mr,lr=law(I(R.h))
    m=I(np.maximum(slope.l,mr.l),np.minimum(1,ml.h));l=I(np.maximum(slope.l,lr.l),np.minimum(1,ll.h))
    dead=R.h<=start.l
    m=transform.where(dead,one,m);l=transform.where(dead,one,l)
    t=(R-start)/width;t=I(np.clip(t.l,0,1),np.clip(t.h,0,1))
    g0=I(t.l)*(one-I(t.l));g1=I(t.h)*(one-I(t.h));top=np.where((t.l<=.5)&(t.h>=.5),.25,np.maximum(g0.h,g1.h))
    tp=I(np.maximum(0,np.minimum(g0.l,g1.l)),top)
    dd=-30*(one-slope)*tp.sq()/width
    mp=(l-m)/R;mp=I(mp.l,np.minimum(0,mp.h))
    q=m/l;q=transform.where(dead,one,I(np.maximum(1,q.l),q.h))
    e=X/R[:,None];nu=(dots[2]/R if dots is not None else transform.dot(e,N))
    a=(one+(q.sq()-one)*nu.sq()).sqrt()
    NN=(N+e*((q-one)*nu)[:,None])/a[:,None]
    tangent=([v/R for v in dots[:2]] if dots is not None else [transform.dot(v,e) for v in P])
    PP=[m[:,None]*v+((l-m)*ell)[:,None]*e for v,ell in zip(P,tangent)]
    curv=[]
    for (i,j),K in zip(((0,0),(0,1),(1,1)),II):
        gij=gram[len(curv)]
        curv.append((m*K-nu*(q*mp*gij+(q*dd-(q+2)*mp)*tangent[i]*tangent[j]))/a)
    G=[m.sq()*g+(l.sq()-m.sq())*tangent[i]*tangent[j] for (i,j),g in zip(((0,0),(0,1),(1,1)),gram)]
    return (m[:,None]*X,PP,NN,curv),G


def compact_support_witness(X,center,radius):
    """Certify that this entire Cartesian box misses the interior of a point-supported bump."""
    v=[X[:,j]-I(center[j]) for j in range(3)]
    dist=v[0].sq()+v[1].sq()+v[2].sq()
    return dist.l>=I(radius).sq().h

def take(state,i):
    X,P,N,II=state
    return X[i],[v[i] for v in P],N[i],[v[i] for v in II]


def insert(state,index,new):
    def merge(x,y):
        a=x.l.copy();b=x.h.copy();a[index]=y.l;b[index]=y.h
        return I(a,b)
    X,P,N,II=state;Y,T,M,H=new
    return merge(X,Y),[merge(v,w) for v,w in zip(P,T)],merge(N,M),[merge(v,w) for v,w in zip(II,H)]


def bump(state,center,axis,tangent,radius,coeff):
    X,P,N,II=state
    index=np.flatnonzero(~compact_support_witness(X,center,radius))
    if not len(index):return state,0
    X,P,N,II=take(state,index);C,e,v=I(center),I(axis),I(tangent);rr=I(radius).sq();co=I(coeff)
    d=X-C;q=one-transform.dot(d,d)/rr
    q=I(np.maximum(0,q.l),np.minimum(1,np.maximum(0,q.h)));u2=q.sq();u3=u2*q;u4=u2.sq();u5=u4*q
    t=transform.dot(d,v);g=(u5*t)[:,None]*v-(5*t.sq()*u4/rr)[:,None]*d
    f=t.sq()*u5/2
    denom=one+co*transform.dot(g,e)
    if np.any(denom.l<=0):raise ArithmeticError('The interval line slope failed on a local patch')
    n0=transform.dot(N,e)/denom
    M=N-(co*n0)[:,None]*g;m=transform.magnitude(M)
    # J^(-T)N cannot have norm smaller than the reciprocal of the operator norm of J.
    Dnorm=I(1)+I(abs(coeff))*transform.magnitude(g)*((e[0].sq()+e[1].sq()+e[2].sq()).sqrt())
    m=I(np.maximum(m.l,(one/Dnorm).l),m.h)
    dp=[transform.dot(d,a) for a in P];vp=[transform.dot(v,a) for a in P]
    K=[]
    for (i,j),old in zip(((0,0),(0,1),(1,1)),II):
        metric=transform.dot(P[i],P[j])
        hess=u5*vp[i]*vp[j]-10*t*u4*(vp[i]*dp[j]+vp[j]*dp[i])/rr
        hess+=t.sq()*(40*u3*dp[i]*dp[j]/rr.sq()-5*u4*metric/rr)
        K.append((old-co*n0*hess)/m)
    S=X+(co*f)[:,None]*e,[a+(co*transform.dot(g,a))[:,None]*e for a in P],M/m[:,None],K
    return insert(state,index,S),len(index)

def final_margins(state,gram,r,theta):
    X,P,N,II=state;out=[]
    for sign in (-1,1):
        e,g,k=[g+sign*r*t for g,t in zip(gram,II)];out.extend((e,e*k-g.sq()))
    A,B,C,D,fx,fy=map(I,theta);center=X-r*N
    flow=N[:,0]*(A*center[:,0]+B*center[:,1]-fx)+N[:,1]*(B*center[:,0]+C*center[:,1]-fy)+N[:,2]*D*center[:,2]
    return out+[flow]


def main(cfg,src,out):
    import json,time
    from flint import ctx
    import r939_enclose_the_full_spindle_support_polygon_and_the_signed_radial_curvature_pencils_on_the_remaining_initial_geometry as sharp
    ctx.prec=120;start=time.perf_counter();op=cfg['support_belt']
    meta=json.loads((src/op['metadata']).read_text());lo,hi=p.q(meta['domain_lo']),p.q(meta['domain_hi'])
    doc=json.loads((src/'rational-shared-hermite-spindle-input.json').read_text())
    with np.load(src/op['metadata'].replace('.json','.npz')) as a:terms=p.profiles(a,meta);w=p.controls(a,lo,hi)
    with np.load(src/'inner-physical-flow-0-quadratic.npz') as a:theta=a['theta']
    mer=[p.Table.hermite(m) for m in doc['meridians']]
    fr=[sharp.FineFrozen(doc[f'angular_{j}'][0],op['frozen_subdivision']) for j in (0,1)]
    with np.load(src/'bounded-reference-endpoint-0.npz') as a:
        knots=a['knots'];n=int(a['angular']);rad_min=float(a['radial'][1])
        control=np.zeros((len(knots)-6,n,3));control[3:-3]=a['coeff'].reshape(-1,n,3)
        tensor=Tensor(knots,control,op['angular_basis_subdivision']);budget=I(float(a['initial_radius']));width=I(float(a['initial_cut_width']))
    prior=json.loads((src/'natural-old-summary.json').read_text())
    parent_source=json.loads((src/'cartesian-old-summary.json').read_text())
    archive=json.loads((src/'natural-frame-remaining-boxes.json').read_text())
    if parent_source['nonzero_local_fields']!=186 or parent_source['patch_box_applications']!=0:raise ArithmeticError('Cannot inherit inactive localized fields')
    ka=op['cartesian_angle_parts'];kz=op['cartesian_height_parts']
    sectors=prior['sectors']*ka
    failures=np.zeros(5,dtype=int);violations=np.zeros(5,dtype=int);small=np.full(5,np.inf);small_upper=np.full(5,np.inf)
    witness=[]
    alltr=p.trigonometry(sectors)
    N=op['support_normals'];rays=sharp.ray_grid(N);extra=p.angular_corrections(rays);cosine=p.arf((arb.pi()/N).cos())
    r=I(356055)/I(1000000);total=failed=patch_count=oldball_boxes=0;rows=[];strips=[]
    for band,row in enumerate(archive):
        a,b=map(Q,row['z']);old=np.asarray(row['failed'],dtype=int)
        if not len(old):
            rows.append(dict(z=[str(a),str(b)],failed=[],inherited=True))
            if strips and strips[-1][1]==str(a):strips[-1][1]=str(b)
            else:strips.append([str(a),str(b)])
            continue
        idsall=(old[:,None]*ka+np.arange(ka)).ravel()
        tr={m:(x[idsall],y[idsall]) for m,(x,y) in alltr.items()};ex=p.angular_corrections(tr)
        for j in range(kz):
            l,u=a+(b-a)*j/kz,a+(b-a)*(j+1)/kz;z=p.bound(l,u)
            M=[v.span(l,u) for v in mer];W=[v.span(l,u) for v in w];H=p.full(M,fr,terms,tr,W,ex)
            if min(H[0].l.min(),H[5].l.min())<=0:
                ids=idsall;mins=None;visits=0
            else:
                outer=sharp.radius_bound(M,fr,terms,rays,W,extra,cosine,z)
                state=transform.start_state(z,H,*tr[1])
                rr=H[0].sq()+H[3].sq()
                # The angular support polygon bounds horizontal radius independently of z inside this height band.
                polygon=outer.sq()-z.sq();rr=I(rr.l,np.minimum(rr.h,polygon.h))
                if np.any(rr.l>rr.h):raise ArithmeticError('Two radius enclosures are disjoint')
                gauge=((one-I(op['width']))/(one+I(op['width']))).sq()*(I(op['budget']).sq()-z.sq())-rr
                active=np.flatnonzero(gauge.l<=0)
                size=len(idsall);gram=[I(np.ones(size)),I(np.zeros(size)),I(np.ones(size))]
                if len(active):
                    S=transform.horizontal(take(state,active),I(op['budget']),I(op['width']));state=insert(state,active,S)
                    for idx,(ii,jj) in enumerate(((0,0),(0,1),(1,1))):
                        g=transform.dot(S[1][ii],S[1][jj]);a0=gram[idx].l.copy();b0=gram[idx].h.copy();a0[active]=g.l;b0[active]=g.h;gram[idx]=I(a0,b0)
                # In the natural horizontal normal frame these scalar products have only two terms.
                h,pz,_,hp,_,_=H;a0=(one+pz.sq()).sqrt()
                R2=rr+z.sq();dots=[hp,(h*pz+z)/a0,(h-z*pz)/a0]
                if len(active):
                    X,P,N,_=state
                    def put(x,y):
                        lo=x.l.copy();hi=x.h.copy();lo[active]=y.l;hi[active]=y.h;return I(lo,hi)
                    Y=X[active]
                    R2=put(R2,sum((Y[:,i].sq() for i in range(3)),I(0)))
                    dots=[put(q,transform.dot(v[active],Y)) for q,v in zip(dots,[*P,N])]
                if tensor.lo<u and l<tensor.hi:
                    if not tensor.lo<=l<=u<=tensor.hi:raise ArithmeticError('Ambient cutoff seam was not split')
                    X=state[0];actual_horizontal=(X[:,0].sq()+X[:,1].sq()).sqrt()
                    if np.any(actual_horizontal.l<=rad_min):raise ArithmeticError('The physical bearing still meets its radial cutoff')
                    C=tensor.read(X,l,u)
                    state,gram,R2,dots=bounded_displacement(state,C,budget,width,gram,R2,dots);oldball_boxes+=len(idsall)
                state,gram=radial_frame(state,I(op['radial_identity']),I(op['radial_width']),I(op['outer_slope']),gram=gram,square=R2,dots=dots)
                visits=0;margins=final_margins(state,gram,r,theta)
                ids=idsall[~np.logical_and.reduce([x.l>0 for x in margins])]
                mins=[float(x.l.min()) for x in margins]
                failures+=np.array([(v.l<=0).sum() for v in margins]);violations+=np.array([(v.h<0).sum() for v in margins])
                small=np.minimum(small,mins);small_upper=np.minimum(small_upper,[v.h.min() for v in margins])
                for k,mm in enumerate(margins):
                    ids_local=np.argsort(mm.h)[:2]
                    witness.extend(dict(z=[str(l),str(u)],sector=int(idsall[ii]),pencil=k,
                           lower=float(mm.l[ii]),upper=float(mm.h[ii])) for ii in ids_local)
                if len(witness)>1000:
                    witness=[v for k in range(5) for v in sorted((r for r in witness if r['pencil']==k),key=lambda r:r['upper'])[:24]]
            patch_count+=visits;total+=len(idsall);failed+=len(ids)
            rows.append(dict(z=[str(l),str(u)],failed=ids.tolist(),margins=mins,patch_box_applications=visits))
            if not len(ids):
                if strips and strips[-1][1]==str(l):strips[-1][1]=str(u)
                else:strips.append([str(l),str(u)])
        if band%40==0:
            (out/'radially-refined-natural-remaining-boxes.json').write_text(json.dumps(rows,allow_nan=False))
            print('REGISTERED_INITIAL_HEIGHT_CHAMBERS_PACKET',band,total,failed,flush=True)
    if total!=prior['remaining']*ka*kz:raise ArithmeticError('Failed-sector count mismatch')
    (out/'radially-refined-natural-remaining-boxes.json').write_text(json.dumps(rows,allow_nan=False))
    witness=[v for k in range(5) for v in sorted((r for r in witness if r['pencil']==k),key=lambda r:r['upper'])[:24]]
    (out/'pointwise-refinement-addresses.json').write_text(json.dumps(witness,allow_nan=False))
    report=dict(seconds=time.perf_counter()-start,height_domain=prior['height_domain'],sectors=sectors,refined=total,
                passed=total-failed,remaining=failed,inherited=(prior['passed']+prior['inherited'])*ka*kz,old_ball_boxes=oldball_boxes,full_circle_height_strips=strips,failed_by_pencil=failures.tolist(),strictly_wrong=violations.tolist(),smallest_lower=small.tolist(),smallest_upper=small_upper.tolist())
    (out/'summary.json').write_text(json.dumps(report,allow_nan=False));print('REGISTERED_INITIAL_HEIGHT_CHAMBERS',json.dumps(report),flush=True)


if __name__=='__main__':
    import sys,json
    from pathlib import Path
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
