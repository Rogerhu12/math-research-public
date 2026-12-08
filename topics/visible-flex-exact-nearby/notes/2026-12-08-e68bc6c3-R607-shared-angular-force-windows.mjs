import {readFileSync,writeFileSync,unlinkSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const eps=2**-48,tiny=1e-285;
const up=x=>x*(1+eps)+tiny,lo=x=>x*(1-eps)-tiny;
const pos=(a,b)=>up(a+b),times=(a,b)=>up(a*b),rat=(a,b)=>up(a/b);
function binSum(a){let s=0;for(const x of a)s=pos(s,x);return s;}
function convolution(a,b){const out=Array(10).fill(0);for(let i=0;i<10;i++)for(let j=0;j<10;j++){const n=Math.min(9,i+j);out[n]=pos(out[n],times(a[i],b[j]));}return out;}
function ratioPower(a,p0,frac){
 const u=a.map((x,i)=>i?rat(x,p0):0),q=binSum(u);
 if(q>=.80)return null;
 const result=Array(10).fill(0);let power=result.slice();power[0]=1;let factor=1;
 for(let l=0;l<=8;l++){for(let n=0;n<10;n++)result[n]=pos(result[n],times(factor,power[n]));
  power=convolution(power,u);factor=times(factor,rat(l+frac,l+1));}
 const scale=frac===1?rat(1,p0):rat(1,lo(p0*Math.sqrt(p0)));
 result[9]=pos(result[9],rat(times(factor,binSum(power)),lo(1-1.05*q)));
 return result.map(x=>times(x,scale));
}
function angleData(){
 const {I,U,exp,log,add,sub,div,mul,scale,toFloat}=A;
 const q=exp(I('-92.16')),a=I('1.122'),inv=div(U,a);
 const sum=div(scale(add(div(exp(scale(log(a),708)),sub(U,inv)),scale(exp(scale(log(a),307)),308)),6),sub(U,q));
 const gram=add(U,mul(q,sum));
 if(gram[1]>=I('1.002')[0])throw Error('angular quadrature Gram');
 const rates=['0','.015','.03','.045','.06','.07'].map(x=>{
   const X=I(x),u=exp(X),y=log(div(sub(u,I('.43')),sub(U,mul(I('.43'),u))));
   if(y[1]>=I('.18')[0])throw Error('outside original complex scalar strip');
   const yy=[];for(let j=0;j<=256;j++)yy.push(up(toFloat(exp(scale(y,j)))[1]));
   return {x,yy,decay:Object.fromEntries([47,129,257].map(j=>[j,up(toFloat(exp(scale(X,-j)))[1])]))};
 });
 rates.push({x:'y045',yy:Array.from({length:257},(_,j)=>up(toFloat(exp(scale(I('.045'),j)))[1]))});
 return {gram:toFloat(gram)[1],rates};
}
const grid=angleData(),q136=2**-136;
function modeNorm(a,rate){
 if(a.degree>=rate.yy.length)throw Error('uncovered angular degree '+a.degree);
 const d=Array(10).fill(0);
 for(let t=0;t<a.rows.length;t++){const row=a.rows[t],p=Math.min(9,t);
  for(let j=0;j<row.length;j++){const v=row[j];if(v)d[p]=pos(d[p],times(up(Number(v<0n?-v:v)*q136),rate.yy[Math.abs(j-a.m)]));}}
 return d;
}
function finiteTimeModel(F,W,wi){
 const err=a=>up(Number(a.err)*q136),fe=err(F),we=err(W),ii=err(wi);
 const denomReal=lo(.567-we),denI=lo(1/1.726**2-ii);
 if(!(denomReal>.56&&denI>.33))throw Error('physical real denominator');
 const inv32=rat(1,lo(denomReal*Math.sqrt(denomReal))),fhi=pos(1.885e-9,fe);
 const real=pos(times(fe,rat(inv32,denI)),times(times(fhi,rat(inv32,denI)),pos(rat(ii,denI),rat(times(1.5,we),denomReal))));
 const rows=grid.rates.map(r=>{
   const cf=modeNorm(F,r),cw=modeNorm(W,r),ci=modeNorm(wi,r);
   // At normalized material time zero the actual W is in the known R567 half-plane.
   const w0=lo(.37684-times(we,r.yy[W.degree]));
   if(w0<.25)return [r.x,null,null];
   const c=ratioPower(cw,w0,1.5),d=ratioPower(ci,denI,1);
   if(!c||!d)return [r.x,null,null];
   const v=convolution(convolution(cf,c),d);return [r.x,v[9],binSum(v)];
 });
 return {real,fe,we,ii,rows};
}
// Match only the coefficients through time degree eight. Unmeasured time and angular tails stay separate.
const mag=p=>binSum(Array.from(p,Math.abs));
function sampleFee(a,geo,scalar=false){
 let e=0;
 for(let p=0;p<=Math.min(8,a.t);p++)for(let j=0;j<=a.m;j++){
  const q=a.rows[p][a.m+j]+(j?a.rows[p][a.m-j]:0n),y=up(Math.abs(Number(q))*q136);
  const rel=(scalar?0:geo.ce[j])+(scalar?12:2*a.m+24)*2**-52;
  e=pos(e,times(y,rel));if(!scalar&&y<1.02e-26)e=pos(e,y);
 }return e;
}
function lowProduct(a,b){
 const out=Array(9).fill(0);
 for(let i=0;i<9;i++)for(let j=0;j<9-i;j++)out[i+j]+=a[i]*b[j];
 return out;
}
function inverseFee(q,y,fee,twice){
 const nq=mag(q),ny=mag(y),power=twice?lowProduct(y,y):y,nyp=twice?times(ny,ny):ny;
 const residual=lowProduct(q,power);residual[0]-=1;
 const d=pos(mag(residual),pos(times(fee,nyp),times(4e-14,pos(1,times(nq,nyp)))));
 if(!(d<.01&&q[0]>0&&y[0]>0))throw Error('truncated inverse residue');
 return rat(d,lo(1-d));
}
export function consumeShared(o){
 const {F,W,wi,B,vF,vW,wsq,wic,N,half,geo,physical,weights,stored,l,r,id,stage}=o;
 const check=[0,49,307],centers=check.map(()=>new Float64Array(9));
 let common2=0,select2=0,pol=0,w0=0,max=0;
 const sf=sampleFee(F,geo),sw=sampleFee(W,geo),si=sampleFee(wi,geo,true),iw=inverseFee(wic.c,wsq.c,si,false);
 for(let z=0;z<N;z++){
  const w=(1-.43*.43)/(1+.43*.43+2*.43*geo.C[1][z])/((z===0||z===half)?2*half:half);
  const pt=s=>B.make(s.powers.map(q=>q[z]),s.error),inv=B.sqrtInverse(pt(vW));
  const f=B.multiply(pt(vF),B.multiply(wsq,B.multiply(inv,B.multiply(inv,inv))));
  const fc=mag(f.c),iy=inverseFee(pt(vW).c,inv.c,sw,true);
  const gain=times(mag(wsq.c),times(mag(inv.c),times(mag(inv.c),mag(inv.c))));
  const mult=pos(2e-13,times(5,pos(iw,iy)));
  const e=times(gain,pos(times(sf,pos(1,mult)),times(mag(pt(vF).c),mult)));
  select2=pos(select2,times(w,times(e,e)));
  common2=pos(common2,times(w,times(f.e,f.e)));pol=pos(pol,times(w,fc));w0=pos(w0,w);max=Math.max(max,f.e);
  for(let h=0;h<check.length;h++){const c=weights[z][check[h]][0];for(let p=0;p<=8;p++)centers[h][p]+=c*f.c[p];}
 }
 for(let h=0;h<check.length;h++)for(let p=0;p<=8;p++){if(centers[h][p]!==stored[10*check[h]+p])throw Error('retained center identity at '+[l,r,stage,check[h],p,centers[h][p],stored[10*check[h]+p]]);}
 // 2^-53 is the operation rounding unit, including subnormals under the final tail.
 const massFee=up((.86*geo.ce[1]+40*2**-53)/.32489+12*2**-53),angleFee=up(Math.hypot(physical.ce[1],physical.se[1])+12*2**-53);
 const perOrder=[];
 for(let j=47;j<=354;j++){
   const z=times(j,angleFee),c=rat(z,lo(1-z)),weight=pos(c,times(massFee,pos(1,c)));
   perOrder.push(pos(times(pol,pos(weight,times(3e-13,pos(1,weight)))),2.001e-27));
 }
 const common=x=>times(grid.gram,times(x,pos(1,massFee))), old=Array.from({length:308},(_,i)=>stored[10*i+9]);
 const norm=q=>up(Math.sqrt(binSum(q.map((x,j)=>rat(times(2,times(x,x)),1+9*(j+47)**2)))));
 const root=x=>up(Math.sqrt(x)),ac=finiteTimeModel(F,W,wi),den=lo(Math.sqrt(1+9*47**2));
 const y=ac.rows.find(q=>q[0]==='y045'),mx=y?.[2];
 if(!(mx>=0&&Number.isFinite(mx)))throw Error('no finite contour for projected alias');
 const analyticBands=[[47,128],[129,256],[257,354]].map(([j,k])=>{
  const b=ac.rows.filter(r=>r[0]!=='y045'&&r[1]!=null).map(([x,v])=>times(1.415,times(v,grid.rates.find(r=>r.x===x).decay[j])));
  return [j,k,Math.min(...b)];
 });
 // Same real error is charged once across *all* angular orders.
 const tail=up(Math.sqrt(binSum(analyticBands.map(([j,k,v])=>rat(times(v,v),1+9*j*j)))));
 const refined=pos(rat(pos(ac.real,root(common(select2))),den),pos(tail,norm(perOrder.map(x=>pos(x,times(1e-20,mx))))));
 return {l,r,id,stage,common2:common(common2),selection2:common(select2),pol,w0,max,massFee,angleFee,correction:perOrder,angularTime:ac,analyticBands,
  physicalH1:[norm(old),pos(rat(root(common(common2)),den),norm(perOrder)),refined]};
}
function pinned(name,sha){
 const b=readFileSync(new URL(name,import.meta.url)),digest=createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
 if(digest!==sha)throw Error('different source '+name);return b.toString();
}
async function main(){
 const [cache,coarse,final,output,part,extent]=process.argv.slice(2);
 if(![0,2].includes(Number(part))||extent!=='pilot')throw Error('original two pilot shards required');
 const raw=pinned('./2026-12-07-e68bc6c3-R570-packed-force-stream.mjs','f9aa4ae5b1e2c408d8a0dbcfbafa5d8ded126778');
 const high=pinned('./2026-12-08-e68bc6c3-R596-high-material-forcing.mjs','6a7439a0d13c50b7fb666a6bfb7be3b3306199fe');
 const first=high.indexOf('s=s.slice(0,first)+`'),last=high.indexOf('`+s.slice(last);',first);
 const insert=high.slice(first+'s=s.slice(0,first)+`'.length,last);
 if(first<0||last<=first)throw Error('missing fixed angular design');
 for(const stage of ['parent','refined']){
   let s=raw;
   const start=s.indexOf('const [cache,dir'),stop=s.indexOf('const balanced=',start);
   const pre=`import {consumeShared} from '${import.meta.url}';\nconst cache=${JSON.stringify(cache)},shard=${Number(part)},count=16,high=false,oldDir=${JSON.stringify(stage==='refined'?coarse:null)},stage='${stage}';
   const targetDir=${JSON.stringify(final)},dir=${JSON.stringify(output)},key=(l,r)=>l+'|'+r;
   const prior=JSON.parse(readFileSync(join(targetDir,'force-'+shard+'.json'))),buf=readFileSync(join(targetDir,'force-'+shard+'.bin'));
   if(buf.length!==prior.length*308*10*8)throw Error('target stream dimensions');
   const packed=new Float64Array(buf.buffer,buf.byteOffset,buf.length/8),scope=shard===0?[3.67144,3.73733]:[7.23763,7.42932];
   const wanted=new Map(prior.map((e,i)=>[key(e[0],e[1]),i]).filter(([,i])=>prior[i][0]<scope[1]&&scope[0]<prior[i][1]));
   const rows=[];\n`;
   s=s.slice(0,start)+pre+s.slice(stop);
   s=s.replace('half=512,E=high?22:25','half=1024,E=308').replaceAll('4e-13','1e-12');
   s=s.replace("readFileSync(join(oldDir,'packed-'+shard+n))","readFileSync(join(oldDir,'force-'+shard+n))")
       .replace('const target=1.5e-17','const target=6e-18').replace('e*e/((j?.5:1)*(1+9*j*j))','2*e*e/(1+9*(j+47)**2)').replace('Math.min(5,Math.max(0,Math.ceil(Math.log2(Math.sqrt(price)/target)/7)))','Math.min(4,Math.max(0,Math.ceil(Math.log2(Math.sqrt(price)/target)/7)))');
   const q=s.indexOf(',pr=physicalGalerkinWeights('),z=s.indexOf(',a=fromFloat(state.warp)',q);
   s=s.slice(0,q)+insert+s.slice(z);
   s=s.replace(",fd=openSync(join(dir,tag+shard+'.bin'),'w'),head=[]",",head=[]");
   const q0=s.indexOf('   if(!b.depth){'),z0=s.indexOf('   b.seen=true;\n  }else',q0);
   if(q0<0||z0<q0)throw Error('missing retained rule');
   s=s.slice(0,q0)+'   if(!b.depth)return;\n'+s.slice(z0);
   s=s.replace('  computed++;',"  const id=wanted.get(key(l,r));if(id===undefined)return;computed++;");
   const q1=s.indexOf('  for(let v=0;v<N;v++){const a=B.sqrtInverse(');
   if(q1<0)throw Error('missing true force samples');
   s=s.slice(0,q1)+`  rows.push(consumeShared({F:M.F,W:M.W,wi,B,vF:F,vW:W,wsq,wic,N,half,geo,physical,weights,stored:packed.subarray(id*3080,(id+1)*3080),id,l,r,stage}));
 });}finally{}
 writeFileSync(join(dir,'shared-'+shard+'-'+stage+'.json'),JSON.stringify(rows));\n`;
   const tmp=new URL('.r607-shared-'+process.pid+'-'+stage+'.mjs',import.meta.url);
   writeFileSync(tmp,s);try{await import(tmp.href);}finally{unlinkSync(tmp);}
 }
 const finalRows=JSON.parse(readFileSync(join(final,'force-'+part+'.json')));
 const scope=+part===0?[3.67144,3.73733]:[7.23763,7.42932],expected=finalRows.filter(x=>x[0]<scope[1]&&scope[0]<x[1]).length;
 const got=['parent','refined'].flatMap(stage=>JSON.parse(readFileSync(join(output,'shared-'+part+'-'+stage+'.json'))));
 if(!expected||got.length!==expected||new Set(got.map(v=>v.id)).size!==expected)throw Error('incomplete retained cell coverage '+[got.length,expected]);
 const sq=[0,1,2,3].map(k=>up(Math.sqrt(binSum(got.map(q=>{const n=k===3?Math.min(...q.physicalH1):q.physicalH1[k];return times(up(q.r-q.l),times(n,n));})))));
 console.log('R607_SHARED_FORCE_PILOT',JSON.stringify({part,expected,gram:grid.gram,physicalH1:sq,first:got[0],maxCommon:Math.max(...got.map(q=>q.common2)),maxTrueModel:Math.max(...got.map(q=>q.angularTime.real))},(k,v)=>k==='correction'?undefined:v));
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href) main().catch(e=>{console.error(e);process.exitCode=1;});
