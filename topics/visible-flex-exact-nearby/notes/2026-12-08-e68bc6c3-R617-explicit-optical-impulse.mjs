import {I,add,mul,sub,div,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...a)=>a.map(I).reduce(add),M=(...a)=>a.map(I).reduce(mul),R=(x,y)=>div(I(x),I(y));
const b='.385', w='.627', p='2.65', a='.90', B='1.145', iw='1.112', q='.921', n='1.561';
const dp='.000020',da=dp,dB='.000010',dM='.000018',dW='.000002',dlog='1e-10',dq='.000003281',du='1.4e-8';
const trueF='3.121527e-8',baseF=M(n,'1.885001e-9');
const invB=R(1,b),invW=R(1,w),iw2=M(iw,iw),izlo=sqrt(I(w));
const dl1=M(2,iw,R(1,izlo),A(da,M(B,dp,invB),M(p,dM,invB),M(p,B,dB,invB,invB)));
const ell0=M(2,iw,R(1,izlo),A(a,M(B,p,invB)));
const dl=A(dl1,M(ell0,A(M('1.00001',dlog),M('.50001',dW,invW))));
const dg0=A(du,M(2,iw2,invB,A(M(q,dp),M(p,dq),M(p,q,dB,invB),M('2.00001',p,q,dlog))));
const dg=A(M(n,dg0),M(2,p,invB,invW,A(trueF,baseF)));
const Iz=M(dq,'5.156'), IFz=A(M(67,trueF),R(A('1.532860e-10','9.524792e-11'),sqrt(I(2))));
const rate1=A(M('.5',dg),M('.5','.96',n,dl),M('.5',ell0,Iz),M('2.74',exp(I('.015657')),Iz));
const rate2=A(M('.5',dg),M(2,R(exp(I('.385036')),'2.74'),invB,A(Iz,M('.96',n,dB,invB))),
 M(3,R(exp(I('.385036')),'2.74'),invB,invW,'1.726','1.726',IFz));
const tail=M(2,'.000102',A(M('.5',A('13.2',M('.05',ell0))),M('2.74',exp(I('.015657')),'.05'),M(2,R(exp(I('.385036')),'2.74'),invB,'.05')));
const reg=A('1.882200054','.765534753',rate1,rate2,tail);
const impulse=M('.5','2.442052',sqrt(R('4.426','.630')),exp(reg)),fiber=M(impulse,'2.094396');
const rp0=R(M('.919527167','.89830158',exp(I('-.0000635')),exp(I('-.008755209'))),M('1.000025','1.005903'));
const rp1=R(M('.919527625','1.14360110',exp(I('.0000635')),exp(I('.258580459'))),M('.999975','.994097'));
const factor=M(rp1,'1.515',iw,R(1,'.630'));
// The two smooth rows and the short sleeves have different singular-time weights.
const smooth=A('2.147170e-7','2.626104e-6'),smoothRoot=A('1.882696e-7','2.505536e-6','2.257304e-6','.000023503905');
const totalU3=M(factor,A(M(29,'.469702990'),M(67,smooth),R(smoothRoot,sqrt(I(2)))));
const Hcore=M(4,sqrt(sqrt(I('.00002'))),A('3.263226e-7','1.099393e-6'));
const weightedU3=M(factor,A(M(29,sqrt(I(29)),'.469702990'),M(152,sqrt(I(152)),smooth),Hcore));
if(toFloat(reg)[1]>=2.651514||toFloat(impulse)[1]>=45.877306||toFloat(fiber)[1]>=96.085246
 ||toFloat(R(rp1,rp0))[1]>=1.718||toFloat(factor)[1]>=3.663752)throw Error('current Green or slot reserve');
const current={dg,dl,Iz,IFz,reg,impulse,fiber,rp0,rp1,factor,totalU3,weightedU3};
console.log(JSON.stringify(Object.fromEntries(Object.entries(current).map(([k,v])=>[k,toFloat(v)]))));