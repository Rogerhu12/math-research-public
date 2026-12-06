'use strict';
import {readFileSync} from 'node:fs';
function responses(input,M,outerCells,ringSteps,indices,iterations){
 const a0=1.1498119348148124,v0=.5670942281424102,A=3.2235272023,om=5.65,c=.03734375,nm=M+1;
 const rt=Math.sqrt(3)/6,C=[.5-rt,.5+rt],bc=[[.25,.25-rt],[.25+rt,.25]], xmax=5.5;
 function KK(y){const t=Math.min(1,Math.max(0,(y-.005)/.395)), sm=t**3*(10+t*(-15+6*t)),sp=30*t*t*(1-t)**2/.395;
   function pulse(z){if(z<-.07||z>3.3)return [0,0];const q=Math.sin(z),v=Math.cos(z);if(q<=-.05)return [0,0];if(q>=.05)return [q,v];const t=(q+.05)/.1;return [.1*t**4*(2.5+t*(t-3)),v*t**3*(10+t*(-15+6*t))];}
   let z=om*y,[h,dh]=z<=1.6?[Math.sin(z),Math.cos(z)]:pulse(z),[g,dg]=pulse(om*(y-c));
   return [.025*sm+2*h/om+A*g,.025*sp+2*dh+A*om*dg];}
 const radii=indices.map(j=>2**(-10-j)),xs=[0],split=.0021;
 function xAtY(y){
  const pts=[0,-.5384693101056831,.5384693101056831,-.906179845938664,.906179845938664],wg=[.5688888888888889,.4786286704993665,.4786286704993665,.2369268850561891,.2369268850561891];
  let x=0;for(let k=0;k<5;k++){const z=y*(pts[k]+1)/2;const a=a0+v0*z-a0*z**3/3-v0*z**4/6;x+=wg[k]*y/(2*a);}return x;}
 const near=Array.from(new Set([0,split,...radii.flatMap(r=>Array.from({length:6},(_,k)=>xAtY((1.05+.18*k)*r)))])).sort((a,b)=>a-b);
 for(let i=1;i<near.length;i++)for(let j=1;j<=ringSteps;j++)xs.push(near[i-1]+(near[i]-near[i-1])*j/ringSteps);
 for(let i=1;i<=outerCells;i++){const s=i/outerCells;xs.push(split+(xmax-split)*(.035*s+.965*s*s));}
 const N=xs.length-1,stages=[];let state=[a0,v0,0],xx=0;
 function vel(q){let [a,v,y]=q;return [v*a,-a*a*KK(y)[0],a];}
 function at(x){let count=Math.ceil((x-xx)/.001);
  if(count){const h=(x-xx)/count,plus=(q,f,k)=>q.map((z,l)=>z+k*f[l]);
   for(let j=0;j<count;j++){const d=vel(state),e=vel(plus(state,d,h/2)),f=vel(plus(state,e,h/2)),g=vel(plus(state,f,h));state=state.map((v,l)=>v+h*(d[l]+2*e[l]+2*f[l]+g[l])/6);}
  }xx=x;const [a,v,y]=state,[K,Kp]=KK(y),d0=y>.65?Math.sqrt(.025):Math.sqrt(1-v*v)/a;
  return {a,v,y,K,Kp,d0,d:K/d0**2};}
 for(let i=0;i<N;i++)for(let k=0;k<2;k++)stages.push(at(xs[i]+C[k]*(xs[i+1]-xs[i])));
 // Four arbitrary Gauss forcing components. Store each left-to-stage map,
 // left-to-next U map and the backward affine pole condition for that mode.
 function solve4(m){for(let k=0;k<4;k++){let p=k;for(let i=k+1;i<4;i++)if(Math.abs(m[i][k])>Math.abs(m[p][k]))p=i;
  [m[p],m[k]]=[m[k],m[p]];const d=m[k][k];for(let j=k;j<10;j++)m[k][j]/=d;
  for(let i=0;i<4;i++)if(i!==k){let q=m[i][k];for(let j=k;j<10;j++)m[i][j]-=q*m[k][j];}}
  return m.map(z=>z.slice(4));}
 const fac=new Float64Array(N*nm*36);
 for(let j=0;j<nm;j++){let next=2*j;
  for(let i=N-1;i>=0;i--){const h=xs[i+1]-xs[i],z=stages.slice(2*i,2*i+2),A=z.map(v=>[[-2*v.v,-v.d],[-((2*j)**2),-v.v*(v.d+1)]]);
   const rows=[];for(let k=0;k<2;k++)for(let l=0;l<2;l++){let row=[];for(let m=0;m<2;m++)for(let n=0;n<2;n++)row.push(+(k===m&&l===n)-h*bc[k][m]*A[m][l][n]);
    row.push(+(l===0),+(l===1));for(let m=0;m<2;m++)for(let n=0;n<2;n++)row.push(h*bc[k][m]*+(n===l));rows.push(row);}
   const G=solve4(rows),T=Array.from({length:2},(_,l)=>Array.from({length:6},(_,c)=>{let out=+(l===c);for(let k=0;k<2;k++)out+=h*(A[k][l][0]*G[2*k][c]+A[k][l][1]*G[2*k+1][c]+ +(c===2+2*k+l))/2;return out;}));
   let o=36*(j*N+i);for(let k=0;k<4;k++)fac.set(G[k],o+6*k);fac.set(T[0],o+24);
   const den=T[1][1]-next*T[0][1],ratio=(next*T[0][0]-T[1][0])/den;fac[o+30]=ratio;fac[o+31]=1/den;
   for(let k=0;k<4;k++)fac[o+32+k]=(next*T[0][k+2]-T[1][k+2])/den;next=ratio;
  }}
 let width=1;while(width<4*M+1)width*=2;
 const rev=new Int32Array(width);for(let i=1,t=0;i<width;i++){let b=width>>1;while(t&b){t^=b;b>>=1;}t^=b;rev[i]=t;}
 const co=Array.from({length:width/2},(_,k)=>Math.cos(2*Math.PI*k/width)),si=co.map((v,k)=>Math.sin(2*Math.PI*k/width));
 function fft(re,im,s){for(let i=1;i<width;i++){const j=rev[i];if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]];}}
 for(let n=2;n<=width;n*=2)for(let i=0;i<width;i+=n)for(let k=0;k<n/2;k++){let a=i+k,b=a+n/2,l=k*width/n,x=co[l]*re[b]-s*si[l]*im[b],y=s*si[l]*re[b]+co[l]*im[b];re[b]=re[a]-x;im[b]=im[a]-y;re[a]+=x;im[a]+=y;}}
 function packet(t,k){const s=Math.abs(t);if(s>=.45)return 0;let z=0;const bw=.18,bc=[1,5,10,10,5,1],fact=[24,6,2];
  for(let m=0;m<=5;m++)z+=(m%2?-1:1)*bc[m]*Math.max(0,.45-s-bw*m)**(4-k);
  return z/(fact[k]*bw**5)*(k===1&&t>0?-1:1);}
 function geom(r){
  const first=1.05*r,last=1.95*r;
  const base=y=>a0+v0*y-a0*y**3/3-v0*y**4/6;
  const integral=y=>{const end=Math.min(last,y);if(end<=first)return 0;
   const knots=[first,end];for(let k=1;k<5;k++){const z=first+.18*r*k;if(z<end)knots.push(z);}knots.sort((a,b)=>a-b);
   const pts=[0,-.5384693101056831,.5384693101056831,-.906179845938664,.906179845938664],wg=[.5688888888888889,.4786286704993665,.4786286704993665,.2369268850561891,.2369268850561891];
   let v=0;for(let i=1;i<knots.length;i++){let lo=knots[i-1],hi=knots[i],h=(hi-lo)/2,mid=(lo+hi)/2;for(let j=0;j<5;j++){const z=mid+pts[j]*h;v+=wg[j]*h*packet(z/r-1.5,0)/base(z)**2;}}return v;};
  const total=integral(last);return stages.map(z=>{const y=z.y,p=y/r-1.5,daAt=packet(p,0),dvAt=packet(p,1)/r,ddaAt=packet(p,2)/r**2;
   const dy=z.a*(y>=last?total:integral(y)),da=daAt+z.v*dy,dv=dvAt-z.a*z.K*dy,dK=-(ddaAt+z.K*daAt)/z.a+z.Kp*dy;
   const dd0=y>.65?0:z.d0*(-z.v*dv/(1-z.v*z.v)-da/z.a);
   return {dv,dd0,dd:(dK-2*z.d*z.d0*dd0)/z.d0**2};});}
 const Bg=[],Bs=[],Rs=[],Ubase=[],Vbase=[],Rbase=[],ans=[];
 function run(tangent){const sz=2*N*nm,F=new Float64Array(2*sz),U=new Float64Array(sz),V=new Float64Array(sz),Rt=new Float64Array(sz),root=new Float64Array(nm),shift=new Float64Array(N+1);
  const re=new Float64Array(width),im=new Float64Array(width);let polar=0,last=0;
  for(let it=0;it<iterations;it++){for(let j=0;j<nm;j++){shift[N]=j===0?polar/2:0;
    for(let i=N-1;i>=0;i--){const o=36*(j*N+i);let s=shift[i+1]*fac[o+31];for(let c=0;c<4;c++)s+=fac[o+32+c]*F[(4*i+c)*nm+j];shift[i]=s;}
    let u=!tangent&&j>0?input[j-1]/(2*j):0;
    for(let i=0;i<N;i++){const o=36*(j*N+i),v=fac[o+30]*u+shift[i];if(!i)root[j]=v;
     for(let k=0;k<5;k++){const p=o+6*k;let out=fac[p]*u+fac[p+1]*v;for(let l=0;l<4;l++)out+=fac[p+2+l]*F[(4*i+l)*nm+j];
      if(k===4)u=out;else (k%2?V:U)[(2*i+(k>>1))*nm+j]=out;}}}
   last=0;for(let i=0;i<2*N;i++){const z=stages[i],p=nm*i,t=tangent&&tangent[i];
    re.fill(0);im.fill(0);re[0]=V[p]+(t?0:z.d0);
    for(let j=1;j<nm;j++){const v=V[p+j],b=-2*j*U[p+j];re[j]=(v+b)/2;re[width-j]=(v-b)/2;}fft(re,im,1);
    if(!t&&it===iterations-1){Bg[i]=re.slice();Bs[i]=im.slice();Rs[i]=new Float64Array(width);}
    for(let j=0;j<width;j++){
     if(t){const C=Bg[i][j],B=Bs[i][j],v=C-z.d0;
      re[j]=(t.dd*v*v+2*z.d*v*re[j]+2*B*im[j]-Rs[i][j]*(re[j]+t.dd0))/C;}
     else {const C=re[j],B=im[j];re[j]=(z.d*(C-z.d0)**2+B*B)/C;if(it===iterations-1)Rs[i][j]=re[j];}im[j]=0;}
    fft(re,im,-1);
    for(let j=0;j<nm;j++){const k=p+j,h=(j?2:1)*re[j]/width;
     const f0=t?h-2*t.dv*Ubase[k]-t.dd*Vbase[k]:h, extra=t?t.dv*(Rbase[k]-(z.d+1)*Vbase[k]+2*z.v*Ubase[k]):0;
     const f1=z.v*f0+extra,i0=(2*i)*nm+j,i1=i0+nm;
     last=Math.max(last,Math.abs(f0-F[i0]),Math.abs(f1-F[i1]));F[i0]+=.55*(f0-F[i0]);F[i1]+=.55*(f1-F[i1]);
     Rt[k]+=.55*(h-Rt[k]);}if(i===2*N-1)polar=Rt[p];
   }}
  if(!tangent){for(let j=0;j<sz;j++){Ubase[j]=U[j];Vbase[j]=V[j];Rbase[j]=Rt[j];}}return {last,rows:Array.from(root).slice(1,17).map(v=>v/2)};}
 const base=run(null);for(const r of radii){const raw=run(geom(r));ans.push({r,raw:lastOnly(raw),signedUnit:raw.rows.map(v=>v*1e-6*r**4)});}return {M,outerCells,ringSteps,radialCells:N,iterations,base,atoms:ans};
 function lastOnly(s){return {last:s.last,rows:s.rows};}
}
const input=JSON.parse(readFileSync(new URL('../2026-12-05-a95a6ced-exact-384-mixed-cap-input.json',import.meta.url))).mixedNumerators.map(x=>Number(x)*2**-52);
const fine=process.argv[2]==='fine';console.log(JSON.stringify(fine?responses(input,64,240,5,[0,1,2,3],44):responses(input,32,150,3,[0,1,2,3],35)));
