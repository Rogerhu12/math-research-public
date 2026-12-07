'use strict';
const fs = require('fs'), path = require('path');
function compiler(word,read=name=>fs.readFileSync(path.join(__dirname,name+'.js'),'utf8')){
 const [northC,northArc,southC,theta,L0,L1,b0,b1,d0,d1]=word;
 const mods={};
 function get(name){
  name=name.split('/').at(-1);if(mods[name])return mods[name];
  let source=read(name);
  if(name==='c3_transfer'){
   const signature='const north=reference(-.55,2.475)';
   if(!source.includes(signature)||!source.includes('function data('))throw Error('c3_transfer signature');
   source=source.replace(signature,'const north=reference('+northC+','+northArc+')').replace('function data(','function baseData(');
   source+='\nfunction data(a,b,k0,k1,L,u){const raw=baseData(a,b,k0,k1,L,u),f=k1===0?'+b0+':'+b1+',g=k1===0?'+d0+':'+d1+',t=Math.PI*u,x=Math.sin(t),y=Math.cos(t);return [raw[0]+x*x*(f+g*y),raw[1]+Math.PI*x*(2*y*f+g*(3*y*y-1))/L];}';
  }
  const m={exports:{}};new Function('module','require','process',source)(m,get,{argv:[]});return mods[name]=m.exports;
 }
 const shape=[theta,L0,L1];return {get,shape,southC};
}
function brackets(F,N=14){
 const A=F.get('c3_transfer'),calc=t=>A.solve(A.polar(F.southC,t,N),F.shape,N),out=[];
 let a=.42,x=calc(a);
 for(let j=1;j<=14;j++){const b=.42+j*.16,y=calc(b);if(x&&y&&x.cross*y.cross<0)out.push([a,b]);x=y;a=b;}return out;
}
function analyze(word,N=16,bracket=null,read){
 const F=compiler(word,read),C=F.get('c3_cubic_return'),out=[];
 for(const pair of bracket?[bracket]:brackets(F,N)){
 try{let M=C.setup(N,{Cs:F.southC,shape:F.shape,bracket:pair}),a=C.one(M,3,0),w=M.w;
 let c0=0,m=0,ds=[],integ=0;
 for(let k=0;k<3;k++){let rows=w.ps[k];for(let i=0;i<rows.length;i++){let z=rows[i],r=z.r;if(r<0)throw Error('negative r');c0=Math.max(c0,Math.abs(z.k),r?z.w/r:0);m=Math.max(m,Math.hypot(3*z.B,z.f));if(i%Math.max(1,Math.floor(rows.length/25))===0||i===rows.length-1)ds.push([r,k===0?z.z:w.H-z.z]);
 if(k===1&&i>0){const slope=z.bs/z.w-z.p*z.B/(z.r*z.w),v=-z.k/(z.r*z.w**3),ker=16/z.r*(9*v*z.B**2-slope*slope);integ+=Math.abs(ker)*(M.sSouth[i]-M.sSouth[i-1]);}}}
 let D=0;for(let p of ds)for(let q of ds)D=Math.max(D,Math.hypot(p[0]+q[0],p[1]-q[1]));
 const eps=.1*D/m,norm=w.ps[1].at(-1).r/(3*w.mu*Math.hypot(...a.u));
 out.push({word,bracket:pair,thetaSouth:w.th,price:a.price,raw:a.price/norm,eps,normalCost:eps*eps*Math.abs(a.price/(norm*integ)),c0,D,cd:c0*D,det6:w.det,etaN:w.etaN,etaS:w.etaS,mu:w.mu});}catch(e){}
 }return out;
}
function sweep(n=100,seed=14623){let z=seed;const u=()=>((z=Math.imul(z,1664525)+1013904223>>>0)/4294967296);
 const out=[];for(let i=0;i<n;i++){const cn=-.83+.94*u(),ang=.85+.8*u(),rn=1+cn*Math.sin(ang)**2;
 // The requested north arc is an intrinsic arclength and is independently integrated below.
 const S=(1.85+1.12*u())*(cn<-.62?1.04:1),cs=-.65+4.8*u(),theta=1.55+1.09*u(),l0=.46+1.04*u(),l1=.43+1.17*u();
 const word=[cn,S,cs,theta,l0,l1,...Array.from({length:4},()=>.8*(u()-.5))];out.push(...analyze(word,10));}
 return out;
}
module.exports={compiler,brackets,analyze,sweep};if(require.main===module)console.log(JSON.stringify(sweep(Number(process.argv[2]),Number(process.argv[3]))));
