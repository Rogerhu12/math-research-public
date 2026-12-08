import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {complete} from './2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.mjs';

export function tail(A,side,J,sigma,power,delta){
 const {I,U,add,sub,mul,div,exp,sqrt,toFloat}=A;
 const m=(...a)=>a.map(I).reduce(mul), d=(a,b)=>div(I(a),I(b));
 const s=I(side?'.000281':'.000284'),sig=I(sigma),band=add(sig,I(delta)),q=I(power);
 const damping=sub(m(6,sub(s,band)),d(2*power+1,J));
 if(damping[0]<=0n)throw Error('need positive high-frequency summability');
 const slack=sub(U,exp(m(-1,add(m(6,band),d(2*power,J)))));
 const weighted=sqrt(add(U,d(slack,sub(exp(damping),U))));
 let derivative=m(weighted,exp(m(3,sig,J)),sqrt(d(2,sub(U,exp(m(-6,delta))))));
 for(let j=0;j<power;j++)derivative=m(derivative,3*J);
 return {weighted,derivative};
}
export function physicalParticular(A,initial,J,sigma){
 const {I,U,add,sub,mul,div,sq,sqrt,log,exp,toFloat}=A;
 const p=(...x)=>x.map(I).reduce(add),m=(...x)=>x.map(I).reduce(mul),d=(a,b)=>div(I(a),I(b)),max=(...z)=>z.map(I).reduce((a,b)=>a[1]>=b[1]?a:b);
 const w=I('1.726'),wl=I('.89'),W=I('7.278'),Wl=I('.612'),u=I('1.003'),X=I('8.218'),C=I('12.252'),M=I('1.477'),Cmin=I('.242'),F=I('.14'),zinv=I('1.976'),qlo=I('.911511'),B=I('1.010289');
 const xt=d(m('5.225','1.000230'),qlo),ix=I('2.353704'),lim=I('.000088'),r=I('.000086'),xi=m(xt,lim);
 if(xi[1]>=I('.00050824195')[0]||I(sigma)[1]>=r[0])throw Error('curvature or physical tube');
 const J0=d(1,m(Wl,sqrt(Wl))),Jinv=m(W,sqrt(W));
 const imp=m(ix,sq(w),J0,'4.014875e-8');
 const boost=max('114.285',sqrt(d(m(w,W),sqrt(I('.000226')))));
 const sum=m(sqrt(I(2)),'1.081178e7',boost,p(initial,imp));
 const atLayer=max(m('4.973',sum),m(4,p(initial,imp)));
 const Y=max(d(sum,'1.11'),d(atLayer,'.77454')),P=max(m(sqrt(d('.961',m(wl,Wl))),sum),m(B,atLayer));
 const Yx=max(m(sqrt(d(m(w,W),sqrt(I('.000226')))),sum),d(m(B,atLayer),'.007803'));
 const ha=m(xt,Yx),ht=p(d(m(w,W,P),qlo),d(m(M,ha),Cmin)),hatt=d(ha,sub(lim,r)),hmt=d(ht,sub(lim,r));
 const corr=d(m(Jinv,J0,F),m(Cmin,sub(I('.005'),r)));
 const w2K=d('.961','.89'),kpart=p(sq(w2K),d(m('1.5',F),Wl));
 const dW=p(m(2,Y),d(m(2,p(m('1.531',ht),m('.708',ha))),wl));
 const htt=d(p(m(sq(w),F),m(2,M,hmt),m(p(X,d(F,Cmin)),hatt),m(u,p(X,C),ht),m(2,u,M,ha),m(sq(w),kpart,dW),m(corr,ha)),Cmin);
 const top=max(Y,d(ht,wl),d(ha,wl),d(ht,sq(wl)),d(ha,sq(wl)),d(p(htt,m(u,ht)),sq(wl)),d(p(hmt,m(u,ha)),sq(wl)),d(p(hatt,m(u,ht)),sq(wl)));
 const gap=sub(r,I(sigma)),ex=m(3,J,gap),exact=d(m(2,top),sqrt(sub(U,exp(m(-6,gap)))));
 // Keep the Fourier exponential in a separate binary scale.
 const L2=log(I(2)),grid=1n<<160n,k=ex[0]/L2[1],shift=[k*grid,k*grid];
 const tail=m(exact,exp(sub(m(shift,L2),ex)));
 return {x:A.toFloat(xi),top:A.toFloat(top),raw:[Y,ht,ha,htt,hmt,hatt].map(A.toFloat),ceilQ160:tail[1].toString(),scale2:-Number(k),display:toFloat(tail)[1]*2**(-Number(k))};
}
export function rawTaylor(A,metric,epsilon='.001'){
 const {I,U,add,sub,mul,div,sq,sqrt,exp,toFloat}=A;
 const m=(...x)=>x.map(I).reduce(mul),p=(...x)=>x.map(I).reduce(add),d=(a,b)=>div(I(a),I(b)),eps=I(epsilon),zero=I(0);
 const sum=(...x)=>[0,1,2].map(i=>p(...x.map(a=>a[i]))),prod=(a,b)=>[m(a[0],b[0]),p(m(a[1],b[0]),m(a[0],b[1])),p(m(a[2],b[0]),m(2,a[1],b[1]),m(a[0],b[2]))];
 const c=x=>[I(x),zero,zero],linear=(x,y=1)=>[p(x,m(eps,y)),I(y),zero],e=metric?1:0;
 const S=exp(m(2,e,eps)),E=[S,m(2,e,S),m(4,e,S)],delta=sub(S,U),u1=linear(0,e),pp=linear('1.531'),aa=linear('.708');
 const Wbounds=sum(linear('7.278',2),prod(E,sum(prod(pp,pp),prod(aa,aa))));
 const Wdiff=p(m(2,eps),m(delta,p(sq(I('1.531')),sq(I('.708')))),m(S,p(m(2,eps,p('1.531','.708')),m(2,sq(eps)))));
 const wl=sub(I('.612'),Wdiff),Wmax=p('7.278',Wdiff),W=[Wmax,Wbounds[1],Wbounds[2]];
 if(wl[0]<=0n)throw Error('actual W loses separate positive real part');
 // exp(-2λγ)(X+1+λHss-λγ'/w (p/w+λhτ/w))-1.
 // The ordinary λ-derivatives need the +1; the value uses cancellation at zero.
 function curv(B,q,half){const anchor=p(B,half),base=sum(linear(anchor),prod(u1,q)),raw=prod(E,base);
 const diff=p(m(delta,anchor),m(S,eps,p(1,m(e,q[0]))));return [p(B,diff),raw[1],raw[2]];}
 const X=curv('8.218',pp,1),C=curv('12.252',pp,1),M=curv('1.477',aa,0),ww=sq(I('1.726')),w2K=I('14.65');
 const det=sum(prod(X,C),prod(M,M)),numer=sum(prod(prod(c(ww),E),det),prod(linear(w2K,m(ww,e)),W));
 const Jlo=d(1,m(wl,sqrt(wl))),J1=m('1.5',d(W[1],wl),Jlo),J2=m(Jlo,p(m('3.75',sq(d(W[1],wl))),m('1.5',d(W[2],wl))));
 numer[0]=p(m('.79','7.278',sqrt(I('7.278'))),m(eps,numer[1]));
 const remainder=d(prod(numer,[Jlo,J1,J2])[2],2);
 return {Wmin:toFloat(wl)[0],numer0:toFloat(numer[0])[1],upper:toFloat(remainder)[1],q160:remainder[1].toString()};
}
if(process.argv[1]?.endsWith('R607-analytic-source-strong-traces.mjs')){
 for(const metric of [false,true])console.log(JSON.stringify({metric,...rawTaylor(A,metric)}));
 for(const init of ['0','18845','192622'])for(const J of [196608,262144,393216,524288])for(const s of ['0','.000025'])console.log(JSON.stringify({init,J,s,...physicalParticular(A,init,J,s)}));
 for(const J of [98304,114688,131072]){
  for(const side of [0,1]){
   const R=complete(side,J);
   for(const sigma of ['0','.000025','.00005']){
    for(let p=0;p<=4;p++){
     const t=tail(A,side,J,sigma,p,'.000065');
     const bounds=Object.fromEntries(Object.entries(R).map(([k,v])=>[k,A.toFloat(A.mul([0n,BigInt(v.q160)],t.derivative))[1]]));
     console.log(JSON.stringify({side,J,sigma,p,weighted:A.toFloat(t.weighted)[1],bounds}));
    }
   }
  }
 }
}