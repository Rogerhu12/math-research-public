'use strict';
const fs=require('fs'),path=require('path'),pair=require('./c3_distance_cold'),startup=require('./c3_real_pair_case');
const {FFT}=require('./r389_receiver_core');
const dot=(a,b)=>a.reduce((s,v,k)=>s+v*b[k],0);
function setup(opts,read=name=>fs.readFileSync(path.join(__dirname,name+'.js'),'utf8')){
 const shim=(name)=>{let src=read(name);if(name!=='c3_finite_pair_rich')return src;
 function swap(a,b){if(!src.includes(a))throw Error('invalid parent signature '+a);src=src.replace(a,b);}
 if(opts.wave)swap('rows=B.build(w,N)','rawRows=B.build(w,4*N),rows=rawRows.filter((v,i)=>i%4===0||i<=16||i>=rawRows.length-17)');
 if(opts.wave)swap(' const [e0,g0,R,Rs,aw]=mt',' if(o.onMetric)o.onMetric(r.s,tab);\n const [e0,g0,R,Rs,aw]=mt');
 swap('caps=new Map()','caps=new Map(),ncache=new Map()');
 swap('const [sign,scale,offset,...extra]=input,np=north;','const [sign,scale,offset]=input,extra=input.slice(3,59),[bn=1,sn=1,ss=1,cnv=0,csv=0]=input.slice(59);const key=[bn,sn,cnv].join();let np=ncache.get(key);if(!np){np=polar.run({C:w.north.C+cnv,S:w.north.arc*sn,b0:eps*bn,Q:q,steps,cloud:true,meshRings:26});if(ncache.size>8)ncache.clear();ncache.set(key,np); }');
 swap('let south=caps.get(beta);','const keyS=[beta,ss,csv].join();let south=caps.get(keyS);');
 swap('C:w.Cs,S:w.s,b0:beta','C:w.Cs+csv,S:w.s*ss,b0:beta');swap('caps.set(beta,south)','caps.set(keyS,south)');
 swap('Math.max(north.actualC,south.actualC/lam)','Math.max(np.actualC,south.actualC/lam)');swap('Math.max(north.actualGram,south.actualGram)','Math.max(np.actualGram,south.actualGram)');swap('cn=north.actualC','cn=np.actualC');swap('capG:Math.max(north.actualGram,south.actualGram)','capG:Math.max(np.actualGram,south.actualGram)');return src;};
 const mod={exports:{}};new Function('module','require','process',shim('c3_finite_pair_rich'))(mod,require,{argv:[]});let rows=[],met=[];const ff=new FFT(opts.q);
 const E=mod.exports.model(startup.word,startup.bracket,startup.eps,{...opts,capture:(s,L,y)=>rows.push({s,y}),onMetric:(s,t)=>met.push(t.map(a=>[a[1]/a[2],Math.sqrt(a[5]),1/a[2]]))},read);
 return (x,full=true)=>{rows=[];met=[];const w=E(x,'residual'),f=rows[0].y.map(a=>a[0]),n=rows.at(-1).y.map(a=>a[0]),Q=f.length,ell=Array(Q).fill(0);for(let i=1;i<rows.length;i++){const a=rows[i-1],b=rows[i],h=(b.s-a.s)/2;for(let j=0;j<Q;j++)ell[j]+=h*(Math.hypot(...a.y[j][1])+Math.hypot(...b.y[j][1]));}
 if(opts.collect)opts.collect(rows);const minA=x=>Math.min(...x),minL=minA(ell),nearest=(F,N)=>N.map(a=>Math.sqrt(Math.min(...F.map(b=>b.reduce((s,v,i)=>s+(a[i]-v)**2,0))))),a=nearest(f,n),b=nearest(n,f),far=Math.max(...a,...b),span=(far-minL)/minL;
 const waves=[];for(const dir of opts.wave?[1,-1]:[]){
 let y=Array(Q).fill(0);const velocity=(v,t)=>{const p=ff.op(v,1);return t.map(([b,a,c],j)=>{let d=1-c*p[j]**2;if(d<=.03)throw Error('transverse eikonal leaves chart');return dir*b*p[j]+a*Math.sqrt(d);});};
 for(let i=0;i+1<met.length;i++){const s=dir>0?i:met.length-1-i,t=s+dir,h=Math.abs(rows[t].s-rows[s].s),v=velocity(y,met[s]),pred=y.map((a,j)=>a+h*v[j]),u=velocity(pred,met[t]);y=y.map((a,j)=>a+h*(u[j]+v[j])/2);}
 const m=y.reduce((a,b)=>a+b,0)/Q;waves.push({m,range:Math.max(...y)-Math.min(...y),a:Array.from({length:8},(_,k)=>2*y.reduce((s,z,j)=>s+z*Math.cos(2*Math.PI*j*3*(k+1)/Q),0)/Q)});
 }
 const base=w.data.slice(0,-4);for(const a of waves){base.push(2.7*a.range/a.m);for(const z of a.a)base.push(4*z/a.m);}
base.push(.58*w.arc,1.0*Math.max(0,w.CD-9.93),31*Math.max(0,.2035-w.ratio),0);
 // Both directed distances are necessary, with a small design margin to withstand grid refinement.
 for(const v of [...a,...b])base.push(5.5*Math.max(0,v/minL-.994)/Math.sqrt(Q));base.push(4*Math.max(0,far/minL-.994));delete w.data;
 const aretw={w,waves,sep:far,short:minL,rel:span,axisLength:[ell[0],ell[Q/2]],minIndex:ell.indexOf(minL)};return full?{r:base,...aretw}:base;};
}
function linear(H,y){const n=y.length;for(let k=0;k<n;k++){let a=k;for(let j=k+1;j<n;j++)if(Math.abs(H[j][k])>Math.abs(H[a][k]))a=j;[H[k],H[a]]=[H[a],H[k]];[y[k],y[a]]=[y[a],y[k]];let t=H[k][k];for(let j=k+1;j<n;j++){let u=H[j][k]/t;y[j]-=u*y[k];for(let i=k;i<n;i++)H[j][i]-=u*H[k][i];}}for(let j=n-1;j>=0;j--){for(let i=j+1;i<n;i++)y[j]-=H[j][i]*y[i];y[j]/=H[j][j];}return y;}
const scale=j=>j===59?.14:j===60?.07:j===61?.075:j===62?.065:j===63?.45:j===0?.18:j===1?.07:j===2?.16:.10;
function run(o={},read){
 const Q=o.Q||64,opts={q:Q,rad:o.rad||24,steps:o.steps||75,N:120,wave:!!o.wave},ev=setup(opts,read),inds=o.active||[0,1,2,3,4,5,6,7,8,9,10,17,18,19,20,21,31,32,33,34,35,59,60,61,62,63],case0=pair.frozen.concat([1,1,1,0,0]);
 let x=(o.start||case0).slice(),r=ev(x,false),cost=dot(r,r),damp=.018,logs=[],der=null;
 const info=v=>({arc:v.w.arc,cd:v.w.CD,mark:v.w.mark,ratio:v.w.ratio,D:v.w.D,C:v.w.C,sep:v.sep,short:v.short,rel:v.rel,support:v.w.hmin,waves:v.waves.map(z=>z.range/z.m)});
 for(let it=0;it<(o.iters||6);it++){const J=[],dv=[];for(const j of inds){const z=x.slice(),h=2e-5*scale(j);z[j]+=h;const w=ev(z,true);J.push(w.r.map((v,i)=>(v-r[i])/(2e-5)));dv.push(info(w));}if(!it)der=dv;
 const H=J.map(a=>J.map(b=>dot(a,b))),rhs=J.map(a=>-dot(a,r));let hit=false;
 for(let k=0;k<5&&!hit;k++){const d=linear(H.map((z,i)=>z.map((p,j)=>p+(j===i?damp*(.15+p):0))),rhs.slice());for(const f of [1,.5,.25,.125,.0625]){const z=x.slice();inds.forEach((j,i)=>{let l=j===59?[.68,1.45]:j===60?[.80,1.12]:j===61?[.76,1.25]:j===62?[-.22,.22]:j===63?[-1.6,1.6]:j===0?[-1.75,1.75]:j===1?[.65,1.28]:j===2?[-.9,.4]:[-.26,.26];z[j]=Math.max(l[0],Math.min(l[1],z[j]+f*d[i]*scale(j)));});
 try{const a=ev(z,true),newc=dot(a.r,a.r);if(newc<cost*(1-1e-9)){r=a.r;cost=newc;x=z;logs.push({it,cost,...info(a),capParameters:x.slice(59)});damp=Math.max(.00015,.72*damp);hit=true;break;}}catch(e){}}
 if(!hit)damp*=4;}if(!hit)break;}
 return {x,logs,initial:info(ev(case0,true)),final:info(ev(x,true)),der};}
function inspect(x,read,o={q:128,rad:80,steps:190,N:120,rays:48,raySteps:240}){
 const geo=require('./c3_finite_fermi'),polar=require('./c3_polar_support'),root=require('./c3_real_pair_case');
 let rr;const points=[],visit=(X,n)=>points.push([X.reduce((s,v,j)=>s+v*n[j],0),n[2]]);
 const e=setup({...o,wave:true,collect:v=>rr=v.map(r=>({s:r.s,w:r.y})),onShoulder:visit},read)(x),w=e.w,f=geo.solve(rr,o.q,o.rays,o.raySteps);delete f.outputs;
 const lam=w.w[1]*x[1],eps=root.eps;
 polar.cap(root.word[0]+x[62],eps*x[59],root.word[1]*x[60],o.q,o.steps,visit);
 polar.cap(root.word[2]+x[63],w.w[2]*eps*x[0],w.arcSouth*x[61],o.q,o.steps,(u,n)=>visit([lam*u[0],lam*u[1],w.pose-lam*u[2]],[n[0],n[1],-n[2]]));
 return {arc:w.arc,raw:w.G,C:w.C,D:w.D,CD:w.CD,mark:w.mark,ratio:w.ratio,capGram:w.capG,radialShort:e.short,directedChord:e.sep,waves:e.waves,fermi:f,support:polar.whole(points,w.C,w.D)};
}
function cold(read){const active=Array.from({length:64},(_,k)=>k);
 const a=run({Q:64,rad:28,steps:95,iters:9,active},read),b=run({Q:64,rad:32,steps:90,iters:8,active,start:a.x,wave:true},read);
 return {chord:{x:a.x,log:a.logs,independent:inspect(a.x,read)},twoDirections:{x:b.x,log:b.logs,independent:inspect(b.x,read)}};
}
module.exports={setup,run,inspect,cold};if(require.main===module)console.log(JSON.stringify(cold()));
