'use strict';
// Same rigid arms and registered entrance data as R327. Only the
// directional support proof at the compact initial phase changes.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');

function strengthen(hashRows) {
  const initial = prelim(4096, 768);
  const rows = initial.cmp.flat();
  const azimuths = 192, elevations = 7;
  const maxElevation = mul(point(elevations - 1), div(pi, point(144)));
  const topSin = trig(maxElevation)[0][0];
  if (rows.length !== 1666) throw Error('Incomplete original two-arm section cover');
  const maximumZ = Math.max(...rows.map(row => row.r[1]));
  const zDifference = mul(point(2), point(maximumZ));
  if (topSin <= div(zDifference, dec(3.74))[1]) {
    throw Error('A large actual chord is outside the angular cover');
  }
  let maximum = 0, site;
  for (let j = 0; j < azimuths; j++) {
    const angle = mul(mul(pi, point(2)), unit(j, azimuths));
    const horizontal = pol(angle);
    for (let k = 0; k < elevations; k++) {
      const elevation = mul(div(pi, point(144)), point(k));
      const [s, c] = trig(elevation);
      const bounds = support(rows, sv(horizontal, c), s);
      const width = sub(point(bounds[1]), point(bounds[0]))[1];
      if (width > maximum) {
        maximum = width;
        site = [j, k];
      }
    }
  }
  // cos(v-v_i) - cos(v)cos(v_i)(1-cos(u-u_j)).
  const nearestCos = sub(plus(trig(div(pi,point(192)))[1],
                              trig(div(pi,point(288)))[1]),one)[0];
  const diameter = Math.max(dec(3.74)[1], div(point(maximum),point(nearestCos))[1]);
  const relative = div(dec(.1125), point(diameter))[0];
  const curvatureProduct = mul(dec(.1125), dec(8.888))[1];
  if (!(diameter < 3.749592 && relative > .03 && curvatureProduct < 1)) {
    throw Error('The stricter original complete-arm budget did not pass');
  }
  return {axis_cells:768, actual_section_boxes:rows.length, azimuths, elevations,
          section_box_SHA256:hashRows(rows), absolute_arm_z_upper:maximumZ,
          top_sine_lower:topSin, large_chord_elevation_sine_upper:div(zDifference,dec(3.74))[1],
          maximum_projected_width_upper:maximum, direction_indices:site,
          nearest_dot_lower:nearestCos, complete_initial_arm_diameter_upper:diameter,
          reach_over_arm_diameter_lower:relative, curvature_reach_product_upper:curvatureProduct};
}

const original = fs.readFileSync(path.join(__dirname,'2ecf-r327-material-curvature-two-arms.cjs'),'utf8');
const originalSHA = crypto.createHash('sha256').update(original).digest('hex');
if (originalSHA !== '25f177678620c57338c52b84568b8ac2f08e8e35d904827b84bec311f52d0cfd') {
  throw Error('Original source does not match the R327 arm and registered frame');
}
const marker = "if(typeof require==='function' && require.main===module){";
if (original.split(marker).length !== 2) throw Error('Unrecognized original entry point');
const compute = new Function('hashRows',original.split(marker)[0] + '\nreturn (' + strengthen.toString() + ')(hashRows);');
const hashRows = rows => crypto.createHash('sha256').update(JSON.stringify(rows)).digest('hex');
console.log(JSON.stringify({source_arm_SHA256:originalSHA, ...compute(hashRows)}));
