import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';

function extractPlainSupport(coefficients, modes, panels) {
  const sector = Math.PI / 3;
  const halfSteps = 2 * panels;
  const dx = sector / halfSteps;
  const S = .675, transition = .3, k = .5, lambda = .256;
  const material = new Float64Array(halfSteps + 1);
  const radius = new Float64Array(halfSteps + 1);
  const window = new Float64Array(halfSteps + 1);
  const normalDerivative = new Float64Array(halfSteps + 1);
  const normal = new Float64Array(halfSteps + 1);
  const base = coefficients.map((a, i) => {
    const j = i + 1;
    return (1 - 9*j*j) * a * (j % 2 ? -1 : 1);
  });

  function integrate(value) {
    let sum = 0, compensation = 0;
    for (let i = 0; i <= halfSteps; i++) {
      const weight = i === 0 || i === halfSteps ? 1 : i % 2 ? 4 : 2;
      const increment = weight * value(i) - compensation;
      const next = sum + increment;
      compensation = (next - sum) - increment;
      sum = next;
    }
    return sum * dx / 3;
  }

  for (let i = 0; i <= halfSteps; i++) {
    const x = i * dx;
    let u = x, rho = 1;
    for (let j = 1; j <= base.length; j++) {
      u += base[j-1] * Math.sin(3*j*x) / (3*j);
      rho += base[j-1] * Math.cos(3*j*x);
    }
    const t = Math.max(0, Math.min(1, (u-S)/transition));
    window[i] = t**5 * (126+t*(-420+t*(540+t*(-315+70*t))));
    material[i] = u;
    radius[i] = rho;
  }
  const beta = integrate(i => (1-window[i])*(1-k*radius[i])) /
               integrate(i => window[i]*radius[i]);
  for (let i = 0; i <= halfSteps; i++) {
    const w = window[i];
    normalDerivative[i] = 1-lambda*(1-w) + lambda*((1-w)*k+w*beta)*radius[i];
  }
  let sum = 0, compensation = 0;
  for (let i = 0; i < halfSteps; i += 2) {
    const a = normalDerivative[i], b = normalDerivative[i+1], c = normalDerivative[i+2];
    normal[i+1] = sum + 2*dx*(5*a+8*b-c)/24;
    const increment = 2*dx*(a+4*b+c)/6 - compensation;
    const next = sum + increment;
    compensation = (next-sum)-increment;
    sum = next;
    normal[i+2] = sum;
  }

  const plain = Array.from({length:modes}, (_, i) => {
    const j = i+1, sign = j % 2 ? -1 : 1;
    return 2*sign*integrate(l => radius[l]*Math.cos(3*j*normal[l])) /
           (sector*(1-9*j*j));
  });
  const centerSupport = integrate(i => radius[i]*Math.cos(sector-normal[i])) / Math.sin(sector);
  let X = centerSupport, Y = 0;
  const tangentX = i => -radius[i]*Math.sin(normal[i]);
  const tangentY = i => radius[i]*Math.cos(normal[i]);

  // Ordinary PlanarSupportCore uses the global normal and no sign-twisted coefficients.
  function ordinaryAt(phi) {
    let arc = phi, rho = 1, h = 1, dh = 0;
    for (let j = 1; j <= modes; j++) {
      const a = plain[j-1], m = 3*j, d = (1-m*m)*a;
      const c = Math.cos(m*phi), s = Math.sin(m*phi);
      arc += d*s/m;
      rho += d*c;
      h += a*c;
      dh -= m*a*s;
    }
    const c = Math.cos(phi), s = Math.sin(phi);
    return {arc,rho,x:h*c-dh*s,y:h*s+dh*c,c,s};
  }

  const sectorCos = Math.cos(sector), sectorSin = Math.sin(sector);
  let materialPosition = 0, materialTangent = 0, materialSecond = 0;
  let inverseResidual = 0;
  function compareGlobalMaterial(i) {
    const theta = sector + material[i];
    const targetPhi = sector + normal[i];
    let phi = targetPhi;
    let v = ordinaryAt(phi);
    for (let n = 0; n < 5 && Math.abs(v.arc-theta)>5e-16; n++) {
      phi -= (v.arc-theta)/v.rho;
      v = ordinaryAt(phi);
    }
    const oldX = sectorCos*X - sectorSin*Y, oldY = sectorSin*X + sectorCos*Y;
    const c = Math.cos(targetPhi), s = Math.sin(targetPhi);
    const oldKappa = normalDerivative[i]/radius[i];
    inverseResidual = Math.max(inverseResidual,Math.abs(v.arc-theta));
    materialPosition = Math.max(materialPosition,Math.hypot(v.x-oldX,v.y-oldY));
    materialTangent = Math.max(materialTangent,Math.hypot(v.c-c,v.s-s));
    materialSecond = Math.max(materialSecond,Math.hypot(v.c/v.rho-c*oldKappa,v.s/v.rho-s*oldKappa));
  }

  let radiusError = 0, arcError = 0, positionError = 0, supportError = 0;
  let minRadius = Infinity, maxRadius = -Infinity;
  for (let i = 0; i <= halfSteps; i += 2) {
    if (i) {
      X += 2*dx*(tangentX(i-2)+4*tangentX(i-1)+tangentX(i))/6;
      Y += 2*dx*(tangentY(i-2)+4*tangentY(i-1)+tangentY(i))/6;
    }
    compareGlobalMaterial(i);
    const phi = normal[i];
    let newRadius = 1, newArc = phi, H = 1, Hp = 0;
    for (let j = 1; j <= modes; j++) {
      const angle = 3*j*phi;
      const a = plain[j-1] * (j % 2 ? -1 : 1);
      const c = Math.cos(angle), s = Math.sin(angle);
      const density = (1-9*j*j)*a;
      newRadius += density*c;
      newArc += density*s/(3*j);
      H += a*c;
      Hp -= 3*j*a*s;
    }
    const nx = Math.cos(phi), ny = Math.sin(phi);
    const newX = H*nx-Hp*ny, newY = H*ny+Hp*nx;
    radiusError = Math.max(radiusError, Math.abs(newRadius-radius[i]/normalDerivative[i]));
    arcError = Math.max(arcError, Math.abs(newArc-material[i]));
    positionError = Math.max(positionError, Math.hypot(newX-X, newY-Y));
    supportError = Math.max(supportError, Math.abs(H-X*nx-Y*ny));
    minRadius = Math.min(minRadius, newRadius);
    maxRadius = Math.max(maxRadius, newRadius);
  }
  return {
    nodes:panels, mode_count:modes, beta_original:beta,
    angle_end_error:normal[halfSteps]-sector, first:plain[0],
    odd_sum:plain.reduce((a,v,i) => a+(i%2===0?v:0), 0),
    original_halfgap:(X*Math.cos(sector)+Y*Math.sin(sector)-centerSupport)/2,
    phi_matched_max_radius_error:radiusError, material_coordinate_error:arcError,
    phi_matched_max_xy_error:positionError, phi_matched_max_support_error:supportError,
    global_same_material_F_max:materialPosition, global_same_material_Ft_max:materialTangent,
    global_same_material_Ftt_max:materialSecond, plain_inverse_label_residual:inverseResidual,
    mother_min_rho:minRadius, mother_max_rho:maxRadius, normal_support_coefficients:plain
  };
}

function build(seed) {
  if (seed.source_run_sha256 !== 'ab28328112d247e8832ef16cf457609492e6898f6212b25d522bd44342bd56c4' ||
      seed.seed_normal_support_coefficients.length !== 48)
    throw Error('Expected the original accepted wide-window .256/M48 physical vector');
  const layers = [], levels = [[48,2048],[48,8192],[48,32768],[64,8192],[80,8192]];
  let physical;
  for (const [m,n] of levels) {
    const {normal_support_coefficients, ...scalars} = extractPlainSupport(seed.seed_normal_support_coefficients,m,n);
    if (m===48 && n===32768) physical=normal_support_coefficients;
    layers.push(scalars);
  }
  return {
    kind:'plain_lambda0_cap_gap_physical_warm_candidate',
    source_run_sha256:seed.source_run_sha256, source_lambda:.256,
    source_original_halfwidth:.675, source_k:.5, source_transition:.3,
    seed_frozen_delta:seed.seed_frozen_delta, state_normalization:.012, warp_reference:.012,
    physical_normal_support_coefficients:physical,
    accepted_original_BVP:false, whole_field_and_original_gates_unchecked:true,
    certification:'finite composite Simpson diagnostics; sampled maxima',
    levels:layers
  };
}

const path = process.argv[2] || new URL('./geometry_f9f458c8_short_endpoint_seed.json',import.meta.url);
const input = readFileSync(path);
if (createHash('sha256').update(input).digest('hex') !== 'bca71379843ea1bd2a93c6554078b4d962e2b49775ea0d19d2e1010b73cd1bd7')
  throw Error('The physical support input changed');
console.log(JSON.stringify(build(JSON.parse(input)),null,2));
