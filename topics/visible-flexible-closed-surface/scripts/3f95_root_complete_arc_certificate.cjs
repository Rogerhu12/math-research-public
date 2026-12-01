'use strict';
// A directed certificate for the exact meridian arc used by every full
// Cartesian correction. No metric or normal-tube claim is made here.
const I=require('./3f95_r262_binary_interval.cjs');
const Z=I.rat(0),O=I.rat(1),T=I.rat(2),H=I.rat(1,2);
const abs=a=>[0n,(-a[0]>a[1]?-a[0]:a[1])];
const upper=a=>[a[1],a[1]], lower=a=>[a[0],a[0]];
const pow=(a,n)=>{let r=O;while(n){if(n&1)r=I.mul(r,a);a=I.mul(a,a);n>>=1;}return r;};
const add=(...a)=>a.reduce(I.add,Z);
function binomial(n,k){let v=1n;for(let j=1;j<=k;j++)v=v*BigInt(n+1-j)/BigInt(j);return v;}
function shifted(p,c){return p.map((_,k)=>p.reduce((s,a,n)=>n<k?s:I.add(s,I.mul(I.mul(a,I.rat(binomial(n,k))),pow(c,n-k))),Z));}
function variation(p,c,r){const q=shifted(p,c);return q.slice(1).reduce((s,a,k)=>I.add(s,I.mul(abs(a),pow(r,k+1))),Z);}
const rational=(a,b=1)=>I.rat(BigInt(a),BigInt(b));
const sq=I.sq;
const positive=a=>{if(a[0]<=0n)throw Error('unproved positive quantity');return a;};
const P=[0,0,0,0,0,4,0,-8,0,5,0,-1].map(a=>I.rat(a));
const width=I.real(.045);
const bouter=[I.real(-.3883029695)[0],I.real(-.3883029692)[1]];
function speed2(c,b,side,early){
  const d=I.sub(T,sq(c));
  const r=I.add(I.mul(rational(3*side,2),I.div(I.sub(O,sq(c)),I.sqrt(positive(d)))),
                I.mul(I.mul(I.rat(12),b),I.horner(P,c)));
  const fp=early?I.horner([Z,Z,Z,Z,I.div(I.rat(5),pow(width,3)),
             I.neg(I.div(I.rat(6),pow(width,4))),I.div(T,pow(width,5))],c):I.sub(I.mul(T,c),width);
  return {d,r,fp,s:I.add(sq(r),I.mul(rational(25,16),sq(fp)))};
}
function analyticBox(c,radius,b,side,early){
  const base=speed2(c,b,side,early);
  const dlow=lower(base.d),dhigh=upper(base.d);
  const eta=I.div(add(I.mul(I.mul(T,abs(c)),radius),sq(radius)),positive(dlow));
  positive(I.sub(O,eta));
  const small=I.sqrt(I.sub(O,eta));
  const deltaSqrt=I.mul(I.sqrt(dhigh),I.sub(O,small));
  const deltaInverse=I.mul(I.div(O,I.sqrt(dlow)),I.sub(I.div(O,small),O));
  const dr=add(I.mul(rational(3,2),add(deltaSqrt,deltaInverse)),
               I.mul(I.mul(I.rat(12),abs(b)),variation(P,c,radius)));
  const fpPoly=early?[Z,Z,Z,Z,I.div(I.rat(5),pow(width,3)),
       I.neg(I.div(I.rat(6),pow(width,4))),I.div(T,pow(width,5))]:[I.neg(width),T];
  const df=variation(fpPoly,c,radius);
  const ds=add(I.mul(dr,add(I.mul(T,abs(base.r)),dr)),
              I.mul(rational(25,16),I.mul(df,add(I.mul(T,abs(base.fp)),df))));
  positive(I.sub(lower(base.s),upper(ds)));
  return {M:I.sqrt(add(upper(base.s),upper(ds))),
          zeroFree:I.sub(lower(base.s),upper(ds)),
          relative:I.div(upper(ds),lower(base.s))};
}
function gauss32(){
  const n=32,x=Array(n),w=Array(n);
  for(let i=0;i<16;i++){
    let z=Math.cos(Math.PI*(i+.75)/(n+.5)),p,dp;
    for(let j=0;j<30;j++){
      let a=1,b=z;for(let k=2;k<=n;k++){const q=((2*k-1)*z*b-(k-1)*a)/k;a=b;b=q;}
      p=b;dp=n*(z*b-a)/(z*z-1);const next=z-p/dp;
      if(next===z||Math.abs(next-z)<1e-16){z=next;break;}z=next;
    }
    let a=1,b=z;for(let k=2;k<=n;k++){const q=((2*k-1)*z*b-(k-1)*a)/k;a=b;b=q;}
    dp=n*(z*b-a)/(z*z-1);
    const ww=2/((1-z*z)*dp*dp);
    x[i]=-z;x[n-1-i]=z;w[i]=ww;w[n-1-i]=ww;
  }
  return {nodes:x,weights:w,producer:'independent-binary64-Legendre-Newton32'};
}
function ruleCertificate(rule){
  if(rule.nodes.length!==32||rule.weights.length!==32)throw Error('not 32 nodes');
  const x=rule.nodes.map(I.real),w=rule.weights.map(I.real);
  for(let i=0;i<32;i++){
    if(abs(x[i])[1]>I.S||w[i][0]<=0n)throw Error('invalid quadrature rule');
  }
  let weighted=Z,largest=Z;
  for(let k=0;k<64;k++){
    const value=x.reduce((s,a,i)=>I.add(s,I.mul(w[i],pow(a,k))),Z);
    const exact=k%2?Z:rational(2,k+1),error=abs(I.sub(value,exact));
    weighted=I.add(weighted,I.mul(error,pow(H,k)));
    if(error[1]>largest[1])largest=error;
  }
  return {weightedMomentDefect:weighted,largestMomentDefect:largest,weightSum:w.reduce(I.add,Z)};
}
function rationalInterval(a){return {lower_numerator:a[0].toString(),upper_numerator:a[1].toString(),denominator:I.S.toString()};}
function decimal(a){return [Number(a[0])/Number(I.S),Number(a[1])/Number(I.S)];}
function certificate(rule){
  const proof=ruleCertificate(rule);
  const knots=[Z,width,...Array.from({length:15},(_,i)=>rational(i+1,16)),O]
    .sort((a,b)=>a[0]<b[0]?-1:1);
  let fullErrors=[],minimumZeroFree=null,maxRelative=Z,maxM=Z,analyticBoxes=0;
  for(const side of [1,-1]){
    const b=side===1?bouter:I.real(.2);let total=Z,boxes=0;
    for(let i=0;i<knots.length-1;i++){
      const l=knots[i],rr=knots[i+1],radius=I.sub(rr,l),half=I.mul(H,radius);
      // Every prefix [l,t] with t in [l,rr] has center in this interval.
      const center=[l[0],I.mul(H,I.add(l,rr))[1]];
      let box=null;
      for(let sub=0;sub<32;sub++){
        const left=I.add(l,I.mul(half,rational(sub,32)));
        const right=I.add(l,I.mul(half,rational(sub+1,32)));
        const trial=analyticBox([left[0],right[1]],radius,b,side,i===0);
        analyticBoxes++;
        if(box===null)box=trial;
        else {
          if(trial.M[1]>box.M[1])box.M=trial.M;
          if(trial.zeroFree[0]<box.zeroFree[0])box.zeroFree=trial.zeroFree;
          if(trial.relative[1]>box.relative[1])box.relative=trial.relative;
        }
      }
      const tail=I.div(I.mul(add(T,proof.weightSum),pow(H,64)),I.sub(O,H));
      const error=[0n,I.mul(I.mul(half,box.M),I.add(proof.weightedMomentDefect,tail))[1]];
      total=I.add(total,error);boxes++;
      if(minimumZeroFree===null||box.zeroFree[0]<minimumZeroFree[0])minimumZeroFree=box.zeroFree;
      if(box.relative[1]>maxRelative[1])maxRelative=box.relative;
      if(box.M[1]>maxM[1])maxM=box.M;
    }
    fullErrors.push({side,boxes,error:total});
  }
  const eOuter=fullErrors[0].error,eInner=fullErrors[1].error;
  const whole=I.mul(T,I.add(eOuter,eInner));
  const out={
    stage:'directed-canonical-complete-meridian-arc-quadrature',
    target:'Exact integral of sqrt(r_v^2+(5 F_v/4)^2); flat speed=literal binary64 .12',
    coefficient_domain:{outer_b:rationalInterval(bouter),inner_b:rationalInterval(I.real(.2)),width:rationalInterval(width)},
    rule:rule.producer||'provided-32-point-binary64-rule',
    panels_per_nonflat_chart:fullErrors[0].boxes,
    all_partial_panel_endpoints:true,analytic_center_boxes:analyticBoxes,
    taylor_degree:63,cauchy_radius_over_half_panel:2,
    largest_moment_defect:rationalInterval(proof.largestMomentDefect),
    weighted_moment_defect:rationalInterval(proof.weightedMomentDefect),
    minimum_zero_free_margin:rationalInterval(minimumZeroFree),
    maximum_relative_analytic_variation:rationalInterval(maxRelative),
    maximum_complex_speed_bound:rationalInterval(maxM),
    nonflat_primitive_errors:fullErrors.map(v=>({side:v.side,bound:rationalInterval(v.error),decimal:decimal(v.error)})),
    complete_meridian_length_error:rationalInterval(whole),
    complete_meridian_length_error_decimal:decimal(whole),
    claim:'Exact-real quadrature with these literal nodes/weights. The consumer evaluates speed with directed intervals; ordinary floating evaluation errors are not included.',
    field_definition:'The exact-integral coordinate is enclosed here. Archived binary64 Arc evaluations are numerical approximations; their operation-level roundoff is not certified by this result.',
    continuous_metric_or_reach_certificate:false
  };
  return out;
}

function hull(list){return [list.reduce((a,v)=>a<v[0]?a:v[0],list[0][0]),
                            list.reduce((a,v)=>a>v[1]?a:v[1],list[0][1])];}
function speedJets(v,b,side){
  if(v[0]<0n||v[1]>I.S)throw Error('v outside original chart');
  const parts=[];
  for(const early of [true,false]){
    const a=[v[0]>(early?0n:width[0])?v[0]:(early?0n:width[0]),
             v[1]<(early?width[1]:I.S)?v[1]:(early?width[1]:I.S)];
    if(a[0]>a[1])continue;
    const z=speed2(a,b,side,early),root=I.sqrt(positive(z.s)),w=I.sqrt(z.d);
    const dd=I.add(I.mul(rational(3*side,2),
       add(I.neg(I.div(I.mul(T,a),w)),
           I.div(I.mul(I.sub(O,sq(a)),a),pow(w,3)))),
       I.mul(I.mul(I.rat(12),b),I.horner(P.slice(1).map((v,k)=>I.mul(I.rat(k+1),v)),a)));
    const fpp=early?I.horner([Z,Z,Z,I.div(I.rat(20),pow(width,3)),
            I.neg(I.div(I.rat(30),pow(width,4))),I.div(I.rat(12),pow(width,5))],a):T;
    parts.push([root,I.div(add(I.mul(z.r,dd),I.mul(rational(25,16),I.mul(z.fp,fpp))),root)]);
  }
  return [hull(parts.map(v=>v[0])),hull(parts.map(v=>v[1]))];
}
function canonicalArc(rule,b=I.real(-Number.parseInt('18d9f4b293ea6f',16)*2**-54)){
  if(b[0]<bouter[0]||b[1]>bouter[1])throw Error('outer root outside certified domain');
  const proof=certificate(rule);
  const errors=proof.nonflat_primitive_errors.map(v=>BigInt(v.bound.upper_numerator));
  const nodes=rule.nodes.map(I.real),weights=rule.weights.map(I.real);
  const knots=[Z,width,...Array.from({length:15},(_,i)=>rational(i+1,16)),O]
      .sort((a,b)=>a[0]<b[0]?-1:1);
  function point(v,side){
    let sum=Z;const root=side===1?b:I.real(.2);
    for(let i=0;i<knots.length-1;i++){
      const l=knots[i];if(v[1]<=l[0])break;
      const t=v[1]<knots[i+1][0]?v:knots[i+1];
      const dx=I.mul(H,I.sub(t,l)),center=I.mul(H,I.add(t,l));
      const terms=nodes.map((node,k)=>I.mul(weights[k],
          I.sqrt(positive(speed2(I.add(center,I.mul(dx,node)),root,side,i===0).s))));
      sum=I.add(sum,I.mul(dx,terms.reduce(I.add,Z)));
      if(v[1]<=knots[i+1][1])break;
    }
    const error=errors[side===1?0:1];
    return [sum[0]-error,sum[1]+error];
  }
  function primitive(v,side){
    if(v[0]<0n||v[1]>I.S)throw Error('primitive outside original v domain');
    return [point([v[0],v[0]],side)[0],point([v[1],v[1]],side)[1]];
  }
  const outer=primitive(O,1),inner=primitive(O,-1),flat=I.real(.12);
  const length=I.mul(T,add(outer,inner,flat));
  function jets(j,x){
    if(j<0||j>5||x[0]<0n||x[1]>I.S)throw Error('outside original material chart');
    let s,sp,spp;
    if(j===1||j===4){
      s=add(outer,j===4?add(flat,I.mul(T,inner)):Z,I.mul(flat,x));
      sp=flat;spp=Z;
    }else{
      const side=j===0||j===5?1:-1,forward=j===2||j===5;
      const v=forward?x:I.sub(O,x),p=primitive(v,side);
      if(j===0)s=I.sub(outer,p);
      if(j===2)s=add(outer,flat,p);
      if(j===3)s=I.sub(add(outer,flat,I.mul(T,inner)),p);
      if(j===5)s=add(outer,I.mul(T,flat),I.mul(T,inner),p);
      [sp,spp]=speedJets(v,side===1?b:I.real(.2),side);
      if(!forward)spp=I.neg(spp);
    }
    return [I.div(s,length),I.div(sp,length),I.div(spp,length)];
  }
  return {proof,length,outer,inner,jets,primitive};
}

module.exports={canonicalArc,speedJets,certificate,gauss32,ruleCertificate,analyticBox,speed2,decimal,rationalInterval};
if(require.main===module){
  const fs=require('fs'),crypto=require('crypto');
  const k=process.argv.indexOf('--rule');
  const rule=k<0?gauss32():JSON.parse(fs.readFileSync(process.argv[k+1],'utf8'));
  const result=certificate(rule);
  const bytes=Buffer.alloc(64*8);
  [...rule.nodes,...rule.weights].forEach((v,i)=>bytes.writeDoubleLE(v,i*8));
  result.rule_float64_sha256=crypto.createHash('sha256').update(bytes).digest('hex');
  result.source_sha256=crypto.createHash('sha256').update(fs.readFileSync(__filename)).digest('hex');
  console.log(JSON.stringify(result));
}
