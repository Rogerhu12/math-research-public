"""Bound the full wide-foot weighted density on original material slices."""
import argparse, json
from decimal import Decimal as D
from pathlib import Path
import r634_correlated_full_material_mass as mass

def unrefined_inputs(tape):
    original=mass.load_original(tape.parent/"r607_signed_action_mass.py")
    saved=json.loads((tape/"receipt.json").read_text())
    tmp=original.read(tape,saved)
    path=tape/"complete-complex-r607-coefficients.npz"
    if mass.digest(path)!="8eff30c0f8f71a7a37424a6f9888e450f0ad4340ca2bb6a7efb0f6d71c939854":raise ValueError("complex tape")
    import numpy as np
    geo={float(row[1]):row for row in np.load(path)["rows"]}
    out=[[],[]]
    for side in range(2):
        for w,f in tmp[side]:
            a,b=map(float,w[:2]); row=geo[a]
            if row[2]!=b or int(row[3])!=side:raise ValueError("physical clock")
            out[side].append((a,b,w,row,f))
        out[side].sort(key=lambda x:x[0],reverse=bool(side))
        track=sorted((x[0],x[1]) for x in out[side])
        if any(x[1]!=y[0] for x,y in zip(track,track[1:])):raise ValueError("coverage")
    return out

def evaluate(tape,refine):
    if str(refine) != "original":
        sides=mass.exact_inputs(tape,refine)
    else:
        sides = unrefined_inputs(tape)
    box,Box,sq=mass.box,mass.Box,mass.sq
    roots=mass.ROOT
    # Once the high foot is set, the corresponding opposite-foot and optional
    # flat test on that slice remain in the wide contour; Re(r) and |r| from R617.
    # B, H are genuinely complex angular suprema from the independent .00114 table.
    r0=box(".623")
    # Baseline sector from the original wider real/complex contour.
    rm=box('.6305')
    lower=[];tot=[]
    massH=[sum(((box(b)-box(a))*box(geo[7]) for a,b,w,geo,f in rows),box(0)) for rows in sides]
    for side,rows in enumerate(sides):
        aint=box(0); zint=box(0); rr=[]
        timeH=box(0); timeIm=box(0); y=box(".00065"); qtwo=box(0)
        unit=box(".000035");N0=box("1.447") if side else box("1.412")
        C0=box("5582") if side else box("9110")
        B0=box("3.364") if side else box("11.364")
        m0=box(".9015611125") if side else box(".8103879867")
        M0=box("1.139416560") if side else box("1.529222600")
        qb0=box(".919527") if side else box("1.007004")
        bounds=[]
        for n in range(19,37):
            h=unit*n
            # One real-centered Cauchy disk from the enlarged original inverse.
            # All four derivative/height bounds use this same centered disk.
            B=box("1.057009") if side else box("8.248127")
            R=box(".00130"); d=R-h
            if d.lo<=0:break
            def delta(r):
                u=box(".0305").exp()*r
                pw=(box((box("1.671")/(B*box(".00064893"))).hi.ln().next_plus())*u/box(".0032")).exp()
                g=(box((box(".00141")/(box(".00141")-r)).hi.ln().next_plus())*box(".0305")).exp()
                return box(".0305").exp()*u*B*pw+M0*(g-1)
            dh=delta(h);var=delta(R)+d*B0
            bounds.append((h,box((m0-dh).lo),dh,M0+dh,var/d,2*var/sq(d)))
        for a,b,w,geo,f in rows:
            tl=(box(a)-box(roots[side]) if not side else box(roots[side])-box(b))+Box("-3.011e-12","3.011e-12")
            th=(box(b)-box(roots[side]) if not side else box(roots[side])-box(a))+Box("-3.011e-12","3.011e-12")
            dt=box(b)-box(a)
            if tl.lo<=0:
                dt=Box(max(D(0),min(dt.lo,th.lo)),min(dt.hi,th.hi))
            q=mass.positive_bounds(Box(w[3],w[4]).cut(Box(*f['q'])))
            z=mass.positive_bounds(q.sqrt())
            oldH=timeH
            ab=zint+dt*z
            G=mass.span(zint,ab)
            bqt=qtwo+dt*G*Box(*f["q2"])
            Gr=mass.span(qtwo,bqt)
            timeH+=dt*box(geo[7])
            timeIm+=dt*box(".00114")*box(geo[10])
            imcap=timeIm; amp=timeH.exp()
            # For either foot use its own measured drift from the north root.
            northH=timeH if side else box((massH[1]+massH[0]-oldH).hi)
            inverse=box(min((box(1)/rm).hi,(box(".919528")*box("1.26989")*northH.exp()).hi))
            gain=box(max(rm.lo,(box(1)/(inverse*(1+sq(box(".33"))).sqrt())).lo))
            good=None
            for h,mn,af,mx,bb,cc in bounds:
                if y.hi>h.lo or mn.lo<=0:continue
                iv=amp/(qb0*mn)*(imcap+af/mn)
                inc=y+6*dt*z*iv
                if inc.hi<=h.lo:
                    y=box(inc.hi);good=(5*(mx*cc/6+sq(bb)/4)/sq(mn),amp/(qb0*mn))
                    break
            if good is None:y=box(".00130")
            if good:
                inv0=box(".919528") if side else box("1.007005")
                inverse=box(min(inverse.hi,(amp*inv0*mx).hi))
                gain=box(max(gain.lo,(box(1)/(inverse*(1+sq(box(".33"))).sqrt())).lo))
            if th.hi<D(".0008"):gain=box(max(r0.lo,gain.lo))
            rr.append((tl,th,aint,zint,q,dt,w,geo,f,G,Gr,timeH,good,inverse))
            aint+=gain*dt*z; zint=ab;qtwo=bqt
        lower.append(rr);tot.append(aint)
    sectors=[]
    for side,rr in enumerate(lower):
        ans=[box(0) for _ in range(3)];parts=[]
        # For the opposite turn every slice includes at least the full opposite half of this common chart.
        for tl,th,A,A0,q,dt,w,geo,f,G,Gr,timeH,good,inverse in rr:
            if th.hi<D(".0008"):continue
            z=q.sqrt();assert q.lo>0 and A.lo>0
            q1,q2=Box(*f["qt"]),Box(*f["q2"])
            choose=lambda *vals:box(min(x.hi for x in vals))
            # Direct q times regular with *signed radial terms* having common angle.
            ph=(5*sq(q1)/(16*sq(q))-q2/(4*q)).mag()+box(geo[7])*q1.mag()/(4*q)+box(geo[6])
            tx=box(min(A.lo,tot[1-side].lo))
            omega=box("4.59")
            # d=min(Omega Re s,pi-Omega Re s); d<=pi/2.
            # d>=Omega*tx, d/sin d<=pi/2 globally.
            # If tx is small the ratio may still be large at the actual point;
            # use monotonicity of sine on the entire lower half period instead.
            d=omega*tx
            sc=sq(box("3.142")/2)/sq(tx)
            if d.hi < 1:
                sc=choose(sc,box(1)/(sq(tx)*sq(1-sq(d)/6)))
            pp=dt*box(ph)*inverse/(z*z.sqrt())
            pole=dt*box("1.828")*box(5)*sc*z.sqrt()/36
            if good is not None and tl.lo>0 and G.lo>0 and timeH.hi<D(".3") and (6*box("1.828")*G).hi<D(".5"):
                xq=(3*Gr/(2*q*z)).cut(3*G*(q1 if not side else -q1)/(2*q*z)-1)
                alpha=q*5/(36*sq(G))
                rad=alpha*(2*xq+sq(xq))-q2/(4*q)
                g=timeH.exp()-1
                dc=2*g*(2+g)/sq(1-g)
                bare=dt*(box(rad.mag())+box(geo[6])+box(geo[7])*q1.mag()/(4*q)+alpha*dc)*inverse/(z*z.sqrt())
                label=dt*z.sqrt()*good[1]*(good[0]+85)
                if (bare+label).hi<(pp+pole).hi:
                    pp,pole=bare,label
            ans[0]+=pp;ans[1]+=pole
            parts.append([float((pp+pole).hi),float(tl.lo),float(A.lo),float(pp.hi),float(pole.hi)])
        sectors.append([str(x.hi) for x in ans[:2]]+[sorted(parts,reverse=True)[:3]])
    shape_file=tape.parent/"physical-narrow-hermite-shapes.json"
    if mass.digest(shape_file)!="6c2ca703941301ef751f24f214955cadafe5e1b72325cfad69f9ae1f760d5f08":
        raise ValueError("paired pure derivatives")
    j=json.loads(shape_file.read_bytes())
    assert j["seams"]==1943 and D(str(j["sumWeightedThird"]))<D(".695171")
    smooth=box("2.147170e-7")+box("2.626104e-6")
    mc=(box("20.35"),box("2.1964"))
    cores=sum((box(1)/(x.sqrt()*x.sqrt().sqrt()) for x in mc),box(0))
    pure=box("3.36")*box("2.82")/rm*(box(".695171")*box(29).sqrt()+box(152)*box(152).sqrt()*smooth+
           box("1.11e-6")*4*box(".00002").sqrt().sqrt()*cores)
    total=sum((box(x) for rec in sectors for x in rec[:2]),box(0))+box("1609.224")+pure+box(".001")
    weighted=box(sectors[0][0])+box(sectors[0][1])+box("1305.217")+box(".329")*(box(sectors[1][0])+box(sectors[1][1])+box("304.007"))+pure+box(".001")
    assert total.hi < D("24142") and weighted.hi<D("15662")
    return {"weightedFlatTest":str(weighted.hi),"partition":"original" if str(refine)=="original" else "refined","rows":[len(t) for t in sides],"regularExterior":sectors,"realSlopeFloor":str(rm.lo),"pure":str(pure.hi),
            "completeOneFoot":str(total.hi),"completeFlat":str((total*box("2.072")).hi)}
if __name__=="__main__":
    import sys
    out=evaluate(Path(sys.argv[1]),Path(sys.argv[2]))
    text=json.dumps(out,sort_keys=True)+"\n"
    Path(sys.argv[3]).write_text(text)
    print(text,end="")
