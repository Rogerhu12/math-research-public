/** R401 guarded parameter-bin negative evolution, continuous zeroth residual.
 * Parameter-bin field and complete angular-velocity error for the R402 normal clock.
 * Base R400 checker from f552405cb7dfdf9ceda09bb62c2bc48de1ed7c3e.
 * The guarded radial metric has the same raw waist and both endpoint germs.
 * Generator and certification are distinct. All candidate Fourier coefficient
 * doubles are interpreted as exact dyadics. The scalar interval radial data
 * and tail constants are enclosed separately. The a posteriori arithmetic
 * and remainder estimates are research code awaiting an independent audit.
 */
import {calculate,S} from './2026-12-05-a95a6ced-frozen-waist-integer-fourier.mjs';
const A=(n,x=0)=>new Float64Array(n).fill(x);
import {writeFileSync} from 'node:fs';
const guardP=Number(process.env.GUARDED_P??-.07), guardRadius=Number(process.env.GUARDED_RADIUS??0);
if(!(guardRadius>=0&&guardP-guardRadius>=-.2&&guardP+guardRadius<=0))throw Error("outside R401 family");
const angles=[.025787485927693726,-.01396476898176856,-.009436620122505223,-.004508596104744795,-.0004251855697270804,.002526516656604447,.0006175430231490779];
const c0=2/3-.0000993993685275221;
const pi=Math.PI,abs=Math.abs,max=Math.max,min=Math.min;
function outward(x){return Math.abs(x)*(1+8*Number.EPSILON)+1e-300;}
function norm(a){let s=0;for(const x of a)s+=abs(x);return outward(s/(1-a.length*Number.EPSILON));}
function maxabs(a){let s=0;for (const x of a)s=max(s,abs(x));return s;}
const tw=new Map();
function rootTable(N){if(tw.has(N))return tw.get(N);let C=-S,I=0n;for(let m=4;m<=N;m*=2){if(m==4){C=0n;I=S;}else{const x=(S+C)*S/2n;let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));for(;;){let b=(a+x/a)>>1n;if(b>=a)break;a=b;}C=a;I=I*S/(2n*C);}}
let w=S,z=0n,r=A(N/2),i=A(N/2);for(let j=0;j<N/2;j++){r[j]=Number(w)/Number(S);i[j]=Number(z)/Number(S);[w,z]=[(w*C-z*I+(S>>1n))/S,(z*C+w*I+(S>>1n))/S];}tw.set(N,[r,i]);return [r,i];}
function fft(r,i,inv){let n=r.length,[cr,si]=rootTable(n),j=0;for(let k=1;k<n;k++){let b=n>>1;while(j&b){j^=b;b>>=1;}j^=b;if(k<j){[r[k],r[j]]=[r[j],r[k]];[i[k],i[j]]=[i[j],i[k]];}}
for(let m=2;m<=n;m*=2)for(let k=0;k<n;k+=m)for(let j=0,off=0;j<m/2;j++,off+=n/m){let a=k+j,b=a+m/2,w=cr[off],z=inv?si[off]:-si[off],x=w*r[b]-z*i[b],y=w*i[b]+z*r[b];r[b]=r[a]-x;i[b]=i[a]-y;r[a]+=x;i[a]+=y;}
if(!inv)for(let j=0;j<n;j++){r[j]/=n;i[j]/=n;}}
function toGrid(a,odd,d,N){let r=A(N),i=A(N);for(let k=0;k<a.length;k++){let ac=a[k]*(2*k)**d,phase=(d+(odd?1:0))%4;if(phase>=2)ac=-ac;let b=phase%2?i:r;b[k]=ac;if(k)b[N-k]=(phase%2?-ac:ac);}fft(r,i,true);return r;}
function toCoef(x,odd,M){let r=Float64Array.from(x),i=A(r.length);fft(r,i,false);return (odd?i:r).slice(0,M+1);}
function seed(cap,N,waist){
 let rho=A(cap+1),F=A(cap+8),er=0,ef=0;
 const J=(row)=>{let lo=Number(row[0])/Number(S),hi=Number(row[1])/Number(S),x=(lo+hi)/2;return [x,outward(hi-lo+8*Number.EPSILON*max(abs(lo),abs(hi)))];};
 [rho[0],er]=J(waist.constant);
 for(const [k,v] of waist.rho){if(k>cap)break;let [m,r]=J(v);rho[k]=m;er+=2*r;}
 for(let k=0;k<F.length;k++){let a=rho[k]??0;for(let j=1;j<=7;j++)a+=(angles[j-1]*j)*((rho[abs(k-j)]??0)+(rho[k+j]??0));F[k]=a;}
 const tail=waist.tails[cap],rhoErr=outward(er+Number(tail[0]));
 const clockNorm=1+2*angles.reduce((a,x,j)=>a+(j+1)*abs(x),0);
 const FErr=outward(clockNorm*(rhoErr+80*Number.EPSILON*2*norm(rho)));
 const grid=toGrid(F,false,0,N);return {rho,F,grid,rhoErr,FErr};
}
function metric(t,c){
 const xr=Math.cbrt(c),X=xr*Math.sin(t)**2,Z=[1];
 for(let j=0;j<28;j++)Z.push(2.25*(-c*Z[j]+(j?Z[j-1]:0))/((3*j+3)*(3*j+2)));
 let z=0,dz=0,q=X**3;for(let j=Z.length-1;j>=0;j--)z=z*q+Z[j];for(let j=Z.length-1;j>=1;j--)dz=dz*q+j*Z[j];
 let V=-2*X*X*dz,D=.32**2+V*V,K=-(.32**2)*X*(c-X**3)*z**4/D**2;
 let A=3*xr*Math.sin(t)*Math.cos(t)*Math.sqrt(D)/z,B=A*V/Math.sqrt(D),n=Math.sqrt(max(0,-K));
 let U=(X-.25)/.53,g=0,gp=0;if(U>0&&U<1){let w=U*(1-U);g=.006*Math.exp(4-1/w);gp=g*(1-2*U)/(.53*w*w);}let rr=1+(gp?guardP*gp/(1.5*V/z):0),eh=Math.exp(-2*guardP*g);return [A*rr,A*K*eh,B*rr,B*K*eh,n*Math.exp(-guardP*g)/Math.sqrt(rr)];
}
function rhs(U,V,Ur,Vr,F,z){let [a,k,b,g]=z,du=A(F.length),dv=A(F.length);for(let j=0;j<F.length;j++){
 let u=U[j],v=V[j],w=b*u*u+g*v*v;du[j]=(a*u*Ur[j]+k*v*Vr[j])/F[j]-b*u-w*u;dv[j]=a*(u*Vr[j]-v*Ur[j])/F[j]+b*v-w*v;}return [du,dv];}
function slope(state,F,t,c){let M=state[0].length-1,N=F.length,U=toGrid(state[0],true,0,N),V=toGrid(state[1],false,0,N),Ur=toGrid(state[0],true,1,N),Vr=toGrid(state[1],false,1,N);
let d=rhs(U,V,Ur,Vr,F,metric(t,c));return [toCoef(d[0],true,M),toCoef(d[1],false,M)];}
function blend(state,k,h){return state.map((z,i)=>z.map((x,j)=>x+h*k[i][j]));}
function rk(state,F,t,h,c){
 const k=slope(state,F,t,c),l=slope(blend(state,k,h/2),F,t+h/2,c),m=slope(blend(state,l,h/2),F,t+h/2,c),q=slope(blend(state,m,h),F,t+h,c);
 return state.map((row,i)=>row.map((x,j)=>x+(h/6)*((k[i][j]+q[i][j])+2*(l[i][j]+m[i][j]))));}
const Eps=Number.EPSILON;
const lo=x=>x-abs(x)*3*Eps-1e-298,hi=x=>x+abs(x)*3*Eps+1e-298;
const I=x=>[lo(x),hi(x)],Zer=[0,0],One=[1,1];
const addI=(a,b)=>[lo(a[0]+b[0]),hi(a[1]+b[1])],negI=a=>[-a[1],-a[0]];
const subI=(a,b)=>addI(a,negI(b));
function mulI(a,b){let q=a[0]*b[0],w=a[0]*b[1],r=a[1]*b[0],s=a[1]*b[1];return [lo(min(q,w,r,s)),hi(max(q,w,r,s))];}
function divI(a,b){if(b[0]<=0)throw Error('denominator crosses zero');return mulI(a,[lo(1/b[1]),hi(1/b[0])]);}
function sqrtI(a){const p=lo(Math.sqrt(max(0,a[0]))),q=hi(Math.sqrt(a[1]));if(p>0&&hi(p*p)>a[0]||lo(q*q)<a[1])throw Error('square root check failed');return [max(0,p),q];}
function widen(a,r){return [lo(a[0]-r),hi(a[1]+r)];}
function ivTrig(a,b){let x=(a+b)/2,z=-x*x,t=x,v=1,s=t,c=v;
 for(let k=1;k<=12;k++){t*=z/((2*k)*(2*k+1));v*=z/((2*k-1)*(2*k));s+=t;c+=v;}
 let delta=(b-a)/2+6e-14;
 return [[max(0,lo(s-delta)),min(1,hi(s+delta))],[max(0,lo(c-delta)),min(1,hi(c+delta))]];}
const cpCache=new Map();
function radialData(c){
 if(cpCache.has(c))return cpCache.get(c);
 let C=widen(I(c),3e-15),xc=Math.cbrt(c),X=widen(I(xc),2e-15),H=I(.32);
 if(hi(X[0]*X[0]*X[0])>=C[0]||lo(X[1]*X[1]*X[1])<=C[1])throw Error('cube root unverified');
 let D=[One];for(let j=0;j<28;j++)D.push(mulI(I(2.25/((3*j+3)*(3*j+2))),subI(j?D[j-1]:Zer,mulI(C,D[j]))));
 const last=max(...D.slice(-2).flat().map(abs));if(last>1e-24)throw Error('series remainder failed');
 const y={C,X,H,D};cpCache.set(c,y);return y;
}
function baseIV(t0,t1,c){
 let {C,X,H,D}=radialData(c),[s,cs]=ivTrig(t0-3e-15,t1+3e-15),s2=mulI(s,s),sc=mulI(s,cs),x=mulI(X,s2),x2=mulI(x,x),x3=mulI(x2,x);
 let z=Zer,zp=Zer;for(let j=D.length-1;j>=0;j--)z=addI(D[j],mulI(z,x3));for(let j=D.length-1;j>0;j--)zp=addI(mulI(I(j),D[j]),mulI(zp,x3));
 z=widen(z,1e-21);zp=widen(zp,1e-19);
 let V=mulI(I(-2),mulI(x2,zp)),d=addI(mulI(H,H),mulI(V,V)),sq=sqrtI(d),Q=subI(C,x3);
 let Q0=addI(One,addI(s2,mulI(s2,s2))),E=divI(mulI(mulI(H,sqrtI(mulI(X,mulI(C,Q0)))),mulI(z,z)),d),N=mulI(sc,E);
 let A=divI(mulI(I(3),mulI(X,mulI(sc,sq))),z),B=divI(mulI(A,V),sq),K=negI(mulI(N,N));
 let xp=mulI(I(2),mulI(X,sc)),Vp=mulI(I(1.5),mulI(x,mulI(Q,z))),Sx=mulI(I(3),mulI(x2,zp));
 let L=addI(divI(mulI(sc,addI(One,mulI(I(2),s2))),Q0),subI(divI(mulI(I(2),mulI(Sx,xp)),z),divI(mulI(I(2),mulI(V,mulI(Vp,xp))),d)));
 let qlo=sc[1]<=0?0:(cs[0]/max(1e-290,s[1])-s[1]/max(1e-290,cs[0])+L[0]),qhi=cs[1]/max(1e-290,s[0])-s[0]/max(1e-290,cs[1])+L[1];
 return {coef:[A,mulI(A,K),B,mulI(B,K)],n:[max(0,N[0]),max(0,N[1])],q:[lo(qlo),hi(qhi)]};}


const wp=I(guardP), wpBox=[lo(wp[0]-hi(guardRadius)),hi(wp[1]+hi(guardRadius))],Gscale=I(.006),Gspan=I(.53),jfac=[One];
for(let j=1;j<=16;j++)jfac.push(mulI(jfac[j-1],I(j)));
function hullI(a,b){return [min(a[0],b[0]),max(a[1],b[1])];}
function powerI(a,k){let z=One;for(;k;k>>=1){if(k&1)z=mulI(z,a);a=mulI(a,a);}return z;}
function expIv(a){
 let j=0,h=1;while(max(abs(a[0]),abs(a[1]))*h>.251){h*=.5;j++;}
 const x=mulI(I(h),a);let val=One,term=One;for(let k=1;k<=20;k++){term=divI(mulI(term,x),I(k));val=addI(val,term);}val=widen(val,1e-29);
 for(let k=0;k<j;k++)val=mulI(val,val);return val;}
const polys=[new Map([['0,0',1n]])];
for(let j=1;j<=15;j++){let m=new Map();let add=(p,q,v)=>{let z=p+','+q;m.set(z,(m.get(z)||0n)+v);};
 for(let [k,c] of polys.at(-1)){let [p,q]=k.split(',').map(Number);add(p+2,q+1,c);if(p)add(p+1,q+1,-BigInt(p)*c);if(q)add(p,q-1,-2n*BigInt(q)*c);}polys.push(m);}
function profileDerivatives(x,d){
 const w=divI(subI(x,I(.25)),Gspan);if(w[1]<=0||w[0]>=1)return Array.from({length:d+1},()=>Zer);
 const u=[max(0,w[0]),min(1,w[1])],v=mulI(u,subI(One,u)),dw=subI(One,mulI(I(2),u));
 const yl=max(4,lo(1/v[1])),yh=v[0]<=0?Infinity:hi(1/v[0]);
 function val(k,y){if(y>700)return [0,1e-216];return mulI(powerI(I(y),k),expIv(subI(I(4),I(y))));}
 const hm=[];for(let k=0;k<=2*d;k++){let a=val(k,yl),b=val(k,yh),z=hullI(a,b);if(yl<=k&&k<=yh)z=hullI(z,val(k,k));hm.push(z);}
 let powers=[One],s=One;for(let k=1;k<=d;k++)powers.push(mulI(powers[k-1],dw));const out=[];
 for(let k=0;k<=d;k++){let m=Zer;for(const [key,coef] of polys[k]){let [i,j]=key.split(',').map(Number);const cn=Number(coef);let sc=Number.isSafeInteger(cn)?I(cn):widen(I(cn),abs(cn)*4e-16);m=addI(m,mulI(sc,mulI(hm[i],powers[j])));}
  let z=divI(mulI(Gscale,m),s);if(w[0]<=0||w[1]>=1)z=hullI(z,Zer);out.push(z);s=mulI(s,Gspan);}
 return out;
}
function warpCore(t0,t1,c,P=wp){
 const {C,X,D}=radialData(c),[s,k]=ivTrig(t0-3e-15,t1+3e-15),x=mulI(X,mulI(s,s)),g=profileDerivatives(x,2);
 if(g[0]===Zer)return {rr:One,eh:One,dlog:Zer,drdp:Zer,G:Zer};
 const x2=mulI(x,x),x3=mulI(x2,x);let z=Zer,d=Zer;
 for(let j=D.length-1;j>=0;j--)z=addI(mulI(z,x3),D[j]);for(let j=D.length-1;j>0;j--)d=addI(mulI(d,x3),mulI(I(j),D[j]));
 z=widen(z,1e-21);d=widen(d,1e-19);const b=divI(mulI(I(-3),mulI(x2,d)),z),bp=addI(mulI(I(2.25),mulI(x,subI(C,x3))),mulI(b,b));
 const rr=addI(One,divI(mulI(P,g[1]),b)),rx=divI(mulI(P,subI(mulI(g[2],b),mulI(g[1],bp))),mulI(b,b)),
  xt=mulI(I(2),mulI(X,mulI(s,k))),dlog=mulI(xt,subI(negI(mulI(P,g[1])),divI(rx,mulI(I(2),rr))));
 return {rr,eh:expIv(mulI(mulI(I(-2),P),g[0])),dlog,drdp:divI(g[1],b),G:g[0]};
}
function ivMetric(t0,t1,c,P=wp){const r=baseIV(t0,t1,c),{rr,eh,dlog}=warpCore(t0,t1,c,P);
 return {coef:r.coef.map((z,i)=>mulI(z,i%2?eh:rr)),n:mulI(r.n,sqrtI(divI(eh,rr))),q:addI(r.q,dlog)};}


function warpJetBudget(t,h,c){
 const Dg=13,st=ivTrig(t-4e-15,t+h+4e-15),[sn,cs]=st,{X,D}=radialData(c);
 const sinJ=[],ratio=[One];for(let j=1;j<=Dg;j++)ratio.push(divI(mulI(ratio[j-1],I(h)),I(j)));
 for(let j=0;j<=Dg;j++)sinJ.push(mulI(ratio[j],[sn,cs,negI(sn),negI(cs)][j%4]));
 const scalar=v=>[v,...Array(Dg).fill(Zer)],add=(a,b)=>a.map((x,i)=>addI(x,b[i])),sc=(a,k)=>a.map(x=>mulI(x,k));
 const mul=(a,b)=>a.map((_,i)=>{let q=Zer;for(let j=0;j<=i;j++)q=addI(q,mulI(a[j],b[i-j]));return q;});
 const inv=a=>{let v=[divI(One,a[0])];for(let k=1;k<=Dg;k++){let r=Zer;for(let i=1;i<=k;i++)r=addI(r,mulI(a[i],v[k-i]));v.push(negI(divI(r,a[0])));}return v;};
 const x=sc(mul(sinJ,sinJ),X),gs=profileDerivatives(x[0],Dg+1);if(gs[0]===Zer)return {field:0,ray:0,complex:1};
 const dx=[Zer,...x.slice(1)],x2=mul(x,x),x3=mul(x2,x),der=(k)=>divI(gs[k],jfac[k]);
 let zg=scalar(der(Dg)),zgp=scalar(divI(gs[Dg+1],jfac[Dg]));
 for(let k=Dg-1;k>=0;k--){zg=add(mul(zg,dx),scalar(der(k)));zgp=add(mul(zgp,dx),scalar(divI(gs[k+1],jfac[k])));}
 let z=scalar(D.at(-1)),d=scalar(mulI(I(D.length-1),D.at(-1)));
 for(let k=D.length-2;k>=0;k--){z=add(mul(z,x3),scalar(D[k]));if(k)d=add(mul(d,x3),scalar(mulI(I(k),D[k])));}
 z=z.map(y=>widen(y,1e-20));d=d.map(y=>widen(y,1e-20));
 const bneg=sc(mul(x2,d),I(-3)),rr=add(scalar(One),sc(mul(zgp,mul(z,inv(bneg))),wp)),
   ex=sc(zg,mulI(I(-2),wp)),expJ=[expIv(ex[0])];for(let k=1;k<=Dg;k++){let v=Zer;for(let j=1;j<=k;j++)v=addI(v,mulI(I(j),mulI(ex[j],expJ[k-j])));expJ[k]=divI(v,I(k));}
 const pp=sqrtJ(mul(rr,expJ));
 function sqrtJ(v){let q=[sqrtI(v[0])];for(let k=1;k<=Dg;k++){let x=v[k];for(let j=1;j<k;j++)x=subI(x,mulI(q[j],q[k-j]));q.push(divI(x,mulI(I(2),q[0])));}return q;}
 const at=q=>{let y=0;for(let k=Dg-1;k>=0;k--)y=hi(max(...q[k].map(abs))+1.125*y);return y;};
 return {field:max(...rr[Dg].map(abs),...expJ[Dg].map(abs)),ray:max(...rr[Dg].map(abs),...pp[Dg].map(abs)),complex:max(at(rr),at(pp))};
}

function radialDrift(t0,t1,c){
 if(guardRadius===0)return [0,0,0,0,0];
 const b=baseIV(t0,t1,c), v=warpCore(t0,t1,c,wpBox), dg=mulI(I(-2),v.G),de=mulI(dg,v.eh);
 const dn=mulI(I(.5),mulI(sqrtI(mulI(v.rr,v.eh)),addI(dg,divI(v.drdp,v.rr))));
 return [...b.coef.map((z,i)=>mulI(z,i%2?de:v.drdp)),mulI(mulI(b.n,b.coef[0]),dn)].map(iv=>hi(hi(guardRadius)*Math.max(...iv.map(Math.abs))));
}
function rowNorm(q,d){let s=0;for(let k=0;k<q.length;k++)s+=(k?2:1)*abs(q[k])*(2*k)**d;return outward(s/(1-2*q.length*Number.EPSILON));}
function hermite(L,R,P,Q,h){return L.map((x,i)=>[x,x.map((_,k)=>h*P[i][k]),x.map((v,k)=>3*(R[i][k]-v)-h*(2*P[i][k]+Q[i][k])),x.map((v,k)=>2*(v-R[i][k])+h*(P[i][k]+Q[i][k]))]);}
function polyRange(poly,odd,d,N){
 const G=poly.map(x=>toGrid(x,odd,d,N)),W=poly.map(q=>rowNorm(q,d));let err=outward(40*Number.EPSILON*Math.log2(N)*W.reduce((a,b)=>a+b,0));
 return [G,W,err];
}
function continuousSlab({state,end,d0,d1,clock,N,M,t,h,c,first=false,zcount=64}){
 const p=hermite(state,end,d0,d1,h);
 const g0=polyRange(p[0],true,0,N),g1=polyRange(p[1],false,0,N),gr0=polyRange(p[0],true,1,N),gr1=polyRange(p[1],false,1,N);
 const groups=[g0,g1,gr0,gr1],W=groups.map(g=>outward(g[1].reduce((a,b)=>a+b,0)));
 const fg=clock.full,Fmin=.65,Fmax=2.0,Fe=clock.FErr+100*Number.EPSILON*Math.log2(N)*rowNorm(clock.F,0);
 const timeL=9+24,spaceL=4*M+7;
 const factor=1/((1-.5*(pi*spaceL/N)**2)*(1-.5*(pi*timeL/(2*zcount))**2));
 if(factor<1||!Number.isFinite(factor))throw Error('too few verification nodes');
 const xh=h/.019,baseError=outward(11000*xh**13/(1-xh)),warpError=outward(warpJetBudget(t,h,c).field);if(baseIV(t,t+h,c).coef.some(z=>max(...z.map(abs))>10))throw Error("base meridian exceeds product bound");const polerr=outward(baseError*(2+warpError)+10*warpError);
 const Wt=[0,1].map(i=>outward((groups[i][1][1]+2*groups[i][1][2]+3*groups[i][1][3])/h));
 const eps=Number.EPSILON;
 // The exact Hermite polynomial uses the exact differences between its
 // dyadic end data. For each spatial derivative the unrounded difference
 // contributes at most the sum of the two endpoint norms.
 const pe=[0,1,2,3].map(i=>{let a=i%2,d=i>>1;return outward(groups[i][2]+50*eps*(rowNorm(state[a],d)+rowNorm(end[a],d)+h*(rowNorm(d0[a],d)+rowNorm(d1[a],d))));});
 const te=[0,1].map(i=>{let dw=end[i].map((x,k)=>x-state[i][k]);let diff=rowNorm(dw,0),sl=rowNorm(d0[i],0)+rowNorm(d1[i],0);let wt=Wt[i];return outward(200*eps*(diff/h+sl)+(45*Math.log2(N)+50)*eps*wt+1e-290);});
 const magnitude=1+W[0]+W[1]+W[2]+W[3];
 const geom=r=>max(abs(r[0]),abs(r[1])); const R=ivMetric(t,t+h,c).coef.map(geom),errFgrid=100*eps*Math.log2(N)*rowNorm(clock.F,0);const eD=outward(Fmax*max(...te)+errFgrid*(max(...Wt)+R[2]*magnitude+max(R[2],R[3])*magnitude**3)+24*max(...pe)*max(...R)*(1+magnitude)**2+100*eps*(max(...Wt)+max(...R)*(1+magnitude)**3));
 const epoly=outward(polerr*(4*magnitude**3+4*magnitude**2+3*magnitude));
 const G=groups.map(z=>z[0]),x=Array(4),D=Array(2);let hi=[0,0],H=[0,0,0,0],em=0;
 const ct=rootTable(2*zcount)[0];
 for(let j=0;j<=zcount;j++){const z=j==zcount?1:(1-ct[j])/2;
 const [a,ak,b,bk]=metric(t+h*z,c);const tube=ivMetric(t+h*z,t+h*z,c).coef;[a,ak,b,bk].forEach((val,i)=>{em=max(em,abs(val-tube[i][0]),abs(val-tube[i][1]));});
 for(let k=0;k<N;k++){
  for(let i=0;i<4;i++){let E=G[i];x[i]=E[0][k]+z*(E[1][k]+z*(E[2][k]+z*E[3][k]));if(i<2)D[i]=(E[1][k]+z*(2*E[2][k]+z*3*E[3][k]))/h;}
  const [u,v,ur,vr]=x,f=fg[k],sch=b*u*u+bk*v*v;
  const ru=f*(D[0]+b*u+sch*u)-a*u*ur-ak*v*vr;
  const rv=f*(D[1]-b*v+sch*v)-a*(u*vr-v*ur);
  hi[0]=max(hi[0],abs(ru));hi[1]=max(hi[1],abs(rv));
  for(let i=0;i<4;i++)H[i]=max(H[i],abs(x[i]));
 }}
 // eD includes analytic-vs-computed metric evaluation. The unknown tail
 // of F multiplies the time and cubic terms both at nodes and off nodes.
 const eF=[Fe*(R[0]*W[0]*W[2]+R[1]*W[1]*W[3]),Fe*R[0]*(W[0]*W[3]+W[1]*W[2])].map(z=>outward(z/(Fmin*(Fmin-Fe))));
 const bound=hi.map((v,i)=>outward(((v+eD+em*4*magnitude**3+epoly)*factor+epoly)/(Fmin-Fe)+eF[i]));
 let jfactor=1/((1-.5*(pi*M/N)**2)*(1-.5*(3*pi/(2*zcount))**2));H=H.map((x,i)=>outward(jfactor*(x+pe[i]+30*eps*W[i])));return {bound,hi,H,eD,epoly,eF,factor,W,first};
}
function beginRun(M,J,c,waist){
 if(M<1024||J<1024||M&(M-1)||J&(J-1))throw Error('dyadic modes and steps required');
 const width=8*M,N=16*M,clock=seed(M,width,waist);clock.full=toGrid(clock.F,false,0,N);
 let state=[A(M+1),clock.rho.map(x=>-x)],h=pi/(2*J),Ts=J/2,early=true;
 return {M,J,c,clock,state,h,Ts,index:0,E:clock.rhoErr,integral:0,lambda:0,rawR:[0,0],sampleMax:[0,0],d0:null};
}
function evolve(left,steps){
 let {M,J,c,clock,h,Ts}=left,N=16*M;
 let seedR=left.state;
 for(let i=left.index;i<min(J,left.index+steps);i++){
  if((i&3)===0&&globalThis.gc)globalThis.gc();let t=i*h,early=i<Ts,r=ivMetric(t,t+h,c,wpBox),[nl,nu]=r.n;
  const drift=radialDrift(t,t+h,c);
  if(i===Ts)left.E=outward(left.E*ivMetric(t,t,c,wpBox).n[1]);
  let u=0,v=0,ur=0,vr=0,res;
  if(i===0){v=rowNorm(seedR[1],0);vr=rowNorm(seedR[1],1);res=r.coef[0][1]*nu*v*vr/.65+r.coef[2][1]*v*(1+nu*nu*v*v);}
  else{
   let d0=left.d0??slope(seedR,clock.grid,t,c),end=rk(seedR,clock.grid,t,h,c),d1=slope(end,clock.grid,t+h,c);
   let ss=continuousSlab({state:seedR,end,d0,d1,clock,N,M,t,h,c});[u,v,ur,vr]=ss.H;
   const [da,dk,db,dg]=drift;
   const ru=hi((1+32*Number.EPSILON)*(ss.bound[0]+da*u*ur/.65+dk*v*vr/.65+db*u*(1+u*u)+dg*u*v*v));
   const rv=hi((1+32*Number.EPSILON)*(ss.bound[1]+da*(u*vr+v*ur)/.65+db*v*(1+u*u)+dg*v*v*v));
   res=early?ru/nl+rv:ru+nu*rv;
   left.rawR=left.rawR.map((x,j)=>max(x,ss.bound[j]));
   left.sampleMax=left.sampleMax.map((x,j)=>max(x,ss.hi[j]));seedR=end;left.d0=d1;
  }
  let H0=early?(u?u/nl:0)+v:u+nu*v,H1=(early?(ur?ur/nl:0)+vr:ur+nu*vr)/.65;
  let w=r.coef[0][1]*(early?nu:1),z=early?nu**2:1,sign=max(0,early?-r.q[0]:r.q[1]);
  const tube=.02;
  let growth=hi(sign+r.coef[2][1]*(1+3*z*(H0+tube)**2)+w*H1+1e-11);
  let dt=hi((1+4*Number.EPSILON)*h),x=hi(dt*growth);
  // exp(x) <= 1/(1-x) suffices at these time steps.
  if(x>=.9)throw Error('scalar comparison requires smaller step');
  let top=hi((left.E+hi(dt*res))/(1-x));
  if(top>tube)left.over=true;
  const vdiff=hi((1+16*Number.EPSILON)*(w*top+drift[0]*u+drift[4]*v));
  if(left.capture)left.capture.push([top,hi(w*H1),vdiff,nu,hi(ur/.65),hi(vr/.65),early?1:0,r.coef[2][0],r.coef[2][1],r.n[0]]);
  left.integral=hi(left.integral+hi(dt*vdiff));left.lambda=hi(left.lambda+hi(dt*w*H1));left.E=top;
 }
 left.index=min(J,left.index+steps);left.state=seedR;return left;
}
function main(){
 const M=Number(process.argv[2]??1024),J=Number(process.argv[3]??2048),c=c0+Number(process.argv[4]??0),last=Number(process.argv[5]??J);
 let waist=calculate(17);const s=beginRun(M,J,c,waist);s.capture=[];waist=null;if(globalThis.gc)globalThis.gc();
 for(let i=0;i<last;i+=16){
  evolve(s,min(16,last-i));
  console.log(JSON.stringify({completed:s.index,E:s.E,lambda:s.lambda,weighted_error_integral:s.integral,r0:s.rawR,sampled:s.sampleMax,tube_exceeded:!!s.over}));
 }
 if(s.over||s.index!==J)throw Error('incomplete field tube');
 writeFileSync(process.env.GUARDED_ROWS??'guarded-rows.json',JSON.stringify({M,J,guardP,guardRadius,rows:s.capture}));
 const d=Math.exp(s.lambda)*s.integral;
 console.log(JSON.stringify({modes:M,slabs:J,final:s.index,E:s.E,tube_exceeded:!!s.over,lambda:s.lambda,delta:d,orbit_error:d*(2+Math.exp(s.lambda)),seed:s.clock.rhoErr,clock:s.clock.FErr,r0:s.rawR}));
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('threecycle-clock-field.mjs'))main();

export {beginRun,rk,slope,hermite,metric,ivMetric,rootTable,rowNorm,warpJetBudget,radialDrift};
