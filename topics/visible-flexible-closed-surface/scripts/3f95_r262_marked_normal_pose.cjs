'use strict';

const exact = require('./3f95_r262_d2_three_marked_normal_caps.cjs');
const I = exact.interval;
const KINDS = ['inside-diameter', 'far-outside', 'near-outside'];
const dot = (x,y) => x[0]*y[0]+x[1]*y[1]+x[2]*y[2];
const add = (x,y) => x.map((a,i)=>a+y[i]);
const sub = (x,y) => x.map((a,i)=>a-y[i]);
const scaled = (x,c) => x.map(a=>c*a);
const length = x => Math.hypot(...x);

// A feasible common outer unit normal m obeys row.a dot m >= row.b.
function rows(q, anchors, r, diameterCap) {
  if (!(r>0 && diameterCap>2*r)) throw Error('invalid radius and diameter');
  const R=diameterCap/r-2, result=[];
  for (let i=0; i<anchors.length; i++) {
    const {p,n}=anchors[i], d=scaled(sub(q,p),1/r), a=add(d,n), c=sub(n,d);
    const terms=[[a,(dot(a,a)+1-R*R)/2],[a,(3-dot(a,a))/2],[c,(3-dot(c,c))/2]];
    for (let k=0;k<3;k++) result.push({anchor:i,kind:KINDS[k],a:terms[k][0],b:terms[k][1]});
  }
  return result;
}

// These signed margins and first variations use the actual moving surface
// normal and position. Supply zero derivatives for a stationary anchor.
function physical(q,m,p,n,r,diameterCap,dq=[0,0,0],dm=[0,0,0],dp=[0,0,0],dn=[0,0,0]) {
  const d=scaled(sub(q,p),1/r), dd=scaled(sub(dq,dp),1/r), R=diameterCap/r-2;
  const a=add(sub(d,m),n), da=add(sub(dd,dm),dn);
  const b=add(add(d,m),n), db=add(add(dd,dm),dn);
  const c=sub(sub(d,m),n), dc=sub(sub(dd,dm),dn);
  return {margins:[R*R-dot(a,a),dot(b,b)-4,dot(c,c)-4],
    derivatives:[-2*dot(a,da),2*dot(b,db),2*dot(c,dc)]};
}

// Minimize |sum w a| - sum w b over the simplex. The smoothing is only
// for picking weights. The exact verifier below uses the unsmoothed cone.
function separate(input,iterations=256) {
  const constraints=input.filter(row=>row.b > -length(row.a));
  if(!constraints.length)return {found:false,weights:[]};
  const norms=constraints.map(row=>Math.max(length(row.a),Math.abs(row.b),1e-12));
  const a=constraints.map((row,i)=>scaled(row.a,1/norms[i]));
  const b=constraints.map((row,i)=>row.b/norms[i]);
  const w=new Float64Array(a.length);
  let start=0;
  for(let i=1;i<a.length;i++)if(length(a[i])-b[i]<length(a[start])-b[start])start=i;
  w[start]=1;let combined=a[start].slice(),right=b[start];
  for(let step=0;step<iterations;step++) {
    const denom=Math.sqrt(dot(combined,combined)+1e-24);
    let next=0,score=Infinity;
    for(let i=0;i<a.length;i++){const d=dot(a[i],combined)/denom-b[i];if(d<score){next=i;score=d;}}
    const da=sub(a[next],combined),db=b[next]-right;
    function derivative(t) {
      const x=add(combined,scaled(da,t));
      return dot(x,da)/Math.sqrt(dot(x,x)+1e-24)-db;
    }
    if (derivative(0)>=-1e-13)break;
    let lo=0,hi=1;
    if(derivative(1)<=0)lo=1;
    else for(let j=0;j<40;j++){
      const t=(lo+hi)/2;if(derivative(t)<0)lo=t;else hi=t;
    }
    const t=(lo+hi)/2;
    for(let i=0;i<w.length;i++)w[i]*=1-t;
    w[next]+=t;combined=add(combined,scaled(da,t));right+=t*db;
    if(right-length(combined)>.001) break;
  }
  const raw=w.map((x,i)=>x/norms[i]), maximum=raw.reduce((a,b)=>Math.max(a,b),0);
  const weights=[];let v=[0,0,0],bound=0;
  for(let i=0;i<raw.length;i++){
    const weight=Math.round(raw[i]/maximum*1048576);
    if(weight>0){
      const item=constraints[i];weights.push({anchor:item.anchor,kind:item.kind,weight});
      v=add(v,scaled(item.a,weight));bound+=weight*item.b;
    }
  }
  return {found:bound>length(v),numericGap:bound-length(v),weights};
}

function decimal(text) {
  if (/^-?\d+\/\d+$/.test(text)) {
    const [n,d]=text.split('/').map(BigInt);return I.rat(n,d);
  }
  const m=/^(-?)(\d+)(?:\.(\d+))?$/.exec(text);
  if(!m)throw Error('use an integer, decimal, or rational input string');
  const a=m[3]||'';
  return I.rat(BigInt((m[1]||'')+m[2]+a),10n**BigInt(a.length));
}
function numberBox(value) {
  if(typeof value==='string')return decimal(value);
  if(typeof value==='number')return I.real(value);
  if(!Array.isArray(value)||value.length!==2)throw Error('two interval endpoints required');
  const a=numberBox(value[0]),b=numberBox(value[1]);
  if(a[0]>b[1])throw Error('invalid interval order');
  return [a[0],b[1]];
}
function vectorBox(vector) {
  if(!Array.isArray(vector)||vector.length!==3)throw Error('three physical components required');
  return vector.map(numberBox);
}

// Inputs must enclose actual physical points and outward unit normals in the
// same frame. The caller supplies their provenance; unit-norm inclusion alone
// cannot establish it. Decimal strings are exact, numbers are literal dyadics.
function verify({q,anchors,r,diameterCap,weights}) {
  const point=vectorBox(q),radius=numberBox(r),D=numberBox(diameterCap);
  if(radius[0]<=0n || I.sub(D,I.mul(radius,I.rat(2)))[0]<=0n)
    throw Error('invalid radii for the directed check');
  const bank=anchors.map(({p,n})=>{
    const normal=vectorBox(n),n2=I.norm(normal);
    if(n2[0]>I.S||n2[1]<I.S)throw Error('supplied box contains no unit normal');
    return exact.caps(point,vectorBox(p),normal,radius,D);
  });
  let total=[I.rat(0),I.rat(0),I.rat(0)],right=I.rat(0);
  for(const item of weights){
    const kind=KINDS.indexOf(item.kind);
    if(!Number.isInteger(item.anchor)||item.anchor<0||item.anchor>=bank.length||
        kind<0||!Number.isSafeInteger(item.weight)||item.weight<0)throw Error('invalid dual weight');
    const [a,b]=bank[item.anchor][kind],w=I.rat(item.weight);
    total=I.plus(total,I.scale(a,w));right=I.add(right,I.mul(b,w));
  }
  const gap=I.sub(I.sq(right),I.norm(total)),excluded=right[0]>0n&&gap[0]>0n;
  return {excluded,scale_bits:128,right_lower_numerator:right[0].toString(),
          squared_gap_lower_numerator:gap[0].toString()};
}

// Positive value excludes a pose independently of the not-yet-known normal.
// Hold the selected nonnegative weights fixed while differentiating a trial.
function eliminated(q, anchors, r, diameterCap, weights, dq=[0,0,0], variations=[]) {
  const bank=rows(q,anchors,r,diameterCap);
  let a=[0,0,0], da=[0,0,0], b=0, db=0;
  for(const item of weights) {
    const k=KINDS.indexOf(item.kind),i=item.anchor,w=item.weight;
    if(k<0 || !Number.isInteger(i) || i<0 || i>=anchors.length ||
        !Number.isSafeInteger(w) || w<0)throw Error('invalid frozen weight');
    const change=variations[i] || {dp:[0,0,0],dn:[0,0,0]};
    const dd=scaled(sub(dq,change.dp),1/r);
    const v=add(change.dn,scaled(dd,k===2?-1:1));
    const row=bank[3*i+k];
    a=add(a,scaled(row.a,w));da=add(da,scaled(v,w));
    b+=w*row.b;db+=w*(k===0?1:-1)*dot(row.a,v);
  }
  const mag=length(a);
  return {violation:b-mag,directionalDerivative:db-(mag?dot(a,da)/mag:length(da)),
    combined:a,right:b};
}

module.exports={rows,physical,separate,verify,eliminated};

if(require.main===module) {
  if(process.argv[2]!=='--registered-fixture')throw Error('use --registered-fixture or import the module');
  const prefix=require('./3f95_root_material_margin_d2_prefix.cjs');
  const observer=require('./3f95_r262_d2_planar_band_observe.cjs');
  const body=prefix.build(), identity=observer.coefficientDigest(body);
  if(identity!==prefix.registered)throw Error('fixture requires the actual registered field');
  const [p,n]=exact.rim(body);
  const enclose=x=>x.map(z=>z.toString()+'/'+I.S.toString());
  const midpoint=x=>Number(x[0]+x[1])/(2*Number(I.S));
  const plusPoint={p:p.map(enclose),n:n.map(enclose)};
  const reflected=x=>x.map(z=>[-z[1],-z[0]]);
  const minusPoint={p:reflected(p).map(enclose),n:reflected(n).map(enclose)};
  const anchors=[{p:p.map(midpoint),n:n.map(midpoint)},
                 {p:reflected(p).map(midpoint),n:reflected(n).map(midpoint)}];
  const proposal=separate(rows([0,1.686,-.939],anchors,.3825,3.89));
  const proof=verify({q:[['-0.00001','0.00001'],['1.68599','1.68601'],['-0.93901','-0.93899']],
    anchors:[plusPoint,minusPoint],r:'153/400',diameterCap:'389/100',weights:proposal.weights});
  if(!proposal.found || !proof.excluded)throw Error('shared normal fixture failed');
  console.log(JSON.stringify({identity,weights:proposal.weights,...proof}));
}
