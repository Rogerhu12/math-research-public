"""Directed local metrics, marked feet and the global tube of the reverse roll."""
import json, sys
from pathlib import Path
from flint import arb, ctx
from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import ar, Directed, Boundary, load_single, norm


def unit_cell(i, n):
    return (arb(2*i+1)+arb(0,1))/(2*n)


def interval_centers(cfg):
    pts=[]
    for rad, ang in cfg['negative_tips']:
        radius=ar(rad)
        angle=arb.pi()-ar('.42') if ang=='pi-.42' else ar(ang)
        pts.append([radius*angle.cos(),radius*angle.sin()])
    return pts


def main():
    ctx.prec=192
    q=json.loads(Path(sys.argv[1]).read_text())
    waists=json.loads(Path(sys.argv[2]).read_text())['waists']
    pg=load_single(sys.argv[3]);d=Directed(Boundary(waists[pg['waist']],pg).waist)
    out=Path(sys.argv[4]);out.mkdir(parents=True,exist_ok=True)
    a,w=map(ar,[q['slope'],q['width']]);r0,s=map(ar,['.90','1.23'])
    C=(arb(6)/7)**3/arb(7).sqrt()
    U=lambda t:t*(1-t*t)**3/C
    # Integral of (U^2)' on [s,sigma(s)] removes dependency when alpha approaches zero.
    metric=arb(0);mind=arb(1);maxd=arb(1);neg=arb(0);hess=arb(0)
    for i in range(2048):
        x=unit_cell(i,2048);z=x*x
        for j in range(16):
            alpha=unit_cell(j,16)/5
            A=1+alpha*z*(1-z)**3
            Az=alpha*(1-z)**2*(1-4*z);sig=x*A;der=A+2*z*Az
            mind=min(mind,der.lower());maxd=max(maxd,der.upper())
            t=x+arb('0.5','0.5')*x*alpha*z*(1-z)**3
            uder=(1-t*t)**2*(1-7*t*t)/C
            deviation=a*a*abs(2*U(t)*uder*x*alpha*z*(1-z)**3)
            metric=max(metric,deviation.upper())
            # The strictly decreasing quotient U(sigma(x))/x excludes negative umbilics off axis.
            b=1-z*A*A
            neg=max(neg,(Az*b-3*A*(A*A+2*z*A*Az)).upper())
            hess=max(hess,(a/w*abs((1-sig*sig)**2*(1-7*sig*sig)*der)/C).upper(),
                         (a/w*abs(A*(1-sig*sig)**3)/C).upper())
    assert metric<ar('.0000009') and mind>ar('.6') and maxd<ar('1.6') and neg==0
    assert hess<ar('.18')
    tips=interval_centers(q);strong_w=list(map(ar,q['tip_widths']));strong_h=list(map(ar,q['tip_depths']))
    pts=[*tips,list(map(ar,['-.28','2.47'])),list(map(ar,['-3.62','2.55']))]
    radii=[*strong_w,ar('.16'),w]
    clear=arb(40)
    for i,p in enumerate(pts):
        for c in [list(map(ar,['-2','3.125'])),list(map(ar,['2.05','-3.20']))]:
            clear=min(clear,(norm([a-b for a,b in zip(p,c)])-radii[i]-ar('1.34')).lower())
        for j in range(i):
            clear=min(clear,(norm([a-b for a,b in zip(p,pts[j])])-radii[i]-radii[j]).lower())
    assert clear>0
    gate=[arb(-20),arb(20),arb(-20)]
    for j in range(128):
        ph=ar('.86')*unit_cell(j,128)
        for k in [0,1,3]:
            x=pts[k][0]*ph.cos()-pts[k][1]*ph.sin()
            if k==1:gate[1]=min(gate[1],(x-radii[k]).lower())
            else:
                ix=0 if k==0 else 2
                gate[ix]=max(gate[ix],(x+radii[k]).upper())
    assert gate[0]<ar('-2.156') and gate[2]<ar('-2.156') and gate[1]>ar('2.1')
    def position(pt,dep,ph):
        x,y=pt
        sx=x*ph.cos()-y*ph.sin()
        g,th=d.at(sx);th+=arb(0,ar('.000021'))
        return [g[0]-dep*th.sin(),x*ph.sin()+y*ph.cos(),g[1]+dep*th.cos()]
    chord=[]
    for ph in [ar('.86'),arb(0)]:
        pp=[position(tips[i],strong_h[i],ph) for i in range(2)]
        chord.append(norm([x-y for x,y in zip(*pp)]))
    assert abs(chord[0]-chord[1])>ar('.05')
    sig=[8*h/w0**2 for h,w0 in zip(strong_h,strong_w)]
    assert sig[0]>sig[1] and a/(w*C)>sig[0]
    b=max((8*h*C/w0).upper() for h,w0 in zip(strong_h,strong_w))
    b=max(b,a,ar('.000401'));D=max(a*w,*strong_h,ar('.000005066'))
    k=max((56*h/w0**2).upper() for h,w0 in zip(strong_h,strong_w))
    k=max(k,hess,ar('1.098518'))
    assert k<1/r0
    stretch=max((1+b*b).sqrt().upper(),((1+ar('.9995')*ar('.000005066'))**2+ar('.000401')**2).sqrt().upper())
    near=stretch*2*r0*(s/(2*r0)).asin()
    assert near<arb.pi()*r0/2
    tube=(1-2*D/s)**2/(1/r0+2*b/s+4*D/s**2);diam=ar('8.84')+2*D
    marks=[d.mark(pg[key],sg)-2*D for key,sg in [('positive',1),('negative',-1)]]
    assert tube>diam/10 and min(marks)>3*diam/10
    rep=dict(full_free_metric=str(metric.upper()),slope_reparam=[str(mind),str(maxd)],max_free_curvature=str(hess),
             slot_clearance=str(clear),flat_gates=list(map(str,gate)),tip_chords=list(map(str,chord)),chord_change=str(abs(chord[0]-chord[1]).lower()),
             center_negative_rates=list(map(str,sig+[a/(w*C)])),single_lobe_gauss_mass=str(2*arb.pi()*(1-1/(1+a*a).sqrt())),
             full_area_charge=str((arb.pi()*w*w*a*a/2).upper()),height=str(D),normal_change=str(b),
             near_length=str(near),tube=str(tube.lower()),diameter=str(diam.upper()),thickness_margin=str((tube-diam/10).lower()),
             signed_material=list(map(str,marks)))
    (out/'reverse-roll-free-plate-and-closed-geometry.json').write_text(json.dumps(rep,indent=2))
    print('CLOSED REVERSE ROLL',json.dumps(rep),flush=True)

if __name__=='__main__':main()
