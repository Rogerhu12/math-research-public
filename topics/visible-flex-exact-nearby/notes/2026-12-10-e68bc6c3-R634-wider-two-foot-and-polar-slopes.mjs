import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const bytes=readFileSync(new URL('./2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.mjs',import.meta.url));
if(createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')!=='0b50d19ea70e4daa4b8f4d50f8893e4470cf39bc')throw Error('R607 original complete port');
const old=bytes.toString();
const portSource=old.slice(old.indexOf('export function widerPort'),old.indexOf('function pinned',old.indexOf('export function widerPort'))).replace('export ','').replace("side?'.000281':'.000284'","shift").replace("rr=I('.000865')","rr=I('.00141')");
const result=(()=>{
const {I,U,Z,add,sub,mul,div,scale,sq,sqrt,exp,log,toFloat}=A;
const sum=(...v)=>v.map(I).reduce(add),pr=(...v)=>v.map(I).reduce(mul),d=(a,b)=>div(I(a),I(b)),pow=(x,n)=>exp(pr(n,log(I(x))));
const gates=[],lt=(name,x,y)=>{if(!(I(x)[1]<I(y)[0]))throw Error(name+' '+toFloat(I(x))[1]+' vs '+toFloat(I(y))[0]);gates.push([name,toFloat(I(x))[1],toFloat(I(y))[0]]);};
const a=I('.00065'),b=I('.00130'),width=I('.00141'),pi=I('3.141593');
const mreal=[I('.8103879867'),I('.9015611125')],Mreal=[I('1.529222600'),I('1.139416560')],Breal=[I('11.364'),I('3.364')];
function delta(side,r){const B=I(side?'1.057009':'8.248127'),z=exp(I('.0305')),y=pr(z,r);return sum(pr(z,y,B,pow(d('1.671',pr(B,'.00064893')),d(y,'.0032'))),pr(Mreal[side],sub(pow(d(width,sub(width,r)),'.0305'),U)));}
const da=delta(1,a),db=delta(1,b),lo=sub(mreal[1],db),hi=sum(Mreal[1],db),init=pr(a,sum(Mreal[1],da));
lt('opposite chart contains both real signs',pr(init,exp(I('.267336'))),pr(b,lo));
lt('intermediate physical tube',pr('2.353704',d(init,3),exp(I('.534672'))),'.00114');
const ang=sum('.134468',d(db,lo)),cos=sub(U,scale(sq(ang),1,2));
const mr=pr(d(exp(I('-.259')),pr('.919528',hi)),cos),Mr=d(exp(I('.259')),pr('.919527',lo)),eta=d(ang,cos);
lt('full lower real r','.62',mr);lt('full upper |r|',Mr,'1.84');lt('sector',eta,'.33');
const small=I('.0003'),h=I('.0008'),oldS=[I('1.044085'),I('10.693008')],coreMax=[45.003137,3.852408],hAbs=['.044352370','.037796969'],mu=['20.35','2.1964'],muTop=['20.539','2.274'],k2=['231.543857','95.719262'],k3=['86.250207','.000001'],hth=['.998182880','.157697888'],dh=['5.776442369','1.823234824'],qmin=['1.007003','.919527'],qmax=['1.007005','.919528'];let cores=[];
for(let e=0;e<2;e++){
 const c=I('.00072'),del=delta(e,c),m=sub(mreal[e],del),M=sum(Mreal[e],del),g=sub(exp(pr(h,hAbs[e])),U);
 const im=d(sum(d(g,m),d(del,sq(m))),qmin[e]),ray=sub(d(sub(U,scale(sq(d(del,m)),1,2)),pr(qmax[e],M)),d(g,pr(qmin[e],m))),abs=d(sum(1,g),pr(qmin[e],m));
 lt('collar continuation '+e,sum(a,pr(4,sqrt(I(30)),h,sqrt(h),im)),c);lt('collar real slope '+e,'.61',ray);lt('collar maximum '+e,abs,'1.603');
 const big=I('.00120'),dc=sub(big,c),varr=sum(delta(e,big),pr(Breal[e],dc));
 const BB=d(varr,dc),CC=d(pr(2,varr),sq(dc)),label=pr(5,d(sum(d(pr(M,CC),6),d(sq(BB),4)),sq(m)));
 const l=d(k2[e],pr(4,mu[e])),lp=sum(d(k3[e],pr(6,mu[e])),pr(2,sq(l)));
 const R=pr(d(pr(2,sqrt(I(30))),'.0805'),exp(pr(hAbs[e],h)),hth[e]);
 const b1=sum(l,hAbs[e],pr(R,h,sqrt(h))),K=exp(pr(b1,h)),L=pr('.4',K,b1),iv=d(1,sub(U,pr(L,h)));
 const point=sum(d(sum(lp,dh[e]),12),d(pr(K,sq(b1)),14),pr(d(5,16),sq(L),sum(3,pr(2,L,h)),sq(iv)),
  pr(R,sqrt(h),sum(d(5,32),d(pr(exp(pr('.4',R,sq(h),sqrt(h))),sq(iv)),8))),d(sq(l),4),d(lp,2),d(pr(hAbs[e],l),2),coreMax[e].toString());
 const inner=d(pr(4,sqrt(sqrt(small)),point),pr(ray,sqrt(I(mu[e])),sqrt(sqrt(I(mu[e])))));
 const outer=d(pr(oldS[e],'.718'),pr(ray,sqrt(sqrt(pr(mu[e],small)))));
 const pole=pr(sum(label,85),abs,d(4,5),sqrt(sqrt(I(muTop[e]))),h,sqrt(sqrt(h)));
 cores.push({m:toFloat(ray)[0],M:toFloat(abs)[1],label:toFloat(label)[1],total:sum(inner,outer,pole)});
}
const bare=d(sum('2345.452945','8755.014641'),mr),polex=pr('63325.055917',d(Mr,'1.603'),sq(d('.718',mr)));
const common=sum(pr(5,sum(bare,polex)),...cores.map(x=>x.total),d(pr('94.385','.376354'),mr),'.001');
const jcdf=I('.33'),v=exp(pr(pi,jcdf)),rr=sum(1,v),cosh=x=>d(sum(exp(x),exp(pr(-1,x))),2),ratio=pr(v,cosh(d(pr(pi,jcdf),2)),d(Mr,mr));
const sec=sqrt(d(sub(U,d(jcdf,sqrt(sum(1,sq(jcdf))))),2)),cdf=sum(1,pr(pow(sec,d(-7,6)),sum(pow(ratio,d(1,7)),d(pr(rr,sub(pow(rr,d(1,6)),U)),sub(rr,U)))));
const jac=pr(d(mr,Mr),d(sub(U,sq(jcdf)),sum(1,sq(jcdf)))),fj=d(sum(1,jac),2);
const cost=d(sum(1,d(log(I(40)),pr(sqrt(I(2)),exp(U)))),sqrt(fj));
const weighted=I('15660'),actualmass=I('24142'),factor=pr(2,sqrt(sum(1,sq(jcdf))),d(Mr,sum(Mr,mr)));
lt('true larger physical foot to flat correction',factor,'2.072');lt('weighted dense flat leg',pr(8,cdf,cost,weighted),1292000);lt('weighted finite-rank flat leg',pr(4,sqrt(I(2)),cdf,weighted),373000);
const Troot=pr(d('1.531','.612'),sum('8.218',d(sq(I('1.477')),'.242'))),Groot=sum('.392',pr(2,Troot)),Hroot=sum(d(pr('.392','8.218'),'.242'),Troot);
const sigmaMax=sum(d(Groot,2),d(Hroot,10),d('231.544',pr(10,'2.1964')));
lt('sigma on complete wider translated root',pr(2,'1.8',sigmaMax),215);lt('actual root density',d('1.007005',pr('.995','.612')),'1.8');
const caps=[];
for(const [side,shifts] of [[0,['.00025','.00030','.00034','.00036']],[1,['.00025','.00029','.00031','.00032','.00033','.00034']]]){
 for(const sf of shifts){
  const q=Function('A','shift',portSource+';return widerPort;')(A,sf)(side,170000,0);
  lt('positive collar '+side+'/'+sf,0,q.crc);lt('wider root physical tube '+side+'/'+sf,q.rootDist,'.0018');lt('actual contour slope '+side+'/'+sf,sum(Mreal[side],q.dp),2);
  caps.push({side,shift:sf,crc:toFloat(q.crc)[0],MU:toFloat(q.MU)[1],me:toFloat(q.me)[1],dm:toFloat(q.dmRoot)[1]});
 }
}
return {gates,caps,cores:cores.map(x=>[x.m,x.M,x.label,toFloat(x.total)[1]]),mass:toFloat(common),cdf:toFloat(cdf),gj:toFloat(jac),poisson:toFloat(cost),dense:toFloat(pr(8,cdf,cost,common)),thin:toFloat(pr(4,sqrt(I(2)),cdf,common))};

})();
console.log(JSON.stringify(result));
