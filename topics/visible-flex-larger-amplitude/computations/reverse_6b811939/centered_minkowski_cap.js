'use strict';
const pi=Math.PI,quarter=pi/2;
function integral(cb,a,b,n){const d=(b-a)/n,y=[0],sim=(x,t)=>t*(cb(x)+4*cb(x+t/2)+cb(x+t))/6;for(let i=0;i<n;i++)y.push(y[i]+sim(a+i*d,d));return v=>{let j=Math.max(0,Math.min(n-1,Math.floor((v-a)/d)));return y[j]+sim(a+j*d,v-a-j*d);};}
function make(opts={}){const {L=3.4,flat=.06,A=2.4,base=2.6,eps=.07,R=1.03,blend=.003,mid=.52,n=640}=opts;
 const vEar=v=>{const w=1-v,D=v**10+w**10,ph=2*Math.atan2(v**5,w**5),d=10*v**4*w**4/D;return [ph,d,10*2**(-.8)*D**(-.2)];};
 const beta=integral(v=>{const [x,d,z]=vEar(v);return Math.sin(x)*(R*d+blend*z);},0,.5,n),earExtra=(base-beta(.5))*315/128;
 function tip(v){const [ph]=vEar(v),sn=Math.sin(ph),p=integral(z=>{let [x,d]=vEar(z);return Math.sin(x)**9*d;},0,.5,n);return [L+R*sn+5*blend*sn**.2+earExtra*sn**9/9,base-beta(v)-earExtra*p(v)];}
 function shape(f){const c=Math.cos(f),s=Math.sin(f),a=Math.hypot(c,eps*s),b=Math.hypot(s,eps*c),w=(1-eps*eps)*c*s;return [a,b,-w/a,w/b,eps**2/a**3,eps**2/b**3];}
 const I=integral(v=>shape(v)[0],0,quarter,n),J=I(quarter),mean=J/quarter;
 function along(q,t){const dir=Math.sign(q),u=Math.max(0,Math.min(1,(Math.abs(q)-flat)/(L-flat))),d=1-u**3*(10-15*u+6*u*u),pd=-dir*30*u*u*(1-u)**2/(L-flat),dd=-60*u*(1-u)*(1-2*u)/(L-flat)**2,
 r=base+A*d*(mean-mid),rq=A*pd*(mean-mid);
 function elem(f){const a=shape(f),varf=(1-t)*a[0]+t*a[1]-mid,df=(1-t)*a[2]+t*a[3],rho=base+A*d*((1-t)*a[4]+t*a[5]-mid),p=base+A*d*varf,p1=A*d*df,Hq=A*pd*varf,Hqq=A*dd*varf,Hfq=A*pd*df,
  aa=Math.hypot(1,Hq),nt=1/(aa*rho),m=-nt*Hfq/aa,nu=(-Hqq/aa+Hfq*Hfq*nt)/(aa*aa);
  const pp=(1-t)*I(f)+t*(J-I(quarter-f))-mid*f,ar=(base*f+A*d*(pp+df))/r,
   B=ar*rq-A*pd*pp;
  return {ph:f,p,p1,rho,aa,Hq,Hqq,Hfq,rq,r,B,ar,C:Math.abs(nu+nt)/2+Math.hypot((nu-nt)/2,m),K:nu*nt-m*m,support:(p-q*Hq)/aa};}
 function arc(alpha){let lo=0,hi=quarter,f=alpha;
  for(let i=0;i<30;i++){const a=elem(f),d=a.ar-alpha;if(Math.abs(d)<1e-13)return a;if(d>0)hi=f;else lo=f;const z=f-d*r/a.rho;f=z>lo&&z<hi?z:(lo+hi)/2;}return elem(f);}
 return {elem,arc,r};}
 return {along,tip,earExtra,L,flat,A,base,eps,R,mark:(1-eps)*A};}
function run(L=3.4,flat=.06,A=2.4,base=2.6,eps=.07,R=1.03,mid=.52,n=640,nq=120,na=48,phases=8){
 const b=make({L,flat,A,base,eps,R,mid,n}),qs=Array.from({length:nq+1},(_,i)=>L*i/nq);
 const ear=Array.from({length:100},(_,j)=>b.tip(.5*j/99));const ref=qs.map(q=>{const a=b.along(q,0);return Array.from({length:na+1},(_,j)=>a.arc(quarter*j/na));});
 const out=[];for(let it=0;it<=phases;it++){const t=it/phases;let G=0,curv=1/R,sup=Infinity,where=[],minK=Infinity,maxR=0,area=0;const stamps=[];
  for(let i=0;i<=nq;i++){const q=qs[i],a=b.along(q,t),supp=[];for(let j=0;j<=na;j++){const e=a.arc(quarter*j/na),z=ref[i][j],f=(e.B-z.B)/z.aa,d=(e.aa/z.aa)**2+f*f-1;G=Math.max(G,Math.abs(d)/2+Math.hypot(d/2,f));if(e.C>curv){curv=e.C;where=[q,quarter*j/na];}sup=Math.min(sup,e.support);minK=Math.min(minK,e.K);maxR=Math.max(maxR,Math.hypot(q,e.p,e.p1));area+=2*pi*2*L/(nq*na)*e.aa*a.r*(i===0||i===nq?.5:1)*(j===0||j===na?.5:1);supp.push(a.elem(quarter*j/na).p);}
   stamps.push(supp);}
  // Each whole body is centrally symmetric, so D=2 maximum Euclidean radius.
  for(let [x,r] of ear)maxR=Math.max(maxR,Math.hypot(x,r));out.push({t,G,C:curv,width:2*maxR,CD:2*maxR*curv,where,support:sup,minK,centralArea:area});}
 return {L,flat,A,base,eps,R,mid,n,nq,na,phases,earExtra:b.earExtra,mark:b.mark,ratio:b.mark/out[0].width,out};}
module.exports={make,run};if(require.main===module)console.log(JSON.stringify(run(...process.argv.slice(2).map(Number))));