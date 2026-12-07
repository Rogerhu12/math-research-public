import {I,U,Z,ONE,fd,fromFloat,neg,add,sub,scale,mul,div,sq,sqrt,sym,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function completeBound(){const inf=[I('1.008'),I('.921')],head=['.00007143902','.00015621453'],core=['.00000527578','.00001551985'],outer=['.00029911475','.00054406228'],klo=['20.32722','2.18685'],khi=['20.53832','2.27355'],kp=['20.33034','2.18740'],dr=['.00000000002034','.00000000036920'];
 const plus=(...v)=>v.reduce(add,Z),m=(...v)=>v.reduce(mul,U),sqt=sqrt,w=I('1.723'),W=I('.629'),wmin=I('.998'),Cmin=I('.386'),time=I('.00090000040');
 const cap=[0,1].map(i=>{const k=m(I('.00089999960'),I(klo[i])),km=m(time,I(khi[i])),qmean=m(inf[i],exp(m(I('8.51'),time))),Qlo=div(m(wmin,Cmin),sqt(I('7.03'))),T=plus(div(km,sq(wmin)),div(I('.0004'),W)),G=plus(I('.4'),div(m(I(2),I('1.514'),w,T),Cmin)),ell=div(m(I(2),w,add(m(I('1.514'),I('1.16')),m(I('.515'),I('7.56')))),W);
 const integr=plus(div(m(qmean,sq(add(div(I(kp[i]),scale(k,2)),G))),scale(sqt(k),8)),div(m(w,w,w,add(div(scale(T,3),sqt(W)),div(km,m(sq(wmin),sqt(W))))),scale(sqt(k),2)),div(m(sqt(km),sq(ell)),scale(Qlo,8)));
 const endpoint=m(I(dr[i]),integr),total=div(plus(I(head[i]),I(core[i]),I(outer[i]),endpoint),I('9.42477796076937'));
 return {movingEnd:toFloat(endpoint)[1],b:toFloat(total)[1]};});
 return {cap,total:toFloat(plus(I('.000316790'),fromFloat(cap[0].b),fromFloat(cap[1].b)))[1]};}
function finiteChords(){
 const alpha=div(add(I(-1114),scale(sqrt(I(3)),3)),I(1693)),beta=[I('.69840719677')[0],I('.70130638860')[1]],err=I('.000000029259'),pi=[I('3.14159265358979323846264338327950288')[0],I('3.14159265358979323846264338327950289')[1]];
 const stops=new Set([199,978,1120,1575,1717,2048,4096,8192,16384,32768,65536,131072,262144]);const result=[],first=[],sparse=[];let count=0,below=0,minChord=null,index=null,minBefore=null;
 for(let j=1;j<=262144;j++){
  const y=add(scale(alpha,j),div(beta,I(j))),box=add(y,sym(scale(err,j))),m=fd(box[0]+box[1],2n*ONE);
  let dist=ONE;
  for(let k=-1;k<=1;k++){
   const t=(m+BigInt(k))*ONE+ONE/2n;const d=t<box[0]?box[0]-t:t>box[1]?t-box[1]:0n;
   if(d<dist)dist=d;
  }
  const theta=mul(pi,[dist,dist]),sl=sub(theta,scale(mul(sq(theta),theta),1,6)),chord=scale(sl,2*j)[0];
  if(chord===0n){if(!count)minBefore={j:index,lower:toFloat([minChord,minChord])[0]};count++;if(first.length<16)first.push(j);}
  if(chord<I('.1')[0]){below++;if(j<4097)sparse.push(j);}
  if(minChord===null||chord<minChord){minChord=chord;index=j;}
  if(stops.has(j))result.push({j,possibleExactResonance:count,weightedChordBelowPointOne:below,minimumToHere:minChord===0n?0:toFloat([minChord,minChord])[0],activeMinimum:index});
 }
 return {radius:'.000000029259',beta:['.69840719677','.70130638860'],minimumBeforeFirst:minBefore,first16:first,lessThanPointOneThrough4096:sparse,cumulative:result};
}
export {completeBound,finiteChords};
if(process.argv[1]?.endsWith('R552-projected-finite-phase-postprocessor.mjs'))console.log(JSON.stringify({phase:completeBound(),chords:finiteChords()},null,2));
