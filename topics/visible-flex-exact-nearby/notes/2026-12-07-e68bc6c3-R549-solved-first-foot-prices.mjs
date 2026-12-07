// Outward Q128 arithmetic for the complete m=3 solved shell columns.
const U=1n<<128n;
const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
const ceil=(a,b)=>-floor(-a,b);
function I(v){
 const [part,ex='0']=String(v).toLowerCase().split('e');
 const [integer,frac='']=part.split('.');
 const power=Number(ex)-frac.length;
 const numerator=BigInt((integer||'0')+frac)*U*10n**BigInt(Math.max(0,power));
 const den=10n**BigInt(Math.max(0,-power));
 return [floor(numerator,den),ceil(numerator,den)];
}
const low=a=>a.reduce((x,y)=>x<y?x:y),high=a=>a.reduce((x,y)=>x>y?x:y);
const plus=(...a)=>a.reduce(([l,h],[s,t])=>[l+s,h+t],I(0));
const minus=(a,b)=>[a[0]-b[1],a[1]-b[0]];
const times=(...a)=>a.reduce((x,y)=>{const t=x.flatMap(v=>y.map(w=>v*w));return[floor(low(t),U),ceil(high(t),U)];},I(1));
const div=(a,b)=>{if(b[0]<=0n)throw Error('denominator');return times(a,[floor(U*U,b[1]),ceil(U*U,b[0])]);};
const sq=a=>times(a,a),abs=a=>[0n,high([-a[0],a[1]])];
function intsqrt(n){
 if(n<0n)throw Error('radicand');if(n<2n)return n;
 let r=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 for(;;){const y=(r+n/r)>>1n;if(y>=r)return r;r=y;}
}
const rt=a=>[intsqrt(a[0]*U),1n+intsqrt(a[1]*U)];
const hyp=(a,b)=>rt(plus(sq(a),sq(b)));
const up=x=>Number(x[1])/Number(U)*(1+3e-15)+1e-30;
const down=x=>Number(x[0])/Number(U)*(1-3e-15)-1e-30;
const fee=(m,r)=>plus(I(m),[-I(r)[1],I(r)[1]]);
const one=I(1),hz=I('1.000003'),alpha=I('.304343'),beta=I('.004130'),az=I('.09738581');
const ms=I(28621),gap=I('.00261975141'),s=I('.00036448590'),sigma=I('.000426481091'),eL=I('.000041492');
const normI=plus(one,div(rt(I(82)),times(I(1449),I('3.14'))));
const angle=I('.021199'),eps=I('.000000000043');
const typeChange=I('.000181366'),geom=I('1.761602e-10');
const obs=[
 {raw:'1.138971e-7',h:'.000013634',Z:'2.729851e-10',left:['5.023657644443133e-9','1.338595155e-9'],dot:['-4008295294097201658602713275953353','-4008295294097201658602713275874948']},
 {raw:'1.202798e-7',h:'.000013732',Z:'3.289453e-10',left:['5.005572270998053e-9','1.409227966e-9'],dot:['-3993865291880717488230657796123411','-3993865291880717488230657796045006']}];
const w=I('1.594'),wmin=I('1.5816'),iw2=div(one,sq(wmin)),W=I('1.1488'),C=I('.474'),MD=I('.1781');
const p=I('2.096'),a=I('.1781'),u=I('.391'),A=I('2.319475'),Ad=I('.788364'),Add=I('3.131726');
const hp=div(I(7),I(2048)),hh=sq(hp),L=I('.01515');
const DC=plus(times(iw2,plus(times(Add,hh),times(plus(times(u,A),p),hp))),times(I(2),hh,I('2.097')));
const DM=plus(times(iw2,plus(times(Ad,hp),times(u,Ad,hh),times(a,hp))),times(I(2),hh,MD));
const DW=plus(times(I(2),A,hh),times(I(2),iw2,plus(times(p,A,hp),times(a,Ad,hh))),times(I(2),hh,I('7.531')));
const regular=times(I('1.00056'),L,plus(times(div(w,rt(W)),plus(DM,times(div(MD,C),DC))),times(I('.19'),plus(hh,div(DC,C),div(DW,times(I(2),W))))));
const qmin=I('.002'),dk=I('1.032e-9');
const weight=times(I('.000104'),div(L,times(I(2),rt(qmin))));
const root=div(times(I('1.00056'),L,dk),times(I(4),qmin,rt(qmin)));
const direct=minus(I('.005173085'),plus(regular,weight,root));
const KW=times(I('3.006e-9'),rt(I('.0171')),I(10),div(DC,C));
const rows=obs.map((o,j)=>{
 const bZ=times(hz,I(o.raw)),Y=plus(I(o.raw),times(alpha,bZ));
 const action=plus(abs(plus(fee(...o.left),times(sigma,o.dot.map(BigInt)))),I(o.Z),times(eL,normI,I(o.h)));
 const proj=div(plus(action,times(angle,Y)),rt(minus(minus(one,eps),sq(angle))));
 const nodal=hyp(div(proj,s),div(Y,gap));
 const err=plus(times(nodal,plus(one,times(hz,hyp(alpha,beta)))),div(times(hz,bZ),az));
 const response=plus(times(plus(I(o.h),err),plus(one,times(ms,typeChange))),times(ms,plus(geom,KW)));
 const fieldPhase=times(response,hyp(I('7.565466'),div(I('13.026531'),I(16))));
 return {pair:up(action),effectiveNorm:up(Y),firstProjection:up(proj),nodalError:up(nodal),wholeError:up(err),geometricResponse:up(response),phaseFeedback:up(fieldPhase),...(j===0?{firstLower:down(minus(direct,fieldPhase))}:{})};
});
const result={regular:up(regular),exponential:up(weight),metricRoot:up(root),fixedFirstLower:down(direct),externalColumn:up(KW),rows};
if(result.fixedFirstLower<=.00504||rows[0].firstLower<=.00067||rows[0].geometricResponse>=.000574)throw Error(JSON.stringify(result));
console.log(JSON.stringify(result,null,2));
