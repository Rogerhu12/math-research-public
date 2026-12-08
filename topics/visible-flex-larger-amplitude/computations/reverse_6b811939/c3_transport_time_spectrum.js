'use strict';
const {FFT}=require('./r389_receiver_core');
const Field=require('./c3_marked_cartesian_collocation');
const Phase=require('./c3_direct_geometric_phase');
const Movie=require('./c3_coherent_transport_movie');
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const spin=v=>[-v[1],v[0],0];
const plus=(a,b,f=1)=>a.map((u,i)=>u+f*b[i]);
const zero=()=>Array.from({length:6},()=>[0,0,0]);
function accum(a,J,x){for(let i=0;i<6;i++)for(let k=0;k<3;k++)a[i][k]+=x*J[i][k];}
function whiten(t,E,F,G){const [e,f,g]=t,d=e*g-f*f,a=E/e;
 return [a,(F-f*a)/Math.sqrt(d),(e*G-2*f*F+f*f*a)/d];}
function norm(m){return Math.abs((m[0]+m[2])/2)+Math.hypot((m[0]-m[2])/2,m[1]);}
function site(b,geom,o,x,s,p){
 const {K,J,M,lambda}=o,{a,b:B,na,nb}=Movie.parts(J,K,M),clock=Phase.clock(geom,s),A=zero();
 for(const [i,V] of Field.col(s,p,0,b.L,b.mark,K,a))accum(A,V,x[i]);
 const Bf=Array.from({length:M},()=>[zero(),zero()]);
 for(const [i,V] of Field.col(s,p,0,b.L,b.mark,K,B)){const even=!!B[i][3]===(B[i][1]===2);for(let l=0;l<M;l++)accum(Bf[l][+even],V,x[na+l*nb+i]);}
 const ref=clock.at(p).v,refJet=[ref.X,ref.U,ref.V,ref.ss,ref.sp,ref.pp].map((v,i)=>plus(v,A[i])),target=Movie.form(refJet);
 return function at(h){const v=clock.at(p+h).v,t=(lambda-1)*h;
 const U=[v.U,v.V].map(vec=>Movie.rot(vec,-h)),Ud=[v.sp,v.pp].map((vec,i)=>plus(Movie.rot(vec,-h),spin(U[i]),-1));
 for(let i=0;i<2;i++){const a=Movie.rot(A[1+i],t);U[i]=plus(U[i],a);Ud[i]=plus(Ud[i],spin(a),lambda-1);}
 for(let l=1;l<=M;l++){const c=Math.cos(3*l*h),sn=Math.sin(3*l*h);
 for(let i=0;i<2;i++){const odd=Bf[l-1][0][1+i],even=Bf[l-1][1][1+i];
 U[i]=plus(plus(U[i],odd,sn),even,1-c);Ud[i]=plus(plus(Ud[i],odd,3*l*c),even,3*l*sn);}}
 const [u,w]=U,[du,dw]=Ud,m=whiten(target,dot(u,u)-target[0],dot(u,w)-target[1],dot(w,w)-target[2]);
 const dh=whiten(target,2*dot(u,du),dot(u,dw)+dot(w,du),2*dot(w,dw));
 return {m,dh,gram:norm(m),rate:norm(dh)*Math.PI/3};};
}
// On an interior Fourier/Hermite cell the entries of the normalized Gram
// difference are finite trigonometric polynomials in h/2. The first and last
// mathematical cap cells require a separate tail estimate.
function scan(at,{keep=64,lambda,M=2,samples=2048,intervals=32}={}){
 if(!Number.isInteger(2*(lambda-1)))throw Error('rotation frequency must be a half-integer');
 const degree=2*Math.max(6*keep,Math.abs(2*(lambda-1)),6*M);
 if(samples<=2*degree||(samples&(samples-1)))throw Error('FFT aliasing');
 const f=new FFT(samples),rows=Array.from({length:3},()=>new Float64Array(samples));
 for(let i=0;i<samples;i++){const {m}=at(4*Math.PI*i/samples);for(let j=0;j<3;j++)rows[j][i]=m[j];}
 const coeffs=rows.map(r=>{const a=r.slice(),b=new Float64Array(samples);f.run(a,b,false);return [a.map(x=>x/samples),b.map(x=>x/samples)];});
 const modes=[];let tail=0,curv=0;
 for(let k=1;k<samples/2;k++){const magnitudes=coeffs.map(([a,b])=>Math.hypot(a[k],b[k])),amp=2*Math.hypot(magnitudes[0],Math.SQRT2*magnitudes[1],magnitudes[2]);if(k>degree)tail+=amp;else{curv+=amp*(k/2)**2;modes.push({k,amplitude:amp});}}
 let max=0,maxAt=0,maxRate=0,replay=0,fd=0;
 for(let j=0;j<=intervals;j++){const h=Math.PI*j/(3*intervals),v=at(h);if(v.gram>max){max=v.gram;maxAt=j/intervals;}maxRate=Math.max(maxRate,v.rate);
 const z=coeffs.map(([a,b])=>{let q=a[0];for(let k=1;k<=degree;k++)q+=2*(a[k]*Math.cos(k*h/2)-b[k]*Math.sin(k*h/2));return q;});replay=Math.max(replay,...z.map((v0,i)=>Math.abs(v0-v.m[i])));
 if(j%4===0){const e=1e-5,w=at(h+e),u=at(h-e);fd=Math.max(fd,...w.m.map((m,i)=>Math.abs((m-u.m[i])/(2*e)-v.dh[i])));}}
 const rem=curv*(Math.PI/(3*intervals))**2/8;
 return {degree,samples,intervals,max,maxAt,interpolationAllowance:rem,idealUpper:max+rem,
 initialRate:at(0).rate,endRate:at(Math.PI/3).rate,maxRate,roundoffTail:tail,fourierReplay:replay,fdRateError:fd,
 strongest:modes.sort((a,b)=>b.amplitude-a.amplitude).slice(0,10)};}
module.exports={site,scan};
