import {readFileSync,writeFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
const [base,out,sub='8',dataset,argumentMode='2']=process.argv.slice(2);
const h=base+'/2026-12-06-e68bc6c3-amplitude-smooth-turning-pair-';
const {createSmoothKernel}=await import(pathToFileURL(h+'kernel.mjs'));
const dat=JSON.parse(readFileSync(dataset||h+'18-seed.json','utf8')),N=dat.rows,ne=dat.cols;
const buf=Buffer.from(dat.payload,'base64'),Z=Array.from({length:N},()=>Array(ne).fill(0));
let off=0;
for(let j=0;j<ne;j++){let dv=0,v=0;for(let i=0;i<N;i++){let u=0,p=1,x;do{x=buf[off++];u+=(x&127)*p;p*=128;}while(x>=128);dv+=u%2?-(u+1)/2:u/2;v+=dv;Z[i][j]=v/dat.scale;}}
if(off!==buf.length)throw Error('invalid data stream');
const K=createSmoothKernel(+argumentMode),c=dat.c,n=c.n,R=K.mesh(dat.gamma,c).R,mat=K.basis(n,c.ma),eps=dat.eps;
let st=0,rows=[],rt=[];
for(let i=0;i<R.length;i++){
 const row=R[i],f=K.rowCalc(mat,R,Z,i,eps,false),at=t=>row.at(t);
 let cuts=Array.from({length:+sub+1},(_,j)=>j/+sub);
 for(let j=0;j<+sub;j++){let a=j/+sub,b=(j+1)/+sub,fa=at(a).k,fb=at(b).k;if(fa*fb<0){for(let m=0;m<48;m++){let x=(a+b)/2;if(at(x).k*fa>0)a=x;else b=x;}cuts.push((a+b)/2);}}
 cuts.sort((a,b)=>a-b);
 const refined=[cuts[0]];
 function subdiv(a,b,level) {
   const ka=at(a).k,kb=at(b).k,km=at((a+b)/2).k;
   const s=Math.max(.00008,Math.min(Math.abs(ka),Math.abs(kb),Math.abs(km))),
         v=Math.max(Math.abs(ka-kb),4*Math.abs(km-(ka+kb)/2));
   if(level<11 && Math.min(ka,kb,km)<0 && v>.05*s){
     const m=(a+b)/2;subdiv(a,m,level+1);subdiv(m,b,level+1);
   }else refined.push(b);
 }
 for(let j=1;j<cuts.length;j++)subdiv(cuts[j-1],cuts[j],0);
 cuts=refined;
 const arT=t=>t*(at(0).dt+4*at(t/2).dt+at(t).dt)/6;
 for(let j=0;j<cuts.length;j++){const t=cuts[j];if(j===cuts.length-1&&i<R.length-1)continue;
 const rr=at(t),y=K.hermiteSample(Z[i],Z[i+1],f.fl,f.fr,t).y,a0=K.meanOnly(mat,rr,y,eps);
 const k=Math.abs(rr.k)<1e-12?0:rr.k;
 if(k===0)rt.push(rows.length);
 rows.push([st+arT(t),k,rr.w,rr.u,a0,...y]);}
 st+=arT(1);
}
writeFileSync(out,JSON.stringify({n,eps,rt,rows}));
