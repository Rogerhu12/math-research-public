import {readFileSync,openSync,readSync,closeSync} from 'node:fs';
import {join} from 'node:path';
import {writeFileSync} from 'node:fs';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {putPolarRows,priceMaterialBorderedInertia} from './2026-12-06-e68bc6c3-R487-low-schur-material-arrow-inertia.mjs';
const {I,as,add,sub,mul,div,neg,one,zero,two,upper}=pairedFieldPrimitives();
const area=process.argv[2];
if(process.argv[3]==='--grid'){
 const P=readVerifiedPhysicalCache(join(area,'physical-input.v8'),'089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb');
 const end=P.currentTimes.at(-1),anchor=P.currentTimes[P.current.anchor],cuts=[0,4.65,5.05,anchor,6,6.60,end],grid=[];
 for(let i=0;i+1<cuts.length;i++){
  const l=cuts[i],r=cuts[i+1],density=l>=4.65&&r<=6.6?2600:1450,n=Math.ceil((r-l)*density);
  for(let j=0;j<n;j++)grid.push(l+(r-l)*j/n);
 }
 grid.push(end);
 if(grid.length!==19602||grid.indexOf(anchor)<0)throw Error('changed radial grid');
 writeFileSync(join(area,'directional-head.json'),JSON.stringify({grid,anchor:grid.indexOf(anchor),state:P.stateSha256}));
 process.exit(0);
}
const head=JSON.parse(readFileSync(join(area,'directional-head.json'))),meta=JSON.parse(readFileSync(join(area,'moment-inertia.json')));
const grid=head.grid,m=meta.m,e=m+1,n=grid.length*e,w=2*e-1,span=w+1;
if(m!==15||grid.length!==19602||meta.cells!==19601||head.state!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203')throw Error('changed material grid');
function band(){
 const a=new Float64Array(n*span),error=new Float64Array(n);
 function put(i,j,v){
  if(i<j)return;
  const k=i*span+i-j,center=(v[0]+v[1])>>1n,value=Number(center)/2**128,old=a[k];a[k]+=value;
  const err=upper(v[1]-v[0])+(Math.abs(old)+Math.abs(value)+Math.abs(a[k]))*1e-15+1e-30;
  error[i]+=err;if(i!==j)error[j]+=err;
 }
 return {a,error,n,w,put};
}
const lo=band(),hi=band(),mass=band(),num=[new Float64Array(n),new Float64Array(n)],numerr=[new Float64Array(n),new Float64Array(n)];
function putColumn(col,i,v){
 const center=(v[0]+v[1])>>1n,value=Number(center)/2**128,old=num[col][i];num[col][i]+=value;
 numerr[col][i]+=upper(v[1]-v[0])+(Math.abs(old)+Math.abs(value)+Math.abs(num[col][i]))*1e-15+1e-31;
}
const unit=Array.from({length:e},(_,j)=>I(j?'.5':'1')),omega=Array.from({length:e},(_,j)=>I(1+9*j*j));
const fd=openSync(join(area,'certified-moments.bin'),'r'),arr=new Float64Array(meta.columnsPerElement),buf=Buffer.from(arr.buffer);
const hal=v=>div(v,two),quarter=v=>div(v,I(4)),minH=Math.min(...grid.slice(1).map((v,i)=>v-grid[i])),m0=minH*(1-1e-13)/12;
for(let c=0;c+1<grid.length;c++){
 let read=0;while(read<buf.length){const h=readSync(fd,buf,read,buf.length-read,null);if(h<=0)throw Error('short element stream');read+=h;}
 const vals=Array.from(arr,as),size=e*e,ss=vals.slice(0,size),sa=vals.slice(size,2*size),aa=vals.slice(2*size,3*size);
 const direct=vals.slice(3*size,3*size+2*e),bubble=vals.slice(3*size+2*e,3*size+4*e),p=vals.slice(3*size+4*e);
 const h=sub(as(grid[c+1]),as(grid[c])),iv=div(one,h),left=c*e,right=left+e;
 for(let i=0;i<e;i++){
  const ui=unit[i],wi=mul(omega[i],ui),di=mul(ui,iv),vi=mul(wi,h),d0=div(vi,I(3)),d1=div(vi,I(6));
  mass.put(left+i,left+i,add(di,d0));mass.put(right+i,right+i,add(di,d0));mass.put(right+i,left+i,sub(d1,di));
  for(let k=0;k<2;k++){
   const flux=p[2*i+k],value=hal(mul(h,p[2*e+2*i+k]));
   putColumn(k,left+i,sub(value,flux));putColumn(k,right+i,add(value,flux));
  }
  for(let j=0;j<e;j++){
   const ij=i*e+j,ji=j*e+i,d=mul(ss[ij],iv),a=quarter(mul(h,aa[ij])),even=hal(add(sa[ij],sa[ji])),odd=hal(sub(sa[ji],sa[ij]));
   const diag=neg(add(d,a)),ll=add(diag,even),rr=sub(diag,even),rl=add(sub(d,a),odd);
   function write(mat,sg,bound){
    let dd=zero,dc=zero;
    if(i===j){
     const dir=mul(di,bound?add(direct[i],bubble[i]):direct[i]),val=quarter(mul(vi,bound?add(direct[e+i],bubble[e+i]):direct[e+i]));
     dd=add(dir,val);dc=sub(val,dir);if(sg<0){dd=neg(dd);dc=neg(dc);}
    }
    mat.put(left+i,left+j,add(ll,dd));mat.put(right+i,right+j,add(rr,dd));mat.put(right+i,left+j,add(rl,dc));
   }
   write(lo,-1,true);write(hi,1,false);
  }
 }
 if(c%4000===3999)console.log('signed elements assembled',c+1);
}
if(readSync(fd,buf,0,1,null)!==0)throw Error('excess element rows');closeSync(fd);
const sys={lo,hi,mass,n,e,minH},gauges=putPolarRows(sys,head.anchor);
const forces={num,price:numerr.map((v,i)=>{let sq=0;for(const x of v)sq+=x*x;const round=Math.sqrt(sq/m0)*(1+1e-8)+1e-22;return {total:meta.completeSourceError[i]+round,round};})};
console.log('SIGNED_SCHUR_SOURCE '+JSON.stringify({forces:forces.price,massLower:m0,exteriorCaps:'two actual R512 raw graphs'}));
const scales={params:[1/16,1],gauges:[1,1],auditRows:true};
let best=0;
for(const shift of [.00044,.00056,.00060,.00038,.00032,.00027,.00019,.00012,.000070,.000040,.000020,.00085,.00158,.00182,.00225,.00320,.00360,.00445,.00470,.0055,.006]){
 for(const young of [Math.min(.000035,shift/12),Math.min(.000006,shift/25)]){
  const result=priceMaterialBorderedInertia(sys,forces,gauges,scales,shift,young);
  console.log('SIGNED_MOMENT_INERTIA '+JSON.stringify(result));
  best=Math.max(best,result.certifiedPhysicalH1Gap||0);
  if(best>.00048)break;
 }
 if(best>.00048)break;
}
