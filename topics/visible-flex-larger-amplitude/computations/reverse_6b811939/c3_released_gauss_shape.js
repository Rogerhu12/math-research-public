'use strict';
const F=require('./c3_frozen_arc_design'),X=require('./c3_open_north_collar'),cap=require('./c3_cap_height_band');
function make(read,g,seed,cut,K,knots=false){
 const N=cap.input.N,span=N[2]-cut,G={exports:{}},px=read('c3_single_metric_refine'),sig='return jet?{A,B,K}: [A,B];';if(!px.includes(sig))throw Error('trace metric two-jet signature');
 new Function('module','require','process',px.replace(sig,'return jet?{A,B,K,a1:e[1],b1:f[1],b2:f[2]}:[A,B];'))(G,require,{argv:[]});const metric=G.exports.profile(g);
 function append(rows,model,old,L,o){
 const Q=o.Q,ang=Array.from({length:Q},(_,i)=>2*Math.PI*i/Q),oldM=F.controls(old,21,7),tv=seed.z.filter((_,i)=>i%25<23),apply=oldM.apply(tv),at=ang.map(q=>oldM.angular(q));
 for(const row of rows){const rr=oldM.radial(row.s);for(let j=0;j<Q;j++){const a=at[j],b=row.e[j].base;
  for(const [i,f,df,dd] of rr)for(let k=0;k<23;k++){const z=tv[i+k],v=a[k];for(let l=0;l<3;l++){b[0][l]+=z*df*v[l];b[1][l]+=z*f*v[l+3];b[2][l]+=z*dd*v[l];b[3][l]+=z*df*v[l+3];b[4][l]+=z*f*v[l+6];}}}
  apply(row.s,old,ang,row.y);row.g0=metric(row.s,true);
 }
 const cr=X.capRows(old,L,cut,Q,o.steps,o.rad,K);let err=[0,0,0],errSq=0;const last=rows.at(-1);for(let j=0;j<Q;j++)for(let i=0;i<3;i++){err[i]=Math.max(err[i],Math.hypot(...cr[0].y[j][i].map((v,h)=>v-last.y[j][i][h])));}
 for(const row of cr){if(row.s<=old+1e-10)continue;row.rad=model.radial(row.s);row.idx=row.rad.flatMap(k=>Array.from({length:model.d},(_,i)=>k[0]+i));rows.push(row);}return err;}
 let s=read('c3_frozen_arc_design');function swap(a,b){if(!s.includes(a))throw Error('expanded receiver missing '+a.slice(0,45));s=s.replace(a,b);}
 swap('d=2+3*J;','d=4+3*J;');swap('}return a;}\n function apply'.replace('\\n','\n'),'}a.push(Array(9).fill(0),Array(9).fill(0));return a;}\n function apply');
 swap('L=rows.at(-1).s,model=controls(L','old=rows.at(-1).s,L=old+span,model=controls(L');
 swap(' function evaluate(z,lin=false){',' const seam=append(rows,model,old,L,o);\n function evaluate(z,lin=false){');
 swap('let loss=0,worst=0','let gauss=0,gaussAvg=0,gate=[],loss=0,worst=0');
 swap('const denom=Math.sqrt(A*B);',`let a0=0,b0=0,ap=row.g0.a1,bp=row.g0.b1,bpp=row.g0.b2;
 for(const [st,f,df,dd] of ps){a0+=f*z[st+d-2];ap+=df*z[st+d-2];b0+=f*z[st+d-1];bp+=df*z[st+d-1];bpp+=dd*z[st+d-1];}
 A=row.g0.A*Math.exp(a0);B=row.g0.B*Math.exp(b0);const kg=-(.5*bpp+.25*bp*(bp-ap))/A;
 if(lin){dA.fill(0);dB.fill(0);for(let i=0;i<ps.length;i++){dA[i*d+d-2]=A*ps[i][1];dB[i*d+d-1]=B*ps[i][1];}}const denom=Math.sqrt(A*B);`);
 swap('w0=.045,wx=3,wq=t.w','w0=.015,wx=3,wq=t.w');
 swap('loss+=wq*(w0*quad+wx*ex*ex);','const pw=.20*(p/(o.reference||.045))**6;loss+=wq*(w0*quad+wx*ex*ex+pw*p*p);');
 swap('+wx*ex*dx);for(let k=0;k<=h;k++)','+(wx*ex+4*pw*p)*dx);for(let k=0;k<=h;k++)');
 swap('+(ex>0?wx*dx*vx[k]:0)','+((ex>0?wx:0)+4*pw)*dx*vx[k]');
 swap('for(let h=0;h<2;h++){const kap=hh',`const ratio=t.dq*t.dq/(A*B),kgX=ratio*(l0*n0-m0*m0),gerr=kgX-kg,gw=o.gaussWeight||0;
 gaussAvg+=wq*gerr*gerr;if(Math.abs(gerr)>gauss){gauss=Math.abs(gerr);gate=[row.s,j,Q,kg,kgX];}loss+=gw*wq*gerr*gerr;
 if(lin&&gw){const W=ss.map((x,k)=>n0*x-2*m0*sq[k]+l0*qq[k]),uw=dot(u,W),vw=dot(q,W),gu=(G*uw-F*vw)/det,gv=(E*vw-F*uw)/det,grad=new Float64Array(ns);let at=0;
 for(const [st,b,dp,dd] of ps)for(let i=0;i<d;i++,at++){if(i===d-2){grad[at]=-gerr*b-.25*bp*dp/A;continue;}if(i===d-1){grad[at]=-kgX*b+(.5*dd+.25*(2*bp-ap)*dp)/A;continue;}const v=ast[j][i];let price=0;for(let k=0;k<3;k++)price+=N[k]*((n0*dd-gu*dp)*v[k]+(-2*m0*dp-gv*b)*v[k+3]+l0*b*v[k+6]);grad[at]=ratio*price;}
 for(let i=0;i<ns;i++){const w=gw*wq*grad[i],h=H[id[i]];b[id[i]]-=w*gerr;for(let k=0;k<=i;k++)h[id[k]]+=w*grad[k];}}
 for(let h=0;h<2;h++){const kap=hh`);
 swap('loss+=cw*price*price*wq;if(!lin)continue;','loss+=cw*(price*price+900*price**4)*wq;if(!lin)continue;');swap('let w=cw*wq*ds[i]','let w=cw*(1+1800*price*price)*wq*ds[i]');
 swap('return {loss:loss/rows.length','return {gauss,gaussRms:Math.sqrt(gaussAvg/rows.length),gate,seam,loss:loss/rows.length');
 let req=require;
 if(knots){const src=read('c3_polar_pair_redesign'),sig='rawRows=B.build(w,4*N),rows=rawRows.filter((v,i)=>i%4===0||i<=16||i>=rawRows.length-17)',ls=(g.L+span)/g.L,
 t=[...Array.from({length:25},(_,j)=>j/24),...Array.from({length:K+4},(_,j)=>j*ls/(K+3)),0,.065,.15,.025,.24,.09,.35,.18,.49,.28,.59,.38,.69,.46,.77,.55,.86,.65,.95,.75,.86,.945,1].filter(v=>v<=1);
 if(!src.includes(sig))throw Error('true radial generators changed');const word='rawRows=B.build(w,16*N),needle='+JSON.stringify(t)+',ids=new Set(needle.flatMap(t=>{let k=0,T=t*rawRows.at(-1).s;for(let j=1;j<rawRows.length;j++)if(Math.abs(rawRows[j].s-T)<Math.abs(rawRows[k].s-T))k=j;return [k-2,k-1,k,k+1,k+2];})),rows=rawRows.filter((v,i)=>ids.has(i)||i%16===0||(i<=64||i>=rawRows.length-65)&&i%4===0)',z={exports:{}};new Function('module','require','process',src.replace(sig,word))(z,require,{argv:[]});req=n=>n.endsWith('c3_polar_pair_redesign')?z.exports:require(n);}
 const m={exports:{}},fm={exports:{}};new Function('module','require','process','append','span',s)(m,req,{argv:[]},append,span);
 new Function('module','require','process',read('c3_frozen_arc_refine'))(fm,n=>n.endsWith('c3_frozen_arc_design')?m.exports:require(n),{argv:[]});return {...fm.exports,prep:m.exports.prep,span};
}module.exports={make};