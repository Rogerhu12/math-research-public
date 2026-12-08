import {I,U,add,sub,mul,div,exp,log,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const P=(...v)=>v.map(I).reduce(mul),A=(...v)=>v.map(I).reduce(add),D=(x,y)=>div(I(x),I(y)),S=x=>sqrt(I(x)),power=(x,p,q)=>exp(P(D(p,q),log(I(x)))),up=x=>toFloat(I(x))[1];
const upper=(v,b)=>{if(I(v)[1]>=I(b)[0])throw Error('upper '+up(v)+' '+b);}, lower=(v,b)=>{if(I(v)[0]<=I(b)[1])throw Error('lower '+up(v)+' '+b);};
const theta=P('1.007005','1.418831','1.671');upper(theta,'2.4');
upper(P('.0038','1.671','1.007005','2.25154'),'.030');
upper(D(P('1.042496','1.621'),'.919527'),3);lower(D(1,P('1.007005','1.671')),'.55');
const b0=P(D(2,3),S(2),'.55'),b1=P(D(2,3),S(36),3),u0=D(S(P('.99','.64')),power(36,1,4)),u1=D(S(P('1.724',14)),power(2,1,4));
lower(P(power(b0,1,6),u0),'.25');upper(P(power(b1,1,6),u1),'7.7');
lower(P(power(b0,5,6),u0),'.15');upper(P(power(b1,5,6),u1),45);
const shift=A(D(A('1.1',D(A(72,P(12,184)),'.64')),2),D(18001,8),P(D(1,10),A(D(18001,4),2700)));
upper(shift,6000);upper(D(42,power('.64',3,2)),83);upper(D(power(14,3,2),'.45'),119);
upper(P(83,'7.7',6000),'4e6');upper(P(83,45),4500);
const J=20480,s=I('.0038'),N=J+1;
function bounds(K){
 const h=S(1+3*K),g=D(P(8,S(2*K+1),exp(P(-1,s,sub(I(J),P('2.4',K))))),S(sub(U,exp(P(-2,sub(s,D(1,N)))))));
 const slow=P(3,power(N,1,6)),fast=P(3,power(N,5,6));
 const f=P('2.4',A(P('7.7',h,slow),P('4e6',slow),P(4500,fast)));
 const inv=A(D(3,P('.25',power(N,1,6))),P(D(3,power(N,5,6)),A(D(6000,'.15'),D(P(119,h),'.15'))));
 return [up(P(g,f)),up(P(g,inv))];
}
for(const [k,x,y] of [[46,'6e-23','8.7e-30'],[354,'2.75e-21','5.23e-28'],[4119,'7.65e-6','2.77e-12']]){
 const [fwd,rev]=bounds(k);upper(fwd,x);upper(rev,y);console.log(JSON.stringify([k,fwd,rev]));}

function across(J,K){
 const a=I('.0014683'),b=I('.0206'),step=sub(a,D(3,1+J));
 lower(step,0);
 const top=A(230,P(3,log(I(1+J))),P(3,log(I(1+K))),P(b,K),P(-1,a,J));
 return up(D(P(32,exp(top)),S(P(sub(U,exp(P(-2,step))),sub(U,exp(P(-2,b)))))));
}
for(const [j,k] of [[229376,46],[245760,354],[262144,354],[262144,4119],[294912,4119]])console.log(JSON.stringify([j,k,across(j,k)]));