'use strict';

function bounds(lo,hi=lo){const e=4e-15;return [lo-e*(1+Math.abs(lo)),hi+e*(1+Math.abs(hi))];}
const add=(x,y)=>bounds(x[0]+y[0],x[1]+y[1]),neg=x=>[-x[1],-x[0]],sub=(x,y)=>add(x,neg(y));
function mul(a,b){const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return bounds(Math.min(...p),Math.max(...p));}
function div(a,b){if(b[0]<=0&&b[1]>=0)throw Error('division by zero');return mul(a,bounds(1/b[1],1/b[0]));}
function sqrt(x){if(x[0]<=0)throw Error('nonpositive square root');const a=bounds(Math.sqrt(x[0]),Math.sqrt(x[1]));if(a[0]*a[0]*(1+1e-15)>=x[0]||a[1]*a[1]*(1-1e-15)<=x[1])throw Error('square-root audit');return a;}
const pt=x=>[x,x],zero=pt(0),one=pt(1),scale=(x,a)=>mul(x,pt(a)),pi=[3.1415926535897927,3.1415926535897936],abs=x=>Math.max(-x[0],x[1]),sum=x=>x.reduce(add,zero),dot=(x,y)=>sum(x.map((v,k)=>mul(v,y[k])));
function ball(s){
 const centered=s.match(/^\[\+\/- ([+\-\d.e]+)\]$/i);
 if(centered)return [bounds(0),bounds(Math.abs(Number(centered[1])))];
 const m=s.match(/^\[([+\-\d.e]+) \+\/- ([+\-\d.e]+)\]$/i);
 if(!m){if(/^[\-+\d.e]+$/i.test(s))return [bounds(Number(s)),bounds(0)];throw Error('incomplete physical ball '+s);}
 return [bounds(Number(m[1])),bounds(Math.abs(Number(m[2])))];
}
function cosTable(n){
 const table=[];
 for(let j=0;j<=n;j++){
   const t=div(scale(pi,Math.min(j,n-j)),pt(n)),t2=mul(t,t);let term=one,y=one;
   for(let k=1;k<=12;k++){term=neg(div(mul(term,t2),pt(2*k*(2*k-1))));y=add(y,term);}
   y=add(y,[-1e-20,1e-20]);table.push(j>n/2?neg(y):y);
 }
 return k=>{const j=k%(2*n);return table[j>n?2*n-j:j];};
}
function series(samples,degree,errorKind){
 const n=samples.length-1,c=samples.map(q=>sub(q[0],samples[0][0])),cos=cosTable(n);
 const coef=Array.from({length:n},(_,k)=>{
  let u=add(c[0],scale(c[n],k%2?-1:1));
  for(let j=1;j<n;j++)u=add(u,scale(mul(c[j],cos(k*j)),2));
  return div(scale(u,(k?2:1)*Math.min(n-degree,n-k)),pt(2*n*(n-degree)));
 });
 const radius=Math.max(...samples.map(q=>q[1][1])),start=samples[0][1][1];
 let err;
 if(errorKind==='area')err=2*radius+start+1.5*.00000439;
 if(errorKind==='mean'){
   const fine=Math.max(...samples.filter((_,j)=>j%6).map(q=>q[1][1]));
   err=2.105368*fine+1.000970*(radius-fine)+start+.000530*.064316;
 }
 if(errorKind==='mirror')err=2*radius+start+1.5*.00000172;
 return {coef,err:err+2e-12};
}
function inv(a){
 const t=div(sub(sum(a.slice(1)),div(scale(a[0],4),pi)),sub(scale(pi,6),pt(16)));
 const n=div(sub(a[0],mul(scale(pi,4),t)),scale(pi,2));
 return [t,...a.slice(1).map(v=>add(n,scale(sub(mul(scale(pi,2),t),v),.25)))];
}
const btToRow=[0,1,2,3].map(k=>inv([0,1,2,3].map(j=>pt(j===k?1:0))));
function certify(input,n=1024){
 const m=input.moments.map(row=>row.map(ball)),p=input.mirrors.map(row=>row.map(ball)),w=input.waist;
 if(m.length!==55||p.length!==55||w.cosine_coefficients.length!==37)throw Error('missing physical clocks');
 const pp=[0,1].map(k=>[...p.map(x=>x[k]),...p.slice(0,-1).reverse().map(x=>x[1-k])]);
 const fs=[series(m.map(q=>q[0]),18,'area'),series(m.map(q=>q[1]),45,'mean'),...pp.map(q=>series(q,36,'mirror'))];
 const zz=w.cosine_coefficients.map(ball).map(([c,r])=>add(c,[-r[1],r[1]])),waistErr=ball(w.q_minus_p_slack);
 fs.push({coef:zz,err:add(waistErr[0],waistErr[1])[1]});
 const full=s=>{const [c,r]=ball(s);return add(c,[-r[1],r[1]]);};
 const A0=full(input.moments[0][0]),a0=[full(input.moments[0][1]),full(input.mirrors[0][0]),full(input.mirrors[0][1]),full(w.period)];
 const center=a0.map(x=>pt((x[0]+x[1])/2)),da0=a0.map((v,i)=>sub(v,center[i])),b0=inv(a0);
 const J0=sub(sub(sub(A0,dot(center,inv(center))),scale(dot(inv(center),da0),2)),dot(da0,inv(da0)));
 if(!a0.every(v=>v.every(Number.isFinite))||J0[0]<=.3||J0[1]>=.4
    ||a0[1][0]-a0[2][1]<.000012||a0[1][1]-a0[2][0]>.000188
    ||a0[3][0]<6.28||a0[3][1]>6.30)throw Error('unaligned physical starting data');
 const table=cosTable(n),low=Array(5).fill(Infinity),high=Array(5).fill(-Infinity);
 let minScale=Infinity,maxScale=-Infinity;
 const stats=fs.map((s,i)=>{let rate=sum(s.coef.map((c,k)=>pt(k*abs(c)*(i<2?2:1))));return add(pt(s.err),div(mul(rate,pi),pt(2*n)))[1];});
 for(let j=0;j<=n;j++){
   const x=fs.map((s,i)=>sum(s.coef.map((c,k)=>mul(c,table(j*k*(i<2?2:1))))));
   const xx=x.map((v,i)=>add(v,[-stats[i],stats[i]]));
   function state(v){const a=v.slice(1),b=inv(a),delJ=sub(sub(v[0],scale(dot(b0,a),2)),dot(a,b)),J=add(J0,delJ);
     let t=sqrt(J),t0=sqrt(J0),dm=neg(div(delJ,mul(t,add(t,t0))));return {b,J,dm,d:add(one,dm),bt:b.map((v,i)=>add(v,b0[i]))};}
   const centerState=state(x),entire=state(xx);
   minScale=Math.min(minScale,entire.d[0]);maxScale=Math.max(maxScale,entire.d[1]);
   [[.30075,-1,0],[.302,1,0],[0,-1,1],[0,-1,2],[0,-1,3]].forEach(([ss,sgn,g],i)=>{
     const s=bounds(ss),m=pt(sgn),{d,b,dm}=centerState;
     const c=add(s,add(mul(add(s,mul(m,b0[g])),dm),mul(mul(m,d),b[g])));
     const DA=neg(div(mul(add(s,mul(m,entire.bt[g])),entire.d),scale(entire.J,2)));
     const derivatives=[DA,...entire.bt.map((v,k)=>add(scale(mul(DA,v),-2),mul(mul(m,entire.d),btToRow[k][g])))];
     const extra=sum(derivatives.map((v,k)=>mul(pt(abs(v)),pt(stats[k]))))[1],iv=add(c,[-extra,extra]);
     low[i]=Math.min(low[i],iv[0]);high[i]=Math.max(high[i],iv[1]);
   });
 }
 const width=low.slice(2).map(v=>Math.ceil((Math.max(0,-v)+.000003)*1e6)/1e6);
 width[1]=Math.max(width[0],width[1]); // initial Py<Px secures a strict terminal volume gap
 const Draw=bounds(2.98824002+2*Math.hypot(...width)+1e-9)[1],G=.89711523-.000047;
 const z=Math.floor(1e7*Math.min((low[1]-low[0])/2,(G-low[0]-.2*Draw)/1.4))/1e7;
 const diameter=bounds(Draw+2*z+1e-8)[1],reach=bounds(Math.min(low[0]+z,low[1]-z)-1e-8)[0];
 const shift=scale(sub(a0[2],a0[1]),.25);
 const gap=Math.max(0,width[1]-width[0]-shift[1]-1.e-9)*(2*(2.2569-Math.abs(z)*.000188)-4*(3+2*Math.abs(z))*(abs(shift)+width[2])-8*width[2]*abs(shift));
 return {initial:J0,primitiveError:stats,low,high,minScale,maxScale,width,z,diameter,reach,
         reachMargin:reach-.1*diameter,markedMargin:G-.3*diameter,volumeGap:gap};

}

if(require.main===module){
 const fs=require('node:fs'),path=require('node:path');
 const data=JSON.parse(fs.readFileSync(path.join(__dirname,'../computations/20261212-physical-t18-moment-and-meridian-intervals-for-the-five-integral-calibration.json'),'utf8'));
 if(process.argv[2]==='--horizontal-length-window') {
   // Enclose the true length change directly under the stated separate hypothesis.
   data.waist={period:'[6.29107567656 +/- 1e-10]',q_minus_p_slack:'[0.000100000001 +/- 1e-12]',
               cosine_coefficients:Array(37).fill('[0 +/- 1e-14]')};
 } else if(process.argv[2]) {
   const raw=fs.readFileSync(process.argv[2],'utf8').trim().replace(/\\n$/,'');
   data.waist=JSON.parse(raw);
 }
 console.log(JSON.stringify(certify(data,4096),null,2));
}
module.exports={certify};
