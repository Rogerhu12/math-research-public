"use strict";
// Numerical atlas of the original 48-phase metric. Only material coordinates,
// its own sampled Gaussian curvature and the preselected transverse normal signs travel.
const F=require("./3f95_strong_unequal_packet_cooriented_first_moment.cjs");
const {ref,grid}=F.baseAtlas(36,7),geo=F.materialGrid();
const signs=ref.edges.map(y=>{
  const side=+(y>.00485),dir=side?1:-1,z=Math.abs(y/.0097-.5),c=geo.y[side];
  let i=0;while(i+1<c.length-1&&c[i+1]<=z)i++;
  const k=geo.ids[side][i];return k<0?0:dir*((geo.masks[side]>>k)&1?1:-1);
});
process.stdout.write(JSON.stringify({x:ref.xg,y:ref.edges,signs,K:grid.map(row=>row[2])}));
