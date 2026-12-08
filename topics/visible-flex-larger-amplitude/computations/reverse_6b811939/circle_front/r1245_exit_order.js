'use strict';
// R1245, equations 10, 26--32. All interval endpoints are fixed-point integers.
const D=10n**21n,one=[D,D],zero=[0n,0n],N=384,jCut=261;
function fd(a,b){return a>=0n?a/b:-((-a+b-1n)/b);}
function ce(a,b){return -fd(-a,b);}
function c(s){s=String(s);let minus=s.startsWith('-');if(minus)s=s.slice(1);const [a,b='']=s.split('.');let m=BigInt(a||0)*D+BigInt((b+'0'.repeat(21)).slice(0,21));if(minus)m=-m;return [m,m];}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
function mul(a,b){const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fd(p.reduce((x,y)=>x<y?x:y),D),ce(p.reduce((x,y)=>x>y?x:y),D)];}
function div(a,b){if(b[0]<=0n)throw Error('nonpositive denominator');return mul(a,[fd(D*D,b[1]),ce(D*D,b[0])]);}
function sq(a){const h=mul(a,a);if(a[0]<=0n&&a[1]>=0n)h[0]=0n;return h;}
function isqrt(a){if(a<0n)throw Error('negative root');if(!a)return 0n;let x=a,y;while((y=(x+a/x)/2n)<x)x=y;return x;}
const root=a=>[isqrt(a[0]*D),isqrt(a[1]*D)+1n];
const hull=(lo,hi)=>[c(lo)[0],c(hi)[1]],pih=hull('3.141592653589793238462','3.141592653589793238463'),step=div(pih,c(2*N)),k=c('1.525'),r=hull('.8912073','.8912074'),p=hull('.4535961','.4535962'),a=c('.68');
function trig(x,sine){let t=sine?x:one,ans=t,xx=neg(sq(x));for(let j=1;j<=16;j++){const n=2*j+(sine?1:0);t=div(mul(t,xx),c(n*(n-1)));ans=add(ans,t);}return add(ans,hull('-.000000000000000001','.000000000000000001'));}
function initial(i){const q=mul(step,c(i+.5)),mid=q,half=div(step,c(2)),sl=add(trig(mid,true),[-half[1],half[1]]),cl=add(trig(mid,false),[-half[1],half[1]]),s2=sq(sl),c2=sq(cl),d=root(sub(one,mul(sq(r),s2))),e=root(sub(one,mul(mul(sq(a),sq(r)),s2))),de=mul(d,e),ad3=mul(a,mul(d,sq(d))),
 n=add(div(mul(a,c2),de),div(mul(mul(e,sq(p)),s2),ad3)),m=neg(div(mul(mul(sub(one,sq(a)),p),mul(sl,cl)),mul(ad3,e)));
 return [div(add(k,m),n),div(sub(k,m),n)];}
function check(){
 if(mul(c(11),step)[0]<=c('.044')[0]||div(mul(c('2.765'),c('.014')),c('.891'))[1]>=c('.044')[0])throw Error('foot');
 const amp=mul(c('.014'),mul(c('.55'),mul(c('2.765'),add(one,sq(c('2.765'))))));
 if(amp[1]>=c('.185')[0])throw Error('growth');
 const table=new Map;for(let i=-11;i<N+11;i++)table.set(i,initial(i));const m=[],n=[];
 for(let i=0;i<N;i++){const P=[],B=[];for(let j=0;j<=11;j++){P.push(table.get(i-j)[0]);B.push(table.get(i+j)[1]);}
 const envelope=col=>[col.reduce((v,z)=>v<z[0]?v:z[0],100n*D)-c('.001')[1],col.reduce((v,z)=>v>z[1]?v:z[1],0n)+c('.186')[1]],
 ph=envelope(P),bh=envelope(B);if(ph[0]<=0n||bh[0]<=0n)throw Error('sign');m.push(div(mul(k,sub([ph[1],ph[1]],[bh[0],bh[0]])),[ph[1]+bh[0],ph[1]+bh[0]])[1]);n.push(div(mul(c(2),k),add(ph,bh)));}
 let sum=0n,min=100n*D,max=-100n*D;
 for(let i=N-1;i>=0;i--){const lower=-(m[i]+m[N-1-i]),inc=mul([lower,lower],step)[0];
 if(i<=jCut){const val=sum+(inc<0n?inc:0n);if(val<min)min=val;}else{const val=n[N-1-i][1]-n[i][0];if(val>max)max=val;}sum+=inc;}
 if(min<=c('.14732')[0]||max>=c('-.22987')[0])throw Error('sector separation '+min+' '+max);
 if(min-mul(c('.04'),pih)[1]<=0n||max+c('.08')[1]>=0n)throw Error('uniform .04 perturbation separation');
 return {N,jCut,minWLower:min.toString(),maxNUpper:max.toString(),denominator:D.toString()};}
module.exports={check};if(require.main===module)console.log(JSON.stringify(check()));