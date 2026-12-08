import {I,U,Z,add,div,mul,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const sum=(...v)=>v.map(I).reduce(add),prod=(...v)=>v.map(I).reduce(mul),quot=(a,b)=>div(I(a),I(b)),up=x=>toFloat(x)[1];
const test=(x,y)=>{if(x[1]>=I(y)[0])throw Error('upper gate '+up(x)+' >= '+y);};
const fac=[1,1,2,6],jet=fn=>fac.map((_,t)=>fac.map((_,a)=>t+a>3?Z:I(fn(t,a)))),constant=x=>jet((t,a)=>t+a?0:x);
const scaled=(f,v)=>jet((t,a)=>prod(f[t][a],v)),plus=(...fs)=>jet((t,a)=>sum(...fs.map(f=>f[t][a])));
function times(f,g){return jet((t,a)=>{let v=Z;for(let l=0;l<=t;l++)for(let b=0;b<=a;b++)v=add(v,prod(f[l][b],g[t-l][a-b]));return v;});}
const diff=(f,i,j)=>jet((t,a)=>t+a+i+j>3?Z:prod(f[t+i][a+j],quot(fac[t+i]*fac[a+j],fac[t]*fac[a])));
function power(f,floor,p){const x=scaled(f,quot(1,floor));x[0][0]=Z;let factor=U,T=constant(1),s=T;
 for(let j=1;j<=3;j++){T=times(x,T);factor=prod(factor,quot(Math.abs(p+1-j),j));s=plus(s,scaled(T,factor));}
 const base=p<0?quot(1,floor):f[0][0],u=Math.abs(2*p)%2?sqrt(base):base,N=Math.abs(2*p)%2?Math.abs(2*p):Math.abs(p);return scaled(s,prod(1,...Array(N).fill(u)));}
const wide=[['1.708','2.184','37.431','1101.443'],['2.175','2.765','52.404'],['3.970','9.906'],['37.095']];
const unknown=[['3.673e-10','3.71e-9','6.42e-7'],['2.10e-8','2.91e-6'],['1.142e-5'],[167]];
const x=I('2.208e-7'),pulse=[prod('2.32','.0000117'),prod('2.32','.00342'),I('2.32')];
const delta=(t,a)=>{const j=Math.min(a,unknown[t].length-1),h=prod(3990,unknown[t][j],138n**BigInt(a-j));return t===3?h:sum(h,prod('1.72',x,pulse[t],9n**BigInt(a)));};
test(exp(prod(46,'2.57','.07')),3990);test(exp(prod(3,'2.57','.07')),'1.72');
const v=jet((t,a)=>quot(sum(wide[t][a],delta(t,a)),fac[t]*fac[a]));
const dp=delta(1,0),da=delta(0,1),dw=prod('5.1e-12',2,45);
const wd=sum(prod(2,delta(0,0)),quot(sum(prod(dp,sum(prod(2,'2.175'),dp)),prod(da,sum(prod(2,'2.184'),da)),dw),prod('.99','.99')));
const cd=quot(sum(delta(0,2),prod('1.1',dp),prod('1.4e-8','2.175'),dw),prod('.99','.99'));
test(cd,'.00466');test(wd,'.00451');
const mt=a=>jet((t,j)=>j?0:quot(a[t],fac[t]));
const w=mt(['1.724','1.90',4,50]),u=mt(['1.1','.93',22,36000]),k=mt(['.93',22,36000,0]);
const p=diff(v,1,0),a=diff(v,0,1),w2=times(w,w),iw=power(w,'.99',-2);
const W=plus(scaled(v,2),times(iw,plus(times(p,p),times(a,a))));
const b=plus(constant(1),times(iw,plus(diff(a,0,1),times(u,p))));
const ss=plus(constant(1),times(iw,plus(diff(p,1,0),times(u,p)))),m=times(iw,plus(diff(a,1,0),times(u,a)));
const ib=power(b,'.45',-1),iW=power(W,'.64',-1),det=plus(times(ss,b),times(m,m)),F=plus(det,times(k,times(W,iw)));
const h=times(plus(times(u,ss),times(p,times(F,iW))),ib),g=plus(scaled(times(p,times(det,times(ib,iW))),2),u),c=times(m,ib);
const l=scaled(times(diff(W,0,1),iW),'.5'),iq=times(power(w,'.99',-1),times(ib,power(W,'.64',.5))),lg=plus(times(diff(b,0,1),ib),l);
const lap=times(times(iq,iq),plus(diff(l,0,1),times(l,l),times(lg,l)));
const pot=times(times(times(w2,w),iq),plus(scaled(times(k,times(iw,power(W,'.64',-.5))),2),scaled(times(F,power(W,'.64',-1.5)),3)));
const B=plus(scaled(plus(diff(g,1,0),times(c,diff(g,0,1))),'.5'),scaled(times(g,g),'.25'),scaled(times(h,g),'.5'),times(k,lap),pot);
const dh=sum(h[1][0],prod(sum(c[0][0],iq[0][0]),h[0][1]));
test(B[0][0],'3.43e8');test(h[0][0],2700);test(dh,'3.70e8');
console.log(JSON.stringify({Werror:up(wd),Cerror:up(cd),B:up(B[0][0]),H:up(h[0][0]),DH:up(dh)}));