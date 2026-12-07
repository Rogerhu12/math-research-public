import {I,Z,U,add,sub,mul,div,sq,sqrt,log,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function fixedWidthForcing(){
 const val=x=>toFloat(x)[1],bot=x=>toFloat(x)[0],sum=(...a)=>a.reduce(add,Z),prod=(...a)=>a.reduce(mul,U),mn=(a,b)=>a[1]<b[1]?a:b;
 const eps=I(1/32768),w=I('.019'),top=I('.062'),small=I('.0099'),root2=sqrt(I(2)),fullT=I('11.971');
 function layer(s,width) {
  const b=I(s),d=I(width),r=add(b,d);
  if(r[1]>=top[0])throw Error('Cauchy circle not inside');
  const H=x=>prod(I('3e-8'),exp(prod(log(div(I('.48'),I('3e-8'))),div(sub(x,small),sub(top,small)))));
  const T=x=>prod(I('.00015'),exp(prod(log(div(I(2300),I('.00015'))),div(x,top))));
  const a=div(I(3),d),hh=H(r),tt=T(r),h0=H(b),t0=T(b);
  const hp=add(h0,prod(eps,I('.043'),t0)),ha=mul(a,add(prod(eps,I('.134'),hh),prod(sq(eps),I('.0076'),tt)));
  const rr=sum(prod(I('5.399'),div(h0,eps)),t0,prod(I('1.003'),hp)),rc=add(mul(a,add(hh,prod(eps,I('.043'),tt))),mul(I('1.003'),ha));
  const cc=add(prod(I(2),a,ha),mul(I('1.003'),hp)),P=add(I('.282'),mul(w,hp)),A=add(I('.00025'),mul(w,ha)),W=sub(sub(I('4.419'),sq(P)),sq(A));
  if(W[0]<=I(4)[1])throw Error('polar complex root');
  const F=sum(mul(add(rr,I('8.6')),add(cc,I(30))),sq(add(rc,I('2.6'))),I(60));
  const B=mul(sqrt(mul(I(2),eps)),add(div(prod(sq(w),F),mul(W,sqrt(W))),I('.00001')));
  return {s:b,B,W};
 }
 const windows=[['.019','.003'],['.025','.003'],['.031','.003'],['.036','.003'],['.042','.0035'],['.048','.0035'],['.054','.0035'],['.057','.0035'],['.059','.0028'],['.060','.0019'],['.061','.0009']].map(a=>layer(...a));
 const broad=[[.017,.0012190],[.02191,.0018065],[.02789,.0022714],[.03386,.0028819],[.03983,.0037129],[.04778,.0055072],[.05572,.0102206],[.06366,.0374868],[.07158,.302379]];
 const wideGain=exp(I('1.074')),radius=I('1.2e-12'),de=div(radius,I(16)),wmax=I('1.724'),w2=sq(wmax),pole=I('.00973327'),r=sqrt(I(31)),p=prod(r,I('2.047e-10')),a=mul(I('29.758'),radius),y=mul(I('1.841'),radius),q=prod(r,sum(mul(I(1150),I('2.047e-10')),mul(I(25000),radius))),aa=mul(I('997.858'),radius);
 const Dg=mul(I('1.236'),de),Ds=mul(I('2.01'),Dg),Du=mul(I(14),de);
 const dW=sum(prod(I(2),w2,wideGain,y),prod(wmax,wideGain,sum(mul(I('3.2'),p),mul(I('2.8'),a))),prod(w2,I(6),Ds));
 const geom=(x,field,ratio)=>sum(prod(w2,Ds,field),prod(wmax,Du,ratio),mul(wideGain,x));
 const dx=geom(add(q,mul(I('1.003'),p)),I(10),I('1.58')),dm=geom(add(mul(I(45),p),mul(I('1.003'),a)),I(3),I('1.35')),dc=geom(add(aa,mul(I('1.003'),p)),I(38),I('1.58'));
 const dk=sum(prod(w2,I('5.1'),Ds),prod(w2,I(2500),de));
 const dF=sum(mul(I('36.3'),dx),mul(I('8.6'),dc),mul(I('6.2'),dm),mul(I('9'),dk),mul(I('5.1'),dW));
 const gain=sqrt(fullT),wl=I('.375'),jac=div(U,mul(wl,sqrt(wl)));
 const extra=mul(gain,sum(prod(jac,dF),prod(I(380),I('1.51'),jac,div(dW,wl)),prod(I(380),jac,w2,Ds),prod(I(66),I('1.683e-9'))));
 if(extra[1]>=I('.006')[0])throw Error('complete exterior change');
 const exterior=add(I('.302379'),extra);
 const output=[];
 for(const [j,e] of [[128,-4],[192,-5],[256,-7],[384,-10],[512,-12],[1120,-28],[2049,-52],[4097,-106],[8192,-214]]){
  const J=I(j),omega=sqrt(add(U,sq(mul(I(3),J)))),shift=mul(I(-e),log(I(10))),arg=s=>sub(shift,mul(s,J));
  const eligible=windows.filter(row=>arg(row.s)[1]<I(110)[0]);
  const piece=eligible.map(row=>mul(row.B,exp(arg(row.s)))).reduce(mn),exteriorPart=broad.filter(([sigma])=>arg(I(String(sigma)))[1]<I(110)[0]).map(([sigma,norm])=>mul(add(I(String(norm)),extra),exp(arg(I(sigma))))).reduce(mn),all=mul(root2,sqrt(add(sq(piece),sq(exteriorPart))));
  output.push({j,power10:e,weak:val(div(all,omega)),one:val(all),two:val(mul(all,omega))});
 }
  const source=I('4.448e-9');
 function combined(j,order){
   const J=I(j),wave=sqrt(add(U,sq(mul(I(3),J)))),prior=sqrt(add(U,sq(I(3*(j-1))))),a=windows.map(row=>mul(row.B,exp(mul(I(-j),row.s)))).reduce(mn);
   const b=broad.map(([sigma,norm])=>mul(add(I(String(norm)),extra),exp(mul(I(-j),I(String(sigma)))))).reduce(mn);
   const high=mul(root2,sqrt(add(sq(a),sq(b)))),low=mul(source,prior);
   return order===1?sqrt(add(sq(low),sq(high))):sqrt(add(sq(mul(low,prior)),sq(mul(high,wave))));
 }
 const allLoss=[1,2].map(order=>{let choice=128,cost=combined(choice,order);for(let j=129;j<=300;j+=1){const a=combined(j,order);if(a[1]<cost[1]){choice=j;cost=a;}}return {j:choice,upper:val(cost)};});
 return {allLoss,narrowH:3e-8,wideH:.48,exterior:val(exterior),exteriorChange:val(extra),windows:windows.map(v=>[bot(v.s),val(v.B),bot(v.W)]),tail:output};
}
const result=fixedWidthForcing();
if(result.allLoss[0].upper>=2.559e-6||result.allLoss[1].upper>=.001362||result.tail.find(x=>x.j===1120).one>=.06669)throw Error('complete angular losses');
console.log(JSON.stringify(result));
