"""The genuine longer return, its transverse saddle, and every developed winding of the two-ended roll."""
import json
import sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
from r940_build_an_asymmetric_flat_u_disk_with_a_true_open_center_and_two_signed_mark_certificates import Directed,ar
from r940_evaluate_a_genuinely_nonround_moving_material_rim_and_its_common_straight_side import Boundary,prove
from r940_enclose_the_finite_mixed_bour_finger_on_a_complete_thick_moving_surface import exact_rectangle,transfer
from r940_enclose_two_true_moving_planar_rim_arcs_and_a_finite_right_return_dent import second_graph,true_rim
from r940_enclose_all_reach_radii_in_the_four_ball_bridge_test_for_the_cropped_roll import all_radii,nonlocal_chords,convex_shadow
from r940_evaluate_the_explicit_convex_parallel_body_behind_two_separately_moving_planar_rim_arcs import ClosedCarrier

def norm(a):return sum(x*x for x in a).sqrt()
def sub(a,b):return [x-y for x,y in zip(a,b)]
def mid(a,b):return [(x+y)/2 for x,y in zip(a,b)]
def center(d,x,r):
    g,t=d.at(x)
    return [g[0]-r*t.sin(),g[1]+r*t.cos()],t

def short_return(d,pg):
    r=ar('.94');O=[ar('1.59'),ar('1.075')]
    P=[list(map(ar,p)) for p in pg['material_vertices_ccw']]
    for x in [-4,3.7]:
        for i,A in enumerate(P):
            u,v=sub(P[(i+1)%len(P)],A)
            assert -u*A[1]-v*(ar(x)-A[0])>ar('.002')*norm([u,v])
    pts=[center(d,ar(x),r)[0] for x in [-4.69,-4,3.7,4.38]]
    assert max(norm(sub(x,O)) for x in pts)<3
    c=norm(sub(pts[-1],pts[0]));_,t=d.at(ar('4.38'))
    L=ar('1.37')+c+r*(2*arb.pi()-t)
    assert c<ar('.47') and L<ar('4.66')
    world=[]
    for x in [ar('-4'),ar('3.7')]:
        g,_=d.at(x*d.ph.cos());world.append([g[0],x*d.ph.sin(),g[1]])
    far=norm(sub(*world));eps=(far**2-L**2)/(far**2+L**2)
    assert far>ar('6.3150') and eps>ar('.295')
    return dict(path=str(L.upper()),chord=str(far.lower()),epsilon=str(eps.lower()))

def newly_locked_back(d):
    # The constant-y developing path is straight except for the final monotone half bump.
    upper=ar('1.648');x=-4*d.ph.cos();y=-4*d.ph.sin()
    assert x < -d.l+8*d.w-ar('.00001')
    c=norm([d.l+x+ar('1.88'),y,ar('.008')])
    eps=(c*c-upper*upper)/(c*c+upper*upper)
    assert c>ar('4.36') and eps>ar('.749')
    K=((1+ar('.000001'))/(1-ar('.000001'))).sqrt()
    return dict(source_path_upper=str(upper),final_locked_chord=str(c.lower()),error_lower=str(eps.lower()),
                any_final_y_upper=str((y+K*upper).upper()),any_final_X_lower=str((d.l+x-K*upper).lower()))

def moving_return(d,pg):
    e=pg['rolling_background'];r=d.r;O=[ar('.75'),ar('.91')];floor=ar(100);mx=ar(0)
    M,t=center(d,d.l,r)
    for j in range(128):
        v=ar(2*j+1)/256+arb(0,ar(1)/256)
        a,b=[ar(e[key][0])+(ar(e[key][1])-ar(e[key][0]))*v for key in ['left','right']]
        L=[d.l+a,r];R=[M[0]+(b-d.l)*t.cos(),M[1]+(b-d.l)*t.sin()];edge=sub(L,R)
        assert t.cos()*edge[1]-t.sin()*edge[0]>ar('.005') and -edge[1]>ar('.005') and norm(edge)>ar('.01')
        P=b-a+norm(edge)+r*(2*arb.pi()-t)-ar('.0016')
        assert P>ar('15.13')
        floor=min(floor,P.lower());mx=max(mx,norm(sub(L,O)).upper(),norm(sub(R,O)).upper())
    assert mx<ar('3.49')
    # Every full uncut cylindrical circle passes the retained left point x=-6.58.
    spot=[d.l-ar('6.58'),r];rad2=sum(e*e for e in sub(spot,O))
    assert ar('3.5')**2-rad2<ar('.7')**2
    # Two transported plane graph rectangles, including their boundaries, remain exposed.
    trig=t;M,_=center(d,d.l,r)
    for xw in [ar('-2.285'),ar('-1.46')]:
        for side in [0,1]:
            if side==0:
                u=xw-d.l;Y=[xw,r]
                assert ar('-6.589')<u and u<-d.l
            else:
                G,_=d.at(d.l);u=d.l+(xw-G[0])/trig.cos()
                Y=[xw-r*trig.sin(),G[1]+(u-d.l)*trig.sin()+r*trig.cos()]
                assert u>d.l and u<ar('5.834')
            assert sum(e*e for e in sub(Y,O))+ar('1.45')**2<(ar('3.5')-ar('.002'))**2
    return dict(period_lower=str(floor),corner_radii=str(mx))

def windings(d,pg):
    ph=d.ph;slabs=24;P0=ar(pg.get('winding_floor','15.13'));gap=ar('.52')
    angles=[((ph*(2*i+1)/(2*slabs)).sin(),(ph*(2*i+1)/(2*slabs)).cos()) for i in range(slabs)]
    dh=ph/(2*slabs)
    def ranges(pt):
        x,y=pt;hyp=norm(pt);out=[]
        for sn,co in angles:
            a=x*co-y*sn;e=abs(x*sn+y*co)*dh+hyp*dh**2/2
            out.append(((a-e).lower(),(a+e).upper()))
        return out
    def cell(v):
        dims=[norm(sub(v[i],v[(i+1)%3])).upper() for i in range(3)]
        banks=[ranges(x) for x in v]
        b=[(min(p[0] for p in c),max(p[1] for p in c)) for c in zip(*banks)]
        return dict(v=v,b=b,sz=max(dims),i=max(range(3),key=lambda i:float(dims[i])))
    def split(z):
        if 'sub' not in z:
            a,b,c=[z['v'][(z['i']+i)%3] for i in range(3)];m=mid(a,b)
            z['sub']=[cell([a,m,c]),cell([m,b,c])]
        return z['sub']
    pts=[list(map(ar,p)) for p in pg['material_vertices_ccw']]
    cells=[cell([[ar(0),ar(0)],a,pts[(i+1)%len(pts)]]) for i,a in enumerate(pts)]
    t=ar('-.43');cx=ar('3.68')*t.cos();cy=ar('3.68')*t.sin();w=ar('.36')
    square=[]
    for i in range(8):
        ang=arb.pi()*(2*i+1)/8
        square.append([cx+w*ang.cos()/(arb.pi()/8).cos(),cy+w*ang.sin()/(arb.pi()/8).cos()])
    A,B=pts[12],pts[13];e=sub(B,A);L=norm(e)
    finger=[[A[0]+ar(f)*e[0]+ar(s)*e[1]/L,A[1]+ar(f)*e[1]-ar(s)*e[0]/L]
            for f,s in [('.672','-.01'),('.684','-.01'),('.684','.16'),('.672','.16')]]
    for C in (square,finger):
        cells.extend(cell([C[0],C[i],C[i+1]]) for i in range(1,len(C)-1))
    if 'rotating_saddle' in pg:
        a=pg['rotating_saddle'];ri=ar(a['inner_material_radius']);ro=ar(a['radius'])+ar(a['radial_halfwidth']);sl=ar(a['angle_low']);sh=ar(a['angle_high'])
        for j in range(64):
            lo=sl+(sh-sl)*j/64;hi=sl+(sh-sl)*(j+1)/64;outer=ro/((hi-lo)/2).cos()
            v=[[-q*t.cos(),-q*t.sin()] for q,t in ((ri,lo),(outer,lo),(outer,hi),(ri,hi))]
            cells.extend([cell(v[:3]),cell([v[0],v[2],v[3]])])
    E=ar('8.66') if 'rotating_saddle' in pg else ar('8.5')
    assert max(norm(x) for z in cells for x in z['v'])<E/2
    delta=ar('.0120011');slope=ar('.00046')
    assert ((E+2*delta)/(1-slope))**2-E**2<gap
    stack=[(a,b,0) for i,a in enumerate(cells) for b in cells[i:]];count=0;dep=0
    while stack:
        a,b,k=stack.pop();count+=1;dep=max(dep,k)
        X=max(max(abs(u[0]-v[1]).upper(),abs(v[0]-u[1]).upper()) for u,v in zip(a['b'],b['b']))
        need=P0*(2*X-P0)+gap
        if need<0:continue
        for u,v in zip(a['b'],b['b']):
            if u[0]>v[1]:lo,hi=v[1],u[0]
            elif v[0]>u[1]:lo,hi=u[1],v[0]
            else:break
            G,_=d.at(lo);H,_=d.at(hi)
            if not (hi-lo)**2-sum(e*e for e in sub(G,H))>need:break
        else:continue
        if k>36:raise ArithmeticError(('unresolved pair',a['v'],b['v']))
        if a['sz']>b['sz']:stack.extend((z,b,k+1) for z in split(a))
        else:stack.extend((a,z,k+1) for z in split(b))
    return dict(pair_cells=count,depth=dep,period=str(P0),squared_allowance=str(gap))

def back_prisms(d,pg):
    r=d.r;alpha=ar('.008');w=ar('.34');y0=ar('.70');width=ar('.45');y1=y0+width
    q=1+y1*y1/4;qp=ar('1.875')/width*q+y1/2
    qpp=6*q/width**2+2*ar('1.875')/width*y1/2+ar('.5')
    sp=8/w*(ar(1)/7).sqrt()*(ar(6)/7)**3
    g=alpha*((sp*q)**2+qp**2).sqrt()
    a=8*alpha*q/w**2;b=alpha*sp*qp;c=alpha*qpp
    hes=(a+c+((a-c)**2+4*b*b).sqrt())/2
    assert hes<1/r and c<ar('.4')
    # Normal balls that can see the old support plane, and all raised inner centers.
    height=alpha*q;shadow=r*g+(2*r*height+(r*g)**2).sqrt()
    assert shadow<ar('.24') and 2*height<ar('.022')
    _,t=d.at(d.l);G,_=d.at(d.l);O=[ar('.75'),ar('.91')];H=ar('.022')
    minz=ar(100)
    for x in [ar('-1.88')-w-shadow,ar('-1.76')+w+shadow]:
        for face in [0,1]:
            if face==0:point=[x,ar(0)];normal=[ar(0),ar(-1)]
            else:point=[x,G[1]+(x-G[0])*t.sin()/t.cos()];normal=[t.sin(),-t.cos()];minz=min(minz,(point[1]-2*height).lower())
            for dep in [r,r+H]:
                X=point[0]-dep*normal[0];Z=point[1]-dep*normal[1]
                # Straight portions bound a convex quadrilateral in the actual fixed-x kernel.
                lo=ar('-6.59')+d.l+ar('.001')
                rc,_=center(d,ar('5.835')-ar('.001'),r)
                base,_=center(d,d.l,r)
                assert X>lo and X>rc[0] and X<ar(0)
                upper=base[1]+(X-base[0])*t.sin()/t.cos()
                if face==0:assert Z<upper
                else:assert Z>r
                assert norm([X-O[0],Z-O[1],y1+shadow])<ar('3.4999')
    assert minz>2*r
    return dict(shadow=str(shadow.upper()),imposed_depth=str(H),Hessian_upper=str(hes.upper()),axial_second_upper=str(c.upper()),opposite_clearance=str(minz))

def add_back(X,N,t):
    # Both complete planar chart neighborhoods are isolated by the prism proof.
    s=(X[:,0]+1.76+.12*t)/.34;y=X[:,1];v=np.clip((1.15-np.abs(y))/.45,0,1)
    taper=v**3*(10+v*(-15+6*v))
    h=.008*np.maximum(0.,1-s*s)**4*(1+y*y/4)*taper
    flat=(np.abs(N[:,2])>.98)&(np.abs(N[:,1])<1e-9)
    return X-np.where(flat,h,0.)[:,None]*N

def cross_phase_paths(w,pg,out,physical=add_back,extra_marks=None):
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import dijkstra
    c=Boundary(w,pg);tt=np.array([0.,.25,.5,.75,1.]);r=.881
    verts=np.asarray(pg['material_vertices_ccw'])
    marks=np.vstack([.997*((1-f)*verts+f*np.roll(verts,-1,axis=0)) for f in np.arange(12)/12]+[np.array([[-4.,0.],[3.7,0.]])])
    primary_count=len(marks)
    if extra_marks is not None:marks=np.vstack([marks,extra_marks])
    m0=len(marks);n=4096;j=np.arange(n);z=1-(2*j+1)/n;h=np.sqrt(1-z*z);a=j*np.pi*(3-np.sqrt(5))
    V=np.stack([h*np.cos(a),z,h*np.sin(a)],axis=-1)
    f=c.curve
    def world(m,t):
        co,si=np.cos(t),np.sin(t);x=m[...,0]*co-m[...,1]*si;y=m[...,0]*si+m[...,1]*co
        j=np.clip(np.searchsorted(f.knots,x,side='right')-1,0,len(f.knots)-1)
        g=f.prefix[j]-f.prefix[0]+f._integrate(f.knots[j],x)
        a,b=np.cos(f.offset),np.sin(f.offset);N=np.stack([np.sin(f._original(x)),np.zeros_like(x),-np.cos(f._original(x))],axis=-1)
        return np.stack([a*g[...,0]-b*g[...,1],y,b*g[...,0]+a*g[...,1]],axis=-1),N
    shapes=[];states=[];normal_balls=[]
    a=pg['rolling_dent'];b=pg['second_dent'];plans=[(a,np.pi-.43+.01),(b,-.43)]
    for t in tt:
        core=ClosedCarrier(w,pg,float(t));X,N,_=core.ray(V)
        # The core-ray map stretches tiny rounded corners into macroscopic offset arcs.
        # Place additional witnesses directly along their true normal circles and along the exposed back.
        nodes=np.r_[np.linspace(0.,core.period,181,endpoint=False),core.L+core.dr*np.linspace(-1,1,33),core.dl*np.linspace(-1,1,33)]
        Y2,T,k=core.contour(nodes);N2=np.column_stack([T[:,1],-T[:,0]])
        y=np.sqrt(np.maximum(0.,(core.S-.0002)**2-np.sum((Y2-core.O[[0,2]])**2,axis=1)))
        portion=Y2+core.r*N2
        extra=np.concatenate([np.column_stack([portion[:,0],z*y,portion[:,1]]) for z in [-1.,-.7,-.35,0.,.35,.7,1.]])
        en=np.tile(np.column_stack([N2[:,0],np.zeros(len(nodes)),N2[:,1]]),(7,1))
        B=extra-core.r*en;keep=np.linalg.norm(B-core.O,axis=1)<core.S-.0001
        if core.clip is not None:
            clip=core.clip;keep &= np.abs(B[:,1])<clip['width']+clip['slope']*(B[:,0]-clip['gate_X'])-.001
        X=physical(np.vstack([X,extra[keep]]),np.vstack([N,en[keep]]),t)
        Y,N=world(marks,t*.86)
        co,si=np.cos(t*.86),np.sin(t*.86);xs=marks[:,0]*co-marks[:,1]*si
        sound=((xs< -2.20)|(xs>2.05))&(np.arange(m0)<primary_count)
        if extra_marks is not None:Y=physical(Y,N,t)
        charge=np.full(len(X),.0000011)
        for spec,angle in plans:
            cm=spec['center_radius']*np.array([np.cos(angle),np.sin(angle)])
            C,_=world(cm,t*.86);q=np.linalg.norm(marks-cm,axis=-1)/spec['width']
            sound &= q>1.001
            Y-=spec['height']*np.maximum(0.,1-q*q)[:,None]**4*N
            charge=np.where(np.linalg.norm(X-C,axis=-1)<=spec['width']+.00001,spec['height']+.0000011,charge)
        ni=np.where(sound)[0]
        normal_balls.append((np.vstack([Y[ni]+r*N[ni],Y[ni]-r*N[ni]]),np.tile(ni,2),np.r_[np.ones(len(ni)),-np.ones(len(ni))]))
        shapes.append(Y);states.append((np.vstack([Y,X]),np.r_[np.zeros(m0),charge]))
    chords=np.stack([np.linalg.norm(Y[:,None,:]-Y[None,:,:],axis=-1) for Y in shapes])
    outdata=[];last=[];stars=[];ballstars=[]
    for t,(X,err) in enumerate(states):
        rows=[];cols=[];weights=[];N=len(X)
        for x in range(0,N,48):
            y=min(N,x+48);ds=np.linalg.norm(X[x:y,None,:]-X[None,:,:],axis=-1)+err[x:y,None]+err[None,:]+1e-9
            ii,jj=np.nonzero((ds<1.92*r)&(np.arange(x,y)[:,None]<np.arange(N)[None,:]))
            rows.extend((ii+x).tolist());cols.extend(jj.tolist());weights.extend((2*r*np.arcsin(ds[ii,jj]/(2*r))).tolist())
        mat=coo_matrix((weights,(rows,cols)),shape=(N,N)).tocsr()
        D,pre=dijkstra(mat,directed=False,indices=np.arange(m0),return_predecessors=True)
        whole=D;D=whole[:,:m0];Q=chords/(np.maximum(D,1e-20)[None,:,:]);k,i,j=np.unravel_index(np.argmax(Q),Q.shape)
        rat=Q[k,i,j];idx=[int(j)]
        while idx[-1]!=i:
            v=int(pre[i,idx[-1]])
            if v<0:raise ArithmeticError('broken path')
            idx.append(v)
        print('physical comparison',float(tt[t]),float(tt[k]),float(chords[k,i,j]),float(D[i,j]),float((rat*rat-1)/(rat*rat+1)),flush=True)
        last.append(dict(phase=float(tt[t]),other=float(tt[k]),i=int(i),j=int(j),ratio=float(rat),upper=float(D[i,j]),lower=float(chords[k,i,j]),ids=idx))
        outdata.extend([X[idx],err[idx]])

        # Treat an arbitrary exterior material point as an unknown in the comparison world.
        trials=np.unique(np.r_[np.linspace(m0,len(X)-1,242,dtype=int), np.arange(m0+4096,len(X),13)])
        dist=whole[:,trials].T
        best=None;bestball=None
        for kt,Y in enumerate(shapes):
            norm2=np.einsum('ij,ij->i',Y,Y)
            w=norm2[None,:]-dist**2;nearest=np.argmin(dist,axis=1);num=len(trials);arow=np.arange(num)
            means=Y[nearest].copy();sq=norm2[nearest].copy();cost=dist[arow,nearest]**2;lam=np.zeros_like(w);lam[arow,nearest]=1.
            for _ in range(90):
                score=w-2*(means@Y.T);sel=np.argmax(score,axis=1);dxy=Y[sel]-means
                dsq=norm2[sel]-sq;dc=dist[arow,sel]**2-cost
                gap=dsq-dc-2*np.einsum('ij,ij->i',means,dxy)
                a=np.clip(gap/(2*np.maximum(1e-30,np.einsum('ij,ij->i',dxy,dxy))),0,1)
                means+=a[:,None]*dxy;sq+=a*dsq;cost+=a*dc
                lam*=1-a[:,None];lam[arow,sel]+=a
            ratio=(sq-np.einsum('ij,ij->i',means,means))/cost
            ii=int(np.argmax(ratio))
            if best is None or ratio[ii]>best[0]:best=(float(ratio[ii]),kt,int(trials[ii]),lam[ii].copy())
            centers,indices,signs=normal_balls[kt]
            for step in range(32):
                dd=np.linalg.norm(means[:,None,:]-centers[None,:,:],axis=2);jball=np.argmin(dd,axis=1)
                C=centers[jball];unit=(means-C)/np.maximum(dd[arow,jball,None],1e-14)
                pen=np.maximum(0.,r-dd[arow,jball]);grad=-2*(means+pen[:,None]*unit)
                sel=np.argmax(w+grad@Y.T,axis=1);df=Y[sel]-means
                dsq=norm2[sel]-sq;dc=dist[arow,sel]**2-cost
                old=sq-np.einsum('ij,ij->i',means,means)-cost+pen**2
                gain=old.copy();a=np.zeros(num)
                for power in range(16):
                    f=2.**(-power);q=means+f*df
                    new=sq+f*dsq-np.einsum('ij,ij->i',q,q)-cost-f*dc+np.maximum(0.,r-np.linalg.norm(q-C,axis=1))**2
                    keep=new>gain;gain=np.maximum(gain,new);a=np.where(keep,f,a)
                if not np.any(a):break
                means+=a[:,None]*df;sq+=a*dsq;cost+=a*dc;lam*=1-a[:,None];lam[arow,sel]+=a
            dd=np.linalg.norm(means[:,None,:]-centers[None,:,:],axis=2);jball=np.argmin(dd,axis=1)
            pen=np.maximum(0.,r-dd[arow,jball]);vr=sq-np.einsum('ij,ij->i',means,means)
            jj=int(np.argmax((vr+pen**2)/cost));rb=float((vr[jj]+pen[jj]**2)/cost[jj]);ci=int(jball[jj])
            if bestball is None or rb>bestball[0]:bestball=(rb,kt,int(trials[jj]),lam[jj].copy(),ci)
        rat,kt,node,pw,ci=bestball;ids=np.where(pw>1e-7)[0];pw=pw[ids];pw/=pw.sum();Y=shapes[kt][ids]
        cen,ind,sign=normal_balls[kt];T=pw@Y;var=float(pw@np.sum((Y-T)**2,axis=1));bgt=float(pw@(whole[ids,node]**2))
        ci=int(np.argmin(np.linalg.norm(cen-T,axis=1)));d=float(np.linalg.norm(cen[ci]-T))
        val=var+max(0.,r-d)**2;paths=[]
        for src in ids:
            route=[node]
            while route[-1]!=src:route.append(int(pre[src,route[-1]]))
            paths.append(route);outdata.extend([X[route],err[route]])
        ballstars.append(dict(phase=float(tt[t]),other=float(tt[kt]),origin=node,marks=ids.tolist(),weights=pw.tolist(),paths=paths,normal_foot=int(ind[ci]),normal_sign=int(sign[ci]),distance=d,var=var,budget=bgt,relative_error=(val-bgt)/(val+bgt)))
        print('normal ball and common origin',ballstars[-1]['relative_error'],d,flush=True)
        rat,kt,node,pw=best
        # Save the real graph paths of the positive dual mass, including the common origin.
        ids=np.nonzero(pw>1e-5)[0];pw=pw[ids];pw/=pw.sum()
        Y=shapes[kt][ids];var=float(pw@np.sum((Y-pw@Y)**2,axis=1));budget=float(pw@(whole[ids,node]**2));rat=var/budget
        paths=[]
        for jmark in ids:
            path=[node]
            while path[-1]!=jmark:path.append(int(pre[jmark,path[-1]]))
            paths.append(path);outdata.extend([X[path],err[path]])
        stars.append(dict(phase=float(tt[t]),other=float(tt[kt]),origin=node,marks=ids.tolist(),weights=pw.tolist(),paths=paths,var=var,budget=budget,relative_error=(rat-1)/(rat+1)))
        print('common-origin comparison',stars[-1]['phase'],stars[-1]['other'],var,budget,stars[-1]['relative_error'],flush=True)
    np.savez_compressed(out/'winning-physical-edges-and-point-labels.npz',marks=marks,**{'edge_%d'%i:t for i,t in enumerate(outdata)})
    (out/'cross-phase-numerical-return.json').write_text(json.dumps({'hard_pairs':last,'common_origin':stars,'normal_ball_and_origin':ballstars}))

def main():
    ctx.prec=160;wa=json.loads(Path(sys.argv[1]).read_text())['waists'];pg=json.loads(Path(sys.argv[2]).read_text())['polygons']['moving_long']
    w=wa[pg['waist']];c=Boundary(w,pg);d=Directed(c.waist)
    out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    if len(sys.argv)>4 and sys.argv[4]=='finish':
        report={}
    else:
        report={'old_short_return':short_return(d,pg),'locked_new_back':newly_locked_back(d),'moving_return':moving_return(d,pg)};print(json.dumps(report),flush=True)
        one=dict(pg);del one['bour_side_index'];report['background']=prove(w,one);ctx.prec=160
        report['second_graph']=second_graph(d,pg,c.waist)
        report['all_wraps']=windings(d,pg);print(json.dumps(report['all_wraps']),flush=True)
    length,_=exact_rectangle(c.waist,pg);strip=transfer(length,ar('3.5'),'.9','.881','.00025');report['strip']=strip
    lo,hi=convex_shadow(pg);hi=ar('4.05')
    for j in range(512):
        x=lo+(hi-lo)*(2*j+1)/1024;G,_=d.at(x)
        assert G[0]-(hi-lo)/1024-ar('.0120011')>ar('-1.19')
    report["complete_back"]=back_prisms(d,pg)
    signed=[d.mark(pg[k],sg)-ar('.0288') for k,sg in [('positive',1),('negative',-1)]]
    assert min(signed)>ar('2.84');report['signed_lower']=list(map(str,signed))
    report['four_ball']=all_radii(d,lo,hi,'.881','2.14','1.13','.14')
    report['ordinary']=nonlocal_chords(d,lo,hi,'2.24','1.787')
    assert (ar('1.12').sin()/ar('1.12')-ar('.064'))*arb.pi()>2*ar('1.064')
    print(json.dumps(report),flush=True);(out/'long-back.json').write_text(json.dumps(report))
    n=2048;j=np.arange(n);z=1-(2*j+1)/n;h=np.sqrt(1-z*z);a=j*np.pi*(3-np.sqrt(5))
    V=np.stack([h*np.cos(a),z,h*np.sin(a)],axis=-1)
    for i,t in enumerate([0.,.5,1.]):
        H=ClosedCarrier(w,pg,t);X,N,k=H.ray(V)
        X=add_back(X,N,t)
        np.savez_compressed(out/('genuine-long-back-%d.npz'%i),rays=V,world_after_back=X,phase_fraction=t)
        np.savez_compressed(out/('two-arc-physical-rim-%d.npz'%i),**true_rim(c,pg,np.arange(8192)/8192,t*c.phase))
if __name__=='__main__':
    if len(sys.argv)>4 and sys.argv[4]=='paths':
        data=json.loads(Path(sys.argv[1]).read_text())['waists'];pg=json.loads(Path(sys.argv[2]).read_text())['polygons']['moving_long'];out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
        cross_phase_paths(data[pg['waist']],pg,out)
    else:main()
