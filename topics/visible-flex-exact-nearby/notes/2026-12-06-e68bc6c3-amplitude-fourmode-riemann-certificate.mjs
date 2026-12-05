const rgen=String.raw`const K=144,J=12,N=1024,SL=6,BB=62n,SS=1n<<BB,kap=.39,cend=.033,ss=Number(SS),br=.121,ff=.022,aa=1.5735179281227350546221,gr=Math.sqrt(3.4),w0=1.55,u0=1/gr;
const co=Array.from({length:N},(_,i)=>Math.cos(2*Math.PI*i/N)),si=Array.from({length:N},(_,i)=>Math.sin(2*Math.PI*i/N));
function fft(re,im,inv=false){
 const n=re.length;
 for(let i=1,j=0;i<n;i++){let h=n>>1;for(;j&h;h>>=1)j^=h;j^=h;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]];}}
 for(let len=2;len<=n;len*=2){let nn=len/2,fac=N/len;for(let q=0;q<nn;q++){
  const c=co[fac*q],s=(inv?1:-1)*si[fac*q];for(let i=q;i<n;i+=len){let j=i+nn,x=c*re[j]-s*im[j],y=c*im[j]+s*re[j];re[j]=re[i]-x;im[j]=im[i]-y;re[i]+=x;im[i]+=y;}
 }}if(inv){for(let i=0;i<n;i++){re[i]/=n;im[i]/=n;}}
}
function ray(v){
 const c=Math.cos(v),s=Math.sin(v),A=aa/(gr*gr),W=br/(gr*gr)-16*ff,B=4*(br-ff)/gr,D=A+W*c,den=D*D+B*B*s*s,cb=D/Math.sqrt(den),sb=B*s/Math.sqrt(den),cb1=Math.sqrt(cb*cb+w0*w0-1)/w0,ell=gr*(w0*cb1-cb),J=cb+ell*(u0+4*B*(A*c+W)/den);
 const target=v+4*gr*Math.atan2(ell*sb,gr+ell*cb),n=Math.sqrt(1-(aa+br*c)**2/(gr*gr)-16*ff*ff*s*s),C=D*cb1*cb1/(n*cb*J);
 return [target,-sb/(w0*cb1)+kap/(w0*C)];
}
function initial(){
 let z=new Float64Array(N);for(let j=0;j<N;j++){let target=2*Math.PI*j/N,lo=0,hi=2*Math.PI;for(let i=0;i<52;i++){let mid=(lo+hi)/2;if(ray(mid)[0]>target)hi=mid;else lo=mid;}z[j]=ray((lo+hi)/2)[1];}
 return z;
}
function deriv(x,y){
 const u=u0+kap*kap*x; let v=Float64Array.from(y),z=new Float64Array(N);fft(v,z);
 for(let i=0;i<N;i++){let k=i<N/2?i:i-N;let r=v[i];v[i]=Math.abs(k)<=K?-4*k*z[i]:0;z[i]=Math.abs(k)<=K?4*k*r:0;}
 fft(v,z,true);for(let i=0;i<N;i++){let a=y[i],b=-y[(N-i)%N];v[i]=b*v[i]-u*((a+b)/2+a*a*b);z[i]=0;}
 fft(v,z);for(let i=K+1;i<N-K;i++)v[i]=z[i]=0;fft(v,z,true);return v;
}
function step(x,y,h){
 let z=new Float64Array(N),a=deriv(x,y);for(let j=0;j<N;j++)z[j]=y[j]+h*a[j]/2;
 let b=deriv(x+h/2,z);for(let j=0;j<N;j++)z[j]=y[j]+h*b[j]/2;
 let c=deriv(x+h/2,z);for(let j=0;j<N;j++)z[j]=y[j]+h*c[j];let d=deriv(x+h,z);
 for(let j=0;j<N;j++)y[j]+=h*(a[j]+2*b[j]+2*c[j]+d[j])/6;
}
function block(i,x,y){
 const rows=[];let snaps=[];
 for(let j=0;j<=J;j++){
  let t=cend*(i+(1-Math.cos(j*Math.PI/J))/2)/SL;
  while(t-x>1.e-16){let h=Math.min(t-x,0.000025);step(x,y,h);x+=h;}
  let re=Float64Array.from(y),im=new Float64Array(N);fft(re,im);snaps.push([re,im]);
 }
 for(let l=0;l<=J;l++){let row=[];for(let k=-K;k<=K;k++){let v=[0,0];for(let j=0;j<=J;j++){let p=k<0?N+k:k;
  let factor=Math.cos(l*(J-j)*Math.PI/J)/(J*N)*(j===0||j===J?.5:1)*(l===0||l===J?1:2)*(l===0?1:.5);
  v[0]+=factor*snaps[j][0][p];v[1]+=factor*snaps[j][1][p];}
  row.push(v.map(h=>BigInt(Math.round(h*ss))));}row[K][1]=0n;for(let kk=1;kk<=K;kk++)row[K-kk]=[row[K+kk][0],-row[K+kk][1]];rows.push(row);}
 return rows;
}
function generate(){let y=initial(),out=[];for(let i=0;i<SL;i++)out.push(block(i,i*cend/SL,y));return out;}
`;

const rverify=String.raw`const K=144,J=12,SL=6,BITS=288,hex=BITS/4,L=6*K+1,S=1n<<62n,B=1n<<BigInt(BITS),mask=B-1n,zero="0".repeat(hex);
function pack(rows){
 let pos=[],neg=[];
 for(let j=rows.length-1;j>=0;j--){let row=rows[j];for(let k=(j===rows.length-1?row.length:L)-1;k>=0;k--){let x=row[k]||0n;pos.push(x>0n?x.toString(16).padStart(hex,"0"):zero);neg.push(x<0n?(-x).toString(16).padStart(hex,"0"):zero);}}
 return BigInt("0x"+pos.join(""))-BigInt("0x"+neg.join(""));
}
function packC(fn,kk=K,jj=J){
 let a=[],b=[],ab=0n;for(let j=-jj;j<=jj;j++){let u=[],v=[];for(let k=-kk;k<=kk;k++){let z=fn(j,k);u.push(z[0]);v.push(z[1]);ab+=(z[0]<0n?-z[0]:z[0])+(z[1]<0n?-z[1]:z[1]);}a.push(u);b.push(v);}
 return [pack(a),pack(b),ab];
}
const product=(x,y)=>[x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0],x[2]*y[2]];
const shift=(v,k,j,h)=>[v[0]*h<<BigInt(BITS*(k+j*L)),v[1]*h<<BigInt(BITS*(k+j*L)),v[2]*(h<0n?-h:h)];
function add(x,y){return [x[0]+y[0],x[1]+y[1],x[2]+y[2]];}
function l1(Z){
 if(Z<0n)Z=-Z;let txt=Z.toString(16),sum=0n,carry=0n;
 for(let j=txt.length;j>0;j-=hex){let c=BigInt("0x"+txt.slice(Math.max(0,j-hex),j))+carry;if(c>B/2n){c-=B;carry=1n;}else carry=0n;sum+=c<0n?-c:c;}return sum+carry;
}
function isq(n){let z=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(z+n/z)/2n;if(y>=z)return z;z=y;}}
function proof(rows,slab){
 const aa=(j,k)=>rows[Math.abs(j)][k+K];const a=packC(aa),b=[-a[0],a[1],a[2]];
 const at=packC((j,k)=>{let [x,y]=aa(j,k),v=BigInt(4*k);return [-v*y,v*x];});
 const ax=packC((l,k)=>{let x=0n,y=0n;for(let j=Math.abs(l)+1;j<=J;j+=2){let c=aa(j,k),m=BigInt(2*j);x+=m*c[0];y+=m*c[1];}return [x,y];});
 const u0=isq(5n*S*S/17n),u=packC((j,k)=>[j===0?u0+(1521n*11n*BigInt(2*slab+1)*S)/(10000n*4000n):1521n*11n*S/(2n*10000n*4000n),0n],0,1);
 const ba=product(b,at),ab=add(a,b),cub=product(product(a,a),b);
 let Z=shift(ax,2*K,2*J+1,8000n*S**3n);
 Z=add(Z,shift(ba,K,J+1,-22n*S*S));
 Z=add(Z,shift(product(u,ab),2*K,2*J,11n*S*S));
 Z=add(Z,shift(product(u,cub),0,0,22n));
 if(Z[2]>B/2n)throw Error("digit overflow"); const res=Number(l1(Z[0])+l1(Z[1]))/Number(22n*S**4n),A=Number(a[2])/Number(S),cor=(4/Number(S))*(A+A**3);
 return {res:res+cor,raw:res,A,theta: Number(at[2])/Number(S)};
}
`;

const rutil=String.raw`const Q=1n<<100n, P=1n<<62n, S=Q;
const I=(a,b=a)=>[a,b],mn=(a,b)=>a<b?a:b,mx=(a,b)=>a>b?a:b,absb=x=>x<0n?-x:x;
const fl=(a,b)=>{let q=a/b;return a%b!==0n&&((a<0n)!=(b<0n))?q-1n:q;},ce=(a,b)=>-fl(-a,b);
const rat=(a,b=1)=>I(fl(BigInt(a)*Q,BigInt(b)),ce(BigInt(a)*Q,BigInt(b))),one=rat(1),zero=rat(0),add=(a,b)=>I(a[0]+b[0],a[1]+b[1]),neg=a=>I(-a[1],-a[0]),sub=(a,b)=>add(a,neg(b));
function mul(a,b){let z=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return I(fl(z.reduce(mn),Q),ce(z.reduce(mx),Q));}
function div(a,b){if(b[0]*b[1]<=0n)throw Error('zero interval');return mul(a,I(fl(Q*Q,b[1]),ce(Q*Q,b[0])));}
function isq(n){if(n<0n)throw Error('negative sqrt');if(!n)return 0n;let z=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(z+n/z)/2n;if(y>=z)return z;z=y;}}
const sqrt=a=>I(isq(a[0]*Q),isq(a[1]*Q)+1n),sq=a=>a[0]*a[1]>=0n?mul(a,a):I(0n,ce(mx(a[0]*a[0],a[1]*a[1]),Q));
const magn=a=>mx(absb(a[0]),absb(a[1])),wid=(a,e)=>I(a[0]-e,a[1]+e),num=a=>Number(a)/Number(Q),mid=a=>(a[0]+a[1])/2n;
const pi=rat(3141592653589793238462643383279502884197169n,10n**42n),twopi=mul(rat(2),wid(pi,2n));
function roots(N){
 let c=zero,s=one;for(let r=4;r<N;r*=2){s=sqrt(div(sub(one,c),rat(2)));c=sqrt(div(add(one,c),rat(2)));}
 const dc=mid(c),ds=mid(s),R=[],A=[];let cr=Q,sr=0n;
 // Exact unit rotation replaced by dyadic approximation. The two-coordinate Euclidean multiplication error is at most 2/Q per step, plus the enclosed twiddle half-width.
 const err=BigInt(N)*(5n+(c[1]-c[0])+(s[1]-s[0]))*2n;if(err>Q/(1n<<60n))throw Error('root table error');
 for(let j=0;j<N;j++){R.push(cr);A.push(sr);[cr,sr]=[(cr*dc-sr*ds)>>100n,(sr*dc+cr*ds)>>100n];}return [R,A,err];
}
function dftgrid(row,roots,order=0){
 const N=roots[0].length,K=(row.length-1)/2,re=Array(N).fill(0n),im=Array(N).fill(0n);let abs=0n;
 for(let k=-K;k<=K;k++){
  let [a,b]=row[k+K];for(let j=0;j<order;j++) [a,b]=[-b*BigInt(k),a*BigInt(k)];re[(k+N)%N]=a;im[(k+N)%N]=b;abs+=absb(a)+absb(b);
 }
 for(let i=1,j=0;i<N;i++){let h=N>>1;for(;j&h;h>>=1)j^=h;j^=h;if(i<j){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]];}}
 for(let l=2;l<=N;l*=2){const h=l/2,st=N/l;for(let j=0;j<h;j++){let c=roots[0][j*st],s=roots[1][j*st];for(let i=j;i<N;i+=l){let k=i+h,rr=(re[k]*c-im[k]*s)>>100n,ii=(re[k]*s+im[k]*c)>>100n;re[k]=re[i]-rr;im[k]=im[i]-ii;re[i]+=rr;im[i]+=ii;}}}
 // Each coefficient passes at most log2(N) approximate rotations. Bound individual linear transform path errors and every rounded butterfly.
 let e=10n*BigInt(N)+100n*ce(abs*roots[2],Q);return [re,e,abs];
}
function at(x){if(magn(x)>Q/2n)throw Error('wide arctan');let p=x,sum=x,z=neg(sq(x));for(let j=1;j<=29;j++){p=mul(p,z);sum=add(sum,div(p,rat(2*j+1)));}return wid(sum,ce(Q,61n*(1n<<61n)));}
function dec(s){let [a,b='']=s.split('.');return rat(BigInt(a+b),10n**BigInt(b.length));}
const E=rat(17,5),g=sqrt(E),u=div(one,g),w=rat(31,20),kap=rat(39,100),f=rat(22,1000),b=rat(121,1000),a=wid(dec('1.573517928122735054622103629335035769640541295276263230090942645'),2n);
function sector(c,s){
 let A=div(a,E),W=sub(div(b,E),mul(rat(16),f)),B=div(mul(rat(4),sub(b,f)),g),D=add(A,mul(W,c)),den=add(sq(D),sq(mul(B,s))),cb=div(D,sqrt(den)),sb=div(mul(B,s),sqrt(den)),cb1=div(sqrt(sub(add(sq(cb),sq(w)),one)),w),ell=mul(g,sub(mul(w,cb1),cb)),J=add(cb,mul(ell,add(u,div(mul(rat(4),mul(B,add(mul(A,c),W))),den))));
 let n=sqrt(sub(sub(one,div(sq(add(a,mul(b,c))),E)),mul(rat(16),sq(mul(f,s))))),qp=div(mul(n,mul(cb,J)),mul(D,sq(cb1))),A0=div(sub(mul(kap,qp),div(sb,cb1)),w);
 return [mul(mul(rat(4),g),at(div(mul(ell,sb),add(g,mul(ell,cb))))),A0,div(J,mul(w,cb1))];
}
`;

const rjets=String.raw`function jetBounds(ncell){
 const roots0=roots(ncell),cst=x=>[x,zero,zero],A=(x,y)=>x.map((z,i)=>add(z,y[i])),B=(x,y)=>x.map((z,i)=>sub(z,y[i])),M=(x,y)=>[mul(x[0],y[0]),add(mul(x[0],y[1]),mul(x[1],y[0])),add(add(mul(x[0],y[2]),mul(x[1],y[1])),mul(x[2],y[0]))];
 const D=(x,y)=>{let z=div(x[0],y[0]),v=div(sub(x[1],mul(y[1],z)),y[0]);return [z,v,div(sub(sub(x[2],mul(y[1],v)),mul(y[2],z)),y[0])];};
 const H=x=>{let z=sqrt(x[0]),v=div(x[1],mul(rat(2),z));return [z,v,div(sub(x[2],sq(v)),mul(rat(2),z))];},sqj=x=>M(x,x);
 const Aj=cst(div(a,E)),W=cst(sub(div(b,E),mul(rat(16),f))),Bj=cst(div(mul(rat(4),sub(b,f)),g)),wj=cst(w),gj=cst(g),uj=cst(u),oj=cst(one);
 let bound=0n,d0=0n,minJ=Q,angleWidth=ce(4n*Q,BigInt(ncell))+roots0[2];
 for(let i=0;i<ncell;i++){
  let c0=wid(I(roots0[0][i]),angleWidth),s0=wid(I(roots0[1][i]),angleWidth);
  const c=[c0,neg(s0),div(neg(c0),rat(2))],s=[s0,c0,div(neg(s0),rat(2))],d=A(Aj,M(W,c)),den=A(sqj(d),sqj(M(Bj,s))),cb=D(d,H(den)),sb=D(M(Bj,s),H(den)),cb1=D(H(B(A(sqj(cb),sqj(wj)),oj)),wj),ell=M(gj,B(M(wj,cb1),cb)),J=A(cb,M(ell,A(uj,D(M(cst(rat(4)),M(Bj,A(M(Aj,c),W))),den))));
  const nr=H(B(B(oj,D(sqj(A(cst(a),M(cst(b),c))),cst(E))),M(cst(rat(16)),sqj(M(cst(f),s))))),qp=D(M(nr,M(cb,J)),M(d,sqj(cb1))),az=D(B(M(cst(kap),qp),D(sb,cb1)),wj),jac=D(J,M(wj,cb1));
  const second=div(sub(mul(mul(rat(2),az[2]),jac[0]),mul(az[1],jac[1])),mul(sq(jac[0]),jac[0]));
  bound=mx(bound,magn(second));d0=mx(d0,magn(az[1]));minJ=mn(minJ,jac[0][0]);
 }return [num(bound),num(d0),num(minJ)];
}`;

const rinit=String.raw`function endrow(rows,sign){const K=(rows[0].length-1)/2;return rows[0].map((z,k)=>rows.reduce((v,row,l)=>{let m=BigInt(l?(2*sign**l):1);return [v[0]+m*row[k][0],v[1]+m*row[k][1]];},[0n,0n]));}
function initialProof(rows,ncell,ray0){
 const rt=roots(ncell),row=endrow(rows,-1),[vals,error]=dftgrid(row,rt),K=(row.length-1)/2,Q52=1n<<52n;let max=0n,frmax=0n;
 for(let j=0;j<ncell;j++){
  const target=2*Math.PI*j/ncell;let lo=0,hi=2*Math.PI;
  for(let k=0;k<46;k++){let c=(lo+hi)/2;if(ray0(c)[0]<target)lo=c;else hi=c;}
  let i=BigInt(Math.round((lo+hi)/(4*Math.PI)*Number(Q52))),j0=(i*BigInt(ncell))/Q52,ii=Number(j0%BigInt(ncell));
  const d=div(mul(twopi,rat(i*BigInt(ncell)-j0*Q52)),rat(Q52*BigInt(ncell)));
  const d2=sq(d),sin=wid(sub(d,div(mul(d,d2),rat(6))),10n**9n),cos=wid(sub(one,div(d2,rat(2))),10n**14n);
  const rc=wid(I(rt[0][ii]),rt[2]),rs=wid(I(rt[1][ii]),rt[2]),cc=sub(mul(rc,cos),mul(rs,sin)),ss=add(mul(rs,cos),mul(rc,sin));
  const [da,z]=sector(cc,ss),disp=add(da,mul(twopi,rat(i*BigInt(ncell)-BigInt(j)*Q52,Q52*BigInt(ncell))));
  frmax=mx(frmax,magn(disp));const zref=I((vals[j]-error)*(Q/P),(vals[j]+error)*(Q/P));
  max=mx(max,magn(sub(z,zref))+50n*magn(disp));
 }
 let h2=row.reduce((v,[r,i],k)=>v+(absb(r)+absb(i))*BigInt((k-K)**2),0n);
 // Magnitudes below are rounded upward in the final printed assertions.
 let addint=(13+Number(h2)/Number(P))*5/ncell**2;
 return [num(max),num(frmax),Number(h2)/Number(P),num(max)+addint];
}`;

const renv=String.raw`function env(rows,N=2048){
 let K=(rows[0].length-1)/2;const roots0=roots(N),absder=j=>rows.reduce((z,row,l)=>z+BigInt(l?2:1)*row.reduce((s,c,k)=>s+(absb(c[0])+absb(c[1]))*(BigInt(Math.abs(k-K))**BigInt(j)),0n),0n);
 const pu=rows.map(r=>dftgrid(r,roots0,0)),pd=rows.map(r=>dftgrid(r,roots0,1));let maxA=0n,maxD=0n,minG=1000n*P;
 for(let i=0;i<N;i++){
  let amp=0n,dev=0n,gp=0n;for(let j=0;j<pu.length;j++){let pj=pu[j],dj=pd[j],op=pj[0][(N-i)%N];amp+=(j?2n:1n)*(absb(pj[0][i])+pj[1]);dev+=(j?2n:1n)*(absb(dj[0][i])+dj[1]);
  gp+=j?-2n*(absb(pj[0][i]+op)+2n*pj[1]):pj[0][i]+op-2n*pj[1];}
  maxA=mx(maxA,amp);maxD=mx(maxD,dev);minG=mn(minG,gp);
 }
 let u1=absder(1),u2=absder(2),ex=ce(4n*u1,BigInt(N)),dx=ce(4n*u2,BigInt(N));return [Number(maxA+ex)/Number(P),4*Number(maxD+dx)/Number(P),Number(minG-2n*ex)/Number(P),Number(u2)/Number(P)];
}`;

const rangular=String.raw`function angularData(rows,err,N=4096,endpoint=false){
 const K=(rows[0].length-1)/2,rt=roots(N);let obs=endpoint?[endrow(rows,1)]:rows;let G=obs.map(r=>dftgrid(r,rt)),du=obs.reduce((z,row,j)=>z+(j?2n:1n)*row.reduce((s,c,k)=>s+(absb(c[0])+absb(c[1]))*BigInt(Math.abs(k-K)),0n),0n),dx=ce(4n*du,BigInt(N));
 let boundA=[],mm=[];
 for(let i=0;i<N;i++){let z=G[0][0][i],w=G[0][1]+dx;for(let j=1;j<G.length;j++)w+=2n*(absb(G[j][0][i])+G[j][1]);boundA.push(wid(I((z-w)*(Q/P),(z+w)*(Q/P)),err));}
 let maxk=0n,maxM=0n,maxLp=0n,mingap=1000n*Q,integral=zero,twistM=zero,twistC=zero;
 for(let i=0;i<N;i++){
  let a=boundA[i],b=neg(boundA[(N-i)%N]),dif=sub(a,b);if(dif[0]<=0n)throw Error('interval chart');
  const sc=div(kap,mul(w,dif)),ab=mul(a,b),M=mul(sc,add(a,b)),Lm=mul(mul(rat(2),sc),ab),cur=mul(sc,add(I(magn(add(one,ab))),sqrt(mul(add(one,sq(a)),add(one,sq(b))))));
  minG:mingap=mn(mingap,dif[0]);maxk=mx(maxk,cur[1]);maxLp=mx(maxLp,Lm[1]);maxM=mx(maxM,magn(M));
  if(endpoint){const sin=wid(I(rt[1][i]),rt[2]+ce(4n*Q,BigInt(N)));const cos=wid(I(rt[0][i]),rt[2]+ce(4n*Q,BigInt(N))),sin2=wid(I(rt[1][(2*i)%N]),rt[2]+ce(8n*Q,BigInt(N)));integral=add(integral,mul(div(add(a,b),dif),sin));twistM=add(twistM,mul(div(add(a,b),dif),sin2));twistC=add(twistC,div(cos,dif));}
 }
 integral=div(mul(rat(2),integral),rat(N));const cv=x=>{const r=div(mul(rat(2),x),rat(N));return [num(r[0]),num(r[1])];};return [num(maxk),num(maxLp),num(maxM),num(mingap),[num(integral[0]),num(integral[1])],cv(twistM),cv(twistC)];
}`;

const rshape2=String.raw`function shortShapes(rows,N=8192,nt=32,slab=0){
 const rt=roots(N),rt2=roots(4*nt),K=(rows[0].length-1)/2,G=rows.map(r=>dftgrid(r,rt)),d1=rows.reduce((v,row,j)=>v+(j?2n:1n)*row.reduce((s,[a,b],k)=>s+BigInt(Math.abs(k-K))*(absb(a)+absb(b)),0n),0n),base=G.reduce((e,z,j)=>e+(j?2n:1n)*z[1],0n)+ce(4n*d1,BigInt(N));
 let kb=0n,lp=0n,mb=0n;const GD=rows.map(r=>dftgrid(r,rt,1)),d2=rows.reduce((v,row,j)=>v+(j?2n:1n)*row.reduce((s,[a,b],k)=>s+BigInt((k-K)**2)*(absb(a)+absb(b)),0n),0n),sp=Array.from({length:N},(_,i)=>ce(4n*GD.reduce((z,g,j)=>z+BigInt(j?2:1)*(absb(g[0][i])+g[1]),0n),BigInt(N))+ce(8n*d2,BigInt(N*N)));
 for(let l=0;l<nt;l++){
  const c=[],err=[];
  for(let j=0;j<G.length;j++){c.push(j===0?Q:rt2[0][(j*(2*l+1))%(4*nt)]);err.push(j===0?0n:rt2[2]+ce(2n*BigInt(j)*Q,BigInt(nt)));}
  let intervals=[];
  for(let i=0;i<N;i++){
   let m=G[0][0][i],z=base-ce(4n*d1,BigInt(N))+sp[i];
   for(let j=1;j<G.length;j++){let v=G[j][0][i];m+=2n*(v*c[j]>>100n);z+=2n*ce(absb(v)*err[j],Q)+2n;}
   intervals.push(wid(I((m-z)*(Q/P),(m+z)*(Q/P)),ce(Q,100000n)));
  }
  for(let i=0;i<N;i++){
   let a=intervals[i],b=neg(intervals[(N-i)%N]),dif=sub(a,b);if(dif[0]<=0n)throw Error("gap");
   const wl=mul(w,add(one,mul(u,rat(11*slab,2000)))),v=div(kap,mul(wl,dif)),ab=mul(a,b),kk=mul(v,add(I(magn(add(one,ab))),sqrt(mul(add(one,sq(a)),add(one,sq(b))))));
   kb=mx(kb,kk[1]);mb=mx(mb,magn(mul(v,add(a,b))));lp=mx(lp,mul(mul(rat(2),v),ab)[1]);
  }
 }
 return [num(kb),num(lp),num(mb)];
}`;

function need(c,m){if(!c)throw Error(m);}
const g=new Function(rgen+"return {generate,ray}")(),rows=g.generate();
const proof=new Function(rverify+"return proof")();
const api=new Function(rutil+rjets+rinit+renv+rangular+rshape2+"return {jetBounds,initialProof,env,angularData,shortShapes,endrow,Q,P}")();
const jet=api.jetBounds(4096);need(jet[0]<12.99&&jet[1]<9.99&&jet[2]>.222,"initial derivative tube");
const init=api.initialProof(rows[0],65536,g.ray);need(init[3]<3.4e-8&&init[1]<1e-12,"initial trace");
const rho=[.00000001,.00000001,.000000015,.00000003,.00000008,.0000002];
const Ls=[65,78,97,126,174,256],Gs=[1.5,1.6,1.8,2.1,2.7,4.2],report=[];
let err=3.5e-8,end=null;
for(let j=0;j<6;j++){
 const z=rows[j],rr=proof(z,j),e=api.env(z),s=api.shortShapes(z,8192,32,j);
 need(rr.res<rho[j]-1e-13,"polynomial residual");
 need(.549*(1+3*(e[0]+.001)**2)+e[1]<Ls[j]-.01&&e[2]>.081,"bootstrap tube");
 need(s[0]<3.57&&s[1]<.183&&s[2]<.782,"curvature tube");
 const left=api.endrow(z,-1);let jump=0n;
 if(end)for(let k=0;k<left.length;k++)for(let l=0;l<2;l++){let v=left[k][l]-end[k][l];jump+=v<0n?-v:v;}
 end=api.endrow(z,1);need(jump*1000000000000n<api.P,"slab jump");
 // Rational conservative exponential bounds: exp(.0055*Ls[j]) < Gs[j].
 err=Gs[j]*(err+1e-12+.0055*rho[j]);need(err<.000009,"error tube");
 report.push({res:rr.res,state:e,shape:s,err});
}
const final=[4,5].map(j=>api.angularData(rows[j],(api.Q+99999n)/100000n,32768,true));
need(final[0][4][1]<-.033&&final[1][4][0]>.048,"true moment signs");
console.log(JSON.stringify({jet,init,report,terminal:final}));
