"""Combine only the two attained new-port certificates, bounding the signed second-curvature repair and its exact boundary chart."""
import hashlib,json,sys
from pathlib import Path
from flint import arb,ctx

def main():
    ctx.prec=192;cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    f=next(root.rglob('directed-thermal-world-on-the-exact-constant-orbit-rim.json'));ee=next(root.rglob('directed-global-exposure-of-the-constant-geodesic-curvature-port.json'));zz=next(root.rglob('exact-second-curvature-jet-on-the-constant-orbit-port.json'))
    s=json.loads(f.read_text());r=json.loads(ee.read_text());z=json.loads(zz.read_text())
    if r['input_sha']!=cfg['input'] or z['input_sha']!=cfg['input'] or z['unresolved'] or r['remaining'] or r['unresolved_saved']:raise ValueError('new orbit certificates differ')
    assert s['absolute_boundary_bounds'][0]<1.365 and s['absolute_boundary_bounds'][1]<681 and s['C_lower']>.607
    assert s['complete_regular_radius_lower']>.29999585 and s['centered_radius_upper']<1.40947504 and s['true_flow_lower']>.00000451979
    assert z['B_bounds'][0]<600 and z['B_bounds'][1]<9700000 and z['B_bounds'][2]<254000000000 and s['z_min']>-.559 and s['z_max']<-.044
    eps=arb(2)**(-cfg['new_scale']);delta=arb(2)**-145
    assert s['true_delta']==2**-145 and eps<delta and s['true_temperature']==2**-36
    W=arb(3)/20;B=arb(600);Bp=arb(9700000);Bpp=arb(254000000000)
    arc=arb(0,arb('.56').upper());co=arc.cos().lower();tv=abs(arc.tan()).upper();G=(1+(arb('1.365')/co)**2).sqrt();H=681/co**2+tv+arb('1.365')*tv/co
    # On y<=eps the tenth-order-flat at zero physical cusp cutoff is at least 1/2.
    # cutoff=1-z^5*(126-420z+540z^2-315z^3+70z^4), 0<=z<=eps/W.
    cutoff=1-(eps/W)**5*(126+420+540+315+70)
    singular=arb(3)*arb('.607')*cutoff/(4*eps.sqrt()*(1+eps/delta)**arb('1.5'))
    # f=chi*psi with chi=(1-y/W)^5, psi''>=0 supported in y<=eps.
    L=B*(4*G**2/W+arb('2.4')*H+arb('.4')*W)+arb('4.8')*Bp*G/co+arb('.4')*W*(Bpp/co**2+Bp*tv/co)
    P=B*(arb('.4')*W+arb('2.4')*G)+arb('.4')*W*Bp/co
    # Global positivity with the explicit scaled material correction supported to s=sqrt(eps).
    jac=1-4*B/(3*arb('.607'))*7*eps.sqrt()
    assert singular>2*B and jac>arb('.99999') and eps*L<arb('1e-32') and eps*P<arb('1e-38')
    result=dict(member=cfg['input'],heat_sha=hashlib.sha256(f.read_bytes()).hexdigest(),load_sha=hashlib.sha256(zz.read_bytes()).hexdigest(),
       whole_tensor_loss=float((eps*L).upper()),whole_position_loss=float((eps*P).upper()),cusp_domination=float(singular.lower()),material_jacobian_loss=float((1-jac).upper()),
       new_regular_radius_lower=float((arb('.29999585')-eps*L).lower()),new_ball_upper=float((arb('1.40947504')+eps*P).upper()),
       new_P_lower=float((arb('.00000451979')-eps*P).lower()),true_K_inward_derivative=cfg['Kprime'],
       target_dnormsq_dK=0,width=cfg['new_scale'])
    print(json.dumps(result),flush=True);(out/'whole-geometry-and-second-intrinsic-jet-on-the-corrected-thermal-disk.json').write_text(json.dumps(result))
if __name__=='__main__':main()
