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
  const source = restore(__filename, ...["computations/reverse_6b811939/ellipse_lp11/d2_sg_closed.js","d4f9b0773ff826a5a4640e60890045faf0076ca62642d8165609105e1dcedcd3","f7f9a4e421fb148f5a2f128ab254d14f03b654ae657d1d2c0ee921f62f02b2e3",[[7,7,[" const c=config.waveC??.18,L=S.solver?S.solver(c):S;\n"]],[8,9,[" const pr=L.inputs(controls,config.native??8192),w=L.makeWave(pr,config.sgN??4096,config.sgV??.24),r0=pr.r0;\n"]],[10,11,["  const outer=D.baseData(Q,N,{...opt,core:.012,end:.15,extraKnots:[left/speed,right/speed,...Array.from({length:config.releaseChecks??0},(_,i)=>(left+(config.releaseWidth??0)*(i+.5)/(config.releaseChecks??1))/speed)]});\n"]],[12,13,["  const states=Array.from({length:Q+1},(_,i)=>{const [u,[y,z,ty,tz]]=pr.material(opt.pointsQ?opt.pointsQ[i]:i*pi/(2*Q));return [u,0,0,0,y,z,1,0,0,0,ty,tz,0,tz,-ty];});\n"]],[16,17,["   const t=s[i],travel=t*speed,wc=config.releaseWidth??0;\n","   let proper=travel,ut=speed,utt=0;\n","   if(wc>0&&travel>left){const b=Math.min(1,(travel-left)/wc),wgt=D.step(travel,left,left+wc);\n","    proper=left+wc*(b-(2.5*b**4-3*b**5+b**6));ut=speed*(1-wgt[0]);utt=-(speed**2)*wgt[1];}\n","   const end=proper-at,ns=Math.max(1,Math.ceil(end/minstep)),hh=end/ns;\n"]],[18,19,["    const y=states[j],k=L.rhs(w,y),l=L.rhs(w,add(y,hh/2,k)),m=L.rhs(w,add(y,hh/2,l)),o=L.rhs(w,add(y,hh,m));\n"]],[24,26,["    const y=states[j],U=y.slice(6,9),T=y.slice(9,12),normal=y.slice(12,15),[l,m,n]=L.shape(w,y).slice(3);\n","    const F=y.slice(3,6);F[0]+=travel-proper;\n","    const sg=[F,U.map((v,k)=>ut*v+(k===0?speed-ut:0)),T.map(x=>r*x),normal.map((x,k)=>l*ut*ut*x+utt*(U[k]-(k===0?1:0))),T.map((v,k)=>ut*(p*v+r*m*normal[k])),U.map((v,k)=>r*(-p*v+r*n*normal[k]))];\n"]]]]);
  if (require.main === module && process.argv.slice(2).join('\0') === '--restore-original-source') {
    process.stdout.write(source);
  } else {
    module._compile(source, __filename);
  }
}
