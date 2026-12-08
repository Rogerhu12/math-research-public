import {I,U,Z,add,sub,mul,div,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...x)=>x.map(I).reduce(add),P=(...x)=>x.map(I).reduce(mul),D=(x,y)=>div(I(x),I(y)),S=x=>sqrt(I(x)),up=x=>toFloat(I(x))[1],lo=x=>toFloat(I(x))[0],sq=x=>P(x,x);
const lt=(a,b)=>{if(I(a)[1]>=I(b)[0])throw Error('gate '+up(a)+' >= '+lo(b))};
const rad=I('.00292'),tube=I('.0072'),hr=I('.00401975552'),hd=I('.042495611'),hn=I('.0073413'),bn=I(2),gb=P('1.963846524',D('1.14','.86')),bm=D(1,P('1.358273','1.0073413'));
const gM=P(D('1.358273','.820988'),D('1.0073413','.9926651')),gm=D(1,gM);
const centerGn='1.14',spanGn='.546';lt(gM,A(centerGn,spanGn));lt(sub(I(centerGn),I(spanGn)),gm);
const asinh=x=>log(A(x,S(A(1,sq(x))))),avg=(a,b,y,w)=>{const q=P(asinh(D(b,a)),D(y,w));return P(a,D(sub(exp(q),exp(P(-1,q))),P(2,q)));};
const candidate=I('1.755'),sm=D(P(2,rad),A(1,candidate)),hi=P(candidate,sm);
lt(A(centerGn,avg(spanGn,A(gb,centerGn),sm,tube)),candidate);
const hSmall=avg(hn,hd,rad,hr),hBig=avg(hn,hd,hi,hr);
const lsmall=P(sub(U,hSmall),D(2,A(1,candidate))),dSpace=P(sub(U,hBig),rad),ratio=D(lsmall,A(1,hBig)),reserve=D('.00003',sub(U,hd));
const wide=A(hi,reserve),big=A(P(hi,A(1,hBig)),'.00003');
lt(hi,hr);lt(big,P(sub(U,hd),'.00401'));lt(A('.00401',P(6,2,6,'3e-7',S('3e-7'))),hr);
const tan=y=>{const x=D(P('3.14160',y),P(4,tube)),q=sq(x);return D(P(x,A(1,P('-.16666666',q),D(sq(q),120))),A(1,P('-.5',q),D(sq(q),24),D(P(-1,sq(q),q),720)));};
const lower=(m,M,tr)=>D(sub(I(m),P(M,sq(tr))),sub(U,P(D(m,M),sq(tr))));
function domains(y){const tr=tan(y),g=lower(gm,gb,tr),b=sub(lower(bm,bn,tr),P(hd,bn)),imag=P(bn,A(tr,hd)),dual=P(gb,D(A(U,hd),sub(U,hd))),a=D(P(2,S(2),b),3);
 return {g,b,imag,dual,a};}
const graph=domains(wide),inside=domains('.0040197');
lt(0,domains(".00380").g);lt(0,graph.g);lt(0,inside.b);
const J=D(P(2,A(1,hd)),A(1,graph.g)),son=exp(P(D(P(S(5),'3.142'),12),D(graph.imag,graph.b)));
const material=P('3.417419',D(A(rad,P(gb,reserve),'1e-8'),'.862'));
const localratio=sub(U,D(P(3,graph.imag,D(2,3),S('20.55'),'.00080001',S('.00080001')),dSpace));
console.log(JSON.stringify({M:up(gM),m:lo(gm),ratio:lo(ratio),dSpace:lo(dSpace),localRatio:lo(localratio),material:up(material), br:lo(graph.b),bi:up(graph.imag),ar:lo(graph.a),rr:lo(D(graph.b,graph.dual)),jac:up(J),son:up(son),reInner:lo(inside.b),aInner:lo(inside.a),rInner:lo(D(inside.b,inside.dual)),sMax:up(hi),hMax:up(big)}));
const d=I('3e-7'),s=S(d);
const dates=[0,2,3,4];function prod(x,y){
 const z=[Z,Z,Z,Z];for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  const k=dates[i]+dates[j],n=k===0?0:k===2?1:k===3?2:3;
  z[n]=A(z[n],P(x[i],y[j],...(k>4?Array(k-4).fill(s):[])));}return z;}
const sum=(...t)=>dates.map((_,i)=>A(...t.map(x=>x[i])));
const sc=(t,k)=>t.map(x=>P(x,k)),iv=(f,c)=>{
 const m=D(1,c),v=P(m,m),b=A(f[1],P(s,f[2]));
 return [m,P(v,f[1]),P(v,f[2]),P(m,A(P(f[3],m),P(v,b,A(b,P(d,f[3])))))];};
const hu=I(2700),dh=I('3.70e8'),ru=D(10,'.000015'),a0=P(6,6,10,ru),rt0=A(P(10,hu),P(s,a0));
const atu=P(6,A(P(50,10,ru),P(6,rt0,ru),P(6,10,D(rt0,'.000015'))));
const r=[I(10),P(10,hu),P(D(2,3),a0),A(D(A(P(10,dh),P(hu,rt0)),2),P(D(2,5),s,atu))],z=[6,50,0,2000].map(I),q=[22,36000,0,19].map(I);
const a=prod(z,r).map((t,i)=>P(t,[D(2,3),D(2,5),D(1,3),D(2,7)][i]));
const floorA='.218',floorR='.081';
const rz=iv(z,S(2)),ar=iv(a,floorA),rt=iv(r,floorR);
const q2=prod(q,q),q3=prod(rz,prod(rz,rz)),q5=prod(prod(rz,rz),q3);
const H=[hu,dh,Z,Z],hq=prod(H,q);
const tterm=[Z,A(36000,hq[0]),Z,A(38,hq[1],P(s,hq[2]),P(d,hq[3]))];
const main=prod(rt,sum(sc(prod(q2,q5),D(5,16)),sc(prod(tterm,q3),D(1,4)),[Z,Z,Z,P('3.43e8',rz[0])]));
const pst=prod(prod(r,z),sum(sc(prod(ar,ar),D(5,36)),[Z,Z,Z,P(100,d)]));
const remainder=A(main[3],pst[3]);

const c1=A(D(P(14,D(5,16),22,22),P(4,S(2))),P(60,sq(D('3.142',2)),D(D(5,36),sq(floorA))));
const c2=D(P(14,A(36000,P(hu,22))),P(8,S(2))),c3=D(P(14,'3.43e8'),S(2)),td=S(s);
lt(floorA,inside.a);lt(floorR,D(inside.b,inside.dual));lt(D(1,floorR),14);
const rootMass=D(P(J,2,A(P(4,remainder,td),D(P(D(4,7),c1),P(d,s,td)),D(P(D(4,3),c2),P(s,td)),P(4,c3,S(S('.0008001'))))),S(S(2)));
const rho=I('.0028746'),beta=I('.70635'),innerBeta=I('.9320');lt(rho,dSpace);lt(beta,ratio);lt(innerBeta,localratio);
const prime=(wid,rat)=>D(P(2,son),S(P(sub(U,exp(P(-2,wid,rat))),sub(U,exp(P(-2,wid))))));
const qReal=P(13,146495),clock=P(3,'1.663e10'),extMass=P(J,A(P(qReal,exp(P(D('.012','.07'),log(D(clock,qReal))))),'1.611e7'));
lt(D(1,D(graph.b,graph.dual)),13);lt('.27147',graph.b);lt(material,'.012');lt(son,'6.587');
const e0=P(extMass,prime(rho,beta)),e1=P(rootMass,prime(rho,beta));console.log(JSON.stringify({fourthRemainder:up(remainder),rho:lo(rho),ratio:lo(beta),rootRatio:lo(innerBeta),extMass:up(extMass),rootMass:up(rootMass),extPref:up(e0),rootPref:up(e1)}));
