"""Directed physical area projection on precisely the common R937 core, using radians for differential angle and turns for integration."""
from fractions import Fraction as Q
from r894_certified_mass_energy_on_registered_tangent_boxes import I,interval,PI,wave
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import J,Jet,cut,union_jet,cheb,zero,one
from r932_enclose_the_extended_actual_ports_and_cartesian_shell import source as original_r932
from r935_outward_whole_physical_area_and_signed_derivative import vertical as full_vertical,plus,times,dot,cross,n2,lowerlen
from r930_certify_full_time_material_family_and_corrected_shape import descend
from r935_analytic_hard_Hermite_data_on_the_R937_core import A,B,L,W

T=Q(4,5);END=Q(41,50);START=Q(1,25)
JUNCTION=((T-START)/W-A)/L
PORT=(Q(1,80),Q(1,400),Q(1,640))
def partition(x):
    for patch,lo,hi in [('bridge',Q(0),JUNCTION),('return',JUNCTION,Q(1))]:
        a=max(x.lo,lo);b=min(x.hi,hi)
        if a>b or (x.lo<x.hi and a==b):continue
        yield patch,I(a,b)


def initial():
    cuts=sorted({Q(0),(A/L),JUNCTION,Q(1)-2*A/(39*L),Q(1)-A/(39*L),Q(1)})
    return [[str(a),str(b),str(Q(i,8)),str(Q(i+1,8))] for a,b in zip(cuts[:-1],cuts[1:],strict=True) for i in range(8)]


def reduce(blocks):
    return [[I(min(y[i][j].lo for y in blocks),max(y[i][j].hi for y in blocks))
             for j in range(3)] for i in range(6)]


def scale_fields(f):
    return [[z*s for z in v] for v,s in zip(f,(1,W*L,1,(W*L)**2,W*L,1),strict=True)]


def original(u,p,parent=False):
    from r937_directed_two_open_collars_and_frozen_target import source
    fields=[]
    for patch,x in partition(u):
        l=START+W*(A+L*x.lo);r=START+W*(A+L*x.hi)
        call=original_r932 if parent else source
        rec=call(patch,[l,r,p.lo,p.hi],[],[],PORT)
        fields.append(scale_fields(rec))
    return reduce(fields)


def scalar_gate(x):
    v=x.d[0];z=cut(v,0,1);opts=[]
    if v.lo<=0:opts.append(J(0))
    if z is not None:
        h=one-z;pol=z**4*(35+z*(-84+z*(70-20*z)))
        opts.append(x.chain(pol,140*z**3*h**3,420*z**2*h**2*(1-2*z)))
    if v.hi>=1:opts.append(J(1))
    return union_jet(opts)


def mode_six(u,p,labels,q):
    rows=[]
    for patch,sub in partition(u):
        xx=Jet([A+L*sub,interval(L),zero,zero,zero,zero])
        t=START+W*xx
        gate=scalar_gate((xx-A)/A) if patch=='bridge' else scalar_gate((39*(1-xx)-A)/A)
        ph=Jet([2*PI*p,zero,one,zero,zero,zero])
        V=[J(0),J(0),J(0)]
        for label,value in zip(labels,q,strict=True):
            if not value:continue
            if label[0]=='world':
                kind,i,j,k=label;H=(xx*(1-xx))**3*cheb(i,2*xx-1)
            elif label[0]=='local':
                _,region,scale,index,j,k=label
                if patch!=region:continue
                v=(t-START)/(T-START) if region=='bridge' else (t-T)/(END-T)
                z=scale*v-index;rr=cut(z.d[0],-1,1);zz=J(0)
                if rr is not None:
                    h=one-rr.sq()
                    zz=z.chain(h**3,-6*rr*h**2,-6*h*(one-5*rr.sq()))
                    if z.d[0].lo < -1 or z.d[0].hi > 1:zz=union_jet([zz,J(0)])
                H=(v*(1-v))**3*zz
            else:raise ValueError('unexpected actual R937 shape label')
            sn,cs=(abs(j)*ph).sincos();V[k]+=Q(7,100)*64*value*gate*H*(sn if j<0 else cs)
        rows.append([list(z) for z in zip(*(v.d for v in V),strict=True)])
    return reduce(rows)


def vertical(x,p):
    f=full_vertical(A+L*x,p)
    return Jet([v*s for v,s in zip(f.d,(1,L,1,L**2,L,1),strict=True)])


def spatial_six(x,p,labels,q,amp):
    base=original(x,p);d=mode_six(x,p,labels,q);f=vertical(x,p).d
    return [[r[j]+v[j]+(amp*z if j==2 else zero) for j in range(3)] for r,v,z in zip(base,d,f,strict=True)]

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
