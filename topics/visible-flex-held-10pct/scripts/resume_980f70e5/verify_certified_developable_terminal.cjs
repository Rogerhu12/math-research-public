"use strict";
/* Independent closed forms and exact algebraic point evaluations for R295. */
const dev=require("./certified_developable_terminal_series.cjs");
const {Ball,polynomial,q,dnorm}=require("./common_finite_collar_frenet.cjs");
const core=require("./shared_raw_shoulder.cjs");
const {Q}=require("./keep_macro_variable_anisotropy.cjs");
const Qr=s=>new Q(...s.split("/")),zero=q(0),one=q(1);
const abs=x=>x<0n?-x:x;
const min=(a,b)=>a.cmp(b)<0?a:b,max=(a,b)=>a.cmp(b)>0?a:b;
const I=(l,h=l)=>({l,h});
const add=(a,b)=>I(a.l.add(b.l),a.h.add(b.h)),neg=a=>I(a.h.neg(),a.l.neg()),sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>{const v=[a.l.mul(b.l),a.l.mul(b.h),a.h.mul(b.l),a.h.mul(b.h)];return I(v.reduce(min),v.reduce(max));};
const scale=(a,b)=>mul(a,I(b));
function sqrtInterval(x,bits=190){
 const d=1n<<BigInt(bits),v=x.n*d*d/x.d;let y=1n<<BigInt(Math.ceil(v.toString(2).length/2));
 for(;;){const z=(y+v/y)/2n;if(z>=y)break;y=z;}
 return I(q(y,d),q(y+1n,d));
}
const rootHalf=sqrtInterval(q(1,2));
const C=[I(one),rootHalf,I(zero),neg(rootHalf),I(q(-1)),neg(rootHalf),I(zero),rootHalf];
const T=[I(zero),rootHalf,I(one),rootHalf,I(zero),neg(rootHalf),I(q(-1)),neg(rootHalf)];
const mod8=x=>((x%8)+8)%8;
function trig(k,j,sine=false,derivative=0){return scale((sine?T:C)[mod8(k*j+2*derivative)],q(BigInt(k)**BigInt(derivative)));}
function point(a,j,derivative=0){
 if(derivative<0||derivative>2)throw Error("Only the paid C2 remainder can be evaluated");
 let out=I(zero);
 for(let k=-dev.LIMIT;k<=dev.LIMIT;k++){
  if(a.re[k+dev.LIMIT]===0n&&a.im[k+dev.LIMIT]===0n)continue;
  out=add(out,scale(trig(k,j,false,derivative),q(a.re[k+dev.LIMIT],dev.SCALE)));
  out=sub(out,scale(trig(k,j,true,derivative),q(a.im[k+dev.LIMIT],dev.SCALE)));
 }
 const e=q(16n**BigInt(derivative)*a.err,dev.SCALE);return add(out,I(e.neg(),e));
}
function sincos(x){
 if(x.abs().cmp(q(1,2))>0)throw Error("Independent Taylor point outside interval");
 let power=one,fac=1n,c=zero,s=zero;
 for(let k=0;k<=40;k++){
  if(k>0){power=power.mul(x);fac*=BigInt(k);}
  const term=power.div(q(fac));
  if(k%2===0)c=c.add(k%4===0?term:term.neg());else s=s.add(k%4===1?term:term.neg());
 }
 const tail=x.abs().pow(41).mul(q(2)).div(q(fac*41n));
 return [I(c.sub(tail),c.add(tail)),I(s.sub(tail),s.add(tail))];
}
function shiftedTrig(k,j,shift,sine,derivative=0){
 const [c,s]=sincos(shift.mul(q(k))),baseC=trig(k,j,false,derivative),baseS=trig(k,j,true,derivative);
 return sine?add(mul(baseS,c),mul(baseC,s)):sub(mul(baseC,c),mul(baseS,s));
}
function verify(extraRaw=null){
 let assertions=0,maximumIndependentPortError=0,maximumDevelopableGramEnclosure=0;
 const assert=(ok,label)=>{assertions++;if(!ok)throw Error(label);};
 const compare=(a,b,label,tolerance=q(1,10n**28n))=>{
  assert(a.l.cmp(b.h)<=0&&b.l.cmp(a.h)<=0,label+" disjoint exact intervals");
  assert(max(a.h.sub(b.l).abs(),b.h.sub(a.l).abs()).cmp(tolerance)<0,label+" wide enclosure");
 };
 const circle={R_hex:"0x1.0000000000000p-2",W_hex:"0x1.0000000000000p-1",odd:[1],even:[2],x_odd_cos_hex:["0x1.0000000000000p+0"],y_odd_sin_hex:["0x1.0000000000000p+0"],z_even_cos_hex:["0x0.0000000000000p+0"],z_mean_hex:"0x0.0000000000000p+0"};
 const radius=q(5,8),target=dev.terminalSeries(circle,radius),einv=sqrtInterval(q(4,5));
 // Independent circle formulas in physical meridian arclength, not r.
 const harmonic=(j,sine,d,amplitude)=>mul(trig(1,j,sine,d),amplitude);
 for(let j=0;j<8;j++)for(let d=0;d<=2;d++){
  const ca=harmonic(j,false,d,I(one)),si=harmonic(j,true,d,I(one)),constant=x=>d===0?x:I(zero);
  const expected=[
   [scale(ca,radius),scale(si,radius),constant(I(q(-3,16)))],
   [neg(mul(ca,einv)),neg(mul(si,einv)),constant(scale(einv,q(1,2)))],
   [scale(si,radius.neg()),scale(ca,radius),I(zero)],
   [I(zero),I(zero),I(zero)],
   [mul(si,einv),neg(mul(ca,einv)),I(zero)],
   [scale(ca,radius.neg()),scale(si,radius.neg()),I(zero)]
  ];
  for(let k=0;k<6;k++)for(let ax=0;ax<3;ax++)compare(point(target.jets[k][ax],j,d),expected[k][ax],"circle "+[j,d,k,ax]);
 }
 assert(target.phase.norm===0n&&target.b.norm===0n,"Circle has no nonlinear angle change");
 // Finite composition tested at algebraic angles against scalar Taylor intervals.
 const delta=q(1,128),phase=polynomial([2],[delta],true),modes=[1,3,7],coeffs=[q(3,7),q(-1,5),q(2,11)];
 for(const sine of [false,true]){
  const out=dev.composeFinite(modes,coeffs,sine,phase);
  assert(out.degree>0,"Nontrivial composition was evaluated");
  for(let j=0;j<8;j++){
   const sg=[0,1,0,-1,0,1,0,-1][j],cg=[1,0,-1,0,1,0,-1,0][j],shift=delta.mul(q(sg)),v=one.add(delta.mul(q(2*cg))),vp=delta.mul(q(-4*sg));
   const fd=Array.from({length:3},(_,d)=>modes.reduce((z,k,i)=>add(z,scale(shiftedTrig(k,j,shift,sine,d),coeffs[i])),I(zero)));
   const expected=[fd[0],scale(fd[1],v),add(scale(fd[2],v.pow(2)),scale(fd[1],vp))];
   for(let d=0;d<3;d++)compare(point(out.value,j,d),expected[d],"composition "+[sine,j,d]);
  }
 }
 // The inverse receives an intentionally asymmetric rounded center; its change
 // must be enclosed, so checking the resulting residual alone is independent.
 const finite=polynomial([0,2],[one,q(1,64)],false),changed=new Ball(finite.re.slice(),finite.im.slice(),finite.err);
 changed.re[dev.LIMIT+2]+=1n;changed.im[dev.LIMIT-3]+=1n;
 const enclosed=new Ball(changed.re,changed.im,changed.err);
 const inv=dev.inverse(enclosed),defect=dev.scalar(one).sub(enclosed.mul(inv));
 assert(dnorm(defect,0).cmp(q(1,10n**25n))<0,"Paid rounded-center inverse residual");
 // A noncircular space curve has nonzero mixed shape coefficient. The original
 // ports implementation is used only as a separate floating-point diagnostic.
 const spatial={...circle,x_odd_cos_hex:["0x1.0010000000000p+0"],y_odd_sin_hex:["0x1.0000000000000p+0"],z_even_cos_hex:["0x1.0000000000000p-12"]};
 const examples=[{raw:spatial,r:radius}];
 if(extraRaw)examples.push({raw:extraRaw,r:q(6156127417091891n,10000000000000000n)});
 for(const item of examples){
  const x=dev.terminalSeries(item.raw,item.r),old=core.ports({core_frequencies:[],core_coefficients_hex:[]},item.raw,0,item.r.num(),1024).right([]);
  assert(dnorm(x.b,0).cmp(q(1,10n**8n))>0,"Nonzero ruling shear was retained");
  const gram=[dev.dot(x.jets[1],x.jets[1]).sub(dev.scalar(one)),dev.dot(x.jets[1],x.jets[2]),dev.dot(x.jets[2],x.jets[2]).sub(dev.scalar(item.r.pow(2)))];
  for(const g of gram){const bound=dnorm(g,0);maximumDevelopableGramEnclosure=Math.max(maximumDevelopableGramEnclosure,bound.num());assert(bound.cmp(q(1,item.raw===extraRaw?10n**15n:10n**24n))<0,"Developable first fundamental form enclosure");}
  const second=x.jets.slice(3).map(v=>dev.dot(x.normal,v));
  assert(dnorm(second[0].mul(second[2]).sub(second[1].mul(second[1])),0).cmp(q(1,item.raw===extraRaw?10n**15n:10n**24n))<0,"Exact zero Gaussian determinant");
  for(let j=0;j<8;j++){
   const row=old.values[j*128],phaseValue=point(x.phase,j),pcenter=phaseValue.l.add(phaseValue.h).div(q(2)).num();
   const angleError=Math.abs(row[0]-(j*Math.PI/4+pcenter));maximumIndependentPortError=Math.max(maximumIndependentPortError,angleError);
   assert(angleError<2e-10,"Independent original material angle");
   for(let k=0;k<6;k++)for(let ax=0;ax<3;ax++){
    const value=point(x.jets[k][ax],j),center=value.l.add(value.h).div(q(2)).num(),error=Math.abs(row[k+4][ax]-center);
    maximumIndependentPortError=Math.max(maximumIndependentPortError,error);
    assert(error<2e-10,"Independent original physical jet "+[j,k,ax]);
   }
  }
 }
 return {assertions,circle_all_six_jets_with_two_angular_derivatives:true,exact_composition_algebraic_points:true,noncircular_examples:examples.length,maximum_independent_floating_port_error:maximumIndependentPortError,maximum_developable_gram_enclosure:maximumDevelopableGramEnclosure,actual_shoulder_endpoint_certificate:false};
}
if(require.main===module){const fs=require("fs"),p=process.argv[2];console.log(JSON.stringify(verify(p?JSON.parse(fs.readFileSync(p)):null)));}
module.exports={verify,point,sqrtInterval};
