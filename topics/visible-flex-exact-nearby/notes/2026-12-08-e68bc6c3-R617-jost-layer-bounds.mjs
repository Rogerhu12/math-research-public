import {I,U,Z,add,sub,mul,div,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {originalEdges,enumerateDyadic,firstR,repeat} from './2026-12-08-e68bc6c3-R617-effective-matching.mjs';
const alg={I,U,Z,add,sub,mul,div,sqrt,exp};
const A=(...v)=>v.map(I).reduce(add),P=(...v)=>v.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),S=x=>sqrt(I(x));
const lt=(a,b)=>{if(I(a)[1]>=I(b)[0])throw Error('failed strict comparison');};
const pi=I('3.141593');
const m={originalEdges,enumerateDyadic,firstR,repeat,lo:v=>toFloat(v)[0],up:v=>toFloat(v)[1]};
const trims={26:'2e-6',28:'1e-6',32:'2e-7',34:'8e-8'};
const su=(...v)=>v.map(I).reduce(add),pr=(...v)=>v.map(I).reduce(mul),sr=a=>sqrt(I(a)),di=(a,b)=>div(I(a),I(b)),sq=a=>pr(a,a),mn=(a,b)=>a[1]<b[1]?a:b,mx=(a,b)=>a[1]>b[1]?a:b;
// Complex pole cancellation through each actual turn.
const d=I('.0000199'), ds=S(d),dw=I('.000020'),loMu=I('2.1964'),hu=I(2700),c=I(2711),DC=I('3.71e8'),DR=I('1.70e9'),r=I('.376354');
lt(P(2,S('20.54'),'6.58',D(2700,'.0001')),DR);
lt(A('.00173530','.0001',P(2,dw,'3.5')),'.002');lt(P(5400,dw),'.109');
const zq=P(dw,S(dw)), b1=A(c,P(DR,zq)),K=exp(P(b1,dw));
const S1=P(D(2,5),K,b1),S2=P(K,A(P(D(4,35),A(DC,P(b1,c))),P(D(2,5),DR,S(dw))));
const u=P(S1,dw),rho0=P(D(2,5),DR,S(dw));
const ir=D(1,sub(U,u));
const errB=A(P(2,S2),P(sq(S1),A(3,P(2,u)),sq(ir))),errJ=P(rho0,exp(P(rho0,sq(dw))),sq(ir));
const num=A(P(D(5,16),A(errB,errJ)),D(121,4),120,D(P(2700,11),2),'3.43e8',1);
// True bare label jets south and north on their common root tube.
const img=I('.000025'),Fprime=D(1,'.68'),Fc2=D(Fprime,img),Fc3=D(P(2,Fprime),sq(img));
const gmin=D('.68',sq(I('1.723'))),zratio=exp(P(2700,dw));
const secCoeff=D(A(P(D(1,6),Fprime,Fc3),D(sq(Fc2),4)),sq(gmin)); 
const chartErr=P(5,sq(zratio),D(1,sq(I('.919527'))),secCoeff);
const wt=P(D(4,P(r,S(loMu),S(S(loMu)))),S(S(dw)),num);
const hc=P(A(chartErr,1000),D('1.740',1),dw); // z<=1; outer graph factors below.
const Groot=P(2,'2.072',A(wt,hc));
const Du=I('0.0000199'),outer=I('.0008001');
const qinv=D(1,loMu),qin54=P(qinv,S(S(qinv))),qin74=P(qin54,S(qinv)),qin114=P(qin74,qinv);
const i54=D(4,S(S(Du))),i74=D(D(4,3),P(S(Du),S(S(Du)))),i114=D(D(4,7),P(Du,S(Du),S(S(Du))));
const rawNear=D(A(P(D(5,16),900,qin114,i114),P(D(1,4),A(36000,P(2700,30)),qin74,i74),P('3.43e8',S(qinv),S(S(qinv)),4,S(S(outer)))),r);
const poleAction=D(1,P(r,D(2,3),S(loMu),Du,S(Du)));
const farAction=D(1,P(r,D(2,3),S(loMu),I('.00079999'),S('.00079999')));
const qp=P('1.740',D(5,36),sq(D('3.142',2)),D(1,r));
const wpole=P(qp,D(1,S(S(P(Du,loMu)))),A(poleAction,farAction));
const Gnear=P(2,'2.072',A(rawNear,wpole));
// Entire exterior: integrable root poles with ds0=z dt, and pointwise regular material B/P.
const ext=P('2.072','1.561',D(1,r),5,25,A(P(D(5,16),900,625,625),P(D(1,4),A(36000,P(2700,30)),625),'3.43e8'));
const slope=P('2.072',5,qp,2,farAction);
const accel=P('2.072',D(P(2.25,9,'.4700'),P('.64','.99','.99',r,S(P(loMu,Du)),S(S(P(loMu,Du))))));

const eta=I('.00042'),Qtotal=P('.919528',exp(I('.259'))),transport=exp(I('.267336'));
lt(P(eta,'1.188630',transport),'.000653');
lt(D(P('.000653',Qtotal,'6.58'),3),'.00171');
lt(P('.00084','.810204'),'.000681');lt('.000653',P('.00084','.810204'));
lt(P(D(18,3),D(2,3),S('20.54'),exp(P(2700,dw)),dw,S(dw),D(1,'.919527')),'.000002');
lt(A('.000002','.000025'),P('.68',sub(I('.00084'),eta)));
const es=exp(P('3.142','.75')),jroot=S(S(S(sq(A(1,es))))); // (1+exp(.75pi))^(1/4), dominates the 1/6 power.
const jsmall=exp(P(D(1,6),log(P(D(pi,2),1.75,exp(P(D(pi,2),.75))))));
lt(jroot,2);lt(jsmall,2);
const geomJ=D(P(32,2,2),S(P(sub(U,exp(I('-.00084'))),sub(U,exp(I('-.00168'))))));
const prices=[num,chartErr,Groot,Gnear,ext,slope,accel,geomJ,P(geomJ,A(Groot,Gnear,ext,slope,accel))];
lt(prices.at(-1),'6e16');
function evaluate(l,k,breaks,thresholds,highPower,pre=I('6e16'),newJost=true){
 const H=2**highPower,starts=[l,...breaks.map(b=>2**b),H],last=starts.length-1;
 const B=I(27),s=I('17.1'),beta=I('2.23'),eps=I('1e-8'),K=I(150000000);
 const mix=I(l<131072?'.663':'.508');
 const cap=(i,j)=>i===last&&j===last?I('.002436'):i===last||j===last?mix:
  i===0||j===0?I(l<131072?37:19):I(starts[Math.min(i,j)]>=2**30?'.3781':'.96');
 const X=pr('1.21582','1.21582',2150),Y=pr('1.21582',8827);
 const ys=pr('1.21582',1902),yn=sub(Y,ys),pair=su(sq(ys),pr('.658',ys,yn),pr('.104',sq(yn)));
 const gain=n=>mn(I('19.349'),su('6.922',di(54000,n)));
 function edges(j){
  if(j!==l)return m.originalEdges(I(j),I(Math.floor(j*(j===H?.125:.32))));
  const highDelta=newJost?'.000420':'.000299227', lowDelta=newJost?'.000840':'.000749447';
  const leak=n=>{const st=exp(di(sub(pr(lowDelta,n),pr(highDelta,j)),8));let z=pre;for(let i=0;i<8;i++)z=pr(z,st);return pr(z,sr(mn(U,pr(newJost?'.00168':'.00150',n))));};
  const a=[1,4,16,64,256,1024,2048].filter(i=>i<k);for(let n=3072;n<k;n+=1024)a.push(n);a.push(k);
  let x=leak(1),y=pr('96.086',x);for(let i=1;i<a.length;i++){const n=a[i-1],e=leak(a[i]);x=su(x,di(e,3*n));y=su(y,pr(e,mn(I('96.086'),di(gain(n),n))));}
  return [su(di(sq(X),6*k),pr(X,x)),su(di(X,3*k),x),su(pr(Y,y),di(pr(gain(k),pair),2*k))];
 }
 const es=starts.map(edges),R=es.map(a=>es.map(b=>m.repeat(a,b))),V=starts.map((a,i)=>su(6000,pr(3,R[i][0])));
 function first(i,j){
  const a=starts[Math.max(i,j)],same=i===j,split=same?a:a/4;
  if(same&&i===last)return m.firstR(I(H),I('8e-11'));
  if(!same&&(i===last||j===last))return su(eps,m.firstR(di(H,3),I('2e-10')));
  const absolute=su(pr(di(2,3),'1.000003',X),pr(2,su(s,beta)),B);
  if(a===l)return absolute;
  const p=Math.floor(Math.log2(split));
  const trim=trims[p];
  if(!trim)throw Error('trim data '+p);
  const full=m.firstR(I(split),I(trim));
  const sleeve=di('6.961e13',split);
  const signed=su(sub(full,sleeve),mn(sleeve,I('9.345372')));
  const sep=same?(2*a>150000000):(a-split>150000000);
  return mn(absolute,su(signed,sep?eps:su(pr(2,su(s,beta)),B,eps)));
 }
 const c=starts.map((a,i)=>starts.map((b,j)=>{
  let e=cap(i,j),ei=cap(i,0),ej=cap(j,0);
  let combined=i===j?pr(ei,V[j]):su(pr(ei,V[j]),pr(ej,V[i]));
  const p=su(di(pr('.817',combined),l),di(pr(ei,ej,su(1,di(V[0],l))),l));
  const coef=i===last&&j===last?su(di(1,sr(3)),di(pr('3.141593',su(thresholds.at(-1),'.708')),H)):I('1.155');
  return su(first(i,j),R[i][j],pr(coef,e),p);
 }));
 const frac=starts.map((_,j)=>su(di(su(pr(s,su(...c.map(row=>row[j]))),pr(su(s,beta),B),pr(2,s,beta)),sub(I(l),s)),di(pr(2,beta,beta,beta),3*l*l),eps));
 const C=c.map(row=>row.map((v,j)=>su(v,frac[j])));
 const w=thresholds.map((t,i)=>{const x=di(pr('3.141592',t),starts[i]);return di(1,sr(pr(2,starts[i],sub(x,di(pr(x,x,x),6)))));});
 const delta=di(1,su(pr(6,sr(3),K),'846.5')),dstar=pr(4,sub(pr(sub(I(H),K),sub(delta,di(su(thresholds.at(-1),'.708'),H))),I('.708')));
 if(I(2)[1]*di(su(thresholds.at(-1),'.708'),H)[1]>=delta[0]*U[0])throw Error('head spacing');
 const left=w.map((v,i)=>su(pr(v,C[last][i]),i===last-1?di(B,sr(dstar)):Z));
 const right=w.map((v,i)=>su(pr(v,C[i][last]),i===last-1?di(B,sr(dstar)):Z));
 const form=w.map((u,i)=>w.map((v,j)=>sub(i===j?U:Z,pr(u,v,su(mx(C[i][j],C[j][i]),i===j?B:Z)))));
 function quad(b){const A=form.map(row=>row.slice()),v=b.slice();let answer=Z;
  for(let i=0;i<last;i++){const pivot=A[i][i];if(pivot[0]<=0n)throw Error('pivot');
   answer=su(answer,di(sq(v[i]),pivot));for(let j=i+1;j<last;j++){const f=di(A[j][i],pivot);v[j]=sub(v[j],pr(f,v[i]));for(let k=i+1;k<last;k++)A[j][k]=sub(A[j][k],pr(f,A[i][k]));}}
  return answer;}
 const bl=quad(left),br=quad(right),o=quad(w),margin=sub(I('.5714555'),su(C[last][last],sr(pr(bl,br))));
 if(margin[0]<=0n)throw Error('exceptional feedback');
 const inverse=su(o,di(pr(su(1,sr(pr(o,bl))),su(1,sr(pr(o,br)))),margin));
 let extra=0,per=[];for(let i=0;i<last;i++){let a=BigInt(starts[i]),end=BigInt(starts[i+1]),b=1n;while(b<=a)b*=2n;
  let count=0;while(a<end){count+=m.enumerateDyadic(a,b,thresholds[i]);a=b;b*=2n;}extra+=count;per.push(count);}
 return {l,k,breaks,thresholds,margin:m.lo(margin),inverse:m.up(inverse),finite:l+extra,extra:per};}
const rows=[[100000,8500,[28,34],[800,250,40]]];
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('R617-jost-layer-bounds.mjs')) console.log(JSON.stringify({
  poleMass:prices.map(v=>toFloat(v)[1]),rows:rows.map(v=>evaluate(...v,48))
}));
