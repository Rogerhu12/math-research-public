import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';

function readFit(registration, terminal) {
  const {origin, final, hand} = terminal;
  if (terminal.stage !== 'complete' || final.x_sha256 !== registration.x_sha256 ||
      final.d_sha256 !== registration.d_sha256 || final.projected_inf > 2e-5) {
    throw new Error('The registered terminal field, source or accepted residual differs');
  }
  const f=hand.fit;
  const scalars=[origin.theta_deg,f.fitted_alpha_mod180_deg,f.fitted_alpha_plus_theta_wrapped_deg,
    f.minus_theta_family_rms_mm,f.fitted_family_rms_mm,f.material_harmonic_angle_deg,
    f.projected_amplitude_ratio,final.projected_inf];
  if (!scalars.every(Number.isFinite) || f.fitted_family_rms_mm < 0 || f.minus_theta_family_rms_mm < 0) {
    throw new Error('Invalid dimensional family-fit measurements');
  }
  return {...registration,index:origin.index,theta_deg:origin.theta_deg,
    direction:origin.direction??(origin.index<=72?'increasing':'decreasing'),
    fixed_alpha_deg:-origin.theta_deg, rms_fixed_alpha_mm:f.minus_theta_family_rms_mm,
    rms_best_alpha_mm:f.fitted_family_rms_mm,best_alpha_mod180_deg:f.fitted_alpha_mod180_deg,
    best_minus_prescribed_wrapped_deg:f.fitted_alpha_plus_theta_wrapped_deg,
    second_harmonic_material_angle_deg:f.material_harmonic_angle_deg,
    projected_amplitude_ratio:f.projected_amplitude_ratio, projected_residual_inf:final.projected_inf};
}

const [root, registration, output] = process.argv.slice(2);
if (!output) throw new Error('Usage: node receiver.mjs topic-root registration.json output.json');
const q=JSON.parse(readFileSync(registration));
function checked(path, wanted) {
  const data=readFileSync(join(root,path));
  if (createHash('sha256').update(data).digest('hex')!==wanted) throw new Error('Changed source '+path);
  return data;
}
checked(q.source,q.source_sha256);
const rows=q.rows.map(r=>readFit(r, JSON.parse(checked(r.path,r.sha256))));
writeFileSync(output,JSON.stringify({definition:q.definition,scope:q.scope,source:q.source,source_sha256:q.source_sha256,rows},null,2)+'\n');
