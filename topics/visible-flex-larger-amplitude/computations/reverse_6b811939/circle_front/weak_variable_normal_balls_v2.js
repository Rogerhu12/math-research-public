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
  const source = restore(__filename, ...["computations/reverse_6b811939/circle_front/weak_variable_normal_balls.js","6dc8665d3c804336311425fe44c6a7492314db808a4f1f3903870d05853b45a4","c8c58e3140508ad1b2af91d555b48c5a8dccbcbc64e835c6cc57768ec019b8d8",[[2,2,["function diagonal(rows,tau){const c=rows.map(({X,Y})=>Y.map((v,k)=>v*(X[k]-tau*v)));let w,lo=-.2,hi=.3;for(let i=0;i<48;i++){const t=(lo+hi)/2;let P=[[1e-6,1e-6],[1-2e-6,1e-6],[1e-6,1-2e-6]];\n"," for(const k of c){const v=(p)=>k[2]-t+(k[0]-k[2])*p[0]+(k[1]-k[2])*p[1],T=[];for(let j=0;j<P.length;j++){const a=P[j],b=P[(j+1)%P.length],u=v(a),s=v(b);if(u>=0)T.push(a);if((s<0)!==(u<0))T.push(a.map((x,i)=>x+u/(u-s)*(b[i]-x)));}P=T;if(!P.length)break;}if(P.length){lo=t;w=P[0];}else hi=t;}return{margin:lo,weights:w&&w.concat(1-w[0]-w[1])};}\n"]],[10,11,[" return{diagonal:diagonal(rows,tau),sampleDbar:D,sampleCurv:C,focalUpper:1/C,sampleFedererUpper:U,required:tau,pair,points:rows.length,checks,minSampleSupport:minSupport};}\n"]]]]);
  if (require.main === module && process.argv.slice(2).join('\0') === '--restore-original-source') {
    process.stdout.write(source);
  } else {
    module._compile(source, __filename);
  }
}
