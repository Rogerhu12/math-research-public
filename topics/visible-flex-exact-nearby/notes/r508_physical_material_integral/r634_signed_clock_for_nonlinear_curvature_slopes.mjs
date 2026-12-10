import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { I,U,Z,add,sub,mul,div,exp,sqrt,sq,log,toFloat } from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

const S=(...v)=>v.map(I).reduce(add,Z),M=(...v)=>v.map(I).reduce(mul,U),D=(a,b)=>div(I(a),I(b)),hi=q=>toFloat(q)[1],rad=q=>sqrt(I(q));
const gt=(x,y)=>I(x)[0]>I(y)[1],lt=(x,y)=>{if(!gt(y,x))throw Error('failed strict bound');};
const bytes=readFileSync(process.argv[2]);
if(createHash('sha256').update(bytes).digest('hex')!=='c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599')throw Error('R607 metric clock');
const rows=JSON.parse(bytes),mid=5.45176731631273;
if(rows.length!==3483||rows.some((r,i)=>r.r<=r.l||(i&&r.l>rows[i-1].r)))throw Error('physical coverage');
const ans=[];
for(const dir of [-1,1]){
 let clock=Z,u0=I('1e-9'),uk=I('1e-9');
 for(const r of rows){
   const l=dir<0?r.l:Math.max(r.l,mid-1e-14),h=dir<0?Math.min(r.r,mid+1e-14):r.r;
   if(l>=h)continue;
   const dt=sub(I(h),I(l)),qt=Math.max(0,dir<0?-r.qt[0]:r.qt[1]),up=Math.max(0,r.u[1]);
   u0=S(u0,M(dt,up));uk=S(uk,M(dt,up,Math.max(0,r.q[1])));
   if(qt){if(r.q[0]<=0)throw Error('non-dissipative zero-clock cell');clock=S(clock,M(dt,D(qt,M(2,r.q[0]))));}
 }
 lt(clock,dir<0?'.976024':'.414424');
 // Coarser integral prices are valid on subintervals of every metric in the tube.
 const A=I('5.017972'),B=I('2.654876'),Ulog=log(D('1.612','.994'));
 const gain=exp(dir<0?S(Ulog,M('4.5',A),B,clock):S(A,M('4.5',B),clock));
 const C=D('1.146668','.355933'),d=D(rad('4.438177'),M('.994','.355933'));
 const Aq=M(u0,sq(C)),Bq=M(uk,sq(d));
 const fine=exp(dir<0?S(u0,M('4.5',Aq),Bq,clock):S(Aq,M('4.5',Bq),clock));
 ans.push({dir,positiveLogVariation:hi(clock),gain:hi(gain),signedClockGain:hi(fine)});
}
const w=I('1.726'),W=I('.630'),a=D(M(w,'8.22'),rad(W)),m=D(M(w,'1.142'),rad(W)),q=D(M(w,'7.526'),rad(W));
const eta=rad(S('4.426',sq(I('1.530')),sq(I('.708'))));
const et=M(eta,rad(S(sq(a),sq(m)))),ex=M(eta,rad(S(sq(I('1.003')),sq(m),sq(q))));
const multiplier=S(eta,rad(S(sq(S(w,et)),sq(S(w,ex)))));
lt(multiplier,'71.210'); console.log(JSON.stringify({ends:ans,rawMultiplier:hi(multiplier),originalCurvatureDual:hi(M(multiplier,'1.220e-15'))}));
