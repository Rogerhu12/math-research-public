/** Continuous first angular residual for the guarded R409 field, evaluated on the same dyadic Hermite states. The trial field and radial enclosures are reproduced from the zero-order verifier without changing its inputs. */
import {calculate,S} from './2026-12-05-a95a6ced-frozen-waist-integer-fourier.mjs';
const A=(n,x=0)=>new Float64Array(n).fill(x);
import {readFileSync,writeFileSync} from 'node:fs';
const guardP=Number(process.env.GUARDED_P??-.07), guardRadius=Number(process.env.GUARDED_RADIUS??0);
if(!(guardRadius>=0&&guardP-guardRadius>=-.2&&guardP+guardRadius<=0))throw Error("outside R401 family");
const angles=[.025787485927693726,-.01396476898176856,-.009436620122505223,-.004508596104744795,-.0004251855697270804,.002526516656604447,.0006175430231490779];
const c0=2/3-.0000993993685275221;
const pi=Math.PI,abs=Math.abs,max=Math.max,min=Math.min;
function outward(x){return Math.abs(x)*(1+5e-12)+1e-285;}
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
function beginRun(M,J,c,waist){
 if(M<1024||J<1024||M&(M-1)||J&(J-1))throw Error('dyadic modes and steps required');
 const width=8*M,N=16*M,clock=seed(M,width,waist);clock.full=toGrid(clock.F,false,0,N);
 let state=[A(M+1),clock.rho.map(x=>-x)],h=pi/(2*J),Ts=J/2,early=true;
 return {M,J,c,clock,state,h,Ts,index:0,E:clock.rhoErr,integral:0,lambda:0,rawR:[0,0],sampleMax:[0,0],d0:null};
}

function seedFirst(clock,waist,M){
 const eps=Number.EPSILON;
 let er=0;
 for(const [k,v] of waist.rho){if(k>M)break;let l=Number(v[0])/Number(S),u=Number(v[1])/Number(S);
   er=outward(er+4*k*(u-l+8*eps*Math.max(Math.abs(l),Math.abs(u))));}
 const rho1=outward(er+Number(waist.tails[M][1]));
 const g0=1+2*angles.reduce((s,x,j)=>s+(j+1)*abs(x),0);
 const g1=4*angles.reduce((s,x,j)=>s+(j+1)**2*abs(x),0);
 const fe1=outward((g0*(rho1+100*eps*rowNorm(clock.rho,1))+g1*(clock.rhoErr+100*eps*rowNorm(clock.rho,0)))*(1+1e-12));
 return {initial:outward(rho1/.65),fe1};
}
// Absolute value and absolute uncertainty of a rounded expression. All these
// operations majorize both operands and charge the actual floating evaluation.
function plus(x,y){const m=abs(x[0])+abs(y[0]);return [hi(m),hi(x[1]+y[1]+20*Number.EPSILON*(m+x[1]+y[1])+1e-285)];}
function prod(x,y){const m=x[0]*y[0],e=x[0]*y[1]+(x[1])*(y[0]+y[1]);
 return [hi(m),hi(e+20*Number.EPSILON*(m+e)+1e-285)];}
const fixed=x=>[x,0],twice=x=>prod(fixed(2),x);
function ledger(z,t,F,R){
 const [u,v,ur,vr,urr,vrr]=z,[tu,tv,tur,tvr]=t,[f,fr]=F,[a,ak,b,bk]=R;
 const u2=prod(u,u),v2=prod(v,v),sch=plus(prod(b,u2),prod(bk,v2));
 const ds=twice(plus(prod(b,prod(u,ur)),prod(bk,prod(v,vr))));
 const P=plus(plus(tu,prod(b,u)),prod(sch,u)),Q=plus(plus(tv,prod(b,v)),prod(sch,v));
 const Pr=plus(plus(tur,prod(b,ur)),plus(prod(sch,ur),prod(ds,u)));
 const Qr=plus(plus(tvr,prod(b,vr)),plus(prod(sch,vr),prod(ds,v)));
 const lu=plus(prod(a,prod(u,ur)),prod(ak,prod(v,vr)));
 const lur=plus(prod(a,plus(prod(ur,ur),prod(u,urr))),prod(ak,plus(prod(vr,vr),prod(v,vrr))));
 const lv=prod(a,plus(prod(u,vr),prod(v,ur))),lvr=prod(a,plus(prod(u,vrr),prod(v,urr)));
 return [[plus(prod(f,P),lu),plus(plus(prod(fr,P),prod(f,Pr)),lur),lu,lur],
         [plus(prod(f,Q),lv),plus(plus(prod(fr,Q),prod(f,Qr)),lvr),lv,lvr]];
}
function checkFirst({L,R,P,Q,clock,N,M,t,h,c,fe1}){
 const poly=hermite(L,R,P,Q,h);
 const groups=Array.from({length:6},(_,j)=>polyRange(poly[j%2],j%2===0,Math.floor(j/2),N));
 const W=groups.map(g=>outward(g[1].reduce((s,x)=>s+x,0)));
 const eps=Number.EPSILON,G=groups.map(g=>g[0]);let zerr=[],tw=[],terr=[];
 for(let j=0;j<6;j++){let k=j%2,d=j>>1,sl=rowNorm(P[k],d)+rowNorm(Q[k],d);
   const we=outward(groups[j][2]+170*eps*(W[j]+rowNorm(L[k],d)+rowNorm(R[k],d)+h*sl)+1e-290);
   zerr.push(we);if(j<4){let diff=R[k].map((x,l)=>x-L[k][l]),dw=rowNorm(diff,d);
     let wt=outward((groups[j][1][1]+2*groups[j][1][2]+3*groups[j][1][3])/h);
     tw.push(wt);terr.push(outward(300*eps*(dw/h+sl)+(110*Math.log2(N)+130)*eps*wt+1e-280));}}
 const fc=[rowNorm(clock.F,0),rowNorm(clock.F,1)],F=clock.full,Fp=clock.firstGrid;
 const rad=ivMetric(t,t+h,c).coef.map(v=>Math.max(...v.map(abs))),em=[0,0,0,0];
 const Ebase=outward(11000*(h/.019)**13/(1-h/.019)),Ewarp=outward(warpJetBudget(t,h,c).field);
 if(baseIV(t,t+h,c).coef.some(z=>max(...z.map(abs))>10))throw Error('radial product');
 const prodTail=outward(Ebase*(2+Ewarp)+10*Ewarp),raw=[[0,0],[0,0]],H=[0,0,0,0,0,0];
 const nt=64,ct=rootTable(2*nt)[0],x=new Float64Array(6),dt=new Float64Array(4);
 for(let j=0;j<=nt;j++){
   const z=j===nt?1:(1-ct[j])/2,m=metric(t+h*z,c),iv=ivMetric(t+h*z,t+h*z,c);
   for(let k=0;k<4;k++)em[k]=max(em[k],abs(m[k]-iv.coef[k][0]),abs(m[k]-iv.coef[k][1]));
   const [a,ak,b,bk]=m;
   for(let k=0;k<N;k++){
    for(let i=0;i<6;i++){const g=G[i],p1=g[1][k],p2=g[2][k],p3=g[3][k];x[i]=g[0][k]+z*(p1+z*(p2+z*p3));if(i<4)dt[i]=(p1+z*(2*p2+z*3*p3))/h;}
    const u=x[0],v=x[1],ur=x[2],vr=x[3],urr=x[4],vrr=x[5],f=F[k],fr=Fp[k];
    const sch=b*u*u+bk*v*v,ds=2*(b*u*ur+bk*v*vr);
    const p=dt[0]+b*u+sch*u,q=dt[1]-b*v+sch*v;
    const pr=dt[2]+b*ur+sch*ur+ds*u,qr=dt[3]-b*vr+sch*vr+ds*v;
    raw[0][0]=max(raw[0][0],abs(f*p-a*u*ur-ak*v*vr));raw[1][0]=max(raw[1][0],abs(f*q-a*(u*vr-v*ur)));
    raw[0][1]=max(raw[0][1],abs(fr*p+f*pr-a*(ur*ur+u*urr)-ak*(vr*vr+v*vrr)));
    raw[1][1]=max(raw[1][1],abs(fr*q+f*qr-a*(u*vrr-v*urr)));
    for(let i=0;i<6;i++)H[i]=max(H[i],abs(x[i]));
   }
 }
 const pair=(v,e)=>v.map((x,j)=>[x,e[j]]);
 const val=ledger(pair(W,zerr),pair(tw,terr),pair(fc,fc.map(a=>outward(150*eps*Math.log2(N)*a))),pair(rad,em));
 const pol=ledger(W.map((v,i)=>fixed(outward(v+zerr[i]))),tw.map((v,i)=>fixed(outward(v+terr[i]))),fc.map(fixed),pair(rad,rad.map(()=>prodTail)));
 const factor=outward(1/((1-.5*(Math.PI*(4*M+7)/N+1e-12)**2)*(1-.5*(33*Math.PI/(2*nt)+1e-12)**2)));
 const geomfactor=outward(1/((1-.5*(Math.PI*M/N+1e-12)**2)*(1-.5*(3*Math.PI/(2*nt)+1e-12)**2)));
 const HH=H.map((x,i)=>outward(geomfactor*(x+zerr[i]))),f=.65,fm=f-clock.FErr;
 const ip0=outward(clock.FErr/(fm*fm)),ip1=outward(fe1/fm**2+2*(fc[1]+fe1)*clock.FErr/fm**3);
 const zeroResidual=[];
 const residual=raw.map((s,k)=>{
   const bb=s.map((v,i)=>outward(factor*(v+val[k][i][1]+pol[k][i][1])+pol[k][i][1]));
   const lu=outward(val[k][2][0]+val[k][2][1]),lur=outward(val[k][3][0]+val[k][3][1]);zeroResidual.push(outward(bb[0]/fm+lu*ip0));
   return outward((bb[1]/fm+bb[0]*fc[1]/fm**2+lur*ip0+lu*ip1)/f);
 });
 const H0=[HH[0],HH[2]/f,HH[4]/f**2+HH[2]*(fc[1]+fe1)/f**3].map(outward);
 const H1=[HH[1],HH[3]/f,HH[5]/f**2+HH[3]*(fc[1]+fe1)/f**3].map(outward);
 return {zeroResidual,residual,H0,H1,maxima:raw.map(x=>x[1]),round:val.map(a=>a[1][1]),hh:HH};
}
function firstMain(){
 const M=Number(process.argv[2]??2048),J=Number(process.argv[3]??4096),c=c0,N=16*M;
 const bin={M,J,guardP,guardRadius,rows:[]};
 const waist=calculate(17),run=beginRun(M,J,c,waist),{h,clock}=run,first=seedFirst(clock,waist,M);
 clock.firstGrid=toGrid(clock.F,false,1,N);const f=.65,fp=rowNorm(clock.F,1)+first.fe1,ts=J/2;
 let le=run.state,d0=null,e1=first.initial,prev0=clock.rhoErr,peak=e1,rs=[0,0],rc=[0,0];
 for(let j=0;j<J;j++){
  if(j%4===0&&globalThis.gc)globalThis.gc();
  const t=j*h,r=ivMetric(t,t+h,c,wpBox),[nl,nu]=r.n,early=j<ts,A=r.coef[0][1],beta=r.coef[2][1],z=early?nu*nu:1;
  if(j===ts){const nsw=ivMetric(t,t,c,wpBox).n[1];e1=outward(e1*nsw);prev0=outward(prev0*nsw);}
  const dr=radialDrift(t,t+h,c);let uu=[0,0,0],vv=[],R1=0,R0=0;
  if(j===0){const q=le[1],v=rowNorm(q,0),vr=rowNorm(q,1);vv=[v,vr/f,rowNorm(q,2)/f**2+vr*fp/f**3].map(outward);
    R1=outward(A*nu*(vv[1]**2+v*vv[2])+beta*vv[1]*(1+3*nu*nu*v*v));R0=outward(A*nu*v*vv[1]+beta*v*(1+nu*nu*v*v));
  }else{
   const pr=d0??slope(le,clock.grid,t,c),rr=rk(le,clock.grid,t,h,c),qr=slope(rr,clock.grid,t+h,c);
   const s=checkFirst({L:le,R:rr,P:pr,Q:qr,clock,N,M,t,h,c,fe1:first.fe1});uu=s.H0;vv=s.H1;
   const [da,dk,db,dg]=dr,[u,ux,uxx]=uu,[v,vx,vxx]=vv;
   const ru0=outward(s.zeroResidual[0]+da*u*ux+dk*v*vx+db*u*(1+u*u)+dg*u*v*v);
   const rv0=outward(s.zeroResidual[1]+da*(u*vx+v*ux)+db*v*(1+u*u)+dg*v*v*v);
   R0=outward(early?ru0/nl+rv0:ru0+nu*rv0);
   const ru=outward(s.residual[0]+da*(ux*ux+u*uxx)+dk*(vx*vx+v*vxx)+db*ux*(1+3*u*u)+dg*(ux*v*v+2*u*v*vx));
   const rv=outward(s.residual[1]+da*(v*uxx+u*vxx)+db*(vx*(1+u*u)+2*v*u*ux)+3*dg*v*v*vx);
   R1=outward(early?ru/nl+rv:ru+nu*rv);rs=[max(rs[0],ru),max(rs[1],rv)];rc=rc.map((v,i)=>max(v,s.round[i]));
   le=rr;d0=qr;
  }
  const H=uu.map((v,i)=>outward( early?(v?v/nl:0)+vv[i]:v+nu*vv[i]));
  const w=A*(early?nu:1),bad=max(0,early?-r.q[0]:r.q[1]);
  const rate0=outward(bad+beta*(1+3*z*(H[0]+.02)**2)+w*H[1]+1e-12),dt=outward(h);
  if(dt*rate0>=.2)throw Error('zeroth step');const e0=outward((prev0+dt*R0)/(1-outward(dt*rate0)));if(e0>.02)throw Error('zero order tube');prev0=e0;
  const vdiff=outward(w*e0+dr[0]*uu[0]+dr[4]*vv[0]);const zero=[e0,outward(w*H[1]),vdiff,nu,uu[1],vv[1],early?1:0,r.coef[2][0],r.coef[2][1],nl];bin.rows.push(zero);
  const T=H[0]+e0;
  const rhs=x=>outward(bad*x+beta*(x+3*z*(x*T*T+2*e0*T*(H[1]+x)))+w*(x*(2*H[1]+x)+e0*H[2])+R1);
  let cost=outward(1.02*h*rhs(e1)),ok=false;
  for(let i=0;i<50;i++){let top=outward(e1+cost),needed=outward(h*rhs(top));
    if(needed<=cost){e1=top;ok=true;break;}cost=outward(1.012*needed);}
  if(!ok||!(e1<500))throw Error('first jet enclosure at cell '+j);
  peak=max(peak,e1);zero.push(e1,...uu,...vv);
  if((j+1)%128===0)console.log(JSON.stringify({j:j+1,firstError:e1,peak,rs,rc}));
 }
 writeFileSync(process.env.FIRST_ROWS??'first-rows.json',JSON.stringify(bin));
 console.log(JSON.stringify({M,J,guardP,guardRadius,initial:first,finalZero:prev0,final:e1,peak,rs,rc}));
}
if(process.argv[1]?.endsWith('guarded-physical-first-residual.mjs'))firstMain();
