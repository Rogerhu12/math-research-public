"""Cover every actual smooth convex core by directed phase slabs and reprice the two Steiner scalars."""
import sys,json,math
from pathlib import Path
from fractions import Fraction as F
from flint import arb,ctx
from r940_enclose_the_actual_anisotropic_steiner_controls_on_finite_rolling_phase_intervals import ar,enc,Directed,Boundary,load_single,material_sites,normal_bank,transverse,pieces,interval

def main():
    ctx.prec=176
    q=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text())
    ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4])
    out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    d=Directed(Boundary(ws[pg['waist']],pg).waist);sites=material_sites(geo)
    cy=transverse(d,q['transverse']);bank=normal_bank(q['directions'])
    pi=arb.pi();delta=ar(str(q['parallel']));radius=ar('.955')+delta
    (al0,ml0),(ah0,mh0)=pieces(d,sites,cy,bank,['0','0'],q['knots'])
    e0=interval(ml0,mh0)**2-4*pi*interval(al0,ah0)
    assert e0>0
    # D0 <= 2*(S0+R0) directly from the actual initial sphere constraint.
    needed=(ar('3.77')+radius)/5
    queue=[(F(j,q['start']),F(j+1,q['start']),0) for j in reversed(range(q['start']))]
    rows=[];splits=0
    while queue:
        a,b,depth=queue.pop()
        (al,ml),(ah,mh)=pieces(d,sites,cy,bank,[str(a),str(b)],q['knots'])
        A=interval(al,ah);M=interval(ml,mh);E=M*M-4*pi*A
        success=False
        if E>0 and ml**2>4*pi*ah:
            sc=(e0/E).sqrt()
            # With the two independent pairs of brackets, R decreases in M0, increases
            # in A0 and decreases in A/M^2. These give the sharp interval-box bound.
            upper_ratio=1/(1-4*pi*ah/ml**2).sqrt()
            lower_ratio=1/(1-4*pi*al/mh**2).sqrt()
            rl=radius+(mh0-upper_ratio*(mh0**2-4*pi*al0).sqrt())/(4*pi)
            rh=radius+(ml0-lower_ratio*(ml0**2-4*pi*ah0).sqrt())/(4*pi)
            simple=radius+(interval(ml0,mh0)-sc*M)/(4*pi)
            R=interval(max(rl.lower(),simple.lower()),min(rh.upper(),simple.upper()))
            success=bool(R>needed+ar(str(q['reserve'])))
        if not success:
            assert depth<q['max_depth'],(str(a),str(b),str(E),str(R) if E>0 else None)
            m=(a+b)/2;queue.extend([(m,b,depth+1),(a,m,depth+1)]);splits+=1
            continue
        def ab(x):
            return [math.floor(float(x.lower())*1e8-1)/1e8,math.ceil(float(x.upper())*1e8+1)/1e8]
        row=dict(t=[str(a),str(b)],A=ab(A),M=ab(M),scale=ab(sc),R=ab(R))
        rows.append(row)
        if len(rows)%16==0:print('TRUE STEINER BLOCKS',len(rows),str(b),'R interval',row['R'],'splits',splits,flush=True)
        (out/'complete-anisotropic-interval-cover-and-two-controls.json').write_text(json.dumps(rows,separators=(',',':')))
    assert rows[0]['t'][0]=='0' and rows[-1]['t'][1]=='1' and all(x['t'][1]==y['t'][0] for x,y in zip(rows,rows[1:]))
    summary=dict(accepted=len(rows),splits=splits,initial_area=[str(al0),str(ah0)],initial_mean=[str(ml0),str(mh0)],
                 scale=[min(z['scale'][0] for z in rows),max(z['scale'][1] for z in rows)],
                 R=[min(z['R'][0] for z in rows),max(z['R'][1] for z in rows)],
                 diameter_upper=str(2*(ar('3.77')+radius)),reach_required=str(needed),first=rows[0],last=rows[-1])
    print('ALL PHASES',json.dumps(summary),flush=True)
    (out/'summary.json').write_text(json.dumps(summary,indent=2))
if __name__=='__main__':main()
