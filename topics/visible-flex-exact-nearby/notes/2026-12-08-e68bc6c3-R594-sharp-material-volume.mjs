import {I,U,add,sub,mul,div,sqrt,log,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...xs)=>xs.map(I).reduce(add),P=(...xs)=>xs.map(I).reduce(mul),D=(x,y)=>div(I(x),I(y)),S=x=>sqrt(I(x)),pw=(x,q)=>exp(P(log(I(x)),q)),up=x=>toFloat(I(x))[1];
const lt=(x,y)=>{if(I(x)[1]>=I(y)[0])throw Error('invalid upper bound');};
const d=I('1e-9'),sigma=I('.00397'),r=I('1e-6');
lt(A(D(P('3.417419',sigma),'.86'),P(16,r),'.0001'),'.016');
lt(P(3,'2.221',3,D(1,'.9575')),21);
lt(A(sigma,P(42,r),'1e-7'),'.00401975552');
const ys=['0','.00073816383','.00264056563','.00347439830','.00397'],hs=['.007341249','.014204046','.023453533','.042495611'];
const E=A(...hs.map((h,i)=>P(h,sub(I(ys[i+1]),I(ys[i])))));
lt(A('.00384',E,P('1.0425',42,r),'1.5e-7'),sigma);
lt(A(P(sigma,D(P('1.117978','1.418831',exp(I('.262029'))),'.86')),P(3,12,d),P(6,r),'.0001'),'.0097');
const tau=D('.016','.07'),F=P(pw('.000108061',sub(U,tau)),pw(355,tau)),l=P(pw('2.715',sub(U,tau)),pw(P(36,'.669'),tau));
lt(D(A('2.185',P(12,'2.176')),P('.99',S('.64'))),36);
const ig=A(P('.55','1.56'),D(P('2.176','.96','.669'),P('.99','.99','.45')),D(P('2.176','1.56',F),P('.45','.64')));
const diag=P('2.74',exp(I('.006102')));lt(D(P(2,exp(I('.255927'))),P('2.74','.45')),diag);
const ret=A(ig,l,P(diag,'.669'),D(P(3,'1.724','1.724',exp(I('.255927')),F,'5.156'),P('2.74','.45','.64')));
lt(ret,'10.7');
const zmin=S(P(2,d)), fmin=S(D(zmin,P('1.724',14))),fmax=S(D('.96',P('.99','.64'))),fcut=S(D(S(P(36,d)),P('.99','.64')));
const qmin=D(P('.99','.45'),S(14)),qmax=D(P('1.724',42),S('.64'));
lt(A(D(2,fmin),P(2,fcut),P('5.48',qmax,exp(I('.006102')),fcut)),1550);
lt(A(D(1,P('5.48',qmin,exp(I('-.255927')),fmin)),D(fcut,2)),1550);
lt(D('2.443',zmin),55000);
const grad=D(S(P('1.724',14)),2),vv=D(S(P('1.724',14)),P('5.48',qmin,exp(I('-.255927')))),tt=A(D(P(119,'.96'),P(2,S(P('.99','.64')))),P(12,grad));
lt(S(A(P(vv,vv),P(grad,grad),P(tt,tt))),120);
lt(A(D('1.56','.00175'),log(D('.0008',d))),961);
lt(D(P('2.443',120,31),S(zmin)),'1.4e6');
lt(P(exp(U),d,A(D(132,r),'1e5')),'.5');
function bridge(J,K){
 const N=1+J,st=sub(I('.00384'),D(1,N));lt(0,st);
 const ini=A(P('2.4e7',pw(N,D(1,6))),P(13500,pw(N,D(5,6))));
 const den=v=>S(P(sub(U,exp(P(-2,st))),sub(U,exp(P(-2,v)))));
 const common=A(log(P(128,1550,ini)),'10.7',P('-.00384',J));
 const mid=D(exp(A(common,log(I('1.4e6')),P('.04112',K))),den('.04112'));
 const end=D(exp(A(common,log(P(2,1550,55000,S(d),A(20000,P(400,K)))),P('.0097',K))),den('.0097'));
 return up(A(mid,end));
}
for(const [j,k,gate] of [[20480,46,'3e-6'],[20480,354,'.01349'],[22528,354,'5.37e-6'],[24576,354,'2.13e-9'],[32768,354,'5.20e-23'],[65536,4119,'2.70e-10'],[73728,4119,'6.22e-24']]){
 let p=bridge(j,k);lt(p,gate);console.log(JSON.stringify([j,k,p]));}
