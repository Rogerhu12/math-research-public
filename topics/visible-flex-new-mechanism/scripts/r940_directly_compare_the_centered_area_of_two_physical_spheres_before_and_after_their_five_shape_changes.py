"""Enclose the same pair of physical times before and after actual shape changes."""
import sys,json
from pathlib import Path

import numpy as np
from flint import arb,ctx
import r940_change_the_actual_thick_spherical_worlds_using_the_recentered_uniformization_response_of_their_area_covariances as phys
import r940_enclose_the_full_hersch_centered_charts_and_their_physical_area_on_the_two_integral_spherical_endpoints as cert

parent=phys.previous.parent
dy=parent.dy


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    ctx.prec=192
    def get(s):return np.load(next(root.rglob(s)))
    st=get('both-physical-ends-interior-and-the-complete-material-path.npz')
    post=get('new-physical-shapes-from-centered-uniformization-responses.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    P0=np.array([st[k] for k in ('initial','terminal','middle')]);P1=post['physical'];axes=st['axes']
    assert np.array_equal(axes,post['axes'])
    model=phys.joint.Model(6);model.centers=list(np.split(axes,np.cumsum([2*k+1 for k in range(6)])))
    q,w=phys.joint.quad(112);tab=model.tab(q)
    B=phys.free.first.last.RawGeometry(axes,q).B;d=old['donor'];vv=B@old['coeff'][0]
    _,_,A,M,_=phys.free.geo.moments(vv,np.zeros_like(vv),B@d,w,0.,0.,True)
    Fref=cert.mass.build_samples(axes,old['coeff'][[0]])[:,:,0]
    (A0,M0),_,_=parent.initial.price.true_moments(Fref);E0=M0*M0-4*arb.pi()*A0
    records=[];all_prices=[]
    for group,P in enumerate((P0,P1)):
        F=cert.mass.build_samples(axes,P)
        for index in (1,4):
            t=index/4;c=(1-t)*P[0]+t*P[1]+4*t*(1-t)*P[2]
            exact=[(1-dy(t))*dy(a)+dy(t)*dy(b)+4*dy(t)*(1-dy(t))*dy(m) for a,b,m in zip(*P)]
            dr=sum(abs(x-dy(v)) for x,v in zip(exact,c));assert dr<arb('4e-14')
            C=(1-t)*F[:,:,0]+t*F[:,:,1]+4*t*(1-t)*F[:,:,2]
            (Ar,Me),_,_=parent.initial.price.true_moments(C)
            sc=(E0/(Me*Me-4*arb.pi()*Ar)).sqrt()
            shift=dy(float(bal['offset']))+(M0-sc*Me)/(4*arb.pi())
            world=phys.free.prev.Section(model,c,float(bal['offset']),tab,w,d,[M,M*M-4*np.pi*A])
            name=('continued-centered-true-section-' if group else 'true-spherical-chart-')+str(index)+'.npz'
            z=get(name)
            ch,eig,diag=phys.fit(world,(z['harmonic'],z['boost'],z['gauge']),cfg,cfg['fit_steps'])
            stem=f'{group}-{index}'
            print('REFINED WORLD',stem,eig.tolist(),diag,flush=True)
            np.savez_compressed(out/('refined-actual-physical-covariance-'+stem+'.npz'),physical=c,harmonic=ch.c,boost=ch.a,gauge=ch.phase)
            cf,er=cert.raster(axes,c,np.zeros_like(c),ch.c)
            # For a perturbation in one axis-zonal coefficient the two spherical first derivatives
            # are bounded by 21, both Hessian entries by 231 (degree at most six).
            # The following extra error covers rounded convex combinations in every raw Fourier coefficient.
            er[9:15]+=float((300*dr).upper())+2e-12
            for n in cfg['grids']:
                try:
                    a,b,E,m,dl,dh,kk,rr=cert.stage(n,cf,er,cert.I(1.),cert.enclosure(shift/sc),ch.a,float(np.sign(np.linalg.det(ch.phase))),cert.I(0.),True)
                except ValueError as ex:
                    print('COARSE COVARIANCE BOX',stem,n,repr(ex),flush=True);continue
                record=dict(group=group,which=index,order=n,lower=a.tolist(),upper=b.tolist(),energy=E,Kmax=kk,rhoL2=rr,positive=m.tolist(),min_density_times_area=dl,max_density_times_area=dh)
                records.append(record);bounds=cert.covariance(record)
                print('ENCLOSED REFINED WORLD',stem,n,[str(x) for x in bounds],E,kk,rr,flush=True)
                (out/'four-physical-sections-and-their-validated-hersch-tests.json').write_text(json.dumps(records))
        try:aa,bb=[max([z for z in records if z['group']==group and z['which']==i],key=lambda z:z['order']) for i in (1,4)]
        except ValueError:continue
        la,ha,ga=cert.covariance(aa);lb,hb,gb=cert.covariance(bb)
        interval=(la-hb).union(ha-lb)
        print('DIRECTED PHYSICAL PAIR QUARTER TO LAST',group,str(interval),flush=True);all_prices.append(interval)
        for eps in cfg['tests']:
            results=[cert.transport(a,b,dy(eps)) for a,b in ((aa,bb),(bb,aa))]
            print('ANY REGISTRATION TRUE PAIR WASSERSTEIN TEST',group,eps,results,flush=True)
            (out/(f'physical-pair-{group}-both-orientations-at-{eps}.json')).write_text(json.dumps(results))
    if len(all_prices)==2:
        print('CHANGE IN THE FULLY ENCLOSED CENTERED CHART TEST',str(all_prices[0]-all_prices[1]),flush=True)
if __name__=='__main__':main()
