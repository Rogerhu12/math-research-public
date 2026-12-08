import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,U,add,sub,mul,div,sq,sqrt,exp,log,toFloat}=A;
const p=(...v)=>v.map(I).reduce(add),m=(...v)=>v.map(I).reduce(mul),d=(a,b)=>div(I(a),I(b)),pow=(n,a,b)=>exp(d(m(a,log(I(n))),b));
const k=I(170000),Kp=d(p(U,k),k),T=I('2.354'),G=I('.64'),w=I('1.726'),wl=I('.89');
const L2=sqrt(m('2.354','1.8')),Zt=d(m(3,'5.225'),m('.911511',G));
const he=m(L2,d(1,'.44'),pow(Kp,1,6),p(d(3,k),m(Zt,p(d(3800,k),3))));
const pe=m('5.734',L2,p(m(d(3,G),p(m(2,Kp),d(38,k)),d(1,pow(k,1,6))),m(2,10000,3,d(1,'.44'),pow(Kp,1,6),d(1,k))));
const input=m(2,sqrt(p(sq(he),sq(pe)))),g=m('5891.217',input);
// Outward upper for entire omitted angular tail and its first two angular derivatives.
// Split the exponent to avoid a fixed-point floor before multiplication.
const width=I('.000004'),delta=I('.000001'),freq=I(150),q=sub(m(3,width,freq),I('.000795')),z=m(k,q),l2=log(I(2)),scale=z[0]/l2[1],big=1n<<160n,bin=[scale*big,scale*big];
const pre=m(2,'1e29',sq(p(1,k)),sqrt(p(1,m(2,k))),sq(d(2,m('2.71828',delta))),d(1,sub(U,exp(m(-3,width)))));
const en=m(pre,exp(sub(m(bin,l2),z)))[1],den=1n<<scale,tail=[0n,(en+den-1n)/den];
if(tail[1]>=U[0]||q[0]<=d(3,k)[1])throw Error('spectral tail');
// Below 150 K take the actual L2/H^{-1} energy. All slots below are per K^(11/3).
const h=m(sqrt(I(301)),g),one=d(1,pow(k,11,3)),H=p(d(h,sq(k)),one),Ha=p(d(m(450,h),k),one),Haa=p(m(450,450,h),one);
const P=p(d(m(451,h),k),one),Pa=p(m(451,450,h),one),Ht=p(m(25,P),m(3,Ha)),Hta=p(m(25,Pa),m(3,Haa),m(21000,P),m(1275,Ha));
const X=I('8.218'),C=I('12.252'),cl=I('.242'),M=I('1.477'),u=I('1.003'),F=I('.14'),Wl=I('.612');
const dW=p(m(2,H),d(m(2,p(m('1.531',Ht),m('.708',Ha))),wl));
const corr=d(m('7.278',sqrt(I('7.278')),F),m(Wl,sqrt(Wl),cl,'.005'));
const Htt=d(p(m(2,M,Hta),m(p(X,d(F,cl)),Haa),m(u,p(X,C),Ht),m(2,u,M,Ha),m(sq(w),p(sq(d('.961',wl)),d(m('1.5',F),Wl)),dW),m(corr,Ha)),cl);
const slots=[H,d(Ht,wl),d(Ha,wl),d(Ht,sq(wl)),d(Ha,sq(wl)),d(p(Htt,m(u,Ht)),sq(wl)),d(p(Hta,m(u,Ha)),sq(wl)),d(p(Haa,m(u,Ht)),sq(wl))];
const top=slots.reduce((a,b)=>a[1]>b[1]?a:b);
const sum=d(m(pow(2,11,3),top),sqrt(sub(U,exp(m(d(-2,3),log(I(2)))))));
console.log(JSON.stringify(Object.fromEntries(Object.entries({he,pe,input,g,tail,bin:top,ell4:sum,ell4At170000:d(sum,pow(k,1,3))}).map(([k,v])=>[k,{upper:toFloat(v)[1],q160:v[1].toString()}]))));
