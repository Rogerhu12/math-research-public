import {I,add,sub,neg,mul,div,sqrt,log,exp,toFloat}
 from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {offBand} from './2026-12-08-e68bc6c3-R596-optical-cap-frequency-gap.mjs';
import {oppositeCap} from './2026-12-08-e68bc6c3-R596-opposite-cap-wave-coupling.mjs';
const saved=new Map(), gaps=new Map();
function gapAt(j,k){
 const key=j+','+k;
 if(!gaps.has(key))gaps.set(key,offBand(j,k));
 return gaps.get(key);
}
function scalarEnds(J) {
 const caps=[[16384,'411.159127'],[24576,'176.190587'],[32768,'85.416513'],[49152,'29.33465'],[65536,'21.016389'],[131072,'11.306165']];
 const cuts=[0,65536];for(let k=69632;k<J;k+=4096)cuts.push(k);cuts.push(J);
 const A=(...v)=>v.map(I).reduce(add),P=(...v)=>v.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b));
 const min=(a,b)=>I(a)[1]<I(b)[1]?I(a):I(b),up=x=>toFloat(I(x))[1];
 const wholeCap=k=>P('1.007',caps.findLast(([j])=>j<=k)[1]);
 const get=(k)=>{if(!saved.has(k))saved.set(k,oppositeCap(k));return saved.get(k);};
 const uj=get(J),s0=P(sqrt(I(2)),uj[2]),n0=P(sqrt(I(2)),uj[1]);let s=s0,n=n0;
 for(let q=0;q<cuts.length;q++){
    const k=cuts[q],t=cuts[q+1],head=k===0,other=head?[k,'2e25','2e25']:get(k);
    let zs,zn;
    if(t!==undefined){const x=gapAt(J,t-1);zs=I(x.S);zn=I(x.N);
          if(k>=16384){const b=wholeCap(k);zs=min(zs,b);zn=min(zn,b);}
    }else zs=zn=wholeCap(k);
    s=A(s,D(P(other[2],zs),1+k)); n=A(n,D(P(other[1],zn),1+k));
 }

 return {s,n};
}
function angularRow(J,metric,gauge=false){
 const a=(...v)=>v.map(I).reduce(add),m=(...v)=>v.map(I).reduce(mul),d=(x,y)=>div(I(x),I(y)),l=x=>log(I(x)),subx=(x,y)=>sub(I(x),I(y)),up=x=>toFloat(I(x))[1];
 const s=I(gauge?1:'.705'),rate=m('.0014683',s),delta=subx('.015',m('.0206',s));
 const thetaSum=gauge?l(20000):subx(l(12),m(4,l(subx(1,exp(neg(delta))))));
 const pref=a(123,l(32),thetaSum,gauge?0:l('1.56'));
 const expSafe=v=>v[1]<=I(128)[0]?exp(v):mul(exp(d(v,2)),exp(d(v,2)));
 const U=k=>k>=4096?a(pref,m(3,l(1+k)),neg(m(rate,k)),m('-.5',l(subx(1,exp(m(-2,subx(rate,d(3,1+k)))))))):
    a(pref,m(3,l(d(6,rate))),m('-.5',l(subx(1,exp(neg(rate))))));
 const cuts=[0];for(let k=4096;k<J;k+=4096)cuts.push(k);cuts.push(J);
 let total=m(sqrt(I(2)),expSafe(U(J)));
 for(let i=0;i<cuts.length;i++){
   const k=cuts[i],next=cuts[i+1];
   const cap=k>=131072?'11.387':k>=65536?'21.164':k>=49152?'29.542':k>=32768?'86.016':k>=24576?'177.425':k>=16384?'414.038':null;
   let lg;
   if(next!==undefined){
      const gap=gapAt(J,next-1);lg=I(Math.max(gap.logS,gap.logN));
      if(cap&&lg[1]>l(cap)[1])lg=l(cap);
   }else lg=l(cap);
   total=a(total,expSafe(a(U(k),lg,neg(l(1+k)))));
 }
 return m(total,metric);
}
export function joinedBlock(J=245760){
 if(!Number.isSafeInteger(J)||J<245760)throw Error('certified cuts start at 245760');
 const A=(...v)=>v.map(I).reduce(add),P=(...v)=>v.map(I).reduce(mul);
 const D=(x,y)=>div(I(x),I(y)),up=x=>toFloat(I(x))[1];
 const {s,n}=scalarEnds(J);
 const basis=angularRow(J,1),amplitude=angularRow(J,1,true);
 const fromHigh=P(2,A(P('4.041',s),amplitude,'1e-35'));
 const toHigh=P(2,A(P(A('1.041',P(6500,210)),n),P(210,basis),'1e-35'));
 const L=D('1e15',469571),H=I('2.138781'),relative=P(L,H,fromHigh,toHigh),m=sub(I(1),relative);
 if(m[0]<=0n)throw Error('joined feedback');
 const schur=D(H,m),inverse=A(H,D(P(A(1,P(H,fromHigh)),L,A(1,P(H,toHigh))),m));
 return {J,fromHigh:up(fromHigh),toHigh:up(toHigh),relative:up(relative),schur:up(schur),inverse:up(inverse)};
}
if(process.argv[1]?.endsWith('R610-joined-material-optical.mjs')){
 const value=joinedBlock(Number(process.argv[2]??245760));
 if(value.inverse>=2130000000)throw Error('full reconstruction');
 console.log(JSON.stringify(value));
}
