import {readFileSync} from 'node:fs';
import {I,U,Z,add,sub,mul,div,sym,neg,toFloat,exp,sqrt,sq} from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {amplitudeCells} from '../2026-12-07-e68bc6c3-R549-projected-finite-part.mjs';
const metric=JSON.parse(readFileSync(new URL('../2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url)));
const get=amplitudeCells(metric,2),as=v=>[I(v[0])[0],I(v[1])[1]],upper=x=>toFloat(x)[1];
const eta=I('1.337e-10'),xi=I('6e-6'),tN=6.230920331077978;
const all=[];
for(const [dir,s,t] of [[-1,4.671418214839999,5.451767316312741],[1,5.451767316312719,6.230920331110001]]){
 let sum=Z,ui=Z,uki=Z,count=0;
 function cell(l,r,depth){
  const cut=()=>{if(depth>38)throw Error('unresolved radial interval');const v=(l+r)/2;cell(l,v,depth+1);cell(v,r,depth+1);};
  let a;try{a=get(l,r);}catch(e){return cut();}
  const x0=(tN-r)*2048-1e-6,x1=(tN-l)*2048+1e-6;
  const on=x0<=31&&x1>=2,edge=[2,9,23,30].some(b=>x0<=b+1&&x1>=b);
  const fees=[on?mul(xi,I('.00342')):Z,on?xi:Z,edge?mul(xi,I('24207.37')):Z];
  const absolute=(z)=>[0n,z[1]>-z[0]?z[1]:-z[0]];
  const [uu,k,kp]=[a.u,a.k,a.kp].map((z,i)=>add(as(z),sym(add(mul(absolute(as(a.eta[i])),eta),fees[i]))));
  const q=neg(k),qt=neg(kp),pos=dir<0?-qt[0]:qt[1],dt=sub(I(r),I(l));
  if(q[0]<=0n&&!(pos<=0n&&(dir<0?r<4.67143:l>6.23090)))return cut();
  if(pos>0n){
   if(r-l>2e-7 && (q[1]>mul(I('1.03'),q)[0] ||
      mul(dt,[0n,qt[1]-qt[0]])[1]>mul(I('.00006'),q)[0]))return cut();
   sum=add(sum,mul(dt,div([0n,pos],mul(I(2),[q[0],q[0]]))));
  }
  const u=[0n,uu[1]>0n?uu[1]:0n],kp0=[0n,q[1]>0n?q[1]:0n];
  ui=add(ui,mul(dt,u));uki=add(uki,mul(dt,mul(u,kp0)));count++;
 }
 const subdivisions=1024;for(let i=0;i<subdivisions;i++)cell(s+(t-s)*i/subdivisions,s+(t-s)*(i+1)/subdivisions,0);
 all.push({dir,count,posLog:upper(sum),intU:upper(ui),intUk:upper(uki)});
}

const S=(...a)=>a.map(I).reduce(add,Z),M=(...a)=>a.map(I).reduce(mul,U),D=(a,b)=>div(I(a),I(b)),rt=x=>sqrt(I(x)),dif=(x,y)=>sub(I(x),I(y));
const ufee=S(M('24.2','1.34545e-10'),M('.00342','6.1700e-6')),gfee=S(M('1.236','1.34545e-10'),M(sq(I('.00342')),'6.1700e-6'));
const cf=exp(M(2,gfee)),cs=dif(cf,1),r=I('.001');
const dc=S(M(cs,'13.252'),M(cf,S(r,M(D(ufee,'.994'),S('1.530',r))))),dm=S(M(cs,'1.476'),M(cf,S(r,M(D(ufee,'.994'),S('.708',r)))));
const dw=S(M(2,r),M(cs,S(sq(I('1.530')),sq(I('.708')))),M(cf,S(M(2,r,S('1.530','.708')),M(2,sq(r)))));
const C=I('.385'),W=I('.630'),Q_A=M('5.224934','1.000230','1.000001'),d_A=M('1.975133','1.000230','1.000001'),z=dif(1,D(dc,C));
const nerr=M('3.121527e-8',S(D('.391',sq(C)),D('2.65',M(C,W))));
const den=M(d_A,D(M(exp(gfee),rt(S(1,D(dw,W)))),z));
for(const w of all){
 const AU=S('.006101509',M('1.561','.0017'),M(sq(d_A),w.intUk),nerr,'4e-9');
 const A=sq(D(S(rt(M(AU,S(1,D(ufee,'.04466')))),M(D(dm,C),rt(w.intU))),z)),B=M(sq(den),w.intUk);
 const iw=M(1,D(S('12.252',dc),1023)),im=D(S('1.476',dm),1023),iq=D(S('7.278',dw),1023),c0=dif(C,dc),rw=D(iq,dif(W,dw)),rc=D(iw,c0),nr=dif(1,rc);
 const Ac=sq(D(S(rt(A),M(D(im,c0),rt(w.intU))),nr)),Ic=sq(D(S(M(rc,rt(A)),M(D(im,c0),rt(w.intU))),nr)),Bc=D(M(B,S(1,rw)),sq(nr));
 const Hp=Ac,Hm=S(Ic,Bc),bp=S(Hp,B),bm=S(Hm,A),Es=sq(S(rt(Ac),rt(Bc)));
 const real=exp(w.dir<0?S(w.intU,M('4.5',A),B,w.posLog):S(A,M('4.5',B),w.posLog));
 const complex=exp(w.dir<0?S(bp,w.intU,Es,M(2,Hp),w.posLog):S(bm,Es,M(2,Hm),w.posLog));
 const branchH=w.dir<0?Hp:Hm,mid=I('5.45176731631273'),span=w.dir<0?dif(mid,'4.671418214839998'):dif('6.230920331110002',mid);
 const dInitial=exp(branchH),dAngular=M(dInitial,span,den,complex);
 const Fermi=I('3.121527e-8'),df=I('4.014875e-8');
 const force=S(D(df,M('.0018','.456','.385')),
               M(Fermi,D(M('.391',D('1.142','.385')),sq(C))),
               M(Fermi,4,d_A,S(D('.391',sq(C)),D('2.65',M(C,W)))));
 const scalarGain=exp(w.dir<0?S(w.intU,A,w.posLog):S(B,w.posLog));
 Object.assign(w,{firstSpeedForcing:upper(force),firstSpeedChange:upper(M(scalarGain,force)),endDenInitial:upper(dInitial),endDenAngular:upper(dAngular),realA:upper(A),realB:upper(B),curvatureForward:upper(exp(bm)),curvatureBackward:upper(exp(bp)),realSlope:upper(real),complexSlope:upper(complex)});
}
console.log(JSON.stringify({metric:{du:upper(ufee),logMetric:upper(gfee),dC:upper(dc),dM:upper(dm),dW:upper(dw)},legs:all}));
