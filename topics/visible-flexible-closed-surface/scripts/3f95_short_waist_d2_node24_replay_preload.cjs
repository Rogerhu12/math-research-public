'use strict';
// Use in a dedicated numerical replay process. Scientific source, meshes,
// input manifests and all subsequent coefficient identities have their
// original independent hash checks.
const math=require('./3f95_short_waist_d2_node24_finite_arithmetic.cjs').arithmetic();
require('./3f95_short_waist_d2_node24_rayleigh_angles.cjs').install(math);
for(const name of ['sin','cos','exp','hypot','atan','atan2','acos']) {
  Object.defineProperty(Math,name,{...Object.getOwnPropertyDescriptor(Math,name),value:math[name]});
}
