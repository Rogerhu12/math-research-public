import {I,U,add,sub,mul,div,sq,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {firstR,originalEdges,repeat} from './2026-12-08-e68bc6c3-R617-effective-matching.mjs';

const sum=(...x)=>x.map(I).reduce(add), prod=(...x)=>x.map(I).reduce(mul);
const rat=(x,y)=>div(I(x),I(y)), fourth=x=>sq(sq(I(x)));
const up=x=>toFloat(I(x))[1], lt=(x,y)=>{if(I(x)[1]>=I(y)[0])throw Error(up(x)+' >= '+up(y));};
const N=I(2n**72n), unit=I(2n**120n), L=170000;
const eps=rat(1,unit), small=rat(32n*(2n**72n),unit);
const jost=firstR(N,I('2e-15')), edge=originalEdges(N,scale(N,1,4)), repeated=repeat(edge,edge);
lt(jost,'.005123800');lt(repeated,'1.569e-15');
// In the cap products the intermediate D^-1 is kept, split at N/2.
// The other orientation may take its coarser full outer-column estimate.
const mixed=sum(prod('.817',2,'.002436',11274,rat(2,N)),
  prod(sq(I('.002436')),sum(1,rat(22548,N)),rat(2,N)),'1e-20');
const multi=sum(repeated,mixed);lt(multi,'1.187e-14');
const finite=prod(6,'1e6',sub(fourth(sum(1,small)),U));
const h=I('.00042'),x=div(h,I(2));
// Each coefficient difference is bounded by 4 eps m exp(4 eps m).
// Include both signs, and four normalized directional-symbol summands.
const head=rat(prod(32,eps,'1e12'),sq(sub(U,exp(prod(-1,x)))));
lt(head,'5.47e-16');
const stage=(r,v)=>sum(prod(sum(1,fourth(r)),v),'1e-12');
const comm=sum(finite,head,stage('2.01',jost),stage('1.015',prod('1.155','.002436')),stage(16,multi),'1e-12');
lt(comm,'.094559081');
const raw0=rat('8.760919',sub(U,rat('17.1',L)));
const raw=rat(raw0,sub(U,prod(raw0,comm)));
lt(raw,'51.091534');
const normalizedHead=sum('17.1',head);
const post=prod(raw,sum(1,rat(sum(normalizedHead,'2.23'),L)));
lt(post,'51.097344');
const conventional=prod(raw,fourth(sum(1,rat(unit,L))));
lt(conventional,'1.910e125');
// A 160-bit interval cannot represent eps^4 directly; scale the small
// term first and use (2^-120)^4 < 2^-120 independently.
const lift=I('1e30');
const C30=sum(prod('1.01','3.183e-8'),prod('3e7',eps,'2.663164e13'));
const F30=sum(prod('1.01','3.011e-17'),prod('3e7',eps,'2.578510e4'));
const cross=sum(prod('5.034e10','3.183e-38'),prod('231.464','8.629e21'));
const feedback=prod(rat(cross,lift),C30),drive30=sum(F30,prod(C30,'5.859e-8'));
lt(feedback,'3.281e-12');lt(drive30,'1.916e-15');
const coupled=rat(raw,sub(U,prod(raw,feedback)));
lt(coupled,'51.091535');lt(prod(coupled,drive30),'9.79e-14');
console.log(JSON.stringify(Object.fromEntries(Object.entries({
  jost,repeated,mixed,multi,head,finite,comm,raw0,raw,post,conventional,
  C30,F30,feedback,drive30,coupled,highResponseTimes1e30:prod(coupled,drive30)
}).map(([s,x])=>[s,up(x)]))));
