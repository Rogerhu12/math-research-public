'use strict';

// Directed evaluation of the literal periodic quintic x Legendre x Fourier
// correction. Input coefficients are exact binary64 numbers, not fitted data.
// The native parent, its original metric, and its geometry are NOT certified
// by this file. q,q_x,q_xx must enclose the defining material arc map.
const I=require('./3f95_r262_binary_interval.cjs');
const Z=I.rat(0),O=I.rat(1),TWO=I.rat(2);
const sum=a=>a.reduce(I.add,Z);
const hull=a=>[a.reduce((x,y)=>x<y[0]?x:y[0],a[0][0]),
               a.reduce((x,y)=>x>y[1]?x:y[1],a[0][1])];
const pow=(a,n)=>{let v=O;for(let i=0;i<n;i++)v=I.mul(v,a);return v;};
function choose(n,k){
  if(k<0||k>n)return 0n;
  let r=1n;for(let j=1;j<=k;j++)r=r*BigInt(n-j+1)/BigInt(j);return r;
}
function factorial(n){let v=1n;for(let j=2;j<=n;j++)v*=BigInt(j);return v;}
function atanUnit(d,N){
  let s=Z;
  for(let j=0;j<N;j++){
    const t=I.rat(j%2?-1:1,BigInt(2*j+1)*BigInt(d)**BigInt(2*j+1));
    s=I.add(s,t);
  }
  const tail=I.rat(1,BigInt(2*N+1)*BigInt(d)**BigInt(2*N+1));
  return N%2?I.sub(s,[0n,tail[1]]):I.add(s,[0n,tail[1]]);
}
// (5+i)^4(239-i)=114244(1+i), and 0<4 atan(1/5)-atan(1/239)<1.
// Thus the selected angle is pi/4, without assuming a floating pi constant.
const PI=I.sub(I.mul(I.rat(16),atanUnit(5,64)),I.mul(I.rat(4),atanUnit(239,16)));
function sincos(x){
  if(x[0]>x[1])throw Error('reversed angle interval');
  const mid=(Number(x[0])+Number(x[1]))/(2*Number(I.S));
  const k=Math.round(mid/(Math.PI/2));
  if(!Number.isSafeInteger(k))throw Error('angle range too large');
  const v=I.sub(x,I.mul(I.rat(k),I.div(PI,TWO)));
  const M=[-v[0],v[1],v[0],-v[1]].reduce((a,b)=>a>b?a:b,0n);
  // This range check is directed. Math.PI only proposes an integer shift.
  if(M>I.S)return [[-I.S,I.S],[-I.S,I.S]];
  let sn=Z,cs=Z;
  for(let j=0;j<=20;j++){
    sn=I.add(sn,I.mul(I.rat(j%2?-1:1,factorial(2*j+1)),pow(v,2*j+1)));
    cs=I.add(cs,I.mul(I.rat(j%2?-1:1,factorial(2*j)),pow(v,2*j)));
  }
  const ts=I.div(pow([0n,M],43),I.rat(factorial(43)))[1];
  const tc=I.div(pow([0n,M],42),I.rat(factorial(42)))[1];
  sn=[sn[0]-ts,sn[1]+ts];cs=[cs[0]-tc,cs[1]+tc];
  const clip=a=>[a[0]<-I.S?-I.S:a[0],a[1]>I.S?I.S:a[1]];
  const quadrant=((k%4)+4)%4;
  return (quadrant===0?[sn,cs]:quadrant===1?[cs,I.neg(sn)]:
          quadrant===2?[I.neg(sn),I.neg(cs)]:[I.neg(cs),sn]).map(clip);
}
function legendrePowers(degree){
  const rows=[[O]];
  if(!degree)return rows;
  rows.push([I.rat(-1),TWO]);
  for(let n=2;n<=degree;n++){
    const p=Array.from({length:n+1},()=>Z),old=rows[n-1],older=rows[n-2];
    for(let j=0;j<old.length;j++){
      p[j]=I.sub(p[j],I.mul(I.rat(2*n-1,n),old[j]));
      p[j+1]=I.add(p[j+1],I.mul(I.rat(2*(2*n-1),n),old[j]));
    }
    for(let j=0;j<older.length;j++)p[j]=I.sub(p[j],I.mul(I.rat(n-1,n),older[j]));
    rows.push(p);
  }
  return rows;
}
function bernstein(p,a,b,degree=p.length-1){
  if(degree<p.length-1)throw Error('polynomial degree mismatch');
  const width=I.sub(b,a),q=Array.from({length:degree+1},()=>Z);
  for(let k=0;k<=degree;k++)for(let j=k;j<p.length;j++)
    q[k]=I.add(q[k],I.mul(p[j],I.mul(I.rat(choose(j,k)),
         I.mul(pow(a,j-k),pow(width,k)))));
  return q.map((_,i)=>sum(q.slice(0,i+1).map((v,k)=>
      I.mul(v,I.rat(choose(i,k),choose(degree,k))))));
}
function cardinalPiece(control,derivative){
  const d=5-derivative,p=Array.from({length:d+1},()=>Z);
  for(let j=0;j<=5-control;j++)for(let k=0;k<=d;k++){
    const shift=BigInt(5-control-j)**BigInt(d-k);
    const num=(j%2?-1n:1n)*choose(6,j)*choose(d,k)*shift;
    p[k]=I.add(p[k],I.rat(num,factorial(d)));
  }
  return p;
}
function vectorRotate(a,angle,pair){
  const [sn,cs]=pair||sincos(angle);
  return [I.sub(I.mul(cs,a[0]),I.mul(sn,a[1])),
          I.add(I.mul(sn,a[0]),I.mul(cs,a[1])),a[2]];
}
function angularFactors(modes,angle,order,pairs){
  const out=[order===0?O:Z],sins=[];
  for(let k=1;k<=modes;k++){
    const [s,c]=pairs?pairs[k-1]:sincos(I.mul(I.rat(k),angle)),scale=I.rat(BigInt(k)**BigInt(order));
    out.push(I.mul(scale,order===0?c:order===1?I.neg(s):I.neg(c)));
    sins.push(I.mul(scale,order===0?s:order===1?c:I.neg(s)));
  }
  return out.concat(sins);
}
function validate(field){
  const {spans:n,modes:m,time_degree:d,coefficients:c}=field;
  if(!Number.isInteger(n)||n<6||!Number.isInteger(m)||m<0||
     !Number.isInteger(d)||d<0||c.length!==(d+1)*n*(2*m+1)*3)
    throw Error('literal field dimensions mismatch');
  if(c.some(x=>!Number.isFinite(x)))throw Error('nonfinite control');
  if(![0,1,1.5].includes(field.rotation_rate))throw Error('unsupported literal rotation rate');
  if(!(field.phase_end>0&&Number.isFinite(field.phase_end)))throw Error('invalid fixed phase endpoint');
}
function make(field){
  validate(field);
  const n=field.spans,m=field.modes,d=field.time_degree,na=2*m+1;
  const coefficients=Array.from(field.coefficients,I.real),time=legendrePowers(d);
  const radial=Array.from({length:3},(_,order)=>
      Array.from({length:6},(_,k)=>cardinalPiece(k,order)));
  const get=(l,r,a,c)=>coefficients[(((l*n+r)*na+a)*3+c)];
  // Cache only exact interval inputs and immutable coefficient contractions.
  // The interval-operation order inside every contraction is unchanged.
  const controlsCache=new Map(),anglesCache=new Map(),rotationsCache=new Map();
  const stats={control_hits:0,control_misses:0,angle_hits:0,angle_misses:0,
               rotation_hits:0,rotation_misses:0};
  let cachedIntervals=0;
  const pairKey=a=>a[0].toString()+','+a[1].toString();
  function smallMemo(cache,key,build,kind,limit){
    if(cache.has(key)){
      const value=cache.get(key);cache.delete(key);cache.set(key,value);
      stats[kind+'_hits']++;return value;
    }
    stats[kind+'_misses']++;
    const value=build();cache.set(key,value);
    while(cache.size>limit)cache.delete(cache.keys().next().value);
    return value;
  }
  function angularAt(theta){
    return smallMemo(anglesCache,pairKey(theta),()=>{
      const pairs=Array.from({length:m},(_,k)=>sincos(I.mul(I.rat(k+1),theta)));
      return [0,1,2].map(k=>angularFactors(m,theta,k,pairs));
    },'angle',64);
  }
  function prepare(q,h){
    const key=String(field.phase_end)+'|'+pairKey(q)+'|'+pairKey(h);
    if(controlsCache.has(key)){
      const value=controlsCache.get(key);controlsCache.delete(key);controlsCache.set(key,value);
      stats.control_hits++;return value.pieces;
    }
    stats.control_misses++;
    const tau=I.div(h,I.real(field.phase_end));
    const tb=time.map(p=>bernstein(p,[tau[0],tau[0]],[tau[1],tau[1]],d));
    const nq=I.mul(I.rat(n),q),first=Number(I.floor(nq[0],I.S)),last=Number(I.floor(nq[1],I.S));
    if(!Number.isSafeInteger(first)||!Number.isSafeInteger(last)||last-first>n+2)
      throw Error('split the meridian interval before evaluation');
    const pieces=[];
    for(let cell=first;cell<=last;cell++){
      let t=I.sub(nq,I.rat(cell));
      t=[t[0]<0n?0n:t[0],t[1]>I.S?I.S:t[1]];
      if(t[0]>t[1])continue;
      const rids=Array.from({length:6},(_,k)=>((cell+k)%n+n)%n);
      const orders=[];
      for(let order=0;order<3;order++){
        const rb=radial[order].map(p=>bernstein(p,[t[0],t[0]],[t[1],t[1]]));
        const controls=Array.from({length:d+1},()=>Array.from({length:6-order},
              ()=>Array.from({length:na},()=>[Z,Z,Z])));
        for(let ht=0;ht<=d;ht++)for(let rt=0;rt<6-order;rt++)
          for(let a=0;a<na;a++)for(let c=0;c<3;c++){
            let v=Z;
            for(let l=0;l<=d;l++)for(let k=0;k<6;k++)
              v=I.add(v,I.mul(get(l,rids[k],a,c),I.mul(tb[l][ht],rb[k][rt])));
            controls[ht][rt][a][c]=I.mul(v,I.rat(BigInt(n)**BigInt(order)));
          }
        orders.push(controls);
      }
      pieces.push(orders);
    }
    if(!pieces.length)throw Error('empty meridian enclosure');
    const cost=pieces.length*(d+1)*15*na*3;
    if(cost<=65536){
      while(controlsCache.size>=16||cachedIntervals+cost>65536){
        const oldest=controlsCache.keys().next().value;
        cachedIntervals-=controlsCache.get(oldest).cost;controlsCache.delete(oldest);
      }
      controlsCache.set(key,{pieces,cost});cachedIntervals+=cost;
    }
    return pieces;
  }
  function evaluateRelative(qjets,theta,h){
    const [q,qx,qxx]=qjets;
    if(h[0]<0n||h[1]>I.real(field.phase_end)[1])throw Error('outside literal phase interval');
    const angle=I.mul(I.real(field.rotation_rate),h),angular=angularAt(theta);
    const rotation=smallMemo(rotationsCache,pairKey(angle),()=>sincos(angle),'rotation',32);
    const prepared=prepare(q,h),pieces=[];
    for(const orders of prepared){
      const values=orders.map(controls=>[0,1,2].map(angOrder=>[0,1,2].map(c=>
        hull(controls.flatMap(row=>row.map(ctl=>
          sum(ctl.map((v,a)=>I.mul(v[c],angular[angOrder][a])))))))));
      const scalar=(v,a)=>v.map(x=>I.mul(x,a));
      const addv=(v,w)=>v.map((x,c)=>I.add(x,w[c]));
      const raw=[values[0][0],scalar(values[1][0],qx),values[0][1],
        addv(scalar(values[2][0],I.sq(qx)),scalar(values[1][0],qxx)),
        scalar(values[1][1],qx),values[0][2]];
      pieces.push({rotating:raw,world:raw.map(v=>vectorRotate(v,angle,rotation))});
    }
    const combine=key=>Array.from({length:6},(_,j)=>[0,1,2].map(c=>
      hull(pieces.map(p=>p[key][j][c]))));
    return {rotating:combine('rotating'),world:combine('world'),cells:pieces.length};
  }
  // At fixed h, partial_u equals partial_theta for theta=u-rate*h.
  function six(qjets,u,h){
    return evaluateRelative(qjets,I.sub(u,I.mul(I.real(field.rotation_rate),h)),h);
  }
  function sixAtRelativeAzimuth(qjets,theta,h){
    return evaluateRelative(qjets,theta,h);
  }
  function cacheInfo(){
    return {...stats,control_entries:controlsCache.size,control_scalar_intervals:cachedIntervals,
            angular_entries:anglesCache.size,rotation_entries:rotationsCache.size};
  }
  return {six,sixAtRelativeAzimuth,cacheInfo,field};
}
function algebraReceipt(){
  const exact=Array.from({length:3},()=>[]);
  for(let d=0;d<3;d++){
    const p=Array.from({length:6-d},()=>Z);
    for(let k=0;k<6;k++)cardinalPiece(k,d).forEach((v,j)=>p[j]=I.add(p[j],v));
    for(let j=0;j<p.length;j++){
      const target=d===0&&j===0?I.S:0n;
      if(p[j][0]>target||p[j][1]<target)throw Error('cardinal partition or derivative identity failed');
    }
    exact[d]=p.map(v=>(v[1]-v[0]).toString());
  }
  return {interval_bits:128,pi_numerators:PI.map(String),
    radial_partition_coefficient_widths:exact,periodic_basis:'B5(n*q+5-i)',
    time_basis:'Legendre(2*h/phase_end-1)',coefficient_semantics:'exact binary64',
    native_parent_certified:false};
}
module.exports={make,sincos,PI,bernstein,cardinalPiece,legendrePowers,algebraReceipt};
if(require.main===module){
  const fs=require('fs'),crypto=require('crypto');
  const input=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
  const correction=make(input.field);
  const query=input.queries.map(q=>{
    const pair=x=>[I.real(x[0])[0],I.real(x[1])[1]];
    return correction.six(q.arc_jets.map(pair),pair(q.angle),pair(q.phase));
  });
  const output={algebra:algebraReceipt(),queries:query,
    source_sha256:crypto.createHash('sha256').update(fs.readFileSync(__filename)).digest('hex'),
    input_sha256:crypto.createHash('sha256').update(fs.readFileSync(process.argv[2])).digest('hex')};
  console.log(JSON.stringify(output,(_,v)=>typeof v==='bigint'?v.toString():v));
}
