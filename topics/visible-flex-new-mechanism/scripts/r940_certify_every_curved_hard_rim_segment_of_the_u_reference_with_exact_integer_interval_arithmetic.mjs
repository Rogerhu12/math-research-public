"use strict";
const P=104n,Q=1n<<P;
function fl(a,b){if(b<0n)return fl(-a,-b);let q=a/b,r=a%b;return r<0n?q-1n:q;}
function ce(a,b){return -fl(-a,b);}
function bi(s){s=String(s);let neg=s[0]==="-";if(neg)s=s.slice(1);let [a,b=""]=s.split(".");let n=BigInt(a+b),d=10n**BigInt(b.length);return neg?[-ce(n*Q,d),-fl(n*Q,d)]:[fl(n*Q,d),ce(n*Q,d)];}
function I(s){return bi(s);}
const Z=[0n,0n],ONE=[Q,Q],TWO=[2n*Q,2n*Q];
function add(a,b){return[a[0]+b[0],a[1]+b[1]];}
function neg(a){return[-a[1],-a[0]];}
function sub(a,b){return add(a,neg(b));}
function mul(a,b){let p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];let lo=p.reduce((x,y)=>x<y?x:y),hi=p.reduce((x,y)=>x>y?x:y);return[fl(lo,Q),ce(hi,Q)];}
function div(a,b){if(b[0]<=0n&&b[1]>=0n)throw Error("zero denominator "+String(b));let p=[[a[0]*Q,b[0]],[a[0]*Q,b[1]],[a[1]*Q,b[0]],[a[1]*Q,b[1]]];return[p.map(([x,y])=>fl(x,y)).reduce((x,y)=>x<y?x:y),p.map(([x,y])=>ce(x,y)).reduce((x,y)=>x>y?x:y)];}
function sq(a){let lo=a[0]<=0n&&a[1]>=0n?0n:(a[0]*a[0]<a[1]*a[1]?a[0]*a[0]:a[1]*a[1]);let hi=a[0]*a[0]>a[1]*a[1]?a[0]*a[0]:a[1]*a[1];return[fl(lo,Q),ce(hi,Q)];}
function pow(a,n){let r=ONE;while(n){if(n&1)r=mul(r,a);n>>=1;if(n)a=mul(a,a);}return r;}
function isqrt(n){if(n<0n)throw Error("sqrt negative");if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
function sqrt(a){if(a[0]<0n)throw Error("sqrt negative interval "+String(a));let lo=isqrt(a[0]*Q),hi=isqrt(a[1]*Q);if(hi*hi<a[1]*Q)hi++;return[lo,hi];}
function hull(xs){return[xs.map(x=>x[0]).reduce((x,y)=>x<y?x:y),xs.map(x=>x[1]).reduce((x,y)=>x>y?x:y)];}
function intersect(a,b){let lo=a[0]>b[0]?a[0]:b[0],hi=a[1]<b[1]?a[1]:b[1];return lo<=hi?[lo,hi]:null;}
function expPt(n){if(n<0n)return div(ONE,expPt(-n));let v=div([n,n],I(16));if(v[1]>=Q/2n)throw Error("exponential series range");let term=ONE,sum=ONE;for(let j=1;j<=56;j++){term=div(mul(term,v),I(j));sum=add(sum,term);}let next=div(mul(term,v),I(57));let tail=div(next,sub(ONE,div(v,I(58))));sum=[sum[0],sum[1]+tail[1]];for(let j=0;j<4;j++)sum=sq(sum);return sum;}
function exp(a){return[expPt(a[0])[0],expPt(a[1])[1]];}
function tanh(a){function at(n){let e=expPt(2n*n);return div(sub(e,ONE),add(e,ONE));}return[at(a[0])[0],at(a[1])[1]];}
function logPt(n){if(n<Q||n>2n*Q)throw Error("log point outside [1,2]");let z=div([n-Q,n-Q],[n+Q,n+Q]),z2=sq(z),term=z,sum=z;for(let j=1;j<48;j++){term=mul(term,z2);sum=add(sum,div(term,I(2*j+1)));}let tail=div(mul(term,z2),mul(I(97),sub(ONE,z2)));return[2n*sum[0],2n*(sum[1]+tail[1])];}
function log(a){return[logPt(a[0])[0],logPt(a[1])[1]];}
function J(a,d=Z,dd=Z){return[a,d,dd];}
function jadd(a,b){return a.map((x,i)=>add(x,b[i]));}
function jneg(a){return a.map(neg);}
function jsub(a,b){return jadd(a,jneg(b));}
function jmul(a,b){return[mul(a[0],b[0]),add(mul(a[1],b[0]),mul(a[0],b[1])),add(add(mul(a[2],b[0]),mul(TWO,mul(a[1],b[1]))),mul(a[0],b[2]))];}
function jsqrt(a){let s=sqrt(a[0]),d=div(a[1],mul(TWO,s));return[s,d,div(sub(a[2],mul(TWO,sq(d))),mul(TWO,s))];}
function jinv(a){let r=div(ONE,a[0]);return[r,neg(mul(a[1],sq(r))),sub(mul(TWO,mul(sq(a[1]),pow(r,3))),mul(a[2],sq(r)))];}
function jdiv(a,b){return jmul(a,jinv(b));}
function clip(x,edge){let e=I(edge),half=add(e,I(".01")),end=add(e,I(".02"));let out=[];
 let p=intersect(x,[0n,e[1]]);if(p)out.push([p,ONE,Z]);
 p=intersect(x,[e[0],half[1]]);if(p){let v=div(sub(p,e),I(".01"));v=intersect(v,[0n,Q]);let S=mul(sq(v),sub(I(3),mul(TWO,v))),P=mul(pow(v,3),sub(ONE,div(v,TWO)));out.push([add(e,mul(I(".02"),sub(div(v,TWO),mul(I(".75"),P)))),sub(ONE,mul(I("1.5"),S)),neg(mul(I(900),mul(v,sub(ONE,v))))]);}
 p=intersect(x,[half[0],end[1]]);if(p){let v=div(sub(p,half),I(".01"));v=intersect(v,[0n,Q]);let S=mul(sq(v),sub(I(3),mul(TWO,v))),P=mul(pow(v,3),sub(ONE,div(v,TWO)));out.push([add(e,mul(I(".02"),add(sub(I(".125"),mul(I(".25"),v)),mul(I(".25"),P)))),neg(mul(I(".5"),sub(ONE,S))),mul(I(300),mul(v,sub(ONE,v)))]);}
 p=intersect(x,[end[0],100n*Q]);if(p)out.push([e,Z,Z]);if(!out.length)throw Error("clip no segment");return[0,1,2].map(i=>hull(out.map(v=>v[i])));
}
function generator(x,edge,rate,alpha){let [f,fp,fpp]=clip(x,edge),k=I(rate),al=I(alpha),T=tanh(mul(k,f)),S=sub(ONE,sq(T));return[mul(al,T),mul(mul(al,k),mul(fp,S)),mul(mul(al,k),mul(S,sub(fpp,mul(mul(TWO,k),mul(sq(fp),T)))))];}
function chain(g,x){return[g[0],mul(g[1],x[1]),add(mul(g[2],sq(x[1])),mul(g[1],x[2]))];}
function norm(a){return sqrt(a.map(sq).reduce(add,Z));}
function cross(a,b){return[sub(mul(a[1],b[2]),mul(a[2],b[1])),sub(mul(a[2],b[0]),mul(a[0],b[2])),sub(mul(a[0],b[1]),mul(a[1],b[0]))];}
function rim(t,fan){let tm=pow(t,128),den=add(ONE,tm),r=exp(neg(div(log(den),I(128)))),B=div(pow(t,127),den),Bp=div(mul(pow(t,126),sub(I(127),tm)),sq(den));let rj=J(r,neg(mul(r,B)),mul(r,sub(sq(B),Bp))),tr=jmul(J(t,ONE,Z),rj);let x=fan===0?jmul(J(I("3.3")),rj):jmul(J(I("3.3")),tr),y=fan===0?tr:rj;
 let p=chain(generator(x[0],"3.2",".99","1"),x);
 let qt=generator(y[0],".85",".3","1"),q=chain(qt.map(a=>div(a,I(75))),y);
 let aa=jsqrt(jsub(J(ONE),jmul(p,p))),bb=jsqrt(jsub(J(ONE),jmul(q,q))),W=jsqrt(jsub(J(ONE),jmul(jmul(p,p),jmul(q,q))));
 let N=[jdiv(jmul(p,bb),W),jdiv(jmul(aa,q),W),jneg(jdiv(jmul(aa,bb),W))];
 let F1=[mul(aa[0],x[1]),mul(bb[0],y[1]),add(mul(p[0],x[1]),mul(q[0],y[1]))];
 let F2=[add(mul(aa[1],x[1]),mul(aa[0],x[2])),add(mul(bb[1],y[1]),mul(bb[0],y[2])),add(add(mul(p[1],x[1]),mul(p[0],x[2])),add(mul(q[1],y[1]),mul(q[0],y[2])))];
 const R=I("1.00500001");let a1=F1.map((v,i)=>sub(v,mul(R,N[i][1]))),a2=F2.map((v,i)=>sub(v,mul(R,N[i][2]))),V=norm(a1),M=norm(a2),C=norm(cross(a1,a2));return{V,M,C,x,y};
}
function asFloat(a){return a.map(x=>Number(x)/Number(Q));}
function knot(block,i){return block===0?div(mul(I(".93"),I(i)),I(256)):block===1?add(I(".93"),div(mul(I(".06"),I(i)),I(128))):add(I(".99"),div(mul(I(".01"),I(i)),I(64)));}
function piece(fan,block,index,nsub=8){let lo=knot(block,index)[0],hi=knot(block,index+1)[1];lo=lo<0n?0n:lo;hi=hi>Q?Q:hi;let h=[hi-lo,hi-lo],vmax=0n,mmax=0n,kmax=0n,vmin=null;for(let j=0;j<nsub;j++){let a=lo+fl((hi-lo)*BigInt(j),BigInt(nsub)),b=lo+ce((hi-lo)*BigInt(j+1),BigInt(nsub));let o=rim([a,b],fan);if(o.V[0]<=0n)throw Error("regularity unresolved "+[fan,block,index,j]);vmax=vmax>o.V[1]?vmax:o.V[1];mmax=mmax>o.M[1]?mmax:o.M[1];vmin=vmin===null||o.V[0]<vmin?o.V[0]:vmin;let k=div(o.C,pow(o.V,3));kmax=kmax>k[1]?kmax:k[1];}
 let length=mul([vmax,vmax],h),elinear=div(mul([mmax,mmax],sq(h)),I(8)),earc=div(mul([kmax,kmax],sq(length)),I(8)),e0=elinear[1]<earc[1]?elinear[1]:earc[1];
 // Add the actual auxiliary-normal displacement 1e-8 and a separate 1e-10 node error budget.
 let e=add([e0,e0],I(".0000000101")),actualChord=add(length,I(".0000000002")),eps=add(add(mul(I("2.3071"),e),add(sq(e),div(sq(actualChord),I(8)))),I(".000000000001"));
 return {fan,block,index,nsub,t:asFloat([lo,hi]),speed_upper:Number(vmax)/Number(Q),speed_lower:Number(vmin)/Number(Q),curvature_upper:Number(kmax)/Number(Q),second_upper:Number(mmax)/Number(Q),length_upper:asFloat(length)[1],linear_error:asFloat(elinear)[1],arc_error:asFloat(earc)[1],error:asFloat(e)[1],epsilon:asFloat(eps)[1],epsilon_fixed_upper:eps[1].toString(),error_fixed_upper:e[1].toString(),actual_chord_fixed_upper:actualChord[1].toString(),speed_fixed_lower:vmin.toString()};
}
function cylinderBound(){let radius=I(".14499999"),angle=div(I(44),I(7168)),length=mul(radius,angle),e=add(div(mul(radius,sq(angle)),I(8)),I(".0000000101")),chord=add(length,I(".0000000002")),epsilon=add(add(mul(I("2.3071"),e),add(sq(e),div(sq(chord),I(8)))),I(".000000000001"));return {angle_upper:asFloat(angle)[1],error:asFloat(e)[1],epsilon:asFloat(epsilon)[1],epsilon_fixed_upper:epsilon[1].toString()};}


const fs=await import("node:fs");
const crypto=await import("node:crypto");
const args=process.argv.slice(2),configPath=args[args.indexOf("--config")+1],outPath=args[args.indexOf("--out")+1];
if(!configPath||!outPath)throw Error("expected --config and --out");
const cfg=JSON.parse(fs.readFileSync(configPath,"utf8"));
if(cfg.precision_bits!==104||cfg.subcells_per_segment!==8||cfg.node_position_error!=="0.0000000001"||cfg.squared_weight_error!=="0.000000000001")throw Error("input differs from the certified kernel");
const start=process.hrtime.bigint(),records=[];
for(let fan=0;fan<2;fan++)for(let block=0;block<3;block++)for(let i=0;i<[256,128,64][block];i++)records.push(piece(fan,block,i,8));
if(records.length!==896)throw Error("coverage count");
const gate=I(".00001839")[0];
for(const r of records)if(BigInt(r.epsilon_fixed_upper)>=gate||BigInt(r.speed_fixed_lower)<=0n)throw Error("unproved interval "+JSON.stringify(r));
const worst=records.reduce((a,b)=>BigInt(a.epsilon_fixed_upper)>BigInt(b.epsilon_fixed_upper)?a:b),cyl=cylinderBound();
if(BigInt(cyl.epsilon_fixed_upper)>=I(".0000017")[0])throw Error("cylinder budget");
fs.mkdirSync(outPath,{recursive:true});
const exactSource=fs.readFileSync(new URL(import.meta.url));
const summary={basic_segments:records.length,all_disk_segments_by_rigid_reflections:7168,cylinder_rim_segments:2048,subcells_per_segment:8,precision_bits:104,node_position_error_budget:cfg.node_position_error,squared_weight_error_budget:cfg.squared_weight_error,auxiliary_normal_displacement:"0.00000001",active_dual_coefficient:"2.3071",strict_disk_gate:"0.00001839",strict_cylinder_gate:"0.0000017",worst,cylinder:cyl,minimum_certified_speed:Math.min(...records.map(r=>r.speed_lower)),seconds:Number(process.hrtime.bigint()-start)/1e9,source_sha256:crypto.createHash("sha256").update(exactSource).digest("hex"),scope:"All continuous analytic rim segments at lambda=1; conditional only on the explicitly stated position and squared-weight errors of the actual stored endpoint sites. No complete time-family or shared-metric claim."};
fs.writeFileSync(outPath+"/all-directed-rim-segment-bounds.json",JSON.stringify({fixed_denominator:Q.toString(),records},null,2));
fs.writeFileSync(outPath+"/summary.json",JSON.stringify(summary,null,2));
console.log("DIRECTED_ENTIRE_HARD_RIM_RESULT "+JSON.stringify(summary));
