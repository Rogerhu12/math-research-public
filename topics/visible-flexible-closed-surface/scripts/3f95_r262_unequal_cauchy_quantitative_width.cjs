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
 const rx=q(1,2000),ry=q(1,5000),unknown=q(1,4),ywide=mul(q(2),ry),span=dv(rx,L);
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
 const A=sum([mul(appp,U),mul(q(3),mul(mul(ap,app),Ua)),mul(pow(ap,3),Uaa),mul(app,ga),mul(q(2),mul(sq(ap),ga))]);
 const M=sum([mul(app,Uy),mul(sq(ap),Uay),mul(ap,da)]),Cyy=sh(mul(ap,Uyy),yax);
 const proj=sh(O,mul(q(2),mul(sq(tan),gi))),D=mul(proj,sh(mul(A,Cyy),sq(M))),Dy=dv(D,ry);
 const gam=[A,M,Cyy].map(v=>mul(tan,mul(gi,v)));
 // True initial speed f=sqrt(mean(1+b_j q)^2), b_j real positive <.001.
 const br=q(1,1000),qd=mul(br,qmax),fe=mul(qd,sh(q(2),qd)),fl=sub(O,fe),fu=sh(O,fe);
 const cmin=q(88,1000),cmax=q(98,100),curv=mul(T,slope);
 const Nmin=sub(mul(mul(fl,cmin),curv),unknown),Nmax=sh(mul(mul(fu,cmax),curv),unknown);
 const N0y=dv(mul(mul(cmax,curv),mul(qy,mul(br,sh(O,qd)))),fl);
 const Lmax=dv(sh(D,sq(unknown)),Nmin),mass1=sh(unknown,Nmax),mass2=sh(Lmax,unknown);
 const FrM=sum([dv(Dy,Nmin),dv(mul(Lmax,N0y),Nmin),mul(gam[0],mass1),mul(gam[1],mass2)]);
 const FrN=sh(mul(gam[1],mass1),mul(gam[2],mass2));
 const Ac=dv(mul(rx,max(FrM,FrN)),unknown);
 const Bc=dv(mul(rx,max(O,dv(mul(q(2),unknown),Nmin),dv(Lmax,Nmin))),ry);
 const speed=max(O,mul(q(4),Bc),mul(q(8),Ac)),width=dv(rx,mul(q(8),speed));
 const hReal=q(1,10000000),z=dv(mul(hReal,speed),rx),bMove=mul(unknown,dv(z,q(2)));
 const Dreal=mul(D,dv(hReal,sub(rx,hReal))),Lreal=dv(sh(Dreal,sq(bMove)),sub(mul(cmin,curv),bMove));
 const Nreal=sh(mul(mul(cmax,curv),sh(O,br)),bMove);
 const metfloor=sub(O,sh(G11,G12)),Kreal=dv(sh(max(Lreal,Nreal),bMove),metfloor);
 const frame=sum([mul(q(2),mul(tan,max(gam[0],gam[1]))),Lreal,bMove]);
 if(!q(0).less(Nmin)||!hReal.less(width)||!Kreal.less(q(9))||!frame.less(q(8)))throw Error("Cauchy width, curvature or projection");
 return Object.fromEntries(Object.entries({rx,ry,a_minus_one:am,ap,app,appp,b,detDef,D,Dy,Nmin,Nmax,Ac,Bc,speed,width,hReal,Dreal,Kreal,frame,G11,G12,metfloor}).map(([k,v])=>[k,Number(v.n*10n**20n/v.d)/1e20]));
}
function run(base){const q=Function("module","require",base+"\nreturn q;")({},undefined);return prove(q);}
if(typeof module!=="undefined")module.exports={prove,run};
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("fs"),path=require("path"),crypto=require("crypto"),s=fs.readFileSync(path.join(__dirname,"3f95_r262_unequal_grip_preserved_strip.cjs"),"utf8");
 if(crypto.createHash("sha256").update(s).digest("hex")!=="8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5")throw Error("exact rational source");
 console.log(JSON.stringify(run(s)));
}
