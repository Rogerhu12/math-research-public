"use strict";
// First-order analytic majorant for the ACTUAL fixed 48-product Gauss-Codazzi system.
// Positive finite radii use the first one-sided native taper polynomial, not a fitted metric.
function prove(q) {
 const Z=q(0),O=q(1),R=q(673,1000),T=q(203,5000),W=q(97,10000),L=q(309,1000),J=q(2877,12500),e=q(1,25);
 const sh=(x,y)=>x.plus(y),sub=(x,y)=>x.minus(y),mul=(x,y)=>x.times(y),dv=(x,y)=>x.over(y);
 const abs=x=>x.less(Z)?Z.minus(x):x,max=(...z)=>z.reduce((a,b)=>a.less(b)?b:a);
 const sq=x=>mul(x,x),pow=(x,n)=>{let v=O;while(n--)v=mul(v,x);return v;},sum=v=>v.reduce(sh,Z);
 function literal(x){
   const a=new DataView(new ArrayBuffer(8));a.setFloat64(0,x,false);const b=a.getBigUint64(0,false);
   if(b===0n)return Z;const sig=(1n<<52n)+(b&((1n<<52n)-1n)),exp=Number((b>>52n)&2047n)-1075;
   return exp>=0?q(sig<<BigInt(exp)):q(sig,1n<<BigInt(-exp));
 }
 const rx=q(1,40000),ry=q(1,2000),unknown=q(1,256),ywide=mul(q(2),ry),span=dv(rx,L);
 const C=[0,0,0,0,.027022,.047825,.118370,.177575].map(v=>[literal(v)]);
 // Degree 7 clamped spline on the first span: at each de Boor stage all lower knots equal zero.
 for(let j=1;j<=7;j++)for(let i=7;i>=j;i--){
   const denominator=q(i+1-j,8),a=C[i],b=C[i-1],d=Array.from({length:Math.max(a.length,b.length)},(_,k)=>dv(sub(a[k]||Z,b[k]||Z),denominator));
   C[i]=Array.from({length:d.length+1},(_,k)=>sh(b[k]||Z,k?d[k-1]:Z));
 }
 const co=C[7];co[4]=sub(co[4],dv(O,mul(q(4),mul(J,sq(e)))));co[5]=sh(co[5],dv(O,mul(q(10),mul(J,pow(e,3)))));
 if(co.slice(0,4).some(x=>x.n!==0n))throw Error("non-clamped first profile");
 const a=[];for(let d=0;d<=3;d++){
   a.push(sum(co.slice(d).map((v,k)=>{let f=O;for(let z=1;z<=d;z++)f=mul(f,q(k+z));return dv(mul(abs(v),mul(f,pow(span,k))),pow(L,d));})));
 }
 const [am,ap,app,appp]=a,areal=sh(O,am);
 if(!areal.less(q(101,100)))throw Error("native first taper disk");
 const slope=dv(O,mul(W,mul(q(119,250),q(197,200)))),deltaP=mul(ywide,slope),pmax=sh(O,deltaP);
 const qmax=sh(O,sh(mul(q(4),deltaP),mul(q(4),sq(deltaP)))),qy=mul(q(4),mul(sh(O,mul(q(2),deltaP)),slope));
 const T3=mul(q(3),T),ang=mul(T3,pmax),cos=dv(O,sub(O,dv(sq(ang),q(2)))),sin=mul(ang,cos);
 const Bmin=q(347,1000),S2=dv(sh(O,sq(R)),q(4)),Dmin=mul(Bmin,sub(O,dv(mul(sq(T3),cos),q(2))));
 const b=dv(mul(sq(T3),mul(S2,cos)),mul(q(2),Dmin)),lam=sh(O,mul(b,qmax));
 const forceY=sh(mul(mul(b,qmax),cos),dv(mul(sq(ang),cos),q(2))),forceZ=mul(lam,sin),h=sum([mul(q(4),W),ywide]);
 const gY=mul(h,forceY),gZ=mul(h,forceZ),ga=sh(gY,gZ),vel=sh(O,sh(forceY,forceZ)),da=sh(forceY,forceZ);
 // For |a|<=2 Cauchy radius 1 in a bounds Gamma_a and its velocity. Only real integration + one complex segment in y.
 const Uy=sh(mul(gY,sh(O,forceY)),mul(gZ,forceZ)),U=mul(h,Uy);
 // For |a| <=1.01 the U bounds on |a|<=2 allow these Cauchy derivative bounds.
 const rr=q(98,100),Ua=dv(U,rr),Uaa=dv(mul(q(2),U),sq(rr)),Uay=dv(Uy,rr);
 const Xv=sh(mul(app,U),mul(sq(ap),Ua)),sv=sh(Xv,mul(ap,ga)),Ux=mul(ap,Uy),su=sh(Ux,da);
 const G11=mul(sv,sh(q(2),sv)),G12=sh(Ux,mul(sv,sh(O,su))),G22=sh(sq(Ux),mul(mul(b,qmax),sh(q(2),mul(b,qmax))));
 const detDef=sum([G11,G22,mul(G11,G22),sq(G12)]);if(!detDef.less(q(1,4)))throw Error("singular analytic fixed metric");
 const gi=dv(sum([O,max(G11,G22),G12]),sub(O,detDef)),tan=sh(O,max(sv,su));
 const yax=mul(sh(cos,sin),sh(mul(b,qy),mul(lam,mul(mul(areal,T),slope))));
 const Uyy=sh(mul(da,vel),mul(ga,yax));
 // Componentwise direct-sum contraction of the ORIGINAL 48-phase transverse and longitudinal columns.
 const vx=sh(O,Xv),vh=mul(ap,ga),wx=Ux,wh=vel;
 const ax=sum([mul(appp,U),mul(q(3),mul(mul(ap,app),Ua)),mul(pow(ap,3),Uaa)]),ah=sh(mul(app,ga),mul(q(2),mul(sq(ap),ga)));
 const mx=sh(mul(app,Uy),mul(sq(ap),Uay)),mh=mul(ap,da),cx=mul(ap,Uyy),ch=yax;
 const gxx=dv(sh(O,G22),sub(O,detDef)),gxy=dv(G12,sub(O,detDef)),gyy=dv(sh(O,G11),sub(O,detDef));
 function cov(x,h){return [sh(mul(x,vx),mul(h,vh)),sh(mul(x,wx),mul(h,wh))];}
 function gc(u,v){return sum([mul(gxx,mul(u[0],v[0])),mul(gxy,sh(mul(u[0],v[1]),mul(u[1],v[0]))),mul(gyy,mul(u[1],v[1]))]);}
 const cvA=cov(ax,ah),cvB=cov(mx,mh),cvC=cov(cx,ch);
 const D=sum([mul(ax,cx),mul(ah,ch),gc(cvA,cvC),sq(mx),sq(mh),gc(cvB,cvB)]),Dy=dv(D,ry);
 const gcov=[cvA,cvB,cvC].map(v=>[sh(mul(gxx,v[0]),mul(gxy,v[1])),sh(mul(gxy,v[0]),mul(gyy,v[1]))]);
 const gam=gcov.map(v=>max(...v));
 // True initial speed f=sqrt(mean(1+b_j q)^2), b_j real positive <.001.
 const br=q(1,1000),qd=mul(br,qmax),fe=mul(qd,sh(q(2),qd)),fl=sub(O,fe),fu=sh(O,fe);
 const seedLo=mul(q(1,400),slope),ds=dv(q(2142,1000),W),vc=sh(q(139,100),mul(ds,ywide)),v2=mul(sq(T),sq(vc)),den=sub(O,v2);
 const ts=mul(T,sub(O,dv(sq(T),q(6)))),cap=sh(O,v2),derF=dv(mul(mul(br,qy),sh(O,qd)),fl);
 const Nmin=sub(dv(mul(mul(fl,ts),seedLo),cap),unknown),Nmax=sh(dv(mul(mul(fu,T),ds),den),unknown);
 const N0y=mul(mul(T,ds),sh(dv(derF,den),dv(mul(mul(mul(fu,sq(T)),vc),ds),pow(den,3))));
 const Lmax=dv(sh(D,sq(unknown)),Nmin),mass1=sh(unknown,Nmax),mass2=sh(Lmax,unknown);
 const FrM=sum([dv(Dy,Nmin),dv(mul(Lmax,N0y),Nmin),mul(gcov[0][0],unknown),mul(gcov[0][1],Nmax),mul(gcov[1][0],Lmax),mul(gcov[1][1],unknown)]);
 const FrN=sum([mul(gcov[1][0],unknown),mul(gcov[1][1],Nmax),mul(gcov[2][0],Lmax),mul(gcov[2][1],unknown)]);
 const Ac=dv(mul(rx,max(FrM,FrN)),unknown);
 const Bc=dv(mul(rx,max(O,dv(mul(q(2),unknown),Nmin),dv(Lmax,Nmin))),ry);
 const speed=max(O,mul(q(4),Bc),mul(q(8),Ac)),width=dv(rx,mul(q(8),speed));
 const hReal=q(1,500000),z=dv(mul(hReal,speed),rx),bMove=mul(unknown,dv(z,q(2)));
 const Dreal=mul(D,dv(hReal,sub(rx,hReal))),Lreal=dv(sh(Dreal,sq(bMove)),sub(mul(ts,seedLo),bMove));
 const Nreal=sh(mul(q(8994,1000),sq(sh(O,q(177,1000000)))),bMove);
 const metfloor=sub(O,sh(G11,G12)),Kreal=dv(sh(max(Lreal,Nreal),bMove),metfloor);
 const frame=sum([mul(q(2),mul(tan,max(gam[0],gam[1]))),Lreal,bMove]);
 if(!q(0).less(Nmin)||!hReal.less(width)||!Kreal.less(q(902,100))||!frame.less(q(8)))throw Error("Cauchy width, curvature or projection");
 return Object.fromEntries(Object.entries({rx,ry,a_minus_one:am,ap,app,appp,b,detDef,D,Dy,Nmin,Nmax,Ac,Bc,speed,width,hReal,Dreal,Kreal,frame,G11,G12,metfloor}).map(([k,v])=>[k,Number(v.n*10n**20n/v.d)/1e20]));
}
function bands(materialGrid) {
 const a=materialGrid(64),grid=776000,D=100*grid,list=[];
 for(let k=0;k<2;k++){const dir=k?1:-1;for(let i=0;i<a.y[k].length-1;i++){
  if(a.ids[k][i]<0)continue;
  const v=Math.round(a.y[k][i]*grid),w=Math.round(a.y[k][i+1]*grid),hm=50*grid;
  const x=hm+dir*(100*v+w-v),y=hm+dir*(100*w-w+v);
  for(const sg of [-1,1])for(let j=0;j<4;j++)for(const [lo,hi] of [[8,468],[532,992]]){
   const l=sg*(j*D+lo*(D/1000)),r=sg*(j*D+hi*(D/1000));
   const low=Math.max(Math.min(x,y),Math.min(l,r)),high=Math.min(Math.max(x,y),Math.max(l,r));
   if(low<high)list.push([low,high,sg,j,lo]);
  }
 }}
 list.sort((a,b)=>a[0]-b[0]);const length=list.reduce((s,z)=>s+z[1]-z[0],0),gap=Math.min(...list.slice(1).map((z,i)=>z[0]-list[i][1]));
 const groups=new Set(list.map(z=>z.slice(2).join(","))).size;
 if(groups!==12||gap<=0)throw Error("disconnected marked band partition");
 return {bandsPerSide:list.length,groups,length,denominator:D,minGap:gap,fullWidth:8*D};
}
function run(){
 const fs=require("fs"),path=require("path"),crypto=require("crypto");
 function read(n,h){const a=fs.readFileSync(path.join(__dirname,n),"utf8");if(crypto.createHash("sha256").update(a).digest("hex")!==h)throw Error("changed source "+n);return a;}
 const r=read("3f95_r262_unequal_grip_preserved_strip.cjs","8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5"),Q=Function("module","require",r+"\nreturn q;")({},undefined);
 read("3f95_r262_unequal_cooriented_marked_strip.cjs","f1e54bce173d9ff8dab56cef066aa64be8e0d9075c2f459bc2bf40549eaac710");
 const wr=read("3f95_strong_unequal_packet_cooriented_first_moment.cjs","4973f98798a7c269d8697cd0e30d32a3aa7915dfbf43205a737113eb65fcd2c2");
 const core=require("./3f95_r262_unequal_cooriented_marked_strip.cjs").run(96);
 const cut=bands(Function("module","require",wr+"\nreturn materialGrid;")({},{}));
 if(cut.bandsPerSide!==372||cut.length!==419913000||cut.denominator!==77600000||cut.minGap!==12125)throw Error("material intervals");
 const result=prove(Q);
 // The x-tangent has zero lateral component at the true seam. Each strip drifts laterally
 // at most h^2 ||X_xx|| /2; two such drifts must fit inside the projected initial gap.
 const actualGap=Q(cut.minGap,cut.denominator).times(Q(97,10000)).times(Q(99,100));
 if(!Q(1,500000).times(Q(1,500000)).times(Q(8,1000)).less(actualGap)||result.frame>=.008)throw Error("inter-patch isolation");
 return {controlsSHA:core.controlsSHA,initialK:core.K,cut,shoulder:result};
}
if(typeof module!=="undefined")module.exports={prove,bands,run};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(run()));
