import {I,add,mul,div,sqrt,exp,neg,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const P=(...xs)=>xs.map(I).reduce(mul),A=(...xs)=>xs.map(I).reduce(add),R=(x,y)=>div(I(x),I(y)),u=x=>toFloat(x)[1];
export function currentPropagation(){
 const c='.386',W='.630',w='1.726',Fs='3.121527e-8';
 const diag=A(P(R('1.003',c),A(P('.0105','.001800001'),P('.000291','1.028e-8'))),P(R(P(3,'2.65'),P(c,W)),Fs));
 const Fv=R(P(3,w,w),P(W,W,sqrt(I(W))));
 const weighted=P(Fv,A(P(67,Fs),R(A('1.532860e-10','9.524792e-11'),sqrt(I(2)))));
 const Iv=weighted;
 const dI=I(49),a=I(25);
 const g1=exp(P('.5',A(diag,P(R(a,2),Iv))));
 const g0=exp(P('.5',A(diag,P(sqrt(a),A(1,R(sqrt(dI),3)),Iv))));
 const qr=exp(A('1e-8',neg(log(A(1,R('-.000053','.242')))),P('-.5',log(A(1,R('-.000013','.612'))))));
 const E=exp(P('1.561','.0017'));
 const wr=I('1.000001'),Wr=I('1.000025');
 const jac=P(qr,qr,E),ar=P(qr,E,wr),dr=P(qr,E,wr,Wr);
 const extra=P('.25',jac,'1.292','1.976','5.225','.0037',R('.0017','.00235'));
 // The positive baseline Qstart * (1/Qstart) / radius occurs on every launch.
 const core=A(P(jac,wr,Wr),extra);
 const ax=P(ar,core),s=P(sqrt(dr),ax),weak=P(sqrt(dr),'1.0002');
 const S=P(s,g1),V=P(weak,g0);
 const pair=P(S,V),hp=I('1132.908');
 const hh=P(g1,g0,'484.796'),ph=P(hp,'1.008',g1,g0);
 const pp=P(pair,'5543.577');
 const aa=A(pp,neg(hh));
 const total=P('.5',A(hh,pp,sqrt(A(P(aa,aa),P(4,ph,ph)))));
 const hyp=(a,b)=>sqrt(A(P(a,a),P(b,b)));
 const N=1062,gh=hyp(25,A(21000,P(25,N))),gp=A(1275,P(3,N));
 const tests=[[P(16,gh),P(16,gp)],[hyp(P(3,N),A(P(1275,N),P(3,N,N))),A(P(14400,N),P(53,N,N),133)]];
 const columns=[[gh,gp],[I(0),I(1)]];
 const K=tests.map(([h,p])=>columns.map(([b,c])=>A(P(h,A(P(hh,b),P(ph,c))),P(p,A(P(ph,b),P(pp,c))))));
 const norms=[A(K[0][0],P(2200,K[0][1])),A(R(K[1][0],2200),K[1][1])];
 return {rate1:u(g1),rate0:u(g0),densityRatio:u(qr),realExponential:u(E),
  jac:u(jac),first:u(ax),extra:u(extra),launchStrong:u(s),launchWeak:u(weak),
  history:K.map(k=>k.map(u)),historyRows:norms.map(u),paired:u(pair),moment:u(pp),hh:u(hh),hp:u(ph),total:u(total),
  ss8:u(P(pair,'541.790')),sn8:u(P(pair,'327.584')),nn8:u(P(pair,'220.244')),
  impulseS:u(P('144.363',g0,sqrt(ar))),impulseN:u(P('47.351',g0,sqrt(ar)))};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('R607-causal-propagation-prices.mjs'))
 console.log(JSON.stringify(currentPropagation()));