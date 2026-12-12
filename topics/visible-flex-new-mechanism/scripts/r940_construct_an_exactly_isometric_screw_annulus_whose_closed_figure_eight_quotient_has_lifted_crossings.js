'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');

function certifyScrewMaximum(nx=8,ny=8){
 const Z=0n,O=1n,poly=(v)=>v.map(a=>[BigInt(a)]),scalar=(v,c)=>v.map(row=>row.map(a=>a*c));
 function sum(A,B,sign=1n){return Array.from({length:Math.max(A.length,B.length)},(_,i)=>Array.from({length:Math.max(A[i]?.length||0,B[i]?.length||0)},(_,j)=>(A[i]?.[j]||0n)+sign*(B[i]?.[j]||0n)));}
 function prod(A,B){const X=Array.from({length:A.length+B.length-1},()=>[]);for(let i=0;i<A.length;i++)for(let j=0;j<A[i].length;j++)for(let k=0;k<B.length;k++)for(let l=0;l<B[k].length;l++){const r=X[i+k];r[j+l]=(r[j+l]||0n)+A[i][j]*B[k][l];}return X}
 const dx=A=>A.slice(1).map((r,i)=>r.map(v=>v*BigInt(i+1))),valY=(A,y)=>A.map(row=>[row.reduceRight((a,b)=>a*y+b,0n)]),C=(n,k)=>{let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n-i+1)/BigInt(i);return x};
 function boxBasis(n,a,b,q){const out=[];for(let i=0;i<=n;i++){let row=Array(n+1).fill(0n);for(let j=0;j<=i;j++)for(let k=0;k<=n-i;k++)row[j+k]+=C(i,j)*a**BigInt(i-j)*b**BigInt(j)*q**BigInt(n-i)*C(n-i,k);out.push(row);}return out}
 function positive(A,xb,yb){let d=A.length-1,e=Math.max(...A.map(r=>r.length))-1,X=boxBasis(d,...xb),Y=boxBasis(e,...yb),rows=Array.from({length:d+1},()=>Array(e+1).fill(0n));for(let i=0;i<=d;i++)for(let j=0;j<A[i].length;j++)if(A[i][j])for(let k=0;k<=d;k++)for(let l=0;l<=e;l++)rows[k][l]+=A[i][j]*X[i][k]*Y[j][l];return rows.flat().every(v=>v>0n);}
 const P=poly([12,-10,12]),B=poly([1,0,1]),W=poly([1,0,-1]),M=sum(scalar(prod(W,W),25n),scalar(prod(poly([0,0,1]),B),64n));
 const N=scalar(prod(prod(P,P),prod(W,W)),400n),D=prod(sum(scalar(prod(P,P),16n),prod(scalar(prod(B,B),625n),[[0n,1n]]),-1n),M);
 const S=sum(prod(dx(N),D),prod(N,dx(D)),-1n),C2=sum(scalar(prod(S,dx(D)),2n),prod(dx(S),D),-1n);
 for(let i=0;i<nx;i++)for(let j=0;j<ny;j++)if(!positive(C2,[BigInt(2*i),BigInt(2*(i+1)),BigInt(5*nx)],[BigInt(j),BigInt(j+1),BigInt(ny)]))throw Error('concavity '+i+' '+j);
 const D1=valY(D,1n),Pout=sum(scalar(D1,N[0][0]),scalar(N,D1[0][0]),-1n);
 // x=2/5+u sends the entire remaining half-line to the positive monomial cone.
 let dO=Pout.length-1,row=Array(dO+1).fill(0n);for(let i=0;i<=dO;i++)for(let k=0;k<=i;k++)row[k]+=Pout[i][0]*C(i,k)*2n**BigInt(i-k)*5n**BigInt(dO-i+k);
 if(row.some(z=>z<=0n))throw Error('outside '+row.map(String).join(',').slice(0,340));
 return {concavityCells:nx*ny,numeratorDegreeX:C2.length-1,numeratorDegreePitchSquared:Math.max(...C2.map(r=>r.length))-1,positiveOuterCoefficients:row.map(String),R:'12/5',axisAmplitude:'1',heightVelocity:'8/5',pitchRange:['0','5/4']};
}

function certifyScrewEndpoints(g,profile,witness,N=147456){
 const {I,Q,one,zero,pi,add,sub,mul,div,root,sq,scale,neg}=g,P0=Q(12,5),b=Q(8,5),p=Q(7,20),L=Q(7,20),h=Q(5,4),pi2=div(pi,I(2)),twopi=scale(pi,2),dt=div(scale(pi,4),I(N));
 if(N%72)throw Error('grid must include all markings');
 function trig(x,cosine){
  const k=Math.round((x[0]+x[1])/Math.PI),u=sub(x,scale(pi2,k));
  const j=(k%4+4)%4,sign=cosine?(j===1||j===2?-1:1):(j===2||j===3?-1:1),co=cosine?(j%2===0):(j%2!==0);
  const m=I((u[0]+u[1])/2),dr=Math.max(sub(m,I(u[0]))[1],sub(I(u[1]),m)[1]),z=sq(m);
  let y=co?one:m,a=y;for(let i=1;i<=8;i++){const l=2*i+(co?0:1);a=div(mul(a,z),I((l-1)*l));y=(i%2?sub:add)(y,a);}
  const l=18+(co?0:1),dn=div(mul(a,z),I(l*(l-1))),err=add(I(dr),I(Math.max(-dn[0],dn[1])));const v=[Math.max(-1,sub(y,err)[0]),Math.min(1,add(y,err)[1])];return sign>0?v:neg(v);
 }
 const dn=2n**43n;
 function signD(q){const zz=dn*dn-q*q,zd=-2n*q*dn,B=dn*dn+q*q,Bd=2n*q*dn,P=12n*B-10n*q*dn,Pd=12n*Bd-10n*dn*dn,M=25n*zz*zz+64n*q*q*B,Md=50n*zz*zd+64n*(2n*q*dn*B+q*q*Bd),D=16n*P*P-625n*B*B,Dd=32n*P*Pd-1250n*B*Bd;return (2n*Pd*zz+2n*zd*P)*D*M-P*zz*(Dd*M+D*Md);}
 let lo=0n,hi=dn*2n/5n+1n;while(hi-lo>1n){const m=(lo+hi)>>1n;if(signD(m)>0n)lo=m;else hi=m;}const peak=[Q(Number(lo),Number(dn))[0],Q(Number(hi),Number(dn))[1]],bb=add(one,sq(peak)),cp=div(sub(one,sq(peak)),bb),rp=sub(P0,div(scale(peak,2),bb)),gm=add(sq(cp),div(mul(sq(b),sq(peak)),bb)),om=root(div(mul(sq(rp),sq(cp)),mul(sub(sq(rp),sq(h)),gm)));
 const at=new Set(witness.flatMap(q=>q.entries.map(z=>Math.floor(z[0]/3)))),world0={},world1={};let U=zero,Z=zero,Dmax=0,terminalRadius=0;const center=[Q(-55,1000),Q(-6,10),Q(2431,1000)];
 function save(j,w){
   const cs=trig(w,true),ss=trig(w,false),sh=trig(div(w,I(2)),false),ch=trig(div(w,I(2)),true),raw=add(P0,ss),rf=div(root(sub(sq(raw),sq(h))),om),uc=mul(scale(p,2),sh),zc=mul(scale(b,2),sub(one,ch));
   for(let d=0;d<3;d++){const s=scale(L,d-1),angle=add(s,uc),idx=3*j+d;world0[idx]=[mul(raw,trig(angle,true)),mul(raw,trig(angle,false)),zc];const u=add(s,U),a=mul(om,u);world1[idx]=[mul(rf,trig(a,true)),mul(rf,trig(a,false)),add(Z,mul(h,u))];}
 }
 for(let i=0;i<N;i++){
  const st=scale(dt,i),next=scale(dt,i+1),w=[st[0],next[1]],w2=div(w,I(2)),sh=trig(w2,false),ch=trig(w2,true),raw=add(P0,trig(w,false)),cp=trig(w,true),E=sq(raw),gap=sub(E,sq(h)),slope=div(mul(raw,cp),mul(om,root(gap))),K=add(sq(cp),mul(sq(b),sq(sh))),def=sub(K,sq(slope));
  if(i%(N/72)===0&&at.has(i/(N/72)))save(i/(N/72),st);
  if(i%(N/576)===0){
   const rc=div(root(sub(sq(add(P0,trig(st,false))),sq(h))),om);
   for(let j=0;j<=48;j++){const ss=add(neg(L),mul(scale(L,2),Q(j,48))),uu=add(ss,U),phi=mul(om,uu),xyz=[mul(rc,trig(phi,true)),mul(rc,trig(phi,false)),add(Z,mul(h,uu))],dst=root(xyz.reduce((a,z,k)=>add(a,sq(sub(z,center[k]))),zero));terminalRadius=Math.max(terminalRadius,dst[1]);}
  }
  let v=root(mul(div(E,gap),[Math.max(0,def[0]),Math.max(0,def[1])]));const sgn=add(sh,mul(peak,ch));if(sgn[1]<0)v=neg(v);else if(sgn[0]<=0)v=[-v[1],v[1]];
  const dU=sub(mul(p,ch),div(mul(h,v),E));U=add(U,mul(dt,dU));Z=add(Z,mul(dt,v));
  // The original angle is monotone in s, with total magnitude less than pi.
  const rcen=Q(249,100),ang=add(L,scale(p,2*Math.max(-sh[0],sh[1]))),cc=trig(ang,true),H=mul(scale(b,2),ch);
  const d2=add(add(sq(sub(raw,rcen)),mul(scale(mul(raw,rcen),2),sub(one,cc))),sq(H));Dmax=Math.max(Dmax,scale(root(d2),2)[1]);
 }
 function ldl(A){for(let i=0;i<A.length;i++){const pivot=A[i][i];if(pivot[0]<=0)return false;for(let j=i+1;j<A.length;j++)for(let k=j;k<A.length;k++){A[k][j]=sub(A[k][j],div(mul(A[k][i],A[j][i]),pivot));A[j][k]=A[k][j];}}return true;}
 function witnessTest(row){
  const sum=row.entries.reduce((a,q)=>a+q[1],0),weights=row.entries.map(([i,v])=>[i,Q(v,sum)]),m=[0,1,2].map(()=>[zero,zero]),E=weights.map(([idx,w])=>{const x=world0[idx],v=world1[idx],y=[row.sign<0?neg(v[0]):v[0],v[1],v[2]];for(let j=0;j<3;j++){m[j][0]=add(m[j][0],mul(w,x[j]));m[j][1]=add(m[j][1],mul(w,y[j]));}return {x,y,w};});
  let en=zero,H=Array.from({length:3},()=>[zero,zero,zero]);for(const {x,y,w} of E){let a=x.map((z,j)=>sub(z,m[j][0])),b=y.map((z,j)=>sub(z,m[j][1]));for(let j=0;j<3;j++){en=add(en,mul(w,add(sq(a[j]),sq(b[j]))));for(let k=0;k<3;k++)H[j][k]=add(H[j][k],mul(w,mul(a[j],b[k])));}}
  const [[aa,d,e],[f,bb,i],[j,k,c]]=H,M=[[add(add(aa,bb),c),sub(i,k),sub(j,e),sub(d,f)],[sub(i,k),sub(sub(aa,bb),c),add(d,f),add(e,j)],[sub(j,e),add(d,f),sub(sub(bb,aa),c),add(i,k)],[sub(d,f),add(e,j),add(i,k),sub(sub(c,aa),bb)]];
  let lb=0,ub=4;for(let z=0;z<45;z++){let p=(lb+ub)/2,lim=div(sub(en,sq(I(p))),I(2)),K=M.map((r,j)=>r.map((v,k)=>j===k?sub(lim,v):neg(v)));if(ldl(K))lb=p;else ub=p;}
  return {sign:row.sign,numberOfMarkedFeet:weights.length,certifiedFloor:lb};
 }
 const pay=witness.map(witnessTest),rest=add(mul(add(P0,one),div(L,I(48))),mul(root(add(add(one,sq(b)),sq(mul(add(P0,one),p)))),div(twopi,I(576)))),Dend=scale(add(I(terminalRadius),rest),2),phi0=add(L,mul(scale(p,2),trig(div(pi,I(6)),false))),cz=mul(scale(b,4),trig(div(pi,I(6)),true)),cy=scale(mul(add(P0,trig(div(pi,I(3)),false)),trig(phi0,false)),2),DinitLower=root(add(sq(cz),sq(cy))),dH=div(sub(DinitLower,Dend),I(2));if(dH[0]<=0)throw Error('diameter order unresolved');return{pitch:h,initialDiameterLower:DinitLower[0],terminalDiameterUpper:Dend[1],unmarkedHausdorffFloor:dH[0],turningFrequency:om,signedMaximumCoordinate:peak,diameterUpper:Dmax,closureU:U,closureZ:Z,marked:pay,cells:N,paid:pay.every(z=>z.certifiedFloor>.3*Dmax)};
}

function priceFigureEightScrew(h,o={}){
 const R=o.R??2.5,A=o.A??1,b=o.b??1.6,p=o.p??.57,L=o.L??.52,N=o.N??2048;
 const tau=2*Math.PI;
 const raw=w=>R+A*Math.sin(w),rawp=w=>A*Math.cos(w),gz=w=>b*Math.sin(w/2);
 const sym=w=>rawp(w)**2+gz(w)**2;
 const maxf=w=>{const ro=raw(w);return(ro*rawp(w))**2/((ro*ro-h*h)*sym(w));};
 let at=0;for(let j=0;j<512;j++){let w=(j-256)*tau/512;if(maxf(w)>maxf(at))at=w;}
 let lo=at-tau/512,hi=at+tau/512;for(let j=0;j<72;j++){let a=(2*lo+hi)/3,c=(lo+2*hi)/3;if(maxf(a)>maxf(c))hi=c;else lo=a;}at=(lo+hi)/2;let om=h?Math.sqrt(maxf(at)):1;if(!h)at=0;
 function calc(w){let ro=raw(w),E=ro*ro,z=Math.sqrt(E-h*h),rp=ro*rawp(w)/(om*z),m=sym(w),rest=Math.max(0,m-rp*rp),v=(h?Math.sign(Math.sin((w-at)/2))*Math.sqrt(E/(E-h*h)*rest):gz(w)),u=p*Math.cos(w/2)-h*v/E;return{rad:z/om,rp,u,v};}
 let W=[],Z=0,U=0,step=2*tau/N;
 for(let j=0;j<=N;j++){let w=j*step;const x=calc(w);W.push({w,...x,U,Z});if(j===N)break;
   let a1=calc(w+step/2),a2=calc(w+step);U+=step*(x.u+4*a1.u+a2.u)/6;Z+=step*(x.v+4*a1.v+a2.v)/6;
 } 
 function world(s,u){const {rad,rp,U,Z,v}=u,ph=om*(s+U),c=Math.cos(ph),z=Math.sin(ph),nr=-om*rad*v,na=-h*rp,nz=om*rad*rp,den=Math.hypot(nr,na,nz);return{X:[rad*c,rad*z,Z+h*(s+U)],N:[(nr*c-na*z)/den,(nr*z+na*c)/den,nz/den]};}
 if(o.footList)return o.footList.map(([s,w])=>world(s,W[Math.round(N*w/(2*tau))%N]));let pts=[],maxK=0,mingap=Infinity,pair,diam=0; const dot=(a,b)=>a.reduce((x,z,i)=>x+z*b[i],0),nS=o.nS??7,nW=o.nW??80;
 for(let i=0;i<nS;i++)for(let j=0;j<nW;j++)pts.push(world(-L+2*L*i/(nS-1),W[Math.floor(N*j/nW)]));
 for(let j=0;j<pts.length;j++)for(let k=0;k<j;k++){const dx=pts[j].X.map((v,i)=>v-pts[k].X[i]),l2=dot(dx,dx),v=2*Math.max(Math.abs(dot(dx,pts[j].N)),Math.abs(dot(dx,pts[k].N)))/l2;if(v>maxK){maxK=v;pair=[j,k];}diam=Math.max(diam,Math.sqrt(l2));}
 let mer=W.filter((x,i)=>i%Math.ceil(N/300)===0);for(let i=0;i<mer.length;i++)for(let j=0;j<i;j++){let gap=Math.abs(mer[i].w-mer[j].w);if(gap<.5||2*tau-gap<.5)continue;let v=Math.hypot(mer[i].rad-mer[j].rad,mer[i].Z-mer[j].Z);if(v<mingap)mingap=v;}
 return {h,om,wStar:at,closureU:U,closureZ:Z,reachPrice:1/maxK,diameterSample:diam,effectiveRatio:1/(maxK*diam),worstPair:pair,quotientPairScreen:mingap,axialTranslation:2*h*L,turn:2*L*om};
}

const weights=[{"sign":1,"entries":[[29,292241],[80,209445],[135,290236],[186,208077]]},{"sign":-1,"entries":[[18,181361],[32,309098],[35,10538],[128,180639],[138,303453],[141,14911]]}];
function prove(){const g=geometry(100,0,true);return{root:certifyScrewMaximum(),endpoints:certifyScrewEndpoints(g,null,weights,147456)};}
function inspect(h){return priceFigureEightScrew(h,{R:2.4,b:1.6,p:.35,L:.35,N:4096,nS:8,nW:144});}
module.exports={prove,inspect,priceFigureEightScrew};if(require.main===module)console.log(JSON.stringify(process.argv[2]==='--sample'?inspect(Number(process.argv[3]||0)):prove(),null,2));
