#!/usr/bin/env node
/* Fixed dyadic Fourier/quintic scalar input, independent of any period solve.
 * Numerical metric observer and Fourier arithmetic: no interval certificate. */
import {readFileSync,writeFileSync} from 'node:fs';
export function decodeFrozenTrial(input) {
 if(input.nodes)return input;
 const alphabet='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/',map=new Int16Array(128).fill(-1);
 for(let i=0;i<64;i++)map[alphabet.charCodeAt(i)]=i;
 const bytes=new Uint8Array(input.nodeCount*3*(input.angularDegree+1)*8);let pos=0,acc=0,bits=0;
 for(const c of input.payload){const n=c.charCodeAt(0),v=n<128?map[n]:-1;if(v<0)continue;acc=acc*64+v;bits+=6;if(bits>=8){bits-=8;bytes[pos++]=Math.floor(acc/2**bits)&255;acc%=2**bits;}}
 if(pos!==bytes.length)throw Error('frozen trial length');
 const view=new DataView(bytes.buffer),nodes=[];let at=0;
 for(let i=0;i<input.nodeCount;i++){const row=[];for(let d=0;d<3;d++){const coeff=[];for(let j=0;j<=input.angularDegree;j++){coeff.push(view.getFloat64(at,true));at+=8;}row.push(coeff);}nodes.push(row);}
 return {...input,nodes};
}
export function makeFrozenScalarTrial(K,input) {
 const data=decodeFrozenTrial(input),{R}=K.mesh(data.gamma,data.c),mode=data.mode,n=data.angularDegree;
 if(R.length!==data.lengths.length||data.nodes.length!==R.length+1)throw Error('frozen metric identity');
 const polys=R.map((_,i)=>Array.from({length:n+1},(_,j)=>{
  const h=data.lengths[i],a=data.nodes[i],b=data.nodes[i+1],y=a[0][j],d=h*a[1][j],dd=h*h*a[2][j];
  const D=b[0][j]-y-d-dd/2,E=h*b[1][j]-d-dd,G=h*h*b[2][j]-dd;
  return [y,d,dd/2,10*D-4*E+G/2,-15*D+7*E-G,6*D-3*E+G/2];
 }));
 function coefficients(i,t){const h=data.lengths[i];return polys[i].map(a=>[
 a[0]+t*(a[1]+t*(a[2]+t*(a[3]+t*(a[4]+t*a[5])))),
 (a[1]+t*(2*a[2]+t*(3*a[3]+t*(4*a[4]+t*5*a[5]))))/h,
 (2*a[2]+t*(6*a[3]+t*(12*a[4]+t*20*a[5])))/(h*h)]);}
 function evaluateJets(row,cf,theta){
  let v=data.constant,vt=0,vtt=0,va=0,vaa=0,vta=0;
  for(let j=0;j<=n;j++){const [a,d,dd]=cf[j],m=mode*j,co=Math.cos(m*theta),si=Math.sin(m*theta);v+=a*co;vt+=d*co;vtt+=dd*co;va-=m*a*si;vaa-=m*m*a*co;vta-=m*d*si;}
  const {w,u,k}=row,w2=w*w,bs=(vtt-u*vt)/w2-1,bc=(vaa+u*vt)/w2-1,bm=(vta-u*va)/w2,W=2*v-(vt*vt+va*va)/w2;
  const F=bs*bc-bm*bm-k*W/w2,V=W>0?2*k/(w2*W**1.5)+3*F/W**2.5:NaN;
  const H=Math.sqrt(W),Qopt=w*Math.abs(bc)/H,Popt=Qopt*bm/bc,G=w**4*H*bc*V;
  return {v,vt,vtt,va,vaa,vta,W,Bss:bs,Btt:bc,Bst:bm,F,N:F/W**1.5,V,Qopt,Popt,H,G};
 }
 function at(i,t,theta){return evaluateJets(R[i].at(t),coefficients(i,t),theta);}
 function circle(i,t,angles=128){const cf=coefficients(i,t),row=R[i].at(t),fields=[];for(let j=0;j<angles;j++)fields.push(evaluateJets(row,cf,2*Math.PI*j/(mode*angles)));return {i,t,...row,dt:row.dt,fields};}
 function residualFourier(i,t){
  const deg=2*n,angles=2*deg+1,values=circle(i,t,angles).fields,coef={F:[],W:[],Btt:[]};
  for(const key of Object.keys(coef))for(let m=0;m<=deg;m++){let a=0;for(let j=0;j<angles;j++)a+=values[j][key]*Math.cos(2*Math.PI*m*j/angles);coef[key].push(a*(m?2:1)/angles);}
  return {F:coef.F,W:coef.W,Btt:coef.Btt,
   l1F:coef.F.reduce((s,v)=>s+Math.abs(v),0),minW:coef.W[0]-coef.W.slice(1).reduce((s,v)=>s+Math.abs(v),0),
   minAbsBtt:Math.abs(coef.Btt[0])-coef.Btt.slice(1).reduce((s,v)=>s+Math.abs(v),0)};
 }
 return {data,polys,coefficients,at,circle,residualFourier,panels:R.length};
}

if(process.argv[1]&&new URL(import.meta.url).pathname===process.argv[1]){
 const seed=JSON.parse(readFileSync(process.argv[2],'utf8'));
 const kernel=readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-smooth-turning-pair-kernel.mjs',import.meta.url),'utf8').replace(/export /g,'');
 const K=new Function(kernel+';return createSmoothKernel;')()(seed.mode),T=makeFrozenScalarTrial(K,seed);
 const lines=[];for(let i=0;i<T.panels;i++)for(const t of [.25,.5,.75]){
  const r=T.residualFourier(i,t);lines.push({i,t,l1F:r.l1F,minW:r.minW,minAbsBtt:r.minAbsBtt});
 }
 const report={schema:'full-angular-polynomial-residual-observation-v1',status:'floating arithmetic; radial positions sampled',cells:lines};
 if(process.argv[3])writeFileSync(process.argv[3],JSON.stringify(report)+'\n');
 process.stdout.write(JSON.stringify({maxL1F:Math.max(...lines.map(x=>x.l1F)),minW:Math.min(...lines.map(x=>x.minW)),minAbsBtt:Math.min(...lines.map(x=>x.minAbsBtt))})+'\n');
}
