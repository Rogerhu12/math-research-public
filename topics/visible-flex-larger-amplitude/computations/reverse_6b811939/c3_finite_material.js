'use strict';
const {FFT}=require('./r389_receiver_core');
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const H=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5]];
function cardinal(t,d){return H.map(row=>row.reduce((a,v,k)=>k<d?a:a+v*(d===0?1:d===1?k:k*(k-1))*t**(k-d),0));}
function basis(t,d){const a=t*(1-t),b=1-2*t,v=64*a**3,vs=192*a*a*b,x=t*2-1,f=[[1,0],[x,2],[(3*x*x-1)/2,6*x],[(5*x**3-3*x)/2,15*x*x-3],[(35*x**4-30*x*x+3)/8,35*x**3-15*x]];return f.map(p=>d?vs*p[0]+v*p[1]:v*p[0]);}
function compile(input,Q,K=4,J=4){const L=input.at(-1).s,ft=new FFT(Q),kinds=[1,2,3,4,5];if(K>5||J>5)throw Error('maximum five radial/angular modes each');const rows=input.map(r=>{const t=r.s/L,g=basis(t,0),h=basis(t,1);return {s:r.s,t,g,h,w:r.w};}),co=Array.from({length:Q},(_,i)=>kinds.slice(0,J).map(j=>Math.cos(3*j*2*Math.PI*i/Q))),N=rows.length;
 return function evalChart(x,detail=false){const residual=[];let peak=0,raw=0,rs=0,minSlope=Infinity,mark=0,where=[];for(let i=0;i<N;i++){const rr=rows[i],coords=[],us=[],dr=[],heads=[];for(let q=0;q<Q;q++){
 let sx=0,ds=1;for(let k=0;k<K;k++)for(let j=0;j<J;j++){const z=x[k*J+j]*co[q][j];sx+=rr.g[k]*z;ds+=rr.h[k]*z;}minSlope=Math.min(minSlope,ds);if(ds<=.15||rr.t+sx< -1e-10||rr.t+sx>1+1e-10)throw Error('invalid material latitude');
 const s=(rr.t+sx)*L;let lo=0,hi=N-1;while(hi-lo>1){const m=(lo+hi)>>1;if(rows[m].s<=s)lo=m;else hi=m;}const span=rows[hi].s-rows[lo].s,a=Math.min(1,Math.max(0,(s-rows[lo].s)/span)),cw=cardinal(a,0),dw=cardinal(a,1),data=[...rows[lo].w[q],...rows[hi].w[q]];
 const F=[0,0,0],U=[0,0,0];for(let n=0;n<6;n++){const l=span**(n%3);for(let k=0;k<3;k++){F[k]+=cw[n]*l*data[n][k];U[k]+=dw[n]*l*ds/span*data[n][k];}}coords.push(F);us.push(U);}
 const Fq=[0,1,2].map(k=>ft.op(coords.map(v=>v[k]),1)),Uq=[0,1,2].map(k=>ft.op(us.map(v=>v[k]),1)),tab=[],m=[0,0,0,0,0];
 for(let q=0;q<Q;q++){const v=Fq.map(a=>a[q]),dv=Uq.map(a=>a[q]),u=us[q],E=dot(u,u),f=dot(u,v),G=dot(v,v),l=Math.sqrt(G),ls=dot(v,dv)/l,det=E-f*f/G;[E,G,l,ls,l*det].forEach((z,k)=>m[k]+=z/Q);tab.push([E,f,G,l,ls,det]);}
 const [e,g,r,vs,u]=m,A=u/r,du=ft.op(tab.map(w=>w[4]/r-w[3]*vs/r**2),-1),wgt=1/Math.sqrt(N*Q);for(let q=0;q<Q;q++){const [E,F,G,l,,h]=tab[q],mix=(F/l-r*(du[q]-du[0]))/Math.sqrt(A),a=h/A-1+mix*mix,v=Math.abs(a/2)+Math.hypot(a/2,mix),ar=E/e-1,b=G/g-1;raw=Math.max(raw,Math.abs(ar+b)/2+Math.hypot((ar-b)/2,F/Math.sqrt(e*g)));if(v>peak){peak=v;where=[i,q,rr.s,a,mix];}rs+=a*a+2*mix*mix;if(detail){const w=wgt*Math.sqrt(1+36*v*v);residual.push(w*a,w*Math.SQRT2*mix);}}
 const A0=coords[0],B0=coords[Q/2],h0=A0[2]-B0[2],d=Math.hypot(A0[0]+B0[0],h0),mh=Math.max(Math.abs((A0[2]+B0[2])/2),Math.abs(input.poleHeight-(A0[2]+B0[2])/2));mark=Math.max(mark,(-A0[0]*B0[0]>=h0*h0/2&&Math.SQRT2*mh>2*d)?d:Math.abs(Math.abs(A0[0])-Math.abs(B0[0])));}
 return {peak,raw,rms:Math.sqrt(rs/(N*Q)),minSlope,where,mark,...(detail?{residual}:{})};};}
function fit(input,Q,initial,K,J,steps=10){const evalChart=compile(input,Q,K,J),n=K*J,x0=initial||Array(n).fill(0);let x=x0.slice(),v=evalChart(x,true),log=[],damp=.015;
 const target=o=>{const y=o.residual.slice();y.push(.60*o.peak,Math.max(0,.202-o.mark/input.D)*15);return y;},sum=a=>a.reduce((s,v)=>s+v*v,0);let r=target(v),loss=sum(r);
 for(let l=0;l<steps;l++){const A=[];for(let j=0;j<n;j++){const z=x.slice();z[j]+=1e-5;const h=target(evalChart(z,true));A.push(h.map((v,i)=>(v-r[i])/1e-5));}
 const hm=A.map((u,k)=>A.map((z,j)=>u.reduce((s,v,i)=>s+v*z[i],0))),b=A.map(u=>-u.reduce((s,z,i)=>s+z*r[i],0));for(let i=0;i<n;i++)hm[i][i]+=damp*(1+hm[i][i]);for(let i=0;i<n;i++){const di=hm[i][i];for(let j=i+1;j<n;j++){const t=hm[j][i]/di;b[j]-=t*b[i];for(let k=i;k<n;k++)hm[j][k]-=t*hm[i][k];}}
 for(let i=n-1;i>=0;i--){for(let j=i+1;j<n;j++)b[i]-=hm[i][j]*b[j];b[i]/=hm[i][i];}
 let hit=false;for(let f of [1,.5,.25,.125,.0625]){let z=x.map((p,i)=>p+f*b[i]);try{const w=evalChart(z,true),rz=target(w),vv=sum(rz);if(vv<loss*(1-1e-9)){x=z;v=w;r=rz;loss=vv;log.push([l,w.peak,w.rms,w.mark,w.minSlope]);hit=true;break;}}catch(e){}}damp=hit?Math.max(.0003,damp*.7):damp*5;if(damp>40)break;
 }return {x,log,v:evalChart(x)};}
module.exports={compile,fit};
