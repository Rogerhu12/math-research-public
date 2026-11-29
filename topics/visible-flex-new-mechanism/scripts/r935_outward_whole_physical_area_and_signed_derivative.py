"""Exact signed total-area contribution of each R935 material cell and its two physical variations."""
from fractions import Fraction as Q
from r894_certified_mass_energy_on_registered_tangent_boxes import I,interval,hull,PI,wave
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import (
    J,Jet,union_jet,source,cheb,zero,one,cut)
from r930_certify_full_time_material_family_and_corrected_shape import descend,initial

JOIN=Q(38,39);START=Q(1,25);WIDTH=Q(39,50);R=Q(21,200)


def cutoff(x):
    v=x.d[0];r=cut(v,-1,1);out=[]
    if v.lo<=-1 or v.hi>=1:out.append(J(0))
    if r is not None:
        b=one-r.sq()
        out.append(x.chain(b*b*b,-6*r*b.sq(),-6*b*(one-5*r.sq())))
    return union_jet(out)


def vertical(x,turn):
    z=J(0);cx,sx=wave(turn.lo,turn.hi,1)
    if x.hi<=JOIN or cx.lo>=Q(1,4) or cx.hi<=-Q(1,4):return z
    xx=I(max(x.lo,JOIN),x.hi)
    v=Jet([39*xx-38,interval(39),zero,zero,zero,zero])
    w=1-v;g=1+v;r=g.cube_root()
    f=1-w**3*g;fp=3*w**2*g-w**3;u=1-w*r;up=r-w/(3*r**2)
    radius=Q(41,50)-Q(1,50)*f**3*u
    rp=-Q(1,50)*(3*f**2*fp*u+f**3*up);hp=fp/100
    speed=(rp**2+hp**2).sqrt()
    rho=radius+R*hp/speed
    co=Jet([cx,zero,-sx,zero,zero,-cx])
    ans=cutoff((rho-Q(43,50))/Q(1,25))*cutoff(4*co)
    return union_jet((ans,z)) if x.lo<JOIN else ans


def mode_six(x,turn,labels,q):
    xx=Jet([x,one,zero,zero,zero,zero]);phi=Jet([2*PI*turn,zero,one,zero,zero,zero])
    out=[J(0),J(0),J(0)]
    for (kind,i,j,k),v in zip(labels,q,strict=True):
        if kind!='world' or k not in (0,1,2):raise ValueError('invalid R925 Cartesian label')
        if v:
            s,c=(abs(j)*phi).sincos()
            out[k]+=Q(7,100)*64*v*(xx*(1-xx))**3*cheb(i,2*xx-1)*(s if j<0 else c)
    return [list(row) for row in zip(*(v.d for v in out),strict=True)]


def original(x,turn):
    pieces=[]
    for patch,left,right in [('bridge',Q(0),JOIN),('return',JOIN,Q(1))]:
        xl=max(left,x.lo);xr=min(right,x.hi)
        if xl>xr or (x.lo<x.hi and xl==xr):continue
        jet=source(patch,[START+WIDTH*xl,START+WIDTH*xr,turn.lo,turn.hi],[],[])
        pieces.append([[v*s for v in row] for row,s in zip(jet,(1,WIDTH,1,WIDTH**2,WIDTH,1),strict=True)])
    if not pieces:raise ValueError('outside full free annulus')
    return [[I(min(y[i][k].lo for y in pieces),max(y[i][k].hi for y in pieces)) for k in range(3)] for i in range(6)]


def plus(*vec):return [sum(z,zero) for z in zip(*vec,strict=True)]
def times(v,a):return [a*z for z in v]
def dot(a,b):return sum((v*w for v,w in zip(a,b,strict=True)),zero)
def cross(a,b):return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]
def n2(a):return sum((u.sq() for u in a),zero)
def lowerlen(a):
    l=n2(a).sqrt()
    if l.lo<=0:raise ArithmeticError('oriented area not yet separated from zero on this cell')
    return l


def spatial_six(x,p,labels,q,amp):
    base=original(x,p);d=mode_six(x,p,labels,q);v=vertical(x,p).d
    return [[a[k]+b[k]+(amp*z if k==2 else zero) for k in range(3)] for a,b,z in zip(base,d,v,strict=True)]


def area_data(box,labels,q,amplitudes):
    a,b,c,d=map(Q,box);x=I(a,b);p=I(c,d)
    orig=original(x,p);change=mode_six(x,p,labels,q);f=vertical(x,p).d
    U,V=orig[1:3];du,dv=change[1:3];Uq=plus(U,du);Vq=plus(V,dv)
    C=cross(U,V);E0=plus(cross(du,V),cross(U,dv),cross(du,dv))
    B=plus(cross([zero,zero,f[1]],Vq),cross(Uq,[zero,zero,f[2]]))
    base=lowerlen(C);weight=(b-a)*(d-c)
    def packet(r):return [str(r.lo*weight),str(r.hi*weight)]
    out=[]
    for amp in amplitudes:
        E=plus(E0,times(B,amp));new=plus(C,E);length=lowerlen(new)
        change=dot(plus(times(C,2),E),E)/(length+base)
        slope=dot(new,B)/length;second=n2(cross(new,B))/(length.sq()*length)
        out.append([packet(change),packet(slope),packet(second)])
    return dict(reference=packet(base),at=out)


def whole(book,state,labels,q,amplitudes,tag,save,budget,max_depth,target_width,reference_width,slope_width):
    amps=tuple(I(Q(v[0]),Q(v[1])) for v in amplitudes)
    labels=list(map(list,labels));qq=tuple(Q(v) for v in q)
    key=[tag,labels,list(map(str,qq)),list(amplitudes),str(target_width),str(reference_width),str(slope_width),int(max_depth)]
    if state.get('key')!=key:
        state.clear();state.update(key=key,front=[[b,0] for b in initial()],accepted=[],unresolved=[],visits=0)
        save()
    for _ in range(budget):
        if not state['front']:break
        box,depth=state['front'][0]
        def compute():
            try:return area_data(box,labels,qq,amps)
            except (ArithmeticError,ValueError) as ex:return dict(error=str(ex))
        row=book.unit('R935_enclosed_original_area_signed_area_difference_and_first_two_derivatives',[key[:4],box],compute)
        a,b,c,d=map(Q,box);fraction=(b-a)*(d-c)
        # Different absolute error scales apply to the reference, physical difference and first variation.
        good=('at' in row and Q(row['reference'][1])-Q(row['reference'][0])<=reference_width*fraction
              and all(Q(z[0][1])-Q(z[0][0])<=target_width*fraction and
                      Q(z[1][1])-Q(z[1][0])<=slope_width*fraction for z in row['at']))
        state['front'].pop(0);state['visits']+=1
        if good:state['accepted'].append([box,row])
        elif depth>=max_depth:state['unresolved'].append([box,row])
        else:state['front'].extend([[u,depth+1] for u in descend(box)])
        save()
    def size(box):
        a,b,c,d=map(Q,box);return (b-a)*(d-c)
    done=sum((size(b) for b,_ in state['accepted']),Q(0))
    if done+sum((size(b) for b,_ in state['unresolved']+state['front']),Q(0))!=1:
        raise ValueError('gaps or excess in the binary area partition')
    state['covered']=str(done)
    pieces=state['accepted']+state['unresolved']
    if not state['front'] and all('at' in r for b,r in pieces):
        def add(pairs):return [str(sum((Q(z[i]) for z in pairs),Q(0))) for i in range(2)]
        state['total']={'reference':add([r['reference'] for b,r in pieces]),
            'at':[[add([r['at'][i][k] for b,r in pieces]) for k in range(3)] for i in range(len(amps))],
            'all_signed_integrands_enclosed':True,'refinement_width_met':done==1}
    save()
