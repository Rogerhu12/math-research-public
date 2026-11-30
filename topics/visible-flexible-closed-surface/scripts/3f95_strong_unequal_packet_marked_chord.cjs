"use strict";
// A fixed-pose marked chord for the unchanged R407 48-phase material metric.
const fs=require("fs"),path=require("path"),crypto=require("crypto");
function source(n,sha){
 const t=fs.readFileSync(path.join(__dirname,n),"utf8");
 if(crypto.createHash("sha256").update(t).digest("hex")!==sha)throw Error("different "+n);
 return t;
}
function proof(){
 const f=source("3f95_strong_unequal_packet_fourth.cjs","c7e5ca068694f2c90af76240aafad37631b3d94cb85baeceb3681f0dc4489b21");
 const line='return Function("module","require",body+"\\nreturn fourth;")({},undefined)(core);';
 if(f.split(line).length!==2)throw Error("unequal packet input");
 const core=Function("require","module","__dirname",f.replace(line,"return core;")+"\nreturn build;")(require,{},__dirname)();
 const {q,z,one,add,ng,sub,mul,div,sc,sum,sq,pow,rt,D,bigN,conv,integ,evalP,ajet,moments}=Function("module","require",core+"\nreturn {q,z,one,add,ng,sub,mul,div,sc,sum,sq,pow,rt,D,bigN,conv,integ,evalP,ajet,moments};")({},undefined);
 const W=q(97,10000),T=q(203,5000),R=q(673,1000),L=q(309,1000),FL=q(111,1000),length=q(309001,1000000),Y=q(5,1000);
 const [m,h]=moments(),p0=[z,z,z,q(3,197),q(-3,394)],p1=[q(3,394),q(194,197)];
 const complement=a=>a.map((b,j)=>j===0?sub(one,b):ng(b));
 const reverse=a=>{let out=[];for(let j=a.length-1;j>=0;j--){out=conv(out.length?out:[z],[one,q(-1)]);out[0]=add(out[0],a[j]);}return out;};
 const p2=reverse(complement(p0)),ps=[p0,p1,p2,[one],reverse(p2),reverse(p1),reverse(p0)];
 const ye=[0,714,46886,47600,52400,53114,99286,100000].map(x=>q(x,100000));
 const xe=[0,40,125,250,375,460,500,540,625,750,875,960,1000].map(x=>q(x,1000));
 const times=(c,s)=>[c,s,ng(mul(R,s)),ng(mul(R,c))].map(v=>mul(T,v));
 const b2=div(mul(sc(sq(T),1,4),mul(add(one,sq(R)),m[2])),sc(h[0],2));
 const plus=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,j)=>add(a[j]||z,b[j]||z));
 // Directed exact polynomial quadrature, with the first packet truncated at Y.
 const tabs=[];
 for(let j=0;j<4;j++){
  let v=[z,z,z,z,z,z]; // integrals p,q,p^2,p*q,p^3 and unused
  let tall=[z,z];
  for(let k=0;k<7;k++){
   const l=mul(W,add(q(j),ye[k])),dr=mul(W,sub(ye[k+1],ye[k])),r=add(l,dr);
   if(r[1]<=Y[0])continue;
   const u=l[0]>=Y[1]?z:div(sub(Y,l),dr),p=ps[k],p2=conv(p,p),qq=plus(p.map(w=>sc(w,4)),p2.map(w=>sc(w,-4)));
   function pack(pol,weighted){
    const w=weighted?conv(pol,[sub(l,Y),dr]):pol;
    const anti=integ(w);return mul(dr,sub(evalP(anti,one),evalP(anti,u)));
   }
   [p,qq,p2,conv(p,qq),conv(p2,p)].forEach((c,i)=>{v[i]=add(v[i],pack(c,false));});
   tall[0]=add(tall[0],pack(qq,true));tall[1]=add(tall[1],pack(p2,true));
  }
  tabs.push([...v.slice(0,5),...tall]);
 }
 function transverse(c,s){
  const v=times(c,s);let z1=z,z3=z,y2=z,weighted=z;
  for(let j=0;j<4;j++){
   const [mp,mq,mp2,mpq,mp3,wq,wp2]=tabs[j],k=v[j],k2=sq(k);
   z1=sub(z1,mul(k,mp));y2=sub(y2,sub(mul(b2,mq),sc(mul(k2,mp2),1,2)));
   z3=sub(z3,sub(mul(mul(k,b2),mpq),sc(mul(mul(k,k2),mp3),1,6)));
   weighted=add(weighted,sub(mul(b2,wq),sc(mul(k2,wp2),1,2)));
  }
  return [z1,y2,z3,add(sc(weighted,2),sc(sq(z1),1,2))];
 }
 // Each exact integrand a'^2,(aa''+a'^2)^2,(a a')^2 has piecewise degree <=26.
 // Use strictly interior rational nodes so the chosen span and knots are unambiguous.
 const knots=Array.from({length:27},(_,i)=>q(i+1,28)),wt=[];
 for(let i=0;i<27;i++){
  let pc=[one],dd=one;
  for(let j=0;j<27;j++)if(i!==j){pc=conv(pc,[ng(knots[j]),one]);dd=mul(dd,sub(knots[i],knots[j]));}
  const nu=evalP(integ(pc),one);
  wt.push(dd[0]>0n?div(nu,dd):ng(div(nu,ng(dd))));
 }
 const Ix=[z,z,z];
 for(let k=0;k<xe.length-1;k++){
  const dx=mul(L,sub(xe[k+1],xe[k]));
  for(let i=0;i<27;i++){
   const x=add(FL,mul(L,add(xe[k],mul(sub(xe[k+1],xe[k]),knots[i]))));
   const [a,p,pp]=ajet(x),A=add(mul(a,pp),sq(p)),w=mul(dx,wt[i]);
   [sq(p),sq(A),sq(mul(a,p))].forEach((v,j)=>Ix[j]=add(Ix[j],mul(v,w)));
  }
 }
 // The 48-point mean of these even trigonometric polynomials of degree four
 // equals their eight-point half-circle mean. Native R407 mean at the end of each line.
 const ca=rt(sc(add(one,rt(q(1,2))),1,2)),sa=rt(sub(one,sq(ca)));let c=one,s=z,mx=z;
 for(let i=0;i<8;i++){
  const [v,y,w,u]=transverse(c,s);
  mx=add(mx,sc(sum([mul(Ix[0],sq(v)),mul(Ix[1],sq(u)),mul(Ix[2],add(sc(sq(y),4),sc(mul(v,w),6)))]),1,8));
  [c,s]=[sub(mul(c,ca),mul(s,sa)),add(mul(c,sa),mul(s,ca))];
 }
 const bound=Function("require","module","__dirname",f+"\nreturn build;")(require,{},__dirname)();
 if(BigInt(bound.scale)!==D)throw Error("native units");
 // The analytic absolute E majorant includes 2|X_x-1| and so also bounds
 // (X_x-1)^2+Y_x^2+Z_x^2. Here no reference is subtracted from that positive
 // quantity, hence the radius-24 tail for a single phase is half of the
 // two-phase majorant in the native theorem. The x-linear term integrates to zero.
 const tail=sc([0n,BigInt(bound.tail[0])],1,2),meanUpper=add(sq(length),mul(length,add(mx,mul(length,tail))));
 const [z1]=transverse(q(-33,65),q(56,65)),den=mul(h[0],sub(one,sc(sq(T),1,2))),b=div(mul(sq(T),m[2]),sc(den,4));
 const err=mul(sc(W,4),add(mul(mul(b,T),h[1]),sc(mul(mul(add(one,b),pow(T,3)),m[3]),1,6)));
 const lower=(z1[0]>0n?z1[0]:-z1[1])-err[1];if(lower<=0n)throw Error("sign of true held height");
 const chord=add(sq(length),sq([lower,lower])),mismatch=sub(div(chord,meanUpper),one);
 const decode=a=>a.map(v=>v.toString());
 return {grip:[".110999",".005"],shell:[".420",".005"],cos:"-33/65",sin:"56/65",x_integrals:Ix.map(decode),mean_integral_degree_four:decode(mx),native_remainder:decode(tail),abs_z_lower:lower.toString(),path_length_squared_upper:meanUpper[1].toString(),chord_squared_lower:chord[0].toString(),relative_lower:mismatch[0].toString(),scale:D.toString(),approx:bigN(mismatch[0]),passed:mismatch[0]>0n};
}
if(require.main===module)console.log(JSON.stringify(proof()));
module.exports={proof};
