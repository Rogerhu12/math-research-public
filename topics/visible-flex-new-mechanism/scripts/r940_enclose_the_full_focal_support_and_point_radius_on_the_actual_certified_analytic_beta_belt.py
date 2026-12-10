"""Continuous open-belt geometry of the literal two-ended position. All field derivatives are derivatives of that one position."""
import hashlib,json,sys
from pathlib import Path
from math import comb,factorial
import numpy as np
from flint import arb,arb_poly,fmpq_poly
import r940_enclose_the_full_analytic_beta_belt_metric_by_local_chebyshev_norming_of_the_literal_tensor_position as core

def build(cfg,D,co):
    g=core.system(D);raw,er=core.periodic_controls(D,g);nr,nc,_=co.shape;ng=len(raw)
    cells=int(np.lcm(nc,ng));h=g['h'];x=fmpq_poly([0,1]);ff=g['fields']+[(4*x*(1-x))**3*comb(nr-1,j)*x**j*(1-x)**(nr-1-j) for j in range(nr)]
    fs=[ff]
    for i in (1,2):fs.append([q.derivative()/core.Q(h) for q in fs[-1]])
    depthdegree=3*max(v.degree() for v in ff);ns=cfg['depth_nodes'];pi=arb.pi()
    ss=[(1-(pi*j/ns).cos())/2 for j in range(ns+1)]
    mat=np.array([[[core.cast(core.AP(v)(t),core.F(1,10**11)) for v in row] for t in ss] for row in fs])
    B=np.array([[core.NN(core.A(core.bern_norm(v))) for v in q] for q in fs])
    zrad=core.F(1,250);outer=2*zrad;a,b=g['a'],g['b'];m=2*(a+b-1)
    dr=core.A(2*g['d']/g['beta'])*core.A(2*outer).cosh()**(m//2)*(core.A(core.F(2*a-1,m))**(2*a-1)*core.A(core.F(2*b-1,m))**(2*b-1)).sqrt()
    rho=core.A(g['c']+g['d'])+core.A(outer)*dr;rmin=core.A(g['c'])-core.A(zrad)*dr;assert rmin>0
    waistmax=core.NN(2+rho+core.A(outer)*rho*core.A(outer).cosh())
    diffs=[];complexfields=[waistmax,1.,waistmax*(1+float(g['mu']))]
    for values,k,number,error in [(raw.transpose(1,0,2),7,ng,er),(co,5,nc,0.)]:
        scale=core.NN(arb(number)/(2*pi))
        allv=values.astype(np.longdouble);vmax=float(np.max(abs(allv)));seq=[]
        for j in range(3):
            s=(arb(number)/(2*pi))**j;s0=core.cast(s,core.F(1,10**8))
            vv=np.asarray(allv*s0,dtype=float);unc=1e-13*(1+np.max(abs(vv)))+2**j*(error+2e-17*(1+vmax))*scale**j+1e-8*np.max(abs(allv))+1e-14
            seq.append((vv,unc));allv=allv-np.roll(allv,1,axis=1)
        diffs.append(seq)
        for vv in values:complexfields.append(core.derivative_bounds(vv,k,scale,error,float(outer))[0])
    # Cauchy on radius .004 about any point of the smaller center disk.
    F=np.asarray(complexfields)*1.001;radius=float(zrad);rm=float(rmin.lower())
    sizes=[np.sum(B[i]*F) for i in range(3)]
    z,u,v,aa,ab,bb=sizes[0],sizes[1],sizes[0]/(radius*rm),sizes[2],sizes[1]/(radius*rm),2*sizes[0]/(radius*rm)**2
    bound=100*(1+max(aa,bb,ab))*(1+u)*(1+v)+100*(1+z)*(1+z+u*v)
    eta=28;assert (core.A(eta)+1/core.A(eta))*pi/(2*cells)<core.A(zrad)
    na=1
    while 4*bound/((eta-1)*eta**na)>1e-11:na+=1
    nt=cfg['angular_oversample']*na;tail=4*bound/((eta-1)*eta**na);amp=core.NN(1/((pi*na/(2*nt)).cos()*(pi*depthdegree/(2*ns)).cos()))
    controls=[];tt=[(1-(pi*j/nt).cos())/2 if j not in (0,nt) else arb(j//nt) for j in range(nt+1)]
    for cc,k in [(ng,7),(nc,5)]:
        div=cells//cc
        controls.append([np.array([[core.weights((i+f)/div,k-o,0,arb(1),0) for f in tt] for i in range(div)]) for o in (0,1,2)])
    # Full radial Jacobi extrema are enclosed by the rational Bernstein coefficients.
    L=g['L'];p=g['p'];h2=h*h*g['mu'];coef=[core.F(1),core.F(0)]
    for i in range(27):coef.append(h2*(coef[i]-(L**p*coef[i-p] if i>=p else 0))/((i+1)*(i+2)))
    J=fmpq_poly([core.Q(q) for q in coef]);res=J.derivative().derivative()-core.Q(h2)*(1-core.Q(L**p)*x**p)*J
    ej=2*sum(abs(q) for q in core.poly_sig(res));jb=[sum(coef[k]*core.F(comb(i,k),comb(len(coef)-1,k)) for k in range(i+1)) for i in range(len(coef))]
    jlo=float(core.A(min(jb)-ej).lower())-1e-13;jhi=core.NN(core.A(max(jb)+ej));Glo=(1-6.213501e-7)*min(1,jlo*jlo);wlo=(1-6.213501e-7)*jlo;whi=(1+6.213501e-7)*jhi
    print(json.dumps(dict(degree=[na,depthdegree],nodes=[nt+1,ns+1],norming=amp,analytic=bound,tail=tail,radial_jacobi=[jlo,jhi],circulant_error=er)),flush=True)
    out=dict(angles_done=0,shard=cfg['shard'],cells=cells,focal=0.,support_lower=10.,radius_upper=0.,node_focal=0.,node_radius=0.,node_support=10.,sample_jet_width=0.);scale_der=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    true_c=float(core.A(g['c']).lower());radius=float(cfg['tube_radius']);full=range(cfg['shard'],cells,cfg['shards']);batch=cfg['batch']
    for off in range(0,len(full),batch):
        ids=np.array(full[off:off+batch]);matsz=len(ids);ind=np.repeat(ids,nt+1);loc=np.tile(np.arange(nt+1),matsz);points=[(int(i)+t)*2*pi/cells for i in ids for t in tt]
        v=[g['waist'](t) for t in points];r=np.array([core.cast(z[2],core.F(1,10**13)) for z in v])
        A2=[]
        for t,z in zip(points,v):
            sn,cs=t.sin(),t.cos();rho0=z[2];d=core.A(2*g['d']/g['beta']);p1=2*a-1;p2=2*b-1
            der=d*core.ip(sn,p1)*core.ip(cs,p2);sec=d*(p1*core.ip(sn,p1-1)*core.ip(cs,p2+1)-p2*core.ip(sn,p1+1)*core.ip(cs,p2-1))
            n=[cs,sn,arb(0)];ta=[-sn,cs,arb(0)];A2.append([[der*ta[k]-rho0*n[k] for k in range(3)],[arb(0)]*3,[core.A(g['mu'])*((sec-rho0)*n[k]+2*der*ta[k]) for k in range(3)]])
        Y=[];E=[]
        for o in range(3):
            base=np.asarray([[[core.cast(c,core.F(1,10**11)) for c in vec] for vec in row] for row in ([t[o] for t in v] if o<2 else A2)])
            vs=[base];ee=[1.01e-11]*3
            for jj,cc,k,sh in [(0,ng,7,4),(1,nc,5,0)]:
                val,unc=diffs[jj][o];div=cells//cc;w=controls[jj][o][ind%div,loc];ix=(ind[:,None]//div+sh-np.arange(k-o+1)[None,:])%cc
                vs.append(np.einsum('ij,aijb->iab',w,val[:,ix,:]));ee.extend(unc+(k+2)*2e-14*(1+np.max(abs(val),axis=(1,2))))
            yy=np.concatenate(vs,axis=1);Y.append(yy.transpose(1,0,2).reshape(len(ff),-1));E.append(np.array(ee))
        jets=[];errs=[]
        for i,o in scale_der:
            q=(mat[i]@Y[o]).reshape(ns+1,len(points),3);val=np.max(abs(Y[o]),axis=1)
            width=float(B[i]@E[o]+1.01e-11*np.sum(val+E[o])+3e-14*(B[i]@val)+1e-14)
            if o:
                q=q/(r[None,:,None]**o)
                width=width/(true_c**o)+(1.001e-13*o/true_c+4e-15)*(1+np.max(abs(q)))
            jets.append(q);errs.append(width)
        Z,U,T,*H=jets;W=np.cross(T,U);tw=np.max(abs(T));uw=np.max(abs(U));ww=np.max(abs(W));errW=2*((tw+errs[2])*errs[1]+uw*errs[2])+1e-14*(1+tw*uw)
        def dot10(a,b):return np.einsum('ijk,ijk->ij',a,b)
        def ep(v,e):return 3*((ww+errW)*e+np.max(abs(v))*errW)+1e-14*(1+ww*np.max(abs(v)))
        C=np.array([dot10(W,y) for y in H]);ec=max(ep(v,e) for v,e in zip(H,errs[3:]));sp=dot10(W,Z);es=ep(Z,errs[0]);rs=dot10(Z,Z);ez=8*(1+np.max(abs(Z))+errs[0])*errs[0]+1e-14*(1+np.max(abs(Z)))**2
        a0,b0,c0=C;op=(abs(a0+c0)+np.hypot(a0-c0,2*b0))/2
        loc_shape=1.0000001*(amp*(op.max()+2.01*ec)+(amp+1)*tail+1e-11)/(Glo*wlo)
        def endpoints(q,e):
            q=q.reshape(ns+1,matsz,nt+1);lo=q.min(axis=(0,2));hi=q.max(axis=(0,2))
            pad=(amp-1)*(hi-lo)/2+amp*e+(amp+1)*tail+1e-11
            return float(np.min(lo-pad)),float(np.max(hi+pad))
        reg_s= (endpoints(sp,es)[0]-1e-10)/whi;reg_r=np.sqrt(endpoints(rs,ez)[1]+1e-10)
        out.update(angles_done=out['angles_done']+matsz,focal=max(out['focal'],radius*loc_shape),support_lower=min(out['support_lower'],reg_s),radius_upper=max(out['radius_upper'],reg_r),node_focal=max(out['node_focal'],radius*op.max()),node_radius=max(out['node_radius'],np.sqrt(rs.max())),node_support=min(out['node_support'],sp.min()),sample_jet_width=max(out['sample_jet_width'],max(errs)))
    return out
def main():
    conf=json.loads(Path(sys.argv[1]).read_text());conf['shard']=int(sys.argv[4]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    files={hashlib.sha256(f.read_bytes()).hexdigest():f for f in Path(sys.argv[2]).rglob('*.npz')}
    D=np.load(files[conf['source']]);C=np.load(files[conf['member']]);assert C['controls'].tolist()==[384,14]
    res=build(conf,D,C['coefficients'].reshape(14,384,3));print(json.dumps(res),flush=True)
    (out/f"literal-beta-belt-full-geometry-class-{conf['shard']}.json").write_text(json.dumps(res,allow_nan=False))
if __name__=='__main__':main()
