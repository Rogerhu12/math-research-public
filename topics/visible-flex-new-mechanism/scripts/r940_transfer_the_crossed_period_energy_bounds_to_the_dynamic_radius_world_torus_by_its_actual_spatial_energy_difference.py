"""Price just the two Dirichlet energy differences between the certified
five-field images and their returned dynamic-radius physical successors."""
import os,json,math
from pathlib import Path
from fractions import Fraction
import numpy as np
import r940_integrate_two_crossed_period_forms_for_a_registration_and_scale_independent_obstruction_on_the_actual_physical_torus as old
a=old.a;fc,ar,A,mark=old.fc,old.ar,old.A,old.mark;I,J=old.I,old.J

def new_layer(src,book,field):
    x=src.x;layer=a.five.Layer(book,x);coeff=fc.geom.polynomial(src.model,book['parent'],x)
    factor=1-mark.r(book['blend'])*(1-x)**2
    coeff=[v*factor if i<39 else v for i,v in enumerate(coeff)]
    scale=sum(i*mark.r(k) for i,k in zip(fc.rep.Hphi(x),book['scale']))
    def first(t,u):return [scale*q for q in src.b.marked(Fraction(float(t)),2*mark.pi*mark.r(u),coeff)]
    layer.center=[first(t,u) for t,u,_ in book['sites']]
    centers=[[ar.ai(q) for q in layer.point(first(t,u))] for t,u in field['site']]
    controls=field['controls'].reshape(5,-1)
    h=[A(math.comb(4,i))*x**i*(1-x)**(4-i) for i in range(5)]
    cf=[ar.ai(sum(y*mark.r(z) for y,z in zip(h,col))) for col in controls.T]
    return cf,centers,[ar.ai(mark.r(q)) for q in field['width']]

def matrix(Y,cf,centers,widths):
    n=len(Y[0].v)-1;D=[[J.lift(cf[3*j+i]/4,n) for j in range(3)] for i in range(3)]
    for i,(p,w) in enumerate(zip(centers,widths)):
        d=[Y[k]-p[k] for k in range(3)];ss=a.dot(d,d);ss.v[0]=ar.ss([t.v[0] for t in d])
        h=-(ss/(2*w*w)).gauss()/(w*w);z=cf[9+3*i:12+3*i]
        for j in range(3):
            for k in range(3):D[j][k]=D[j][k]+d[k]*h*z[j]
    return D

def difference(raw):
    def evaluate(src,layer,data,ft,angles,i,j,oc,axis,trial,coeff,den,unit):
        n=0 if axis=='point' else 2;sg=(-1)**(oc%2);X,T,Ta,v=data
        X,T,Ta=[[a.take(q,i,axis=='arc',n) for q in Z] for Z in (X,T,Ta)]
        speed=a.take(v,i,axis=='arc',n);speed=J([u*(sg**k) for k,u in enumerate(speed.v)])
        X=old.spatial_tr(X,oc,1);T=old.spatial_tr(T,oc,sg);Ta=old.spatial_tr(Ta,oc,1)
        def uv(d):return old.bishop_jet([ar.quant(ft[i,d,k,0],ft[i,d,k,1],a.Q) for k in range(3)],T,Ta,axis,n)
        U,V=uv(0),uv(1);C=ar.quant(angles[j,0,0],angles[j,0,1],a.Q);S=ar.quant(angles[j,1,0],angles[j,1,1],a.Q)
        co=J([C,-S,-C/2]) if axis=='angle' else J.lift(C,n);si=J([S,C,-S/2]) if axis=='angle' else J.lift(S,n)
        N=a.add(a.scaled(U,co),a.scaled(V,si));E=a.add(a.scaled(V,co),a.scaled(U,-si))
        ell=speed-a.dot(Ta,N);X=a.add(X,N)
        y,rt,re=old.field(X,T,E,src.c,src.centers,[ar.ai(A(21)/10)]*10,True)
        y=a.scaled(y,src.scale);Y,rt,re=old.field(y,rt,re,layer[0],layer[1],layer[2],True)
        area=a.cross(rt,re);jac=a.norm(area);normal=[z/jac for z in area]
        p,q=old.test_form(i,j,len(v.v[0].l),len(angles),trial,coeff,den,unit,axis,oc)
        b=old.jet_sum(a.scaled(re,p),rt,-ell*q)
        D=matrix(Y,*raw(src));cof=[a.cross(D[1],D[2]),a.cross(D[2],D[0]),a.cross(D[0],D[1])]
        trace=D[0][0]+D[1][1]+D[2][2]
        dc=[[cof[l][k]-D[k][l]+(trace if l==k else 0) for k in range(3)] for l in range(3)]
        dn=[a.dot(row,normal) for row in dc];db=[a.dot(row,b) for row in D]
        def sq(z):
            v=a.dot(z,z);v.v[0]=ar.ss([k.v[0] for k in z]);return v
        c=2*a.dot(dn,normal)+sq(dn);sigma=(1+c).sqrt()
        change=(2*a.dot(b,db)+sq(db)-sq(b)*c/(1+sigma))/(ell*jac*sigma)
        return change.v[-1]
    return evaluate

def main():
    def read(n):return np.load(next(Path('.').rglob(n)))
    book=read('repaired-whole-torus-after-strict-localized-world-fields.npz')
    fields=read('whole-torus-coupled-period-pressure-and-rolling-update.npz')
    forms=read('two-signed-rational-period-forms-in-the-raw-bishop-chart.npz')
    assert np.array_equal(book['final'],fields['original_world'])
    assert forms['coeff'].tolist()==[[-1007,100000],[-100000,-48]] and int(forms['coeff_den'])==100000
    P=fc.pa.bsh.prep(384,12288);model=mark.mov.PeriodicMovie([fc.pa.RegularOracle(P,0.,0.,6)],24,12,P[3])
    def layer(src):
        if not hasattr(src,'delta_field'):
            src.model=model;src.delta_field=new_layer(src,book,fields)
        return src.delta_field
    old.integrand=difference(layer)
    i=int(os.environ['FORM_PHASE']);records=[];faults=[]
    for n,nx,nu in ((16384,128,128),(32768,256,256)):
        try:lo,hi=old.solve(book,forms,i,n,nx,nu,model)
        except ArithmeticError as exc:
            faults.append([n,nx,nu,str(exc)]);continue
        records.append([n,nx,nu,lo,hi]);print('ENERGY DIFFERENCE',i,records[-1],flush=True)
        if hi-lo<(.00055 if i==0 else .00002)*old.UNIT:break
    baseline=[5654567377320,174403293296][i]
    upper=min((v[-1]+baseline for v in records),default=None)
    report=dict(phase=i,delta_enclosures=records,faults=faults,unit=old.UNIT,original_upper=baseline,new_energy_upper=upper)
    with open('physical-period-difference-'+str(i)+'.json','w') as fp:json.dump(report,fp)
    print('RESULT '+json.dumps(report,separators=(',',':')))
if __name__=='__main__':main()
