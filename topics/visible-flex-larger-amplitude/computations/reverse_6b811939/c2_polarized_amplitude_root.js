'use strict';
const M=require('./c2_polarized_rotation_design'),H=require('./c2_polarized_curve_family'),A=require('./c2_polarized_amplitude_price'),S=require('./c2_polarized_signed_axis'),V=require('./c2_polarized_continuation'),L=require('./c2_polarized_full_kernel');
const widths=[.12,.04,.1,.08,.09,.08,.06,.05,.05,.04,.045,.04],seed=[.3956000535022292,1.9003811278053528,-.3355514805592664,2.227242869136283,.872654469396844,.6578610317292819,-.08174010773913816,.03362595502461881,.0498803927444855,-.015887653139096874,.03269575490675432,-.05257233406212207];
function assess(p,n,ratio=.2019){const orig=M.assess(p,n,16,false);if(!orig)return null;
 return H.call(()=>{let w=orig.w,g=V.frozen(w,w.b,n).w,ss=S.scan(g,w.b,20,true,3);
 for(let i=0;i<4;i++){w={...w,b:w.b*ratio/ss.ratio};ss=S.scan(g,w.b,20,true,3);}
 const a=A.price(w,n,12);return {w,root:g.t,price:a.price,mean:a.motherMean,k4:a.mode4,h:ss.maxH,CD:ss.CD,ratio:ss.ratio,bad:ss.signBad};});}
function run(initial=seed,n=32,steps=12,emit=()=>{}){
 let cur=assess(initial,n),hist=[];const outs=a=>[a.price,(a.h-.988)*15,Math.max(0,a.CD-9.6),3*(a.root-.16)],norm=a=>outs(a).reduce((s,v)=>s+v*v,0);
 for(let i=0;i<steps;i++){hist.push(cur);if(Math.abs(cur.price)<.002&&cur.h<.993&&cur.CD<9.82)break;
 const p=cur.w.P,x=outs(cur),cols=[];for(let j=0;j<p.length;j++){let v=p.slice();v[j]+=.025*widths[j];let a;try{a=assess(v,n);}catch(e){}if(!a){v=p.slice();v[j]-=.025*widths[j];try{a=assess(v,n);}catch(e){}if(a){cols.push(outs(a).map((z,k)=>(x[k]-z)/.025));continue;}}cols.push(a?outs(a).map((z,k)=>(z-x[k])/.025):Array(x.length).fill(0));}
 const q=x.length,Hi=Array.from({length:q},(_,j)=>Array.from({length:q},(_,k)=>cols.reduce((s,v)=>s+v[j]*v[k],j===k?.0001:0))),sol=L.chol(Hi)(x),direction=cols.map(c=>-c.reduce((s,t,i)=>s+t*sol[i],0)),scale=Math.min(1,.8/Math.max(...direction.map(Math.abs)));
 let next;for(let f of [scale,.5*scale,.25*scale,.125*scale,.0625*scale]){let v=p.map((y,j)=>y+f*direction[j]*widths[j]);let a;try{a=assess(v,n);}catch(e){}if(a&&norm(a)<norm(cur)&&a.CD<10&&a.h<1){next=a;break;}}emit({i,n,src:[cur.price,cur.h,cur.CD,cur.root],next:next&&[next.price,next.h,next.CD,next.root]});if(!next)break;cur=next;
 }return {cur,hist};
}
module.exports={run,assess,seed};if(require.main===module)console.log(JSON.stringify(run(seed,32,12,x=>console.log(JSON.stringify(x))).cur));