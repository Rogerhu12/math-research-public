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
const R3=sqrt(I(3)),M=sqrt(I(2)),A0=[mul(I(18,100),sqrt(I(2,3))),mul(I(36,100),sqrt(I(2,3)))],B0=[div(I(-1,2),R3),div(I(1,2),R3)],co=I(881,800),si=I(-369,800),
 A1=[mul(mul(I(9,100),R3),si),mul(mul(I(9,100),R3),co)],B1=[mul(mul(I(-55,100),R3),co),mul(mul(I(-55,100),R3),si)],
 pnode=[[zero,R3],[I(-6,100),I(190,100)],[I(-425,1000),I(204,100)],[I(-59,100),I(1895,1000)],[mul(R3,si),mul(R3,co)]],
 vnode=[A0.map((a,j)=>add(a,B0[j])),[I(-75,100),I(8,10)],[I(-12,10),I(-4,100)],[I(-65,100),I(-42,100)],B1.map((a,j)=>sub(a,A1[j]))],
 anode=[A0,[I(145,1000),I(37,100)],[I(25,1000),I(34,100)],[I(-5,100),I(19,100)],A1],
 pair=[0,3-1,6-1,14-1], special=[I(10434,10000),I(1749,10000),I(864,10000),I(4944,10000)];
function control(i){const pos=pair.indexOf(i);if(pos>=0)return special[pos];if(i===11)return I(7,2);if(i===12)return I(5,4);if(i<7)return add(I(1,25),mul(I(45,100),I((6-i)**2,36)));return I(1,20);}
const KH=[[mul(M,I(324,10000)),mul(M,I(1,16))],[mul(M,I(162,10000)),mul(M,I(121,600))]];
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
 const src=Array.from({length:5},(_,i)=>{const k=Array.from({length:2},(_,ax)=>{let a=node(j12,ax,i),b=node(j12+1,ax,i);return aa(C(a),fac(v,sub(b,a)));});
 const x=D1.map((d,l)=>aa(mm(d,k[0]),mm(D2[l],k[1])));return [...x,C(zero),ss(mm(p[0],x[0]),mm(p[1],x[1]))];});
 return {P:P[0],D:D[0],R:R[0],p:p.map(a=>a[0]),A:A.map(a=>a[0]),BB:BB.map(a=>a[0]),alpha:alpha[0],V,src};
}
function coeff(o,F,i,h,y0){const ys=[y0],k=o.k;
 for(let n=0;n<k;n++){const f=F.src[i].map(r=>r[n]);for(let j=0;j<=n;j++){const y=ys[n-j],v=F.V[0][j],w=F.V[1][j];
 f[0]=sub(f[0],mul(v,y[2]));f[1]=sub(f[1],mul(w,y[2]));f[2]=add(f[2],sub(mul(v,y[0]),mul(w,y[1])));}
 ys[n+1]=f.map(z=>mul(z,div(h,I(n+1))));}return ys;}
function validate(n=768,order=5){
 if(n%12||order<2)throw Error('grid must split all knots and order>=2');const o=jetOps(order),h=I(1,n);
 const Y=[init.slice(),...Array.from({length:4},()=>Array(4).fill(zero))];
 let mind=10n*B,minp=10n*B,minsup=10n*B,sens=0n,maxSup=0n,kur1=0n,kur2=0n,metTotal=0n;
 for(let j=0;j<n;j++){
 const s=I(j,n),end=I(j+1,n),seg=Math.floor(j*12/n),Z=fields(seg,s,h,o),F=fields(seg,[s[0],end[1]],h,o);
 mind=mn(mind,F.D[0]);minp=mn(minp,F.P[0]);let ms=0n,mt=0n;
 const pp=F.p,metric=a=>add(sub(mul(a[0],a[0]),mul(a[1],a[1])),div(mul(sub(mul(a[0],pp[0]),mul(a[1],pp[1])),sub(mul(a[0],pp[0]),mul(a[1],pp[1]))),F.P));
 const amin=(seg===11?mn(KH[1][0][0],I(1,25)[0]):I(1,25)[0]),bmin=I(1,20)[0];
 kur1=mx(kur1,div(mul(size(ab(F.alpha)),metric(F.A)),mul(size(amin),F.R))[1]);
 kur2=mx(kur2,div(metric(F.BB),mul(size(bmin),F.R))[1]);
 for(let i=0;i<5;i++){
 const y=Y[i],L=ab(F.V[0][0])+ab(F.V[1][0]),sf=F.src[i].reduce((x,v)=>mx(x,ab(v[0])),0n),yn=y.reduce((x,v)=>mx(x,ab(v)),0n);
 const k=upper(mul(h,size(L)));if(k>=B)throw Error('step too wide');
 const cap=upper(div(add(size(yn),mul(h,size(sf))),size(B-k))),de=upper(mul(h,add(mul(size(L),size(cap)),size(sf)))),box=y.map(v=>add(v,rad(de)));
 const a=sub(sub(mul(F.p[0],box[0]),mul(F.p[1],box[1])),box[3]),e=mul(F.R,box[2]);
 if(i===0){minsup=mn(minsup,mn(sub(add(e,a),one)[0],sub(e,a)[0]));mt=mx(ab(add(e,a)),ab(sub(e,a)));}else ms+=mx(ab(add(e,a)),ab(sub(e,a)));
 const pt=coeff(o,Z,i,h,y),rem=coeff(o,F,i,h,box)[order];Y[i]=y.map((v,l)=>{let t=add(v,rem[l]);for(let k=1;k<order;k++)t=add(t,pt[k][l]);return t;});
 }sens=mx(sens,ms);maxSup=mx(maxSup,mt);
 }
 const res=Y[0].map((v,i)=>sub(v,target[i])),iv=[[-32,-40,57,-20],[40,3,-69,2],[-5,34,9,18],[47,115,-61,56]];
 let err=0n,corr=0n;for(let i=0;i<4;i++){let v=zero,sum=0n;for(let j=0;j<4;j++)v=add(v,scale(res[j],iv[i][j]));corr=mx(corr,ab(v));for(let k=0;k<4;k++){let z=I(Number(i===k));for(let j=0;j<4;j++)z=sub(z,scale(Y[k+1][j],iv[i][j]));sum+=ab(z);}err=mx(err,sum);}
 if(err>=B)throw Error('inverse defect >=1: '+Number(err)/Number(B));
 const c=upper(div(size(corr),size(B-err))),ds=minsup-upper(mul(size(c),size(sens))),kc=special.reduce((v,z)=>mn(v,z[0]),B)-c;
 const upperTS=maxSup+mul(size(c),size(sens))[1];const Cbound=(ds>0n&&kc>I(1,20)[1])?mul(size(kur1+kur2),sqrt(div(size(B+upperTS),size(ds))))[1]:0n; const F=fields(4,I(3,8),I(1,n),o);const f=F.BB,pp=F.p,Mb=add(sub(mul(f[0],f[0]),mul(f[1],f[1])),div(mul(sub(mul(f[0],pp[0]),mul(f[1],pp[1])),sub(mul(f[0],pp[0]),mul(f[1],pp[1]))),F.P));const rup=F.R,localLower=mul(div(Mb,mul(I(1,20),rup)),sqrt(div(add(one,size(ds)),size(upperTS))))[0];const a2=add(mul(I(4,9),one),add(sub(mul(bx0,bx0),mul(by0,by0)),mul(z0,z0))),f2=sub(a2,I(32,27)),radial=sub(sqrt(a2),sqrt(f2))[0];const num=x=>Number(x)/Number(B);return {priceAboveTen:mul(size(radial),size(localLower))[0]>10n*B,certifiedCDLowerMicro:floor(mul(size(radial),size(localLower))[0]*1000000n,B).toString(),localLower:num(localLower),radialDiff:num(radial),cdLower:num(mul(size(radial),size(localLower))[0]),upperTS:num(upperTS),kur1:num(kur1),kur2:num(kur2),Cbound:num(Cbound),n,order,minDataDet:num(mind),minP:num(minp),inverseDefect:num(err),correction:num(c),minVarControl:num(kc),nominalSupport:num(minsup),summedSensitivity:num(sens),correctedSupport:num(ds),R4:res.map(v=>v.map(num)),accept:mind>0n&&minp>0n&&kc>0n&&ds>0n};
}
module.exports={validate};if(require.main===module)console.log(JSON.stringify(validate(+process.argv[2]||768,+process.argv[3]||5)));