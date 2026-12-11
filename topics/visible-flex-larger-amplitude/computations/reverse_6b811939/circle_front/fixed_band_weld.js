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
  const source = restore(__filename, ...["computations/reverse_6b811939/circle_front/hard_cartesian_weld.js","912304325dad11105dec43054b8f055e61872f8bff513659cc8ffffca8f85770","b068b80ce9cbff98ada8b6f31ed94beb9a88e52dcde98828fb89a2f3e35509e5",[[1,2,["function prepare(req,d,x,m,waist,{width=.66,R=23,J=9,Qfront=1024,steps=950,knownFront=null,keepFront=false,bands=null,fixedLow=null,completeRest=false,cutAt=null,end=2.0587115585231923}={}){\n"]],[9,10,[" const spectra=[],low=[];\n"," if(bands){for(let b=0;b<bands.length;b++){const [lower,top,span]=bands[b],upper=Math.min(top,Q/2);let group;\n"," if(completeRest&&b===bands.length-1){group=delta.map((jet,o)=>jet.map((D,k)=>D.slice(0,Q/4+1).map((v,i)=>v.map((x,c)=>spectra.reduce((a,prev)=>a-prev[1][o][k][i][c],x)))));}\n"," else{const table=fixedLow?.[b]??dif.map(rows=>Array.from({length:upper-lower+1},(_,n)=>{const j=lower+n,f=(j===0||j===Q/2?1:2)/Q,real=[0,0,0],imag=[0,0,0];for(let i=0;i<Q;i++){const a=2*Math.PI*j*i/Q;for(let k=0;k<3;k++){real[k]+=rows[i][k]*Math.cos(a)*f;imag[k]+=rows[i][k]*Math.sin(a)*f;}}return [real,imag];}));low.push(table);\n"," group=table.map(jet=>[0,1,2].map(der=>Array.from({length:Q/4+1},(_,i)=>{const out=[0,0,0];for(let n=0;n<jet.length;n++){const j=lower+n,a=2*Math.PI*j*i/Q+der*Math.PI/2;for(let c=0;c<3;c++)out[c]+=j**der*(jet[n][0][c]*Math.cos(a)+jet[n][1][c]*Math.sin(a));}return out;})));}\n"," spectra.push([span,group]);}}else spectra.push([width,delta]);\n"]],[12,13,[" const data={...d,gs,ff:3*J+2,rad:R,nb:R*(3*J+2),J,release:s0,base:{...d.base,hardD:front.hardD,hardS:front.minS,world:{...d.base.world,Gpre:front.allG,Cpre:front.C}}};if(!keepFront){const {field,...report}=front;return {data,front:report,gap,low};}return {data,front,gap,low};}\n"]]]]);
  if (require.main === module && process.argv.slice(2).join('\0') === '--restore-original-source') {
    process.stdout.write(source);
  } else {
    module._compile(source, __filename);
  }
}
