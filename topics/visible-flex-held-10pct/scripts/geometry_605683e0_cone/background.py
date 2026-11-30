"""True integral and meridian budget for the new cone-ended r=.24 physical tail."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import subprocess
import sys

HISTORIC=Path(__file__).resolve().parents[1]/'finite_closure/m3_m8_collar_disk'

def old(name,sha):
    data=(HISTORIC/name).read_bytes()
    assert hashlib.sha256(data).hexdigest()==sha
    return data.decode()

def change(text,needle,new):
    assert text.count(needle)==1,needle
    return text.replace(needle,new)

def derive(work):
    dump=old('dump_background_constants.mjs','4eb4a93f98987bf9371c5078d7d713ec350c8d5c3b1900bd8d2af4dfaae1a774')
    dump=change(dump,'scripts/closing_weighted_tail.mjs','scripts/held10-605683e0-cone-weighted.mjs')
    dump=change(dump,'record.config ?? cp.parameters','record.config ?? record')
    (work/'dump-cone.mjs').write_text(dump)
    rect=old('certify_background_integrals_v2.py','2fb5d74212176efd8229133b3439b6f083ea96d8b26a7e95240d58620cdc7249')
    rect=change(rect,"ae = q(cfg['a'])","wcut = wcut + interval(mp.mpf('-1e-14'),mp.mpf('1e-14'))\nmaxw=mp.mpf(0)\nae = q(cfg['a'])")
    rect=change(rect,"            if n == 0 and j == 8: z, dz = rawz, rawdz","""            if n == 0 and j == 8:
                if lower(x)>=mp.mpf('.5'):z,dz=iv.ln(wcut),iv.mpf(0)
                else:
                    assert upper(x)<=mp.mpf('.5')
                    W=smooth(2*x);Wp=2*dsmooth(2*x);gap=iv.ln(wcut)-rawz
                    z=rawz+W*gap;dz=(1-W)*rawdz+Wp*gap""")
    rect=change(rect,"w = iv.exp(z); E = 1+w*w","w = iv.exp(z); maxw=max(maxw,upper(w)); E = 1+w*w")
    rect+="\nq=json.loads(a.out.read_text());q['all_cells_slope_upper']=float(mp.mpf(max(maxw,upper(W)))+mp.mpf('1e-12'));q['cone_wCut_slack']=1e-14;a.out.write_text(json.dumps(q,indent=2)+'\\n')\n"
    (work/'cone-integrals.py').write_text(rect)

def budget(data):
    f=Q.from_float
    rcut=f(.24);R0=Q('.346693');slope=Q('.400000000002')
    assert data['positive_exact_normalization']['lower']>36
    assert Q(data['positive_exact_normalization']['lower_exact'])>36
    assert f(data['all_cells_slope_upper'])<slope
    # Rational upper bounds for three square roots give a metric/mark-aware length.
    S=Q('1.00205');G=Q('1.07704');M=Q('1.000074')
    assert S*S>1+Q('.064')**2 and G*G>1+slope*slope
    assert M*M>(1+Q('1e-6'))*(1+Q('.012')**2)
    L=Q('.3655');B=Q('.1166');l=Q('.34646');gamma=Q('.925')
    assert M*((R0-rcut)*S+rcut*G)<L
    assert L*L-l*l<B*B
    # Curvature of the rotational background, including its changed outer mixing piece.
    lam=Q(data['positive_exact_normalization']['lower_exact'])
    wouter=Q('.065'); eta0=Q.from_float(.006)*Q.from_float(.05)
    assert Q(7)*eta0/Q('3.46')<Q('.000607')
    assert Q('.0641')/(1-Q('.000607'))<wouter  # exp(t)<=1/(1-t), 0<=t<1
    rawdx=Q('.000607'); dzmax=rawdx*(1+Q(15,4))
    rx=Q('.049')*eta0/Q('3.47')
    assert rx>Q('.0000042') and lam>36
    assert wouter*dzmax < Q('2.5')*36*rx/(2*(1+wouter**2))
    # At the protected inner join and on the unchanged deep source use the R21/R58 universal bounds.
    W160=Q(256)*Q(2)**(-280);H160=17+Q(7,5)*160
    raw_deep=Q(7,2)*Q(15,8)*W160*H160/(Q(1,25)*Q(2)**(-240)/5000)+7*W160/Q(1,25)
    assert raw_deep<Q('.04603') and Q(17,20)*Q(1212,1205)<1
    assert slope**2 < Q('7.46')**2*Q('.0499')**2*(1+slope**2)
    c=Q('1.26694'); C=Q('1.27452')
    support=Q('.099');upper=Q('1.530');h=Q(3,32)
    assert (c-B)**2*(1-gamma**2)>(support+L*gamma)**2
    assert L**2+(C+B+h)**2<upper**2
    return dict(background_meridional_curvature_at_most='8',background_angular_curvature_less_than='7.46',meridian_less_than=str(L),total_vertical_travel_less_than=str(B),
                assumed_induced_gradient_at_most=str(gamma),support_greater_than=str(support),
                column_translated_ball_less_than=str(upper))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ['source','config','out']:p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--node',default='node')
    args=p.parse_args();w=args.out.resolve();w.mkdir(parents=True,exist_ok=True)
    config=json.loads(args.config.read_text())
    assert config['rCut']==.24 and config['width']==.19 and config['wCut']==.06395095586840946
    assert config['valleyControls'][:7]==[4.25,3.9375,4.9375,4.9375,8.6875,7.5625,6.6875]
    assert config['pulseCaps']==[[.4,.02]] and config['valleyCaps']==[.1] and config['warpWeightLevels']==[[1,.5,3,.05,1]]
    derive(w)
    subprocess.run([args.node,w/'dump-cone.mjs',args.source,args.config,w/'constants.json'],check=True)
    subprocess.run([sys.executable,w/'cone-integrals.py','--input',w/'constants.json','--out',w/'integrals.json','--cells','16','--panels','128'],check=True)
    r=json.loads((w/'integrals.json').read_text())
    out={k:r[k]for k in ['positive_exact_normalization','exact_background_height','complete_integrals','all_cells_slope_upper']}
    out['conditional_geometry']=budget(r)
    (w/'summary.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
