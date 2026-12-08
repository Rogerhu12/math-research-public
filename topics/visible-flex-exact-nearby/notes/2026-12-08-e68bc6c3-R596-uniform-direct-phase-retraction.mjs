import {I,U,add,sub,mul,div,sq,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...v)=>v.map(I).reduce(add,I(0)),T=(...v)=>v.map(I).reduce(mul,U);
const D=(x,y)=>div(I(x),I(y)),root=x=>sqrt(I(x)),hi=x=>toFloat(x)[1],lo=x=>toFloat(x)[0];
const len=I('.01515'),t0=D(1,1024),dk=I('.000101'),mu=sub(sub(I('2.2735'),T('47.86',len)),D(dk,t0));
const dB=I('.0015'),dW=I('.01'),C=sub(I('.386'),dB),W=sub(I('.629'),dW);
const df=A(T('7.526',dB),T(A('8.153',dB),dB),T('2.286',dB),sq(dB),T('.04',dW),T('.000379','4.436'));
const sigma=A('.036364',T('4.42',A(D(dB,C),D(T('8.153',dB),T('.386',C)))),
              D(T('.0000027',A('8.153',dB)),C),D(T(A('.0028',df),'2.633'),T(C,W)));
const weight=exp(A(T(sigma,len),T(96,'.000000208')));
const J0=D(sub(root(len),root(t0)),root(mu));
const J2=D(sub(D(1,root(t0)),D(1,root(len))),T(2,mu,root(mu)));
const ell=D(7,2048),d=sq(ell),u=I('.393'),p=I('2.100'),a=I('.182'),A0=I('2.32'),A1=I('.789'),A2=I('3.132');
const iw2=D(1,sq(I('1.5814'))),cb=I('.471'),Wb=I('1.138');
const dC=A(T(iw2,A(T(A2,d),T(A(T(u,A0),p),ell))),T(2,d,'2.101'));
const dM=A(T(iw2,A(T(A1,ell),T(u,A1,d),T(a,ell))),T(2,d,'.182'));
const dw=A(T(2,A0,d),T(2,iw2,A(T(p,A0,ell),T(a,A1,d))),T(2,d,'7.56'));
const regular=T(weight,len,A(T(D('1.5952',root(Wb)),A(dM,T(D('.182',cb),dC))),
                  T('.192',A(d,D(dC,cb),D(dw,T(2,Wb))))));
const clock=T(dk,J2),suffix=T(sub(weight,U),J0),direct=sub(I('.005173085'),A(clock,suffix,regular));
if(lo(mu)<=1.444||hi(sigma)>=.771||hi(weight)>=1.0118||lo(direct)<=.00346)throw Error('direct nonlinear physical phase');
console.log(JSON.stringify({mu:lo(mu),dF:hi(df),suffixRate:hi(sigma),weight:hi(weight),rootPrice:hi(clock),weightPrice:hi(suffix),regular:hi(regular),direct:lo(direct)}));
