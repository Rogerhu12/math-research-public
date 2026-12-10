import {readFileSync} from 'node:fs';
import {I,U,Z,add,sub,mul,div,abs,exp,sq,sqrt,toFloat} from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {amplitudeCells} from '../2026-12-07-e68bc6c3-R549-projected-finite-part.mjs';
const data=JSON.parse(readFileSync(new URL('../2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url)));
const clock=amplitudeCells(data,2);
for(const t of [4.671418214845624,6.230920331077979]){
  const row=clock(t-.0001500001,t+.0001500001);
  for(const [j,key,limit] of [[0,'u','.4'],[1,'k','.006']]){
    const size=v=>v.reduce((m,x)=>{const b=abs(I(x));return b>m?b:m;},0n);
    const hi=add([0n,size(row[key])],mul([0n,size(row.eta[j])],I('1.337e-10')));
    if(hi[1]>=I(limit)[0])throw Error('root metric interval');
  }
}
const S=(...z)=>z.map(I).reduce(add,Z),M=(...z)=>z.map(I).reduce(mul,U);
const D=(x,y)=>div(I(x),I(y)),diff=(x,y)=>sub(I(x),I(y)),up=x=>toFloat(x)[1];
const R=I('.0022'),rf=I('.0018'),r=I('.00136'),h=I('.00001'),lam=I(2);
const CF=I('.45'),W=I('.612'),w=I('.993'),wb=I('1.613'),u=I('.4'),k=I('.006');
const C=I('12.252'),V=I('1.476'),X=I('8.217'),p=I(3);
const ct=S(D(V,diff('.005',R)),M(u,S(C,X)),D(M(k,p),sq(w)));
const wt=M(2,S(M(p,X),M('1.5',V)));
const xfer=exp(M(h,S(u,D(ct,CF),D(wt,M(2,W)))));
function below(a,v){if(I(a)[1]>=I(v)[0])throw Error('failed bound '+v);}
below(S(CF,M(ct,h)),'.456'); below(M('5.224934','1.000230',xfer),'5.30');below(M('1.975133','1.000230',xfer),'2.01');
const q=I('5.30'),d=I('2.01'),a=D(V,CF),b=M(lam,d),kk=D(k,sq(lam)),n=D(R,diff(R,r)),nf=D(rf,diff(rf,r)),B=M(n,S(a,b)),ball=I('1e-5');
const br=S(B,ball),brmin=diff(r,M(h,br));below('.00114',brmin);
const grad=D(M(R,S(a,b)),sq(diff(R,r)));
const lips=S(grad,M(u,S(1,M(n,S(sq(a),M(kk,sq(b)))),M(br,S(M(2,n,a),ball)))));
const frc=S(D(M(n,rf),M(sq(CF),sq(diff(rf,r)))),
 M(nf,S(D(M(u,S(a,b)),sq(CF)),D(M(b,p),M(CF,W)))));
const ans=[];
for(const [where,integral,peak] of [['S','1.12586e-11','7.782e-6'],['N','8.0811e-12','3.858e-8']]){
 const e=M(exp(M(h,lips)),frc,integral);below(e,ball);
 const x=D(M(q,e),lam),den=diff(1,x);
 const cp=D(M(C,x),den),mp=D(S(M(V,x),M(C,e)),den);
 const xp=S(D(S(M(V,a,x),M(2,V,e),M(C,sq(e))),den),D(M(sqrt(I('7.278')),k,e),M(w,lam)),D(peak,CF));
 const dU=D(M(wb,S(mp,xp)),sqrt(W)),z=sqrt(S(sq(I('1.531')),sq(I('.709')),'7.278'));
 const Ua=D(M(wb,S(X,V)),sqrt(W)),dz=M(h,dU,z,exp(M(h,S(Ua,dU))));
 const fixedq=D(q,den),fixedm=M(fixedq,S(a,e)),fixeda=S(M(fixedq,sq(S(a,e))),M(k,S(d,D(e,lam))));
 const ss=S(xp,D(M(fixeda,dz),w)),st=S(mp,D(M(fixedm,dz),w)),tt=S(cp,D(M(fixedq,dz),w));
 const val=M(S(z,D(dz,2)),dz);for(const x of [ss,st,tt,val,dz,D(dz,w)])below(x,'1e-4');
 ans.push({where,curvaturePair:up(e),ss:up(ss),st:up(st),tt:up(tt),height:up(val),frame:up(dz)});
}
console.log(JSON.stringify({strip:toFloat(brmin)[0],angularCost:up(br),lipschitz:up(lips),source:up(frc),legs:ans}));
