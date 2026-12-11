// Byte-exact historical CommonJS source, reconstructed from readable line edits.
'use strict';
{
  const path = require('node:path');
  let root = path.dirname(__filename);
  while (path.basename(root) !== 'visible-flex-larger-amplitude') {
    const parent = path.dirname(root);
    if (parent === root) throw new Error('Topic root absent');
    root = parent;
  }
  const restore = require(path.join(root, 'scripts/restore_legacy_commonjs_sources.js')).restore;
  const source = restore(__filename, ...["computations/reverse_6b811939/circle_front/gauss_slow_waist.js","360b3098ad696739e738742ab07e8dcee8a68e2af09b8d8f6715ed89a0ab1e02","22b3a84c13214eb9306f4b11bdb159e1a6124e7e4224bb07d95cc0b8166158b9",[[4,6,["function metric(shape,c=1.30,start=.43,width=.18,N=2048,turn=[]){\n"," const omega=shape.r*shape.low,vel=s=>{const t=s/(start+width);let v=0;if(t>0&&t<1)for(let i=0;i<turn.length;i++)v+=turn[i]*Math.cos((i+1)*Math.PI*t);return c*Math.exp(v*(t>0&&t<1?Math.exp(4-1/(t*(1-t))):0))*(1-1.5*step((s-start)/width));},end=start+width+.02,ds=end/N,theta=[0],p=[0],r=[shape.r],A=[0];let l=start,h=start+width;\n"]],[17,18,[" g=metric(sh,o.c||1.30,o.start||.43,o.width||.18,o.metricN||3200,o.turn||[]),s=g.root+(o.extra||.0001),pre=develop(sh,g,s,Q,N,16,{samples:Math.max(1,Math.floor(N/38))});\n"]]]]);
  if (require.main === module && process.argv.slice(2).join('\0') === '--restore-original-source') {
    process.stdout.write(source);
  } else {
    module._compile(source, __filename);
  }
}
