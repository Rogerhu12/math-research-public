import {I,Z,U,add,sub,mul,div,sq,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directionalRowsForLockedField} from './2026-12-07-e68bc6c3-R567-complete-sixteen-mode-degree.mjs';
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
export function separatedHead(mid,rows) {
 const hi=a=>toFloat(a)[1],sum=(...v)=>v.reduce(add,Z),prod=(...v)=>v.reduce(mul,U),hyp=(a,b)=>sqrt(add(sq(a),sq(b)));
 const raw=I('13890.21'),lw=I('.04777'),sw=I('.017'),k=I('5.1'),w=I('1.724'),w2=sq(w),P=I('1.55'),a=I(1),X=I('8.29'),C=I('20.46'),M=I('2.012'),W=I('7.82'),lo=I('.535'),J=div(U,mul(lo,sqrt(lo)));
 let v=Array(6).fill(Z);
 for(let i=0;i<mid.upper.length;i++)if(mid.groups[i]<7.11&&mid.groups[i+1]>4.29) v=v.map((p,j)=>{const q=mul(I('1.25'),I(rows.jets[i][j]));return p[1]>=q[1]?p:q;});
 const cf=[I('1e-10'),I('5e-9'),I('1e-9'),I('.000006'),I('.00000011'),I('.00000006')],tiny=I('1e-8'),B=exp(mul(I(15),sw)),V=v.map((p,i)=>mul(B,add(p,cf[i])));
 const pert=(p,b,s)=>sum(p,prod(I('2.001'),tiny,add(U,b)),prod(I('1.113'),tiny,s));
 const dx=pert(V[3],I('8.152'),I('1.515')),dm=pert(V[4],I('1.141'),I('.515')),dc=pert(V[5],I('7.525'),I('1.515'));
 const dW=sum(mul(I(2),V[0]),prod(I('3.04'),V[1]),prod(I('1.04'),V[2]),prod(I(6),tiny)),dk=I('.000002');
 const Fn=sum(I('2.2e-7'),prod(I('7.53'),dx),prod(I('8.16'),dc),prod(I('2.29'),dm),sq(dm),prod(k,dW),prod(dk,I('7.01')));
 const narrow=div(prod(I('2.36'),Fn),I('.24')),gn=I('1.235'),g2=I('2499.092'),du=I('14.74'),etaN=div(prod(sqrt(I('2.82')),w2,I('2.36'),Fn,sum(prod(I(2),gn,add(U,div(U,I('.24')))),div(mul(du,I('1.516')),I('.24')))),I(16));
 const dA=add(prod(I(2),gn,add(U,X)),mul(du,P)),dC=add(prod(I(2),gn,add(U,C)),mul(du,P)),dM=add(prod(I(2),gn,M),mul(du,a)),dK=add(g2,prod(I(2),gn,k)),dw=prod(I(2),gn,add(sq(P),sq(a))),F=sum(mul(X,C),sq(M),mul(k,W)),dF=sum(mul(C,dA),mul(X,dC),prod(I(2),M,dM),mul(k,dw),mul(W,dK));
 const etaBroad=div(prod(sqrt(I('11.971')),w2,J,sum(dF,mul(F,add(mul(I(2),gn),div(mul(I('1.5'),dw),lo))))),I(16));
 const pot=prod(w2,J,sum(mul(I(2),k),div(mul(I(3),F),lo)));
 const channels={wideGradient:130,widePotential:10000,wideMetric:50000,wideExternal:230,cap:31,capMetric:1};
 if(etaBroad[1]>=I(channels.wideMetric)[0]||pot[1]>=I(channels.widePotential)[0]||narrow[1]>=I('.007')[0]||etaN[1]>=I('.07')[0])throw Error('coefficient gate '+JSON.stringify([hi(Fn),hi(narrow),hi(etaN),hi(etaBroad),hi(pot)]));
 function blocks(j,power) {
 const frequency=sqrt(add(U,I(9*j*j))),rf=sqrt(frequency),wideExp=exp(sub(mul(I(-power),log(I(10))),mul(lw,I(j-15)))),narrowExp=exp(sub(mul(I(-power),log(I(10))),mul(sw,I(j-15))));
 const field=mul(sqrt(I(2)),add(mul(wideExp,sum(I(130),div(I(10000),frequency),div(I(31),rf))),mul(narrowExp,narrow)));
 const eta=mul(sqrt(I(2)),add(mul(wideExp,add(div(I(50000),frequency),div(U,rf))),mul(narrowExp,div(etaN,frequency))));
 const kw=mul(sqrt(I(2)),mul(wideExp,div(I(230),frequency))),left=hyp(field,wideExp),right=hyp(hyp(field,eta),kw),feedback=prod(raw,left,right);
 return {j,displayPower:power,highToLow:hi(left),lowToHigh:hi(right),feedbackPower:2*power,feedback:hi(feedback),oneLoss:hi(mul(frequency,feedback)),twoLoss:hi(mul(sq(frequency),feedback))};
 }
 return {narrowF:hi(Fn),narrowEta:hi(etaN),broadEta:hi(etaBroad),broadPotential:hi(pot),channels,blocks:[[128,0],[256,0],[355,0],[512,-3],[1120,-8],[2049,-15],[4097,-29],[8192,-59]].map(([j,k])=>blocks(j,k)) ,narrow:hi(narrow)};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=name=>JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-'+name+'.json',import.meta.url),'utf8'));
 const mid=read('R539-middle-radial-coefficient-receipt'),outer=read('R539-outer-polar-coefficient-receipt');
 console.log(JSON.stringify(separatedHead(mid,directionalRowsForLockedField(mid,outer)),null,2));
}
