'use strict';
const B=1n<<88n, one=[B,B],zero=[0n,0n];
const mn=(a,b)=>a<b?a:b,mx=(a,b)=>a>b?a:b;
function floor(x,y){if(y<0n)return floor(-x,-y);return x<0n?-((-x+y-1n)/y):x/y;}
const ceil=(a,b)=>-floor(-a,b);
const I=(n,d=1)=>[floor(BigInt(n)*B,BigInt(d)),ceil(BigInt(n)*B,BigInt(d))];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
function mul(a,b){let q=a[0]*b[0],r=a[0]*b[1],s=a[1]*b[0],t=a[1]*b[1];return [floor(mn(mn(q,r),mn(s,t)),B),ceil(mx(mx(q,r),mx(s,t)),B)];}
function inv(a){if(a[0]*a[1]<=0n)throw Error('interval division by zero');return [floor(B*B,a[1]),ceil(B*B,a[0])];}
const div=(a,b)=>mul(a,inv(b)),scale=(a,t)=>mul(a,I(t)),ab=a=>mx(-a[0],a[1]),rad=x=>[-x,x],size=x=>[x,x],upper=a=>a[1];
function isqrt(x){if(x<2n)return x;let y=1n<<BigInt((x.toString(2).length+1)>>1);for(;;){let z=(y+x/y)>>1n;if(z>=y)return y;y=z;}}
function sqrt(a){if(a[0]<=0n)throw Error('nonpositive square root');return [isqrt(B*a[0]),isqrt(B*a[1])+1n];}
function jetOps(k){
 const C=a=>[a,...Array(k-1).fill(zero)],aa=(a,b)=>a.map((v,i)=>add(v,b[i])),ss=(a,b)=>a.map((v,i)=>sub(v,b[i])),fac=(a,b)=>a.map(v=>mul(v,b)),
 mm=(a,b)=>a.map((_,i)=>{let v=zero;for(let j=0;j<=i;j++)v=add(v,mul(a[j],b[i-j]));return v;});
 const ii=a=>{let b=[inv(a[0])];for(let i=1;i<k;i++){let v=zero;for(let j=1;j<=i;j++)v=add(v,mul(a[j],b[i-j]));b[i]=neg(mul(b[0],v));}return b;};
 const root=a=>{let b=[sqrt(a[0])];for(let i=1;i<k;i++){let v=a[i];for(let j=1;j<i;j++)v=sub(v,mul(b[j],b[i-j]));b[i]=div(v,scale(b[0],2));}return b;};
 return {k,C,aa,ss,fac,mm,ii,root};
}
const R3=sqrt(I(3)),M=sqrt(I(2)),A0=[mul(I(18,100),sqrt(I(2,3))),mul(I(36,100),sqrt(I(2,3)))],B0=[div(I(-1,2),R3),div(I(1,2),R3)],co=div(add(I(383,437),I(437,383)),I(2)),si=div(sub(I(383,437),I(437,383)),I(2)),
 A1=[mul(mul(I(9,100),R3),si),mul(mul(I(9,100),R3),co)],B1=[mul(mul(I(-55,100),R3),co),mul(mul(I(-55,100),R3),si)],
 pnode=[[zero,R3],[I(-6,100),I(190,100)],[I(-425,1000),I(204,100)],[I(-59,100),I(1895,1000)],[mul(R3,si),mul(R3,co)]],
 vnode=[A0.map((a,j)=>add(a,B0[j])),[I(-75,100),I(8,10)],[I(-12,10),I(-4,100)],[I(-65,100),I(-42,100)],B1.map((a,j)=>sub(a,A1[j]))],
 anode=[A0,[I(145,1000),I(37,100)],[I(25,1000),I(34,100)],[I(-5,100),I(19,100)],A1],
 pair=[0,5,7,12],special=[I(35248,100000),I(16685,1000000),I(56482,1000000),I(29897,100000)];
for(let j=0;j<5;j++){if(j>0&&j<4){pnode[j][0]=mul(I(3,10),pnode[j][0]);pnode[j][1]=add(R3,mul(I(3,10),sub(pnode[j][1],R3)));}
 vnode[j]=vnode[j].map(v=>mul(I(3,10),v));anode[j]=anode[j].map(v=>mul(I(3,10),v));}
function control(i){const pos=pair.indexOf(i);if(pos>=0)return special[pos];if(i<11){if(i===1)return I(34,1000);if(i===2)return I(6,1000);if(i===3)return I(5,1000);if(i===4)return I(11,1000);if(i===6)return I(108,1000);return I(4,1000);}
 const j=i-11;if(j===0)return I(107,100);if(j===1)return I(3,10);if(j===2)return I(6,100);if(j===3||j===4)return I(95,1000);if(j<7)return sub(I(95,1000),I(325*(j-4),10000));return add(I(2,100),I(25*(j-7),10000));}
const KH=[[mul(M,I(324,10000)),mul(M,I(1,16))],[mul(M,I(162,10000)),mul(M,I(121,600))]];
for(let j=0;j<2;j++)for(let k=0;k<2;k++)KH[j][k]=mul(KH[j][k],I(9,100));
const z0=sub(I(-1,2),div(M,I(3))),bx0=neg(sqrt(I(32,27))),by0=sqrt(I(2,27)),init=[bx0,by0,I(2,3),z0],target=[mul(by0,si),mul(by0,co),I(2,3),z0];
function fields(j12,s,h,o){
 const {k,C,aa,ss,fac,mm,ii,root}=o,j=Math.floor(j12/3),S=C(s);S[1]=h;
 const u=ss(fac(S,I(4)),C(I(j))),v=ss(fac(S,I(12)),C(I(j12))),alpha=j===0?C(one):j===3?C(I(-1)):ss(C(I(2)),fac(S,I(4)));
 const p=[],dp=[],A=[],BB=[],V=[],D1=[],D2=[];
 for(let l=0;l<2;l++){const c0=pnode[j][l],c1=div(vnode[j][l],I(4)),v1=div(vnode[j+1][l],I(4)),c2=sub(sub(scale(sub(pnode[j+1][l],c0),3),scale(c1,2)),v1),c3=add(scale(sub(c0,pnode[j+1][l]),2),add(c1,v1));
 p[l]=aa(C(c0),mm(u,aa(C(c1),mm(u,aa(C(c2),fac(u,c3))))));dp[l]=fac(aa(C(c1),mm(u,aa(C(scale(c2,2)),fac(u,scale(c3,3))))),I(4));
 A[l]=aa(C(anode[j][l]),fac(u,sub(anode[j+1][l],anode[j][l])));BB[l]=ss(dp[l],mm(alpha,A[l]));
 }
 const P=ss(ss(mm(p[1],p[1]),mm(p[0],p[0])),C(one)),R=root(P),ir=ii(R),D=ss(mm(A[0],BB[1]),mm(A[1],BB[0]));
 if(D[0][0]<=0n)throw Error('lost oriented data determinant');
 const id=ii(D);for(let l=0;l<2;l++){V[l]=mm(ss(mm(alpha,A[l]),BB[l]),ir);D1[l]=mm(BB[1-l],id);D2[l]=mm(A[1-l],id);}
 function node(j,axis,i){if(i===0){if(j===0)return KH[0][axis];if(j===12)return KH[1][axis];return control(j-1+axis*11);}return j>0&&j<12&&j-1+axis*11===pair[i-1]?one:zero;}
 const kbound=[];const src=Array.from({length:5},(_,i)=>{const k=Array.from({length:2},(_,ax)=>{let a=node(j12,ax,i),b=node(j12+1,ax,i);return aa(C(a),fac(v,sub(b,a)));});
 kbound[i]=k.map(v=>v[0]); const x=D1.map((d,l)=>aa(mm(d,k[0]),mm(D2[l],k[1])));return [...x,C(zero),ss(mm(p[0],x[0]),mm(p[1],x[1]))];});
 return {P:P[0],D:D[0],R:R[0],p:p.map(a=>a[0]),A:A.map(a=>a[0]),BB:BB.map(a=>a[0]),dir1:D1.map(a=>a[0]),dir2:D2.map(a=>a[0]),alpha:alpha[0],V,src,kbound};
}
function coeff(o,F,i,h,y0){const ys=[y0],k=o.k;
 for(let n=0;n<k;n++){const f=F.src[i].map(r=>r[n]);for(let j=0;j<=n;j++){const y=ys[n-j],v=F.V[0][j],w=F.V[1][j];
 f[0]=sub(f[0],mul(v,y[2]));f[1]=sub(f[1],mul(w,y[2]));f[2]=add(f[2],sub(mul(v,y[0]),mul(w,y[1])));}
 ys[n+1]=f.map(z=>mul(z,div(h,I(n+1))));}return ys;}
function validate(n=768,order=5){
 if(n%12||order<2)throw Error('grid must split all knots and order>=2');const o=jetOps(order),h=I(1,n);
 const tested=upper(I(1,10000));let cur=0n,len=0n,smallk=B;const Y=[init.slice(),...Array.from({length:4},()=>Array(4).fill(zero))];
 let mind=10n*B,minp=10n*B,minsup=10n*B,sens=0n;
 for(let j=0;j<n;j++){
 const s=I(j,n),end=I(j+1,n),seg=Math.floor(j*12/n),Z=fields(seg,s,h,o),F=fields(seg,[s[0],end[1]],h,o);
 mind=mn(mind,F.D[0]);minp=mn(minp,F.P[0]);let ms=0n,Ti,Si;
 for(let i=0;i<5;i++){
 const y=Y[i],L=ab(F.V[0][0])+ab(F.V[1][0]),sf=F.src[i].reduce((x,v)=>mx(x,ab(v[0])),0n),yn=y.reduce((x,v)=>mx(x,ab(v)),0n);
 const k=upper(mul(h,size(L)));if(k>=B)throw Error('step too wide');
 const cap=upper(div(add(size(yn),mul(h,size(sf))),size(B-k))),de=upper(mul(h,add(mul(size(L),size(cap)),size(sf)))),box=y.map(v=>add(v,rad(de)));
 const a=sub(sub(mul(F.p[0],box[0]),mul(F.p[1],box[1])),box[3]),e=mul(F.R,box[2]);
 if(i===0){Ti=add(a,e);Si=sub(a,e);minsup=mn(minsup,mn(sub(add(e,a),one)[0],sub(e,a)[0]));}else ms+=mx(ab(add(e,a)),ab(sub(e,a)));
 const pt=coeff(o,Z,i,h,y),rem=coeff(o,F,i,h,box)[order];Y[i]=y.map((v,l)=>{let t=add(v,rem[l]);for(let k=1;k<order;k++)t=add(t,pt[k][l]);return t;});
 }sens=mx(sens,ms);
 const delta=mul(size(ms),size(tested))[1];Ti=add(Ti,rad(delta));Si=add(Si,rad(delta));if(Ti[0]<=B||Si[1]>=0n)throw Error('subdivide for true support');
 const ks=F.kbound[0].map((w,l)=>{let v=w;for(let i=1;i<5;i++)v=add(v,rad(mul(size(tested),size(ab(F.kbound[i][l])))[1]));return v;});
 smallk=mn(smallk,mn(ks[0][0],ks[1][0]));if(smallk<=0n)throw Error('k price');
 const prod=(a,b)=>sub(mul(a[0],b[0]),mul(a[1],b[1])),M=v=>add(prod(v,v),div(mul(prod(F.p,v),prod(F.p,v)),F.P)),
 dx=F.dir1.map((a,i)=>add(mul(a,ks[0]),mul(F.dir2[i],ks[1]))),zlen=add(prod(dx,dx),mul(prod(F.p,dx),prod(F.p,dx)));
 len+=mul(h,sqrt(size(zlen[1])))[1];
 // For each chronological half, each positive ratio is monotone in physical time.
 for(let v=0;v<8;v++){
 const lo=I(v,8),hi=I(v+1,8),r1=sqrt(div(sub(hi,Si),sub(Ti,hi))),r2=sqrt(div(sub(Ti,lo),sub(lo,Si))),
 a=div(mul(mul(size(ab(F.alpha)),M(F.A)),r1),mul(F.R,ks[0])),b=div(mul(M(F.BB),r2),mul(F.R,ks[1]));
 cur=mx(cur,F.alpha[1]<=0n?mx(a[1],b[1]):a[1]+b[1]);}
 
 }
 const res=Y[0].map((v,i)=>sub(v,target[i])),iv=[[-4214,-33670,26362,-18780],[6462,37208,-36377,21571],[-2027,-3749,11741,-2257],[4667,46807,-17822,25880]];
 let err=0n,corr=0n;for(let i=0;i<4;i++){let v=zero,sum=0n;for(let j=0;j<4;j++)v=add(v,mul(res[j],I(iv[i][j],1000)));corr=mx(corr,ab(v));for(let k=0;k<4;k++){let z=I(Number(i===k));for(let j=0;j<4;j++)z=sub(z,mul(Y[k+1][j],I(iv[i][j],1000)));sum+=ab(z);}err=mx(err,sum);}
 if(err>=B)throw Error('inverse defect >=1: '+Number(err)/Number(B));
 const c=upper(div(size(corr),size(B-err))),ds=minsup-upper(mul(size(c),size(sens))),kc=special.reduce((v,z)=>mn(v,z[0]),B)-c;
 const num=x=>Number(x)/Number(B);return {certifiedCurvatureUpperMicro:ceil(cur*1000000n,B).toString(),certifiedLengthUpperMicro:ceil(len*1000000n,B).toString(),certifiedProductUpperMicro:ceil(mul(size(cur),size(len))[1]*1000000n,B).toString(),n,order,conditionalPriceCorrection:num(tested),strictPrice:c<tested,curvUpper:num(cur),lengthUpper:num(len),product:num(mul(size(cur),size(len))[1]),minK:num(smallk),minDataDet:num(mind),minP:num(minp),inverseDefect:num(err),correction:num(c),minVarControl:num(kc),nominalSupport:num(minsup),summedSensitivity:num(sens),correctedSupport:num(ds),R4:res.map(v=>v.map(num)),accept:mind>0n&&minp>0n&&kc>0n&&ds>0n};
}
module.exports={validate};if(require.main===module)console.log(JSON.stringify(validate(+process.argv[2]||768,+process.argv[3]||5)));