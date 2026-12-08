'use strict';
const H=require('./c2_polarized_curve_family'),V=require('./c2_polarized_continuation'),A=require('./c2_polarized_signed_axis'),P3=require('./c2_polarized_amplitude_price'),P5=require('./c2_polarized_fifth_prices'),L=require('./c2_polarized_full_kernel');
const base={P:[.4880175040558143,1.9419116530543006,-.33555463388501156,2.1458237531103492,.8613514845688836,.6416760235133111,-.08742559366862573,.03439182513910748,.05262615992491902,-.0063161572906848245,.015961972807037626,-.05753064316151766],br:[.255,.275],b:.15645582866843583,freezeN:240};
const scales=[.13,.07,.14,.10,.12,.10,.065,.065,.07,.06,.065,.06],dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function bracket(P,n,guess){
 for(let d of [.015,.035,.07,.14,.28]){
 const l=Math.max(.026,guess-d),r=Math.min(.72,guess+d),a=H.shoot(P,l,n,false,20),b=H.shoot(P,r,n,false,20);
 if(Number.isFinite(a+b)&&a*b<0)return [l,r];
 }}
function assess(P,n,guess=.26214,nq=20){
 const br=bracket(P,n,guess);if(!br)return null;const w={P,br,freezeN:n,b:base.b};
 return H.call(()=>{const fig=V.frozen(w,w.b,n).w,z=.5683*fig.H,Q=[2.2,.55,1],cloud=[];const g=A.scan(fig,w.b,nq,true,Math.max(1,Math.floor(n/20)),(x,nu)=>{cloud.push([x,nu]);});
 let offset=Infinity;for(const [x,nu] of cloud){const y=[x[0],x[1],x[2]-z];offset=Math.min(offset,nu.reduce((t,v,j)=>t+v*Q[j]*(y[j]-g.D*v/10),0));}offset=Math.min(offset,z-g.D/10,fig.H-z-g.D/10);
 const price3=P3.price(w,n,12),price5=P5.price(w,n,16),v=[price3.price,...price5.price],energy=v.map((x,i)=>x*w.b**(i?5:3));
 const rows=[energy[0]/.025,energy[1]/.045,energy[2]/.045],slacks=[(g.ratio-.20045)/.01,(.9975-g.maxH)/.065,(9.94-g.CD)/.8,(offset-.02)/.16,(fig.t-.07)/.13,(.58-fig.t)/.15];
 if(!Number.isFinite([...rows,...slacks].reduce((a,b)=>a+b)))return null;
 return {P,b:w.b,br,t:fig.t,n,nq,prices:v,energy,rows,slacks,h:g.maxH,CD:g.CD,ratio:g.ratio,signBad:g.signBad,offset,loss:dot(rows,rows)};});
}
function tryit(p,n,t,q){try{return assess(p,n,t,q);}catch(e){return null;}}
function delta(x,J,S,damping,trust){
 const r=J.length,n=scales.length,rows=J.slice(),targets=x.rows.slice(),active=[];
 let d=[];for(let iter=0;iter<8;iter++){const m=rows.length,H=rows.map((v,i)=>rows.map((w,j)=>dot(v,w)+(i===j?damping:0))),a=L.chol(H)(targets);d=scales.map((_,k)=>-rows.reduce((s,v,i)=>s+v[k]*a[i],0));let f=Math.min(1,trust/Math.max(1e-12,...d.map(Math.abs)));d=d.map(t=>t*f);
 let worst=-1,margin=0;for(let k=0;k<S.length;k++){if(active.includes(k))continue;const h=x.slacks[k]+dot(S[k],d);if(h<margin){margin=h;worst=k;}}
 if(worst<0)break;active.push(worst);rows.push(S[worst].map(z=>4*z));targets.push(4*(x.slacks[worst]-.025));}
 return {d,active};
}
function run(p=base.P,n=28,steps=14,emit=()=>{}){
 let a=assess(p,n),hist=[a],cost=1,nq=20,attempts=0;const trace=[];
 for(let k=0;k<steps;k++){const cols=[];for(let j=0;j<scales.length;j++){let da=.014,v=a.P.slice();v[j]+=scales[j]*da;let b=tryit(v,n,a.t,nq);if(!b){da=-da;v=a.P.slice();v[j]+=scales[j]*da;b=tryit(v,n,a.t,nq);}attempts++;cols.push(b?[...b.rows,...b.slacks].map((v,j)=>(v-[...a.rows,...a.slacks][j])/da):Array(9).fill(0));}
 const all=cols[0].map((_,i)=>cols.map(c=>c[i])),J=all.slice(0,3),S=all.slice(3);let chosen,info;for(let damp of [.0004,.005,.05,.4]){const dir=delta(a,J,S,damp,cost);for(let fac of [1,.5,.25,.125,.0625,.03125]){const v=a.P.map((x,i)=>x+fac*scales[i]*dir.d[i]),b=tryit(v,n,a.t,nq);attempts++;if(b&&b.signBad===0&&Math.min(...b.slacks)>=0&&b.loss<a.loss*(1-1e-7)){chosen=b;info=[damp,fac,dir.active];break;}}if(chosen)break;}
 const geomGram=J.map(u=>J.map(v=>dot(u,v))),record={k,n,loss:a.loss,prices:a.prices,geometry:[a.CD,a.ratio,a.h,a.offset],geomGram,accepted:!!chosen,info};trace.push(record);emit(record);
 if(!chosen)break;cost=Math.min(1.5,cost*(info[1]>=.5?1.12:.75));a=chosen;hist.push(a);}
 return {steps,attempts,trace,hist,cur:a};
}
module.exports={base,assess,run};if(require.main===module)console.log(JSON.stringify(run(base.P,28,14,x=>console.log(JSON.stringify(x))).cur));