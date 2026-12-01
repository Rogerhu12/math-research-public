'use strict';

// Evaluate one recorded radial Hermite/Fourier field. Refining radialFactor or
// angularSamples only changes the observations. It keeps all field coefficients.
const bodySource=require('./3f95_r262_d2_planar_band_field.cjs');
const crypto=require('node:crypto');

function coefficientDigest(body) {
  const digest=crypto.createHash('sha256');
  const buf=Buffer.alloc(8);
  for (const row of body.rows) for (const xyz of row) for (const a of xyz) {
    for (const coefficient of a) { buf.writeDoubleLE(coefficient); digest.update(buf); }
  }
  return digest.digest('hex');
}

function inverse(re, im) {
  const n=re.length;
  for (let i=1,j=0; i<n; i++) {
    let bit=n>>1;
    while (j&bit) {j^=bit; bit>>=1;}
    j^=bit;
    if (i<j) { [re[i],re[j]]=[re[j],re[i]]; [im[i],im[j]]=[im[j],im[i]]; }
  }
  for (let span=2; span<=n; span*=2) {
    const half=span/2;
    for (let j=0; j<half; j++) {
      const x=2*Math.PI*j/span, c=Math.cos(x), s=Math.sin(x);
      for (let i=j; i<n; i+=span) {
        const k=i+half, a=c*re[k]-s*im[k], b=s*re[k]+c*im[k];
        re[k]=re[i]-a; im[k]=im[i]-b; re[i]+=a; im[i]+=b;
      }
    }
  }
  return re;
}

function circle(coefficients, axis, order, count, offset) {
  const re=new Float64Array(count), im=new Float64Array(count);
  for (let k=0; k<coefficients.length; k++) {
    const angle=k*offset+order*Math.PI/2;
    const val=coefficients[k]*k**order;
    const a=axis===1?Math.sin(angle):Math.cos(angle);
    const b=axis===1?-Math.cos(angle):Math.sin(angle);
    if (k===0) {re[0]=val*a; continue;}
    re[k]=re[count-k]=val*a/2; im[k]=val*b/2; im[count-k]=-im[k];
  }
  return inverse(re,im);
}

function radialSix(body, piece, t, angles, offset) {
  const pairs=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]];
  const specs=Array.from({length:3},(_,a)=>Array.from({length:3},(_,axis)=>
    bodySource.spectrum(body,piece,t,axis,a)));
  return pairs.map(([a,b])=>specs[a].map((co,axis)=>circle(co,axis,b,angles,offset)));
}

function observe(body, angularSamples, radialFactor, shift=0) {
  if ((angularSamples&(angularSamples-1))!==0 || angularSamples<=body.n ||
      !Number.isSafeInteger(radialFactor)||radialFactor<1) throw Error('observer resolution');
  let maxGram=0,maxCurvature=0,diameter=0,curvatureSite=[],gramSite=[],diameterSite=[];
  for (let l=0;l<body.panels;l++) for(let i=l===0?0:1;i<=radialFactor;i++) {
    const t=i/radialFactor, v=body.knots[l]+t*(body.knots[l+1]-body.knots[l]);
    const g=bodySource.target(body,l,t), et=g.w*g.w,gt=g.f*g.f;
    const [P,V,U,A,B,C]=radialSix(body,l,t,angularSamples,2*Math.PI*shift/angularSamples);
    for(let j=0;j<angularSamples;j++) {
      const dot=(a,b)=>a[0][j]*b[0][j]+a[1][j]*b[1][j]+a[2][j]*b[2][j];
      const e=dot(V,V), f=dot(V,U), h=dot(U,U);
      const er=e/et-1,gr=h/gt-1,fr=f/Math.sqrt(et*gt);
      const gram=(Math.abs(er+gr)+Math.hypot(er-gr,2*fr))/2;
      if(gram>maxGram) {maxGram=gram; gramSite=[v,j];}
      const nx=V[1][j]*U[2][j]-V[2][j]*U[1][j],
        ny=V[2][j]*U[0][j]-V[0][j]*U[2][j], nz=V[0][j]*U[1][j]-V[1][j]*U[0][j];
      const area=Math.hypot(nx,ny,nz);
      const ii=(a)=>(nx*a[0][j]+ny*a[1][j]+nz*a[2][j])/area;
      const aa=ii(A),bb=ii(B),cc=ii(C),det=e*h-f*f;
      const tr=(aa*h+cc*e-2*bb*f)/det, prod=(aa*cc-bb*bb)/det;
      const k=(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*prod)))/2;
      if(k>maxCurvature) {maxCurvature=k;curvatureSite=[v,j];}
      const d=2*Math.sqrt(dot(P,P));
      if(d>diameter) {diameter=d;diameterSite=[v,j];}
    }
  }
  const q=radialSix(body,0,0,angularSamples,0)[0];
  const section=Math.abs(Math.abs(q[0][0])-Math.abs(q[1][angularSamples/4]));
  return {n:body.n,panels:body.panels,end:body.end,amplitudes:body.c,
    angularSamples,radialFactor,shift,maxGram,maxCurvature,diameter,material:section,
    curvatureProduct:maxCurvature*diameter,materialRatio:section/diameter,
    curvatureSite,gramSite,diameterSite};
}

if(require.main===module) {
  const name=process.argv[2]||'smooth';
  const c=bodySource.cases[name];
  if(!c) throw Error('unrecognized case');
  const b=bodySource.build(c,Number(process.argv[3]||96),Number(process.argv[4]||224));
  const report=observe(b,Number(process.argv[5]||512),Number(process.argv[6]||2),Number(process.argv[7]||0));
  console.log(JSON.stringify({coefficientSHA:coefficientDigest(b),...report}));
}
module.exports={inverse,circle,observe,coefficientDigest,radialSix};
