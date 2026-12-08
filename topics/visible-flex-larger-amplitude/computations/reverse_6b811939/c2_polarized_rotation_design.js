'use strict';
const V=require('./c2_polarized_continuation'),M=require('./c2_polarized_curve_family'),P=require('./c2_polarized_rotation_price'),Q=require('./c2_polarized_quadratic_rotation'),A=require('./c2_polarized_signed_axis');
function assess(par,n=48,gran=16,fixB=true){
 let br,old;const orig=V.word;for(let i=0;i<29;i++){let t=.035+i*.02,y=M.shoot(par,t,Math.min(n,32),false,12);if(Number.isFinite(y)&&old&&y*old[1]<0){br=[old[0],t];break;}old=Number.isFinite(y)?[t,y]:null;}if(!br)return null;
 const w={P:par,br,b:orig.b,freezeN:n};return M.call(()=>{const m=V.frozen(w,w.b,n),g=m.w;let s=A.scan(g,w.b,gran,true,3);
 if(fixB){for(let i=0;i<4;i++){let y=w.b*.2028/s.ratio;if(!Number.isFinite(y)||y<.035||y>.3)return null;w.b=y;s=A.scan(g,w.b,gran,true,3);}}
 const a=Q.solve(w,n),pr=P.price(w,n,16,Math.PI/2,a);
 return {w,b:w.b,root:g.t,P:par,br,ratio:s.ratio,CD:s.CD,h:s.maxH,bad:s.signBad,price:pr.terms[1],cost:w.b**3*pr.terms[1],abs:pr.mass[1],profiles:a.max,parts:pr.parts.map(x=>x[1])};
 });}
function sweep(emit=()=>{}){const r=[];for(let i=0;i<6;i++)for(let a of [-.3,-.15,-.06,.06,.15,.3]){let v=Array(6).fill(0);v[i]=a;try{const g=assess([...V.word.P,...v]);if(g){r.push(g);emit({i,a,...g});}}catch(e){emit({i,a,error:e.message});}}return r;}
module.exports={assess,sweep};if(require.main===module)sweep(x=>console.log(JSON.stringify(x)));