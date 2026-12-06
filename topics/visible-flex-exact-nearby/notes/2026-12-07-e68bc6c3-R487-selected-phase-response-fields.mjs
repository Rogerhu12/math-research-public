import {readFileSync} from 'node:fs';
import {join} from 'node:path';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {cubicElementPrimitives} from './2026-12-06-e68bc6c3-amplitude-physical-cubic-cell-models.mjs';
const {ONE,I,as,absTop,add,mul,div,sub,scalar,zero,one,max}=pairedFieldPrimitives(),{compose,cosinePacket}=cubicElementPrimitives();
const sym=e=>[-e,e],range=p=>add(p[0],sym(p.slice(1).reduce((a,b)=>a+absTop(b),0n))),hull=(a,b)=>[a[0]<b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
export function selectedResponseFields(dir){
 const choices=[3,7].map(m=>{
  const setup=JSON.parse(readFileSync(join(dir,'phase-quintic-'+m+'.json'),'utf8')),
   buffer=readFileSync(join(dir,'phase-quintic-'+m+'.bin')),n=setup.grid.length-1,grid=setup.grid.map(x=>as(x)[0]),eta=as(setup.eta),cols=(m+1)*14;
  if(buffer.length!==n*cols*8)throw Error('bad response extent');
  const get=(i,j,k,r)=>as(buffer.readDoubleLE(8*(i*cols+j*14+7*k+r)));
  let total=0n;
  for(let i=0;i<n;i++){let s=0n;for(let j=0;j<=m;j++)for(let k=0;k<2;k++){let v=0n;for(let r=0;r<7;r++)v+=absTop(get(i,j,k,r));s+=BigInt(k?1:1+3*j)*v;}total=max(total,s);}
  function at(t){let a=0,b=n;while(a+1<b){const x=(a+b)>>1;if(grid[x]<=t)a=x;else b=x;}return a;}
  function fields(T,ob,basis){
   const clock=ob.q.clock, t=range(clock.tau),lo=at(t[0]),hi=at(t[1]), maps=[];
   for(let i=lo;i<=hi;i++){
    const l=[grid[i],grid[i]],r=[grid[i+1],grid[i+1]],x=clock.scaled(l,r);
    const xb=range(x),xn=[max(xb[0],-ONE),xb[1]<ONE?xb[1]:ONE];
    if(xn[0]<=xn[1])maps.push({i,x,xn});
   }
   if(!maps.length)throw Error('missed quintic panel');
   let z=T.constant(0),p=z,a=z;
   for(let j=0;j<=m;j++)for(let k=0;k<2;k++){let co;
    if(maps.length===1){
     const {i,x}=maps[0],v=Array.from({length:6},(_,l)=>get(i,j,k,l));
     co=cosinePacket(T,[compose(v,x)],get(i,j,k,6)[1]);
    }else{
     let val=null;for(const {i,xn} of maps){let u=get(i,j,k,5);for(let l=4;l>=0;l--)u=add(get(i,j,k,l),mul(u,xn));
      u=add(u,sym(get(i,j,k,6)[1]));val=val?hull(val,u):u;}
     co=cosinePacket(T,[[val]]);
    }
    if(k===0){z=T.add(z,T.multiply(co,basis.waves[j][0]));if(j)a=T.add(a,T.multiply(T.constant(-3*j),T.multiply(co,basis.waves[j][1])));}
    else p=T.add(p,T.multiply(co,basis.waves[j][0]));
   }
   return {z,p,a,eta};
  }
  return {fields,total:ONE+absTop(eta)+total};
 });
 const take=(T,o,basis)=>choices.map(v=>v.fields(T,o,basis));take.globalSize=j=>choices[j].total;return take;
}
