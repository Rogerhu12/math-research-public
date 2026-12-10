import {I,U,Z,add,sub,mul,div,sq,exp,sqrt,toFloat} from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const g=(...a)=>a.map(I).reduce(add,Z),m=(...a)=>a.map(I).reduce(mul,U),d=(a,b)=>div(I(a),I(b));
const u=I('.289498'),ma=I('.826'),eps=I('.003'),q=I('5.227'),da=I('1.976'),neg=I('.386'),ld=I('2.569');
const f=g(d('4.014875e-8',m('.0018','.242',neg)),m('3.121527e-8',g(d(m('.391',d('1.142',neg)),sq(neg)),m(4,da,g(d('.391',sq(neg)),d('2.65',m(neg,'.630')))))));
const lg=g('1.409','.411772',m(u,g(-1,m(3,sq(ma)),m(eps,g(m(3,ma),eps)))));
for(const input of [false,true]){
 const E=m(g(f,input?'1e-5':0),exp(lg)),nu=m(u,sq(g(ma,eps))),Yratio=m(input?I(6):m(da,ld),exp(g('.411772',m(6,nu))));
 const d0=d(1,q),bulk=sub(d0,d(E,sqrt(I('.000226')))),start=sub(d0,d(E,sqrt(I('.000280')))),end=sub(d(start,exp(m('.00014000001','.391',sq(g(ma,eps))))),m('.00014000001',Yratio));
 const frame=g(input?'.01':0,m('2.70',g(m('.780',g('.396',d(m('1.726','1.142'),sqrt(I('.630'))),q),E),m('3.121527e-8',d('1.726',m(sqrt(I('.630')),neg))))));
 if(E[1]>=eps[0]||bulk[0]<=I(input?'.05':'.05619')[1]||end[0]<=I(input?'.059':'.06638')[1]||sub(sqrt(I('.630')),frame)[0]<=I(input?'.74':'.759')[1])throw Error('northern graph gate');
 console.log(JSON.stringify({open:input,speed:toFloat(E)[1],bulk:toFloat(bulk)[0],end:toFloat(end)[0],frame:toFloat(frame)[1]}));
}
