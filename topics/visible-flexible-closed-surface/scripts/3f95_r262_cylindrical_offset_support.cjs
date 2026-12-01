'use strict';
const I = require('./3f95_r262_binary_interval.cjs');

// In the original cylindrical frame, the offset horizontal vector is
// (rho+s*nr, s*nt). Calling its length d, rho>r gives rho+s*nr>0.
// The change from the original radial normal component to its value in
// the offset radial frame is
// nr - ((rho+s*nr)*nr+s*nt*nt)/d
//   = -s*nt^2*(d+rho)/(d*(d+rho+s*nr)).
// Its denominator stays positive, including at s=0. Multiplying by
// the major radius gives the exact offset-support identity used below.
// Positivity here supplies the toroidal angular projection criterion.
// No curvature, degree, or coverage claim is made by this local routine.
//
// The argument n is the outward UNIT normal in the physical cylindrical
// orthonormal frame of p. The middle component is its azimuthal component.
function offsetSupport(rho, z, n, R, r, panels = 2) {
  if (r[0] < 0n || R[0] <= 0n || rho[0] <= r[1] ||
      !Number.isSafeInteger(panels) || panels < 1)
    throw Error('positive major radius, radial clearance, and integer subdivision required');
  const zero = I.rat(0), one = I.rat(1);
  const unit = x => [x[0] < -I.S ? -I.S : x[0], x[1] > I.S ? I.S : x[1]];
  const [nr, nt, nz] = n.map(unit);
  if ([nr, nt, nz].some(x => x[0] > x[1]))
    throw Error('incompatible unit normal');
  const c = I.add(I.mul(I.sub(rho, R), nr), I.mul(z, nz));
  const t2 = I.sq(nt);
  let lower = c[0];
  for (let j = -panels; j < panels; ++j) {
    const s = I.mul(r, [I.rat(j,panels)[0], I.rat(j+1,panels)[1]]);
    const signedRadial = I.add(rho, I.mul(s, nr));
    const rhoAt = I.sqrt(I.add(I.sq(signedRadial), I.mul(I.sq(s), t2)));
    const sum = I.add(rhoAt, rho);
    const correction = I.div(I.mul(I.mul(R,t2), sum), I.mul(rhoAt,I.add(rhoAt,signedRadial)));
    const bound = I.add(c, I.mul(s, I.sub(one,correction)));
    if (bound[0] < lower) lower = bound[0];
  }
  return {zero_support:c, offset_support_lower:lower, positive:lower>zero[1], panels_per_side:panels};
}
module.exports = {offsetSupport};

if (require.main === module) {
  const q = I.rat;
  const major = q(69,80), radius = q(739,2000);
  const witness = offsetSupport(q(9,5), q(259,1600),
    [q(3,13),q(4,13),q(12,13)], major, radius, 2);
  if (witness.zero_support[1] >= radius[0] ||
      witness.offset_support_lower <= q(13389,1000000)[1]) throw Error('witness');
  const normals = [[3,4,12,13],[4,3,12,13],[12,3,4,13],[-3,4,12,13],
    [0,4,3,5],[0,0,1,1],[1,0,0,1],[-1,0,0,1]];
  let cases = 0, samples = 0, certified = 0, gained = 0;
  for (const [a,b,c,d] of normals) for (const [x,y] of [[1,2],[4,5],[9,5]])
    for (const j of [-15,0,10,23]) {
      const rho = q(x,y), z = q(j,40), n = [q(a,d),q(b,d),q(c,d)];
      const proof = offsetSupport(rho,z,n,major,radius,5);
      for (let k = -25; k <= 25; ++k) {
        const s = I.mul(radius,q(k,25));
        const pos = [I.add(rho,I.mul(s,n[0])), I.mul(s,n[1]), I.add(z,I.mul(s,n[2]))];
        const dist = I.sqrt(I.norm(pos.slice(0,2)));
        const exact = I.sub(I.dot(pos,n),
          I.div(I.mul(major,I.dot(pos.slice(0,2),n.slice(0,2))),dist));
        if (proof.offset_support_lower > exact[1]) throw Error('directed direct check');
        ++samples;
      }
      ++cases;
      if (proof.positive) {
        ++certified;
        if (proof.zero_support[1] < radius[0]) ++gained;
      }
    }
  if (gained !== 5 || certified !== 26 || samples !== 4896) throw Error('fixtures');
  console.log(JSON.stringify({cases,samples,certified,gained,
    witness_lower_units_2neg128:String(witness.offset_support_lower)}));
}
