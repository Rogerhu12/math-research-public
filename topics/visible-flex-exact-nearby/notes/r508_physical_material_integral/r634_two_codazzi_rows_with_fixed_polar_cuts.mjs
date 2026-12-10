import {I,U,Z,add,sub,mul,div,log,exp,sqrt,sq,toFloat} from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const S=(...v)=>v.map(I).reduce(add,Z),M=(...v)=>v.map(I).reduce(mul,U),D=(a,b)=>div(I(a),I(b)),rt=x=>sqrt(I(x)),hi=x=>toFloat(x)[1],dif=(a,b)=>sub(I(a),I(b));
const N=I('.79'),A=I('.79'),ep=I('1.220e-15'),L=I('12.1'),decay=exp(I('-.015'));
const ds=I('8e-10'),base=rt(L),K=2200,j=K+1,cm=2*K+1;
const d0=rt(cm),d1=rt(M(3,K,K+1,cm)),d2=rt(D(M(27,K,K+1,cm,3*K*K+3*K-1),5)),pm=I('.605');
const l0=S(1,log(I(cm))),g=D(1,dif(1,decay)),t0=M(2,exp(M('-.015',j)),g);
const t1=M(3,t0,S(j,M(decay,g))),tm=D(t0,3*j);
const spectral={v:[d0,d1,l0,t0],p:[pm,d0,pm,tm],x:[d1,d2,d1,t1],mean:[U,Z,U,Z]};
const Kmax=exp(I('.2')),K1=D(Kmax,95),K2=D(Kmax,rt(190)),Kp=M(105,K2);
const kern=[Kmax,K1,K2,Kp],one=[U,L,base,Z];
const integ=(a,b)=>[a,M(L,a),M(base,a),M(base,b)];
const J0=integ(K1,S(1,M(105,K1))),J1=integ(M(500,K1),S(500,M(52500,K1)));
function obs(kind,trace,ker,jump){
 const [v,vt,vx]=kind==='pi'?['1.531','18.45','6.51']:['.709','2.96','34.17'];
 const [a,ax,l1,tail]=spectral[trace],[m,k1,k2,kp]=ker;
 const weak=M(ep,S(M(k2,rt(S(sq(M(v,a)),sq(M(vt,a)),sq(S(M(vx,a),M(v,ax)))))),M(kp,v,a)));
 return S(weak,M(k1,A,v,tail),jump?S(D(M(ep,m,v,a),rt(ds)),M(ds,m,N,v,l1)):0);
}
const b=(trace,jump)=>obs('beta',trace,kern,jump), bn=b('v',false),pb=b('p',false),dnb=b('x',false);
const gN=exp(I('.1')), wn=M('.02',gN),an=M(5,gN);
const total=jump=>S(obs('pi','v',one,jump),obs('beta','p',J1,false),obs('beta','x',J0,false),M(an,pb),M(wn,dnb));
const end=total(false),mean=obs('pi','mean',one,false);
const inv=D(sq(I('.524')),dif(1,M('.533',sq(I('.524'))))),Y=M(inv,end);
const Y1=M('.524',S(end,M('.533',Y))),Y2=S(end,mean,M('.533',Y)),h=I('1.539'),hp=I('3.72'),u=I('.390');
const ma=S(b('v',true),M(gN,bn),M(h,Y1)),aa=S(M(100,b('p',true)),M(100,gN,pb),M(S(hp,M(u,h)),Y),D(M(h,mean),'.04466'));
const qa=S(total(true),M(u,S(M(2,h),u),Y),mean,Y2);
const report={end:hi(end),mean:hi(mean),cumulative:hi(total(true)),a:hi(aa),m:hi(ma),q:hi(qa),originalN:hi(N)};
console.log(JSON.stringify(report));

const E=exp(I('.2')),B=exp(D(5,9)),m0=M(E,S(1,B));
const a0=M(E,S(3,M('4.5',B))),ai=M(E,S('.75',D(B,3)));
const kG=S(m0,M(5,ai)),y=D(1,'8.28'),hh=I('1.539');
const aq=M(S('3.72',M('.4',hh)),y),mm=M(hh,3,y),qq=S(1,M(S(9,M('.4',S(M(2,hh),'.4'))),y));
function row(x,g,m){return {F:hi(x),G:hi(S(g,M(x,kG))),F0:hi(m)};}
console.log(JSON.stringify({sameWidth:{a:row(aq,a0,D(hh,'.04')),m:row(mm,m0,Z),q:row(qq,Z,U)}}));
