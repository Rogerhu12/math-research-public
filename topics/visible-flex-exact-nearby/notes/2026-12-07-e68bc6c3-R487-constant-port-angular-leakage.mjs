import {I,U,add,sub,mul,div,scale,sq,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function constantPortPrices(){
 const par=[['south','.226','.001194127','.000021503','.00015940','.00000004298'],['north','.144','.000141040','.000018479','.00002863','.000000007719']];
 return par.map(([side,a,x,m,j0,jd])=>{a=I(a);x=I(x);m=I(m);j0=I(j0);jd=I(jd);
  const rel=div(mul(add(U,m),add(U,mul(I('1.013'),x))),sq(sub(U,mul(I('.000343201'),x)))),
   d=mul(a,rel),dc=mul(a,sub(rel,U)),F=scale(jd,1,3),upper=q=>toFloat(q)[1];
  return{side,Dfull:upper(d),Dnonconstant:upper(dc),full:upper(mul(d,add(j0,F))),nonconstant:upper(add(mul(dc,j0),mul(d,F)))};
 });
}