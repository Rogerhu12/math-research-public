"""Outward pullback of the registered Cartesian changes to the original two positive marginal coordinates."""
from fractions import Fraction as Q
from r894_certified_mass_energy_on_registered_tangent_boxes import I,PI,interval
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import J,Jet,zero,one,cheb,cut,union_jet
from r933_directed_shared_hermite_and_fourier_density import Piecewise,scale
from r935_directed_common_r937_core_density_and_fixed_metric import ExactChart
from r935_directed_area_on_the_shared_r937_core import initial,original
from r935_common_core_metric_and_entire_r937_geometry_certificate import integral_certificate
from r935_hard_collar_coverage_and_corrected_closed_solids import closed,hard_cover
from r935_directed_common_material_disk_interpolant import target as disk_tensor
from r930_directed_full_orbit_gram_and_corrected_curvatures import cell,gram,pull
from r930_certify_full_time_material_family_and_corrected_shape import descend


def gate(t):
    a=t.d[0];sub=cut(a,-1,1);opts=[]
    if a.lo<=-1 or a.hi>=1:opts.append(J(0))
    if sub is not None:
        h=one-sub.sq()
        opts.append(t.chain(h**4,-8*sub*h**3,-8*h**3+48*sub.sq()*h.sq()))
    return union_jet(opts)


def shape(label,y,p):
    real=lambda x:Q(float(x))
    if label[0]=='global':
        _,i,k,vec=label
        z=64*(y*(1-y))**3*cheb(i,2*y-1)
        s,c=(abs(k)*p).sincos()
        return z*(s if k<0 else c)
    _,t0,p0,sy,sp,kind,vec=label
    dy=y-real(t0);dp=p-real(p0);s,c=dp.sincos()
    half,_=(dp/2).sincos();sw=J(real(sp)/2).sincos()[0]
    ans=gate(dy/real(sy))*gate(half/sw)
    if kind in ('y','ya'):ans=ans*dy
    if kind=='yy':ans=ans*dy**2
    if kind in ('a','ya'):ans=ans*s
    if kind=='aa':ans=ans*(2*(1-c))
    return ans


def twice(f):return Piecewise(f.cuts,Piecewise(f.cuts,f.derivatives).derivatives)
def angular2(f):
    return Piecewise(f.cuts,[{(i,k):scale(z,-k*k) for (i,k),z in poly.items()}
                             for poly in f.fields])


class Actual:
    def __init__(self,C,labels,coeff):
        self.C=C;self.labels=labels;self.coeff=coeff
        self.Ntt=twice(C.N);self.mtt=twice(C.m);self.tt=twice(C.twist)
        self.Uaa=angular2(C.U);self.Naa=angular2(C.N)
    def forward(self,x,p):return self.C.forward(x,p)
    def angular_jets(self,x,p):
        C=self.C
        y,F,_=C.forward(x,p)
        # All φ derivatives are per radian. p is supplied in turns only to evaluate Fourier phasors.
        yx,yp=F[0]
        U,N=C.U,C.N
        n=N.at(y,p);nu=U.at(x,p)
        if n.lo<=0 or nu.lo<=0:raise ArithmeticError('unresolved forward density')
        ny=N.at(y,p,'derivative');np=N.at(y,p,angular='angle_derivative')
        yxx=(U.at(x,p,'derivative')-ny*yx.sq())/n
        yxp=(U.at(x,p,angular='angle_derivative')-ny*yx*yp-np*yx)/n
        ypp=(self.Uaa.at(x,p,'integral')-self.Naa.at(y,p,'integral')-ny*yp.sq()-2*np*yp)/n
        m=C.m.at(y,zero);my=C.m.at(y,zero,'derivative');myy=self.mtt.at(y,zero)
        b=N.at(y,p,angular='angle_primitive');by=N.at(y,p,'derivative','angle_primitive')
        ay=C.twist.at(y,zero,'derivative')+by/m-b*my/m.sq()
        ayy=(self.tt.at(y,zero)+self.Ntt.at(y,p,angular='angle_primitive')/m
             -2*by*my/m.sq()-b*myy/m.sq()+2*b*my.sq()/(m.sq()*m))
        ayp=ny/m-n*my/m.sq();app=np/m
        aj=Jet((C.area_map(y,p)*(2*PI),F[1][0],F[1][1],
                ayy*yx.sq()+ay*yxx,ayy*yx*yp+ayp*yx+ay*yxp,
                ayy*yp.sq()+2*ayp*yp+app+ay*ypp))
        return Jet((y,yx,yp,yxx,yxp,ypp)),aj

    def six(self,x,p):
        old=self.C.six(x,p)
        if not any(self.coeff):return old
        y,phi=self.angular_jets(x,p);out=[list(a) for a in old]
        for lab,val in zip(self.labels,self.coeff,strict=True):
            if not val:continue
            w=shape(lab,y,phi);v=Q(float(val))
            for j,unit in enumerate(lab[-1]):
                if unit:
                    q=v*Q(float(unit))
                    for i,a in enumerate(w.d):out[i][j]=out[i][j]+a*q
        return out


def sup(label):
    v=sum((abs(Q(float(z))) for z in label[-1]),Q(0))
    if label[0]=='global':return v
    _,t,p,sy,sp,k,vec=label
    r,h=Q(float(sy)),Q(float(sp));sin=min(Q(1),h)
    return v*{'normal':1,'y':r,'a':sin,'yy':r*r,'ya':r*sin,'aa':min(Q(4),h*h)}[k]


def verify(S,st,save,tol,budget):
    W=S.base;F=W.frozen;book=W.book;rule=W.rule['strict_physical']
    st.setdefault('pending',initial());st.setdefault('accepted',[])
    base=integral_certificate(book,W,st.setdefault('base_area',{}),save,budget,rule)
    frozen=integral_certificate(book,F,st.setdefault('target_area',{}),save,budget,rule)
    if not base or not frozen or not base['applies'] or not frozen['applies']:
        return dict(whole_tolerance=False,reason='reference material or true area bracket remains open')
    a,b=base['reference'],frozen['reference']
    ref=I(max(a.lo,b.lo),min(a.hi,b.hi))
    if ref.lo>ref.hi:raise ArithmeticError('distinct reference area enclosures')
    target=ExactChart(F,ref,frozen['amplitude'])
    current=Actual(ExactChart(W,ref,base['amplitude'],target),S.labels,S.coeff)
    count=F.rule['target_angles']
    def material(t):
        z=[target.orbit_gram(t,Q(i,count)) for i in range(count)]
        m=target.m.at(t,zero);g=sum((a[2] for a in z),zero)/count;f=sum((a[1] for a in z),zero)/count
        return disk_tensor(F,t,f,g,m) if hasattr(F,'data') else ((m.sq()+f.sq())/g,f,g)
    class Reference:
        @staticmethod
        def six(x,p):return original(x,p,parent=True)
    for _ in range(budget):
        if not st['pending']:break
        box=st['pending'][0];t0,t1,p0,p1=map(Q,box)
        def read():
            try:return cell(current,target,I(t0,t1),I(p0,p1),count,tol,Reference(),material)
            except (ArithmeticError,ValueError) as exc:return dict(unknown=str(exc))
        z=book.unit('registered_true_world_outward_metric_and_curvature',[S.tag(),box,str(tol)],read)
        if z.get('metric_fail'):
            st['witness']=dict(box=box,result=z);save()
            return dict(whole_tolerance=False,reason='strict directed Gram counterexample')
        st['pending'].pop(0)
        if z.get('metric_pass') and z.get('length_and_curvature_pass'):st['accepted'].append(box)
        else:st['pending'].extend(descend(box))
        save()
    area=lambda items:sum(((Q(b)-Q(a))*(Q(d)-Q(c)) for a,b,c,d in items),Q(0))
    proven=area(st['accepted']);left=area(st['pending'])
    if proven+left!=1:raise ArithmeticError('incomplete directed core partition')
    if not proven==1:return dict(whole_tolerance=False,proven_area=str(proven),remaining=str(left))
    if not hard_cover(book,st.setdefault('hard_wings',{}),save,budget):
        return dict(whole_tolerance=False,core_complete=True,reason='true hard wing curvature remains open')
    move=Q(1,65536)+Q(7,100)*sum(abs(Q(float(v))) for v in W.q)
    move+=max(abs(base['amplitude'].lo),abs(base['amplitude'].hi))
    move+=sum(abs(Q(float(v)))*sup(l) for l,v in zip(S.labels,S.coeff,strict=True))
    geo=closed(book,move)
    return dict(whole_tolerance=geo['proved'],core_complete=True,hard_complete=True,closed_geometry=geo,
                exact_isometry_established=False)
