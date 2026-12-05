// Validate continuous physical rim/collar comparisons for the R399 disk.
const fs=require("node:fs"), crypto=require("node:crypto"), vm=require("node:vm"), path=require("node:path");
const metricSource=fs.readFileSync(path.join(__dirname,"../../results/R395-positive-cap-budget.mjs"),"utf8");
const metricBlob=crypto.createHash("sha1").update("blob "+Buffer.byteLength(metricSource)+"\0").update(metricSource).digest("hex");
if(metricBlob!=="0edd08b166f11c1ee3f9fd46330f34ccd1aa4d5f")throw Error("Wrong R395 source");
const {S,interval,rational,range,lower,upper,sub,add,mul,div,neg,square,radical,minimum,maximum,absMax,rootMetric,profile,floorK,lead,blend,end0,tailWidth,peak,width,cutoffJet,productJet,expNegative,requireBound}=vm.runInNewContext(metricSource.slice(0,metricSource.indexOf("function report("))+"({S,interval,rational,range,lower,upper,sub,add,mul,div,neg,square,radical,minimum,maximum,absMax,rootMetric,profile,floorK,lead,blend,end0,tailWidth,peak,width,cutoffJet,productJet,expNegative,requireBound})");

// Centered bivariate polynomials, in the local radial variable t in [-1,1]
// and the unit Laurent variable z=exp(2i theta). For odd data store i*B,
// whose Laurent coefficients are real and antisymmetric.
const precision=82n, unit=1n<<precision, oneBit=1/unitNumber();
function unitNumber(){return Number(unit);}
const bias=1n<<255n, block=2n*bias, mask=block-1n, blockBits=256n;
const ab=n=>n<0n?-n:n;
function exactFloat(x){
 if(!Number.isFinite(x))throw Error("Nonfinite trial datum");
 const d=new DataView(new ArrayBuffer(8));d.setFloat64(0,x);let bits=d.getBigUint64(0);
 const sign=bits>>63n?-1n:1n, exp=Number((bits>>52n)&2047n), mant=bits&((1n<<52n)-1n);
 const fac=exp?mant+(1n<<52n):mant, pow=BigInt(exp?exp-1075:-1074)+precision;
 return sign*(pow>=0n?fac<<pow:fac>>-pow);
}
function fixedScalar(v,err=0){return poly(0,[[exactFloat(v)]],err+oneBit);}
function poly(m,r,err=0){
 let norm=r.reduce((s,row)=>row.reduce((t,b)=>t+ab(b),s),0n);
 return {m,r,err,norm:Number(norm)/Number(unit)*(1+1e-13)+1e-29, normInt:norm};
}
function addPoly(x,y,mult=1n){const m=Math.max(x.m,y.m), n=Math.max(x.r.length,y.r.length),r=[];
 for(let i=0;i<n;i++){let a=new Array(2*m+1).fill(0n);for(const [p,v] of [[x,1n],[y,mult]])if(i<p.r.length)
 for(let k=-p.m;k<=p.m;k++)a[k+m]+=v*p.r[i][k+p.m];r.push(a);}
 return poly(m,r,(x.err+Number(ab(mult))*y.err)*(1+1e-13)+1e-29);
}
function encode(x,stride){const words=[],size=stride*x.r.length;let t=0n;
 for(const r of x.r)for(let k=0;k<stride;k++){const v=(k<r.length?r[k]:0n)+t,d=v&mask;t=(v-d)>>blockBits;words.push(d.toString(16).padStart(64,"0"));}
 let packed=BigInt("0x"+words.reverse().join(""));return t<0n?packed-(1n<<BigInt(256*size)):packed;
}
function prod(x,y){if(x.normInt*y.normInt>=bias)throw Error("Kronecker slot bound");
 const m=x.m+y.m,n=x.r.length+y.r.length-1,stride=2*m+1,r=[];
 if(x.m===0||y.m===0){
  let p=x.m===0?x:y,q=x.m===0?y:x;
  for(let i=0;i<n;i++){let low=Math.max(0,i-(q.r.length-1)),hi=Math.min(i,p.r.length-1),row=[];
   for(let k=0;k<stride;k++){let b=0n;for(let j=low;j<=hi;j++)b+=p.r[j][0]*q.r[i-j][k];row.push(b>>precision);}r.push(row);}
 }else{
 const z=encode(x,stride)*encode(y,stride),size=n*stride,hex=BigInt.asUintN(size*256,z).toString(16).padStart(size*64,"0");
 let t=0n,at=hex.length;for(let i=0;i<n;i++){const row=[];for(let k=0;k<stride;k++){
  const v=BigInt("0x"+hex.slice(at-64,at))+t;at-=64;const c=v>=bias?v-block:v;t=v>=bias?1n:0n;row.push(c>>precision);}r.push(row);}
 }
 return poly(m,r,(x.norm*y.err+y.norm*x.err+x.err*y.err+n*stride*oneBit)*(1+1e-13)+1e-29);
}
function scaled(x,k){return prod(x,fixedScalar(k));}
function sum(...terms){return terms.reduce((x,y)=>addPoly(x,y));}
function minus(x,y){return addPoly(x,y,-1n);}

const I0=interval(0);
function fi(x){const z=exactFloat(x);return range(rational(z-1n,unit),rational(z+1n,unit));}
function pack(rows,m){let errUnits=0n;const out=[];
 for(const row of rows){const z=[];for(const pair of row){const low=pair[0],hi=pair[1],v=(low+hi)*unit/(2n*S);
  const radius=(maximum(ab(low*unit-v*S),ab(hi*unit-v*S))+S-1n)/S;
  errUnits+=radius;z.push(v);}out.push(z);}
 return poly(m,out,Number(errUnits)/Number(unit)*(1+1e-13)+1e-29);
}
function jet(y0,y1,d0,d1,dd0,dd1,h){const a0=y0,a1=mul(h,d0),a2=div(mul(square(h),dd0),2);
 const e=sub(sub(sub(y1,a0),a1),a2),e1=sub(sub(mul(h,d1),a1),mul(2,a2)),e2=sub(mul(square(h),dd1),mul(2,a2));
 return [a0,a1,a2,add(sub(mul(10,e),mul(4,e1)),div(e2,2)),sub(add(mul(-15,e),mul(7,e1)),e2),add(sub(mul(6,e),mul(3,e1)),div(e2,2))];}
function shortjet(y0,y1,d0,d1,h){const a1=mul(h,d0),b1=mul(h,d1),d=sub(y1,y0);return [y0,a1,sub(mul(3,d),add(mul(2,a1),b1)),sub(add(a1,b1),mul(2,d))];}
function di(coeff,h){return coeff.slice(1).map((v,k)=>div(mul(k+1,v),h));}
function shifted(co,alpha,beta){let v=[co.at(-1)];for(let i=co.length-2;i>=0;i--){let n=[co[i],...v.map(x=>mul(beta,x))];for(let j=0;j<v.length;j++)n[j]=add(n[j],mul(alpha,v[j]));v=n;}return v;}
function onSegment(n0,n1,rootAdjust){const left=fi(n0.y),right=fi(n1.y),h=sub(right,left);
 const js=n0.u.map((x,j)=>jet(rootAdjust?rootAdjust[j]:fi(x),fi(n1.u[j]),fi(n0.uy[j]),fi(n1.uy[j]),fi(n0.uyy[j]),fi(n1.uyy[j]),h));
 const mean=shortjet(fi(n0.mean),fi(n1.mean),fi(n0.mean_y),fi(n1.mean_y),h);
 return {left,h,js,djs:js.map(z=>di(z,h)),ddjs:js.map(z=>di(di(z,h),h)),mean,dmean:di(mean,h)};
}
function angular(rs,kind){let m=rs.length,deg=rs[0].length-1,out=[];
 for(let k=0;k<=deg;k++){let row=new Array(2*m+1).fill(I0);for(let j=1;j<=m;j++){
 let v=rs[j-1][k],p=kind==="sin"?mul(-j,v):kind==="cos2"?mul(-2*j*j,v):div(v,2);
 row[m+j]=p;row[m-j]=kind==="sin"?neg(p):p;}out.push(row);}return pack(out,m);}
function section(segment,y0,y1){const c=div(add(y0,y1),2),rad=div(sub(y1,y0),2),alpha=div(sub(c,segment.left),segment.h),beta=div(rad,segment.h);
 const shift=x=>shifted(x,alpha,beta),U=segment.js.map(shift),Uy=segment.djs.map(shift),Uyy=segment.ddjs.map(shift);
 return {U:angular(U,"cos"), Uy:angular(Uy,"cos"), Uyy:angular(Uyy,"cos"),IB:angular(U,"sin"),IBy:angular(Uy,"sin"),Bt:angular(U,"cos2"),
 mean:pack(shift(segment.mean).map(x=>[x]),0),mean_y:pack(shift(segment.dmean).map(x=>[x]),0)};
}

function bothSignedFields(f,mt,w,wy){
 const {U,Uy,Uyy,IB,IBy,Bt,mean,mean_y}=f,{a,v,K,Kp}=mt;
 const A=sum(mean,scaled(prod(v,U),2),prod(a,Uy));
 const Ay=sum(mean_y,scaled(prod(prod(a,K),U),-2),scaled(prod(v,Uy),3),prod(a,Uyy));
 const p=minus(K,prod(IB,IB)),py=minus(Kp,scaled(prod(IB,IBy),2));
 const pDer=sum(prod(v,p),prod(a,py)),ap=prod(a,p),va=prod(v,A),A2=prod(A,A),w2=prod(w,w);
 const zero=minus(minus(prod(A,pDer),prod(ap,Ay)),prod(A2,sum(Bt,va)));
 const first=minus(minus(prod(w,pDer),prod(ap,wy)),prod(prod(w,A),sum(scaled(Bt,2),scaled(va,3))));
 const even=minus(zero,prod(w2,sum(Bt,scaled(va,3))));
 const odd=minus(first,prod(prod(v,w),w2));
 return {A,plus:sum(odd,even),negativeMinus:minus(odd,even)};
}

const trueAmp=range(interval("3.366704016"),interval("3.366704017")),tauPole=interval("1.05930");
function metricProfile(y){return y[0]>=tauPole[1]?[floorK,I0,I0]:profile(y)(trueAmp);}
function buildTable(){
 const f=sub(rational(2,3),rational('993993685275221','10000000000000000000'));
 let [a,v]=rootMetric(f);const table=[],N=20000,h=rational(1,N),h2=div(square(h),2),h3=div(mul(square(h),h),6);
 for(let i=0;i<=30200;i++){if(i%10===0)table.push([a,v]);if(i===30200)break;
  const y=rational(i,N),yw=range(y,rational(i+1,N)),[K,Kp,Kpp]=metricProfile(yw),[k,kp]=metricProfile(y),
  aw=add(a,mul(h,range(-2,2))),vw=add(v,mul(h,range(-8,8)));
  requireBound(absMax(aw)<2n*S&&absMax(vw)<2n*S&&absMax(mul(K,aw))<8n*S,"metric state "+i);
  const d3=neg(add(mul(Kp,aw),mul(K,vw))),d4=neg(add(add(mul(Kpp,aw),mul(2,mul(Kp,vw))),neg(mul(square(K),aw))));
  const na=add(add(a,mul(h,v)),add(neg(mul(h2,mul(k,a))),mul(h3,d3)));
  v=add(sub(v,mul(h,mul(k,a))),add(neg(mul(h2,add(mul(kp,a),mul(k,v)))),mul(h3,d4)));a=na;
 }return table;
}
function rawThird(y){if(y[0]>=tauPole[1])return I0;
 function cutoff(s,w){const j=cutoffJet(y,s,w);if(y[1]<s[0]||y[0]>add(s,w)[1])return [...j,I0];
 let t=div(sub(y,s),w),t0=[maximum(0n,t[0]),minimum(S,t[1])];const val=div(add(60,mul(360,mul(t0,sub(t0,1)))),mul(square(w),w));
 return [...j,y[0]<s[0]||y[1]>add(s,w)[1]?[minimum(0n,val[0]),maximum(0n,val[1])]:val];}
 const diff=(b,c)=>b.map((v,i)=>sub(v,c[i])), sumj=(b,c)=>b.map((v,i)=>add(v,c[i])), fm=(b,c)=>[...productJet(b,c),add(add(mul(b[3],c[0]),mul(3,mul(b[2],c[1]))),add(mul(3,mul(b[1],c[2])),mul(b[0],c[3])))];
 const W=cutoff(lead,blend),E=diff([interval(1),I0,I0,I0],cutoff(end0,tailWidth)),
 u=div(sub(y,peak),width),us=square(u),g=expNegative(us),
 G=[g,div(mul(-2,mul(u,g)),width),div(mul(sub(mul(4,us),2),g),square(width)),div(mul(mul(sub(12,mul(8,us)),u),g),mul(width,square(width)))],
 P=[mul(y,add(rational(67,10),mul(y,add(4,mul(90,y))))),add(rational(67,10),mul(y,add(8,mul(270,y)))),add(8,mul(540,y)),interval(540)];
 const branch=sumj([floorK,I0,I0,I0],fm(E,G).map(v=>mul(v,trueAmp)));
 return sumj(P,fm(W,diff(branch,P)))[3];
}
function metricLocal(table,y0,y1){const yc=div(add(y0,y1),2),h=div(sub(y1,y0),2),
 j=Math.max(0,Math.floor(Number(yc[0])/Number(S)*2000)),yy=rational(j,2000),d=sub(yc,yy),
 hull=[minimum(y0[0],yy[0]),maximum(y1[1],yy[1])],gap=absMax(sub(hull,yy)),[aa,vv]=table[j];
 const aw=add(aa,[-2n*gap,2n*gap]),vw=add(vv,[-8n*gap,8n*gap]);
 const [k,kp]=metricProfile(yy),[kw,kpw,kppw]=metricProfile(hull),[kc,kpc,kppc]=metricProfile(yc);
 const d3=neg(add(mul(kpw,aw),mul(kw,vw))),d4=neg(add(add(mul(kppw,aw),mul(2,mul(kpw,vw))),neg(mul(square(kw),aw))));
 const radial=z=>pack(z.map(v=>[v]),0),a=radial(shifted([aa,vv,neg(div(mul(k,aa),2)),div(d3,6)],d,h)),
 v=radial(shifted([vv,neg(mul(k,aa)),neg(div(add(mul(kp,aa),mul(k,vv)),2)),div(d4,6)],d,h));
 const K=radial([kc,mul(kpc,h),div(mul(metricProfile([y0[0],y1[1]])[2],square(h)),2)]);
 const Kp=radial([kpc,mul(kppc,h),div(mul(rawThird([y0[0],y1[1]]),square(h)),2)]);
 Kp.err+=1.000001e-8;return {a,v,K,Kp};
}

function buildTrig(N){function atan(k){const x=rational(1,k),sq=square(x);let term=x,value=I0;for(let i=0;i<35;i++){value=add(value,div(term,2*i+1));term=neg(mul(term,sq));}const er=absMax(div(term,71));return add(value,[-er,er]);}
 const pi=sub(mul(16,atan(5)),mul(4,atan(239)));requireBound(pi[1]<interval("3.141592653589794")[0],"pi upper");
 const co=[],si=[];
 for(let k=0;k<=2*N;k++){let z=k%(2*N),quadr=Math.floor(2*z/N),j=z-quadr*N/2;
 const x=mul(pi,rational(j,N)),x2=square(x);let a=interval(1),b=x,cs=a,sn=b;
 for(let l=1;l<=24;l++){a=neg(div(mul(a,x2),2*l*(2*l-1)));b=neg(div(mul(b,x2),2*l*(2*l+1)));cs=add(cs,a);sn=add(sn,b);}
 const pair=[cs,sn],sel=quadr%2?1:0,c=pair[sel],s=pair[1-sel];co[k]=(quadr===1||quadr===2?-1:1)*Number(c[0]+c[1])/Number(2n*S);
 si[k]=(quadr>=2?-1:1)*Number(s[0]+s[1])/Number(2n*S); }return {N,co,si};}
function boundPoly(p,sg,tab){
 const m=p.m,cc=p.r[0],nv=n=>Number(n)/Number(unit);let tail=0,nom=0,d2=0,d3=0;
 for(let j=1;j<p.r.length;j++)for(let v of p.r[j])tail+=Math.abs(nv(v));
 const coeff=[sg*nv(cc[m])];nom=Math.abs(coeff[0]);for(let j=1;j<=m;j++){const v=sg*nv(cc[m+j]+cc[m-j]);coeff.push(v);nom+=Math.abs(v);d2+=4*j*j*Math.abs(v);d3+=8*j*j*j*Math.abs(v);}
 const cap=p.err+tail*(1+2e-11)+5e-13*(1+nom);if(coeff[0]-(nom-Math.abs(coeff[0]))>cap)return coeff[0]-(nom-Math.abs(coeff[0]))-cap;
 const {N,si,co}=tab,rad=3.141592653589794/(4*N),last=N;let least=Infinity;
 for(let k=0;k<=last;k++){let v=coeff[0],vd=0,vdd=0,idx=0;for(let j=1;j<=m;j++){idx+=k;if(idx>=2*N)idx-=2*N;v+=coeff[j]*co[idx];vd-=2*j*coeff[j]*si[idx];vdd-=4*j*j*coeff[j]*co[idx];}
 const bound=v-Math.abs(vd)*rad-Math.abs(vdd)*rad**2/2-d3*(1+2e-11)*rad**3/6-cap-2e-11*(1+nom);
 least=Math.min(least,bound);}
 return least;
}

function polarPotential(a,kValue){
 const k=fi(kValue),rad=radical(40,2n),kp=pack([[k]],0),k2=prod(kp,kp),rho=prod(prod(a,a),pack([[rational(1,40)]],0));
 const e=poly(1,[[-unit/4n,unit/2n,-unit/4n]]),x=prod(rho,e),pa=prod(k2,x);
 function bin(z,half){let out=fixedScalar(1),term=out,coef=interval(1);
  for(let n=1;n<=7;n++){term=prod(term,z);coef=mul(coef,div(add(n-1,half),n));out=sum(out,prod(term,pack([[coef]],0)));}
  // Both ordinary binomial coefficient sequences have absolute value <= 1.
  if(z.norm+z.err>.011)throw Error("polar series radius");out.err+=2e-15;return out;}
 const rv=Number(rho.r[0][0])/Number(unit),rw=rho.err+rho.r.slice(1).reduce((x,row)=>x+Number(ab(row[0]))/Number(unit),0)+2e-14;
 const rt=radical(sub(1,range(fi(rv-rw),fi(rv+rw))),2n),
 y=prod(pack([[rt]],0),prod(bin(pa,rational(-1,2)),bin(x,rational(1,2))));
 return prod(pack([[div(rad,k)]],0),minus(y,fixedScalar(1)));
}
function avg(p){let sum=I0;for(let j=0;j<p.r.length;j+=2){if(p.r[j].length!==1)throw Error("not a radial integral");sum=add(sum,rational(p.r[j][0],unit*BigInt(j+1)));}
 const err=fi(p.err+1e-14);return add(sum,[-err[1],err[1]]);}
function polarCross(data,table,tab,lookup,segCache,start,end){
 const weights=data.weights,nn=data.nodes,lines=[start,end].map(j=>{const y=weights[j][0],i=lookup(y),z=fi(y),f=section(onSegment(nn[i],nn[i+1],null),z,z),
 mt=metricLocal(table,z,z),tail=polarPotential(mt.a,data.k),disc=minus(prod(prod(mt.a,mt.a),f.U),tail);
 return [boundPoly(disc,1,tab),-boundPoly(disc,-1,tab)];});
 let meanGain=I0,wGain=I0;
 for(let j=start;j<end;j++){const y0=weights[j][0],y1=weights[j+1][0];
 // Split at every exact Hermite knot, including a possible one within roundoff of a weight knot.
 const ii=lookup(y0),mid=[y0];for(let i=ii+1;i<nn.length&&nn[i].y<y1;i++)mid.push(nn[i].y);mid.push(y1);
 for(let k=0;k<mid.length-1;k++){const l=fi(mid[k]),r=fi(mid[k+1]),yc=div(add(l,r),2),hr=div(sub(r,l),2),i=lookup((mid[k]+mid[k+1])/2);
 const n0=nn[i],n1=nn[i+1],l0=fi(n0.y),hh=sub(fi(n1.y),l0),co=shortjet(fi(n0.mean),fi(n1.mean),fi(n0.mean_y),fi(n1.mean_y),hh);
 const mean=pack(shifted(co,div(sub(yc,l0),hh),div(hr,hh)).map(x=>[x]),0),mt=metricLocal(table,l,r),
 ws=div(sub(fi(weights[j+1][1]),fi(weights[j][1])),sub(fi(y1),fi(y0))),
 w=pack([[add(fi(weights[j][1]),mul(ws,sub(yc,fi(y0))))],[mul(ws,hr)]],0);
 meanGain=add(meanGain,mul(sub(r,l),avg(prod(mt.a,mean))));wGain=add(wGain,mul(sub(r,l),avg(prod(mt.a,w))));
 }}
 const upperGap=add(add(meanGain,wGain),sub(fi(lines[1][0]),fi(lines[0][1]))),lowerGap=add(sub(meanGain,wGain),sub(fi(lines[1][1]),fi(lines[0][0])));
 return {start,end,upperGap:upperGap.map(String),lowerGap:lowerGap.map(String),meanGain:meanGain.map(String),wGain:wGain.map(String)};
}
function axisInterval(p,minus){const row=p.r[0];let value=0n;for(let j=0;j<row.length;j++)value+=minus&&((j-p.m)%2)?-row[j]:row[j];const e=fi(p.err+1e-15);return add(rational(value,unit),[-e[1],e[1]]);}
function rimChecks(data,table,tab,exact){const y0=fi(data.nodes[0].y),mt=metricLocal(table,y0,y0),w=fixedScalar(data.weights[0][1]),seg=onSegment(data.nodes[0],data.nodes[1],exact),
 f=section(seg,y0,y0),A=sum(f.mean,scaled(prod(mt.v,f.U),2),prod(mt.a,f.Uy)),p=minus(mt.K,prod(f.IB,f.IB)),margin=minus(prod(pack([[rational(36,10000)]],0),prod(A,minus(A,w))),prod(w,p));
const amin=boundPoly(minus(A,w),1,tab),excess=boundPoly(margin,1,tab);requireBound(amin>.10&&excess>0,"complete rim C interval");const axes=[false,true].map(m=>{const ac=axisInterval(A,m),ka=axisInterval(mt.K,m),ww=fi(data.weights[0][1]);return [div(ka,add(ac,ww))[0],div(ka,sub(ac,ww))[1]].map(String);});return {amin,excess,axes,scale:String(S)};}

function mainCap(data,process,fs,trials){const cache=process.env.METRIC_TABLE;
 let table;if(cache&&fs.existsSync(cache)){table=JSON.parse(fs.readFileSync(cache,"utf8")).map(row=>row.map(z=>z.map(BigInt)));}
 else {table=buildTable();if(cache)fs.writeFileSync(cache,JSON.stringify(table,(k,v)=>typeof v==="bigint"?String(v):v));}
 const nn=data.nodes,weights=data.weights,tab=buildTrig(512),segCache=new Map(),stats={count:0,splits:0,lo:1e100};
 if(weights.length<947||!weights.every((p,i)=>Number.isFinite(p[1])&&p[1]>0&&(i===0||p[0]>weights[i-1][0]))||!(weights[526][0]>1.05930&&weights[946][0]<1.50&&weights[0][0]===nn[0].y&&weights[0][0]<.0166))throw Error("invalid coverage");
 const rooti=fi(nn[0].y),atRoot=metricLocal(table,rooti,rooti).a,base=Number(atRoot.r[0][0])/Number(unit);
 const eb=atRoot.err+atRoot.r.slice(1).reduce((x,row)=>x+Number(ab(row[0]))/Number(unit),0)+2e-13;
 const rr=rootMetric(sub(rational(2,3),rational('993993685275221','10000000000000000000')))[0],ratio=div(square(rr),square(range(fi(base-eb),fi(base+eb))));
 const pdec=s=>{let [m,e="0"]=s.split("e"),[l,r=""]=m.split("."),shift=Number(e)-r.length,n=BigInt(l+r);return shift<0?rational(n,10n**BigInt(-shift)):rational(n*10n**BigInt(shift),1)};
 const exact=nn[0].u.map((_,k)=>k<data.mixed.length?div(mul(ratio,pdec(data.exactMixed[k])),2*(k+1)):I0);
 function lookup(y){let lo=0,hi=nn.length-1;while(hi-lo>1){let m=(lo+hi)>>1;if(nn[m].y<=y)lo=m;else hi=m;}return lo;}
 if(process.env.POLAR){const p=polarCross(data,table,tab,lookup,segCache,526,946);requireBound(BigInt(p.upperGap[0])>interval(".00004")[1]&&BigInt(p.lowerGap[1])<interval("-.00004")[0],"strict polar crossing");console.log(JSON.stringify({polar:p,rim:rimChecks(data,table,tab,exact)}));return;}
 function visit(widx,i,y0,y1,depth){if(segCache.size>3)segCache.clear();if(!segCache.has(i))segCache.set(i,onSegment(nn[i],nn[i+1],i===0?exact:null));
 const left=fi(y0),right=fi(y1),yc=div(add(left,right),2),hr=div(sub(right,left),2);
 const [wa,w0]=weights[widx],[wb,w1]=weights[widx+1],ws=div(sub(fi(w1),fi(w0)),sub(fi(wb),fi(wa))),
 w=pack([[add(fi(w0),mul(ws,sub(yc,fi(wa))))],[mul(ws,hr)]],0),wy=pack([[ws]],0);
 const f=section(segCache.get(i),left,right),mt=metricLocal(table,left,right);
 const {A,plus:fp,negativeMinus:fm}=bothSignedFields(f,mt,w,wy);const amin=boundPoly(minus(A,w),1,tab);
 const low=Math.min(boundPoly(fp,1,tab),boundPoly(fm,1,tab));
 if(amin<=0||low<=0){if(depth>=Number(process.env.MAX_DEPTH||6))throw Error(JSON.stringify({widx,i,y0,y1,depth,low,amin,fpe:fp.err,fme:fm.err, fpRadTail:fp.r.slice(1).reduce((a,q)=>a+q.reduce((b,z)=>b+Number(ab(z))/Number(unit),0),0), norm:fp.norm}));
 const mid=(y0+y1)/2;stats.splits++;visit(widx,i,y0,mid,depth+1);visit(widx,i,mid,y1,depth+1);return;}
 stats.count++;stats.lo=Math.min(stats.lo,low);
 }
 for(const j of trials){const [a]=weights[j],[b]=weights[j+1];const i=lookup(a),cuts=[a];for(let q=i+1;q<nn.length&&nn[q].y<b;q++)cuts.push(nn[q].y);cuts.push(b);
 for(let q=0;q+1<cuts.length;q++)visit(j,lookup((cuts[q]+cuts[q+1])/2),cuts[q],cuts[q+1],0);}
 console.log(JSON.stringify(stats));}
function refinedAmplitude(){
const S0=rootMetric(sub(rational(2,3),rational('993993685275221','10000000000000000000')));
const A=[interval('3.366704014'),interval('3.366704019'),range(interval('3.3665'),interval('3.3670'))];
const states=A.map(()=>S0);let h=rational(1,20000),h2=div(square(h),2),h3=div(mul(square(h),h),6);
let f=interval(0),g=interval(0);
for(let i=0;i<21186;i++){const y=rational(i,20000),ww=range(y,rational(i+1,20000)),all=profile(ww),at=profile(y);
  const Z=all(interval(0)),Z1=all(interval(1));
  const gamma=sub(Z1[0],Z[0]);
  for(let j=0;j<3;j++){const[a,v]=states[j],[K,Kp,Kpp]=all(A[j]),[k,kp]=at(A[j]);
   const aw=add(a,mul(h,range(-2,2))),vw=add(v,mul(h,range(-8,8)));
   requireBound(absMax(aw)<2n*S && absMax(vw)<2n*S && absMax(mul(K,aw))<8n*S,'a');
   const d3=neg(add(mul(Kp,aw),mul(K,vw))),d4=neg(add(add(mul(Kpp,aw),mul(2,mul(Kp,vw))),neg(mul(square(K),aw))));
   states[j]=[add(add(a,mul(h,v)),add(neg(mul(h2,mul(k,a))),mul(h3,d3))),add(sub(v,mul(h,mul(k,a))),add(neg(mul(h2,add(mul(kp,a),mul(k,v)))),mul(h3,d4)))];
   if(j===2){const fw=add(f,mul(h,range(-5,5))),gw=add(g,mul(h,range(-15,15))),force=neg(add(mul(K,fw),mul(gamma,aw)));
    requireBound(absMax(gw)<5n*S && absMax(force)<15n*S,'sensitivity');
    f=add(f,mul(h,gw));g=add(g,mul(h,force));}}
}
const e=states.slice(0,2).map(([a,v])=>add(square(v),mul(floorK,square(a))));
const [a,v]=states[2],dE=mul(2,add(mul(v,g),mul(floorK,mul(a,f))));
requireBound(e[0][1]<interval(".99999999838006")[0] && e[1][0]>interval("1.00000000169381")[1] &&
 dE[0]>interval(".78188")[1] && dE[1]<interval(".78665")[0],"energy and derivative enclosure");
const shift=mul(interval(".000000002"),interval(".78665"));
requireBound(add(e[0],shift)[1]<S && sub(e[1],shift)[0]>S,"refined amplitude signs");
return {lowEnergy:e[0].map(String),highEnergy:e[1].map(String),sensitivity:dE.map(String),scale:String(S)};
}

const raw=fs.readFileSync(process.argv[2]),data=JSON.parse(raw);console.log("trial SHA256",crypto.createHash("sha256").update(raw).digest("hex"));
if(process.argv[3]==="polar"){console.log("amplitude",JSON.stringify(refinedAmplitude()));process.env.POLAR="1";mainCap(data,process,fs,[]);}
else if(process.argv[3]==="shard"){const id=Number(process.argv[4]),total=Number(process.argv[5]);if(!Number.isInteger(id)||!Number.isInteger(total)||id<0||id>=total||total<1)throw Error("Bad shard");const ids=Array.from({length:946},(_,i)=>i).filter(i=>i%total===id);console.log("covered weight segments",id,total,ids.length);mainCap(data,process,fs,ids);}
else throw Error("Expected polar or shard ID COUNT");
