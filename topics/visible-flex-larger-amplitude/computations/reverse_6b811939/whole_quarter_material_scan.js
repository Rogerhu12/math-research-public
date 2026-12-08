'use strict';
// Rows use one closed quadrant, ordered by q=0,...,pi/2 with uniform spacing.
// World axes follow the three physical mirrors; x and y are positive inside
// the first material quadrant relative to center. All lengths retain world units.
function scanQuarter(rows,center=[0,0,0]) {
  if (!Array.isArray(rows) || !rows.length || !Array.isArray(center) ||
      center.length!==3 || !center.every(Number.isFinite)) throw Error('rows / center');
  let mark=-1,radius=-1,markAt,radiusAt;
  for (const row of rows) {
    const pts=row.xyz;
    if (!Number.isFinite(row.s) || !Array.isArray(pts) || pts.length<2) throw Error('s / xyz');
    const end=pts.length-1;
    for (const p of pts) if (!Array.isArray(p) || p.length!==3 || !p.every(Number.isFinite)) throw Error('xyz triple');
    for (let i=0;i<=end;i++) {
      const q=Math.PI*i/(2*end), p=pts[i], t=pts[end-i];
      const r=Math.hypot(p[0]-center[0],p[1]-center[1],p[2]-center[2]);
      const d=Math.hypot(p[0]-center[0]-t[1]+center[1],
                         p[1]-center[1]-t[0]+center[0],p[2]-t[2]);
      if (r>radius) { radius=r; radiusAt=[row.s,q]; }
      if (d>mark) { mark=d; markAt=[row.s,q]; }
    }
  }
  const diameter=2*radius;
  return {gridMark:mark,gridDiameter:diameter,gridRatio:diameter?mark/diameter:null,markAt,radiusAt};
}
module.exports={scanQuarter};
if(require.main===module) {
  const input=JSON.parse(require('node:fs').readFileSync(0,'utf8'));
  console.log(JSON.stringify(scanQuarter(input.rows,input.center)));
}
