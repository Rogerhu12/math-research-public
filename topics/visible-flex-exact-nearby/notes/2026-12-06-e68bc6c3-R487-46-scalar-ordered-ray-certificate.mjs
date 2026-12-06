import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {readScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';

/* Main proof kernel. The radial units are 2^-128. Scalar polynomial domains
 * use the published dyadic reader values. The angular flow remains real.
 * The local time and angular boxes are verified before taking one signed
 * time step, so the only state passed to the next step is one dyadic bound
 * per named foot. See R493 for floating arithmetic error bounds. */
function kernel(accuracy,components=false){
const ONE=1n<<128n;
function fd(n,d){if(d<0n)return fd(-n,-d);const q=n/d;return n<0n&&n%d?q-1n:q;}
function cd(n,d){return -fd(-n,d);}
const min=(...v)=>v.reduce((a,b)=>a<b?a:b),max=(...v)=>v.reduce((a,b)=>a>b?a:b),hull=(x,y)=>[min(x[0],y[0]),max(x[1],y[1])];
const qr=(n,d=1n)=>[fd(n*ONE,d),cd(n*ONE,d)],I=x=>{if(Array.isArray(x))return x;let s=String(x),neg=s[0]==='-';if(neg)s=s.slice(1);let p=s.split('.'),ne=BigInt(p.join(''));return qr(neg?-ne:ne,10n**BigInt(p[1]?.length||0));};
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>{let p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fd(min(...p),ONE),cd(max(...p),ONE)];},div=(a,b)=>{if(b[0]<=0n&&b[1]>=0n)throw Error('zero divisor');return mul(a,[fd(ONE*ONE,b[1]),cd(ONE*ONE,b[0])]);};
const sq=a=>a[0]>=0n?mul(a,a):a[1]<=0n?mul(neg(a),neg(a)):[0n,cd(max(a[0]*a[0],a[1]*a[1]),ONE)],abs=a=>[a[0]>=0n?a[0]:a[1]<=0n?-a[1]:0n,max(-a[0],a[1])],zero=I(0),one=I(1),two=I(2),four=I(4);
const hex=s=>{const v=BigInt('0x'+s),sg=v>>63n?-1n:1n,e=Number(v>>52n&2047n),m=e?(1n<<52n)+(v&((1n<<52n)-1n)):v&((1n<<52n)-1n),p=(e||1)-1075;if(!m)return zero;return p>=0?qr(sg*m*(1n<<BigInt(p))):qr(sg*m,1n<<BigInt(-p));};
function expPos(x){if(x===0n)return one;let a=[fd(x,256n),cd(x,256n)],b=one,s=one;for(let k=1;k<=33;k++){b=div(mul(b,a),I(k));s=add(s,b);}s=[s[0],s[1]+2n*b[1]];for(let j=0;j<8;j++)s=sq(s);return s;}
function ep(x){if(x<=-96n*ONE)return [0n,1n];if(x>96n*ONE)throw Error('exp range');return x<0n?div(one,expPos(-x)):expPos(x);}
const ex=a=>[ep(a[0])[0],ep(a[1])[1]];
function isqrt(n){if(n===0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const sqrt=a=>[isqrt(a[0]*ONE),isqrt(a[1]*ONE)+1n],pt=a=>{let x=(a[0]+a[1])>>1n;return [x,x];};

function floatHex(x){const u=new DataView(new ArrayBuffer(8));u.setFloat64(0,x,false);return u.getBigUint64(0,false).toString(16).padStart(16,"0");}

function derivativeStep(y){
 const ans=[],L=ONE/32n,H=ONE-L,a=max(0n,y[0]),b=min(ONE,y[1]);
 if(a<=L)ans.push([[0n,I('.00000000000005')[1]],[0n,I('.00000000005')[1]],[I('-.000001')[0],I('.000001')[1]]]);
 if(b>=H)ans.push([[ONE-I('.00000000000005')[1],ONE],[0n,I('.00000000005')[1]],[I('-.000001')[0],I('.000001')[1]]]);
 const x=[max(L,a),min(H,b)];if(x[0]<=x[1]){
   const z=sub(one,x),Y=div(one,x),Z=div(one,z),q=sub(Y,Z),s=div(one,add(one,ex(q))),sp=mul(s,sub(one,s)),A=add(sq(Y),sq(Z)),Ap=mul(two,sub(mul(Z,sq(Z)),mul(Y,sq(Y))));
   ans.push([s,mul(sp,A),mul(sp,add(mul(sub(one,mul(two,s)),sq(A)),Ap))]);
 }
 if(!ans.length)throw Error('step argument');return ans.reduce((v,z)=>v.map((a,j)=>hull(a,z[j])));
}
function physicalMetric(data){
 const P=data.knots.map(r=>r.map(hex)),n=data.seam,T=P[n][0],south=sqrt(sub(one,sq(I('.998')))),pieces=[];
 const co=P.slice(0,n).map((p,i)=>{const W=sub(P[i+1][0],p[0]),q=sub(P[i+1][1],p[1]),b=mul(p[2],W),d1=mul(P[i+1][2],W),c=sub(sub(mul(I(3),q),mul(two,b)),d1),d=sub(add(b,d1),mul(two,q)),C=div(c,sq(W)),D=div(d,mul(W,sq(W)));return {t:p[0],a:p[1],b:p[2],c:C,d:D};});
 function pc(i,t){const {t:x,a,b,c,d}=co[i],z=sub(t,x),v=add(a,mul(z,add(b,mul(z,add(c,mul(z,d)))))),dz=add(b,mul(z,add(mul(two,c),mul(I(3),mul(z,d))))),ddz=add(mul(two,c),mul(I(6),mul(z,d)));return [v,dz,ddz];}
 function low(t){const E=ex(mul(two,t)),a=add(one,south),b=mul(sub(one,south),E),u=div(sub(a,b),add(a,b)),v=sub(sq(u),one);return [u,v,mul(two,mul(u,v))];}
 const transitions=[];
 for(let i=0;i<n;i++){
  const center=P[i][0],width=P[i][3],l=i?sub(center,width):zero,r=add(center,width),W=sub(r,l);
  const delta=i?{c:div(sub(pc(i,center)[2],pc(i-1,center)[2]),two),d:sub(co[i].d,co[i-1].d)}:null;
  const blend=t=>{
    const a=i?pc(i-1,t):low(t),z=sub(t,center);
    let D,D1,D2;
    if(delta){
      D=mul(sq(z),add(delta.c,mul(delta.d,z)));
      D1=mul(z,add(mul(two,delta.c),mul(I(3),mul(delta.d,z))));
      D2=add(mul(two,delta.c),mul(I(6),mul(delta.d,z)));
    }else{
      const c=pt(t),dz=sub(t,c),m=low(c),o=pc(0,c),e=pc(0,t);D2=sub(e[2],a[2]);const Dm=sub(o[0],m[0]),D1m=sub(o[1],m[1]);
      D=add(Dm,mul(dz,add(D1m,div(mul(dz,D2),two))));D1=add(D1m,mul(dz,D2));
    }
    const [s,d,dd]=derivativeStep(div(sub(t,l),W)),s1=div(d,W),s2=div(dd,sq(W));
    return [add(a[0],mul(s,D)),add(a[1],add(mul(s,D1),mul(s1,D))),add(a[2],add(add(mul(s,D2),mul(two,mul(s1,D1))),mul(s2,D)))];
  };
  pieces.push({l:l[0],r:r[1],f:blend});
  const end=i+1<n?sub(P[i+1][0],P[i+1][3]):T;
  pieces.push({l:r[0],r:end[1],f:t=>pc(i,t)});
 }
 function jet(I0){let out=null;for(const row of pieces){if(row.l>I0[1])break;if(row.r<I0[0])continue;
   const t=[max(I0[0],row.l),min(I0[1],row.r)],v=row.f(t);out=out?out.map((x,j)=>hull(x,v[j])):v;
 }if(!out)throw Error('outside main part');return out;}
 return {jet,pieces,T,south};
}
function logBump(t,S){
  const d=I('.717374442700289'),x=div(sub(add(t,S),I('5.482363676240343')),d),a=abs(x),edge=I('.99');
  if(a[0]>=ONE)return [zero,zero,zero,zero];
  const small=[I('-.000001')[0],I('.000001')[1]];
  if(a[0]>=edge[1])return [[0n,I('.000000000001')[1]],small,small,small];
  if(a[1]>edge[1]){
    const inner=[max(x[0],-edge[1]),min(x[1],edge[1])],vals=interior(inner);
    return vals.map((v,j)=>hull(v,j?small:[0n,I('.000000000001')[1]]));
  }
  return interior(x);
  function interior(z){
    const y=div(one,sub(one,sq(z))),h=ex(sub(one,y)),y2=sq(y),y3=mul(y,y2),y4=sq(y2),l=neg(mul(two,mul(z,y2))),ll=neg(add(mul(two,y2),mul(I(8),mul(sq(z),y3)))),lll=neg(add(mul(I(24),mul(z,y3)),mul(I(48),mul(mul(z,sq(z)),y4))));
    return [h,div(mul(h,l),d),div(mul(h,add(sq(l),ll)),sq(d)),div(mul(h,add(add(mul(l,sq(l)),mul(I(3),mul(l,ll))),lll)),mul(d,sq(d)))];
  }
}
function radialField(data,N=8192){
 const m=physicalMetric(data),cut=m.T[0],n=BigInt(N),L=ONE/n;if(L*n!==ONE)throw Error('dyadic radial mesh');const sums=[zero],baseJets=[];if(hex(data.bump[0])[0]<=cut)throw Error("positive mass bump reaches main band");
 let peak=0n,logWidth=0n;const S=[I('4.63176731631272')[0],I('4.63176731631274')[1]];
 function integral(a,b){
   if(a===b)return zero;
   if(b<a)return neg(integral(b,a));
   const x=[a,b],h=[b-a,b-a],center=[(a+b)>>1n,(a+b+1n)>>1n],u=m.jet(center)[0],u2=m.jet(x)[2];peak=max(peak,abs(u2)[1]);
   return add(mul(h,u),div(mul(mul(sq(h),h),u2),I(24)));
 }
 for(let j=0n;j*L<cut;j++){const right=min((j+1n)*L,cut);baseJets.push(m.jet([j*L,right]));if(right===(j+1n)*L)sums.push(add(sums.at(-1),integral(j*L,right)));}
 function value(t){const k=Number(t/L),base=BigInt(k)*L;
   if(t<0n||t>cut||k>=sums.length)throw Error('coordinate outside covered main chart');
   return add(sums[k],integral(base,t));
 }
 function query(l,r,lambda){if(l>r)throw Error('reversed interval');const t=[l,r],raw=m.jet(t),i0=Math.min(baseJets.length-1,Number(l/L)),i1=Math.min(baseJets.length-1,Number(r/L)),clip=(a,h)=>[max(a[0],h[0]),min(a[1],h[1])];let band=baseJets[i0];for(let j=i0+1;j<=i1;j++)band=band.map((x,k)=>hull(x,baseJets[j][k]));const jet=raw.map((x,k)=>clip(x,band[k])),mid=pt(t),cen=m.jet(mid),shift=sub(t,mid);jet[1]=clip(jet[1],add(cen[1],mul(shift,jet[2])));jet[0]=clip(jet[0],add(cen[0],mul(shift,jet[1])));const b=logBump(t,S);
   if(jet[0][0]<=0n)throw Error('base w not increasing on this interval');
   const log=[value(l)[0],value(r)[1]],wl=ex(mul(two,add(log,mul(lambda,b[0]))));logWidth=max(logWidth,value(l)[1]-value(l)[0],value(r)[1]-value(r)[0]);
   return {w2:wl,u:add(jet[0],mul(lambda,b[1])),k:neg(add(jet[1],mul(lambda,b[2]))),kp:neg(add(jet[2],mul(lambda,b[3])))};
 }
 return {m,S,query,value,cut,stats:()=>({nodes:sums.length,maxBaseSecondDerivative:Number(peak)/2**128,maximumLogWidth:Number(logWidth)/2**128,endpointLog:value(cut).map(x=>Number(x)/2**128)})};
}

const opad=(z)=>2e-15*Math.abs(z)+1e-290;
const bd=(lo,hi)=>[lo-opad(lo),hi+opad(hi)];
const aa=(x,y)=>bd(x[0]+y[0],x[1]+y[1]),nn=x=>[-x[1],-x[0]],ss=(x,y)=>aa(x,nn(y));
function mm(x,y){let a=x[0]*y[0],b=x[0]*y[1],c=x[1]*y[0],d=x[1]*y[1];return bd(Math.min(a,b,c,d),Math.max(a,b,c,d));}
const iv=x=>[x,x],sc=(x,c)=>c>=0?bd(x[0]*c,x[1]*c):bd(x[1]*c,x[0]*c);
function dd(x,y){if(y[0]<=0&&y[1]>=0)throw Error('zero numeric divisor');return mm(x,bd(1/y[1],1/y[0]));}
function square(x){let q=mm(x,x);if(x[0]<=0&&x[1]>=0)q[0]=0;return q;}
const ab=x=>Math.max(Math.abs(x[0]),Math.abs(x[1]));
function rt(x){if(x[0]<0)throw Error('negative sqrt');const lo=Math.max(0,Math.sqrt(x[0])*(1-1e-14)),hi=Math.sqrt(x[1])*(1+1e-14)+1e-150;
 if(lo&&lo*lo*(1+4e-15)>x[0]||hi*hi*(1-4e-15)<x[1])throw Error('sqrt validation failed');return [lo,hi];}
const f128=x=>bd(Number(x[0])/2**128,Number(x[1])/2**128);
function trigonometry(){
 const N=256,cache=new Map([[0,one],[N,neg(one)],[N/2,zero]]);
 const cut=i=>{const k=(i%(2*N)+2*N)%(2*N);return k>N?2*N-k:k;};
 const ci=k=>{let j=cut(k);if(j>N/2)return neg(ci(N-j));if(cache.has(j))return cache.get(j);const v=sqrt(div(add(one,ci(2*j)),two));cache.set(j,v);return v;};
 const grid=Array.from({length:2*N},(_,k)=>{const v=f128(ci(k));return (v[0]+v[1])/2;});
 return x=>{if(Math.abs(x)>10)throw Error('theta argument');const ph=3*x,j=Math.round(ph*N/Math.PI),d=ph-j*Math.PI/N,k=(j%(2*N)+2*N)%(2*N),c=grid[k],s=grid[((N/2-k)%(2*N)+2*N)%(2*N)],d2=d*d;
  if(Math.abs(d)>.0062)throw Error("trigonometric reduction range");
  const cd=1+d2*(-.5+d2*(1/24-d2/720)),sd=d*(1+d2*(-1/6+d2*(1/120-d2/5040)));
  return [c*cd-s*sd,s*cd+c*sd];};
}
// Actual decimal fractions are frozen by the integer reader. Its binary64 output is covered by a relative 64-bit enclosure.
function makePolynomials(nodes,times){
 const T=times.map(x=>hex(floatHex(x))),polys=[];
 for(let i=0;i<nodes.length-1;i++){if(times[i+1]<4.6713||times[i]>6.2311){polys.push(null);continue;}const h=sub(T[i+1],T[i]),h2=sq(h),v=[];
 for(let j=0;j<129;j++){const a=nodes[i][j].map(x=>hex(floatHex(x))),b=nodes[i+1][j].map(x=>hex(floatHex(x))),d=mul(h,a[1]),dd0=mul(h2,a[2]),D=sub(sub(sub(b[0],a[0]),d),div(dd0,two)),E=sub(sub(mul(h,b[1]),d),dd0),G=sub(mul(h2,b[2]),dd0);
  const raw=[a[0],d,div(dd0,two),add(sub(mul(I(10),D),mul(I(4),E)),div(G,two)),sub(add(mul(I(-15),D),mul(I(7),E)),G),add(sub(mul(I(6),D),mul(I(3),E)),div(G,two))];
  const fx={};let y=raw;for(let k=0;k<3;k++){fx[k]=new Float64Array(2*y.length);for(let q=0;q<y.length;q++){const w=f128(y[q]),m=(w[0]+w[1])/2;fx[k][2*q]=m;fx[k][2*q+1]=Math.max(m-w[0],w[1]-m)+opad(m);}if(k<2)y=y.slice(1).map((a,j)=>div(mul(I(j+1),a),h));}v.push(fx);
 }polys.push(v);}
 return {T,polys};
}
function scalarBand(pre,ints,Ts){
 const u=add(ints,Ts),v=[],length=pre.polys.length;
 let lo=0,hi=length;while(lo+1<hi){const m=(lo+hi)>>1;if(pre.T[m][0]<=u[0])lo=m;else hi=m;}
 for(let i=lo;i<length&&pre.T[i][0]<=u[1];i++){
  const z=[max(u[0],pre.T[i][0]),min(u[1],pre.T[i+1][1])];if(z[0]>z[1])continue;const pos=f128(div(sub(z,pre.T[i]),sub(pre.T[i+1],pre.T[i]))),x=(pos[0]+pos[1])/2,dx=Math.max(x-pos[0],pos[1]-x)+opad(x);
  const C=pre.polys[i],vals=[];
  for(let j=0;j<129;j++){
   const q=C[j],a=[];for(let k=0;k<3;k++){let m=0,d=0;const p=q[k];for(let n=p.length/2-1;n>=0;n--){const e=m*x,z=e+p[2*n],f=(Math.abs(x)+dx)*d+Math.abs(m)*dx+p[2*n+1]+2e-15*(Math.abs(e)+Math.abs(z))+1e-290;d=f*(1+1e-14);m=z;}
    a[k]=bd(m-d,m+d);}
   vals[j]=a;
  }v.push(vals);
 }
 if(!v.length)throw Error('missing scalar panel');
 const A=v[0];for(let i=1;i<v.length;i++)for(let j=0;j<129;j++)for(let k=0;k<3;k++)A[j][k]=[Math.min(A[j][k][0],v[i][j][k][0]),Math.max(A[j][k][1],v[i][j][k][1])];
 return A;
}function fieldBox(A,twist){
 const m=A.length,kind=[0,1,0,0,1,2,1,0,2],d=[0,0,1,2,1,0,2,3,1],C=new Float64Array(9*m),rad=new Float64Array(9),absSum=new Float64Array(9),radDer=new Float64Array(9),second=new Float64Array(9);
 for(let j=0;j<m;j++){const n=3*j;for(let k=0;k<9;k++){const a=A[j][kind[k]],mid=(a[0]+a[1])/2,err=Math.max(mid-a[0],a[1]-mid)+opad(mid),weight=n**d[k],sg=d[k]===1||d[k]===2?-1:1,ic=mid*weight*sg,maxc=(Math.abs(mid)+err)*weight;C[9*j+k]=ic;rad[k]+=err*weight;absSum[k]+=maxc;radDer[k]+=n*err*weight;second[k]+=n*n*maxc;}}
 return function(theta,half,need){
  const [c0,s0]=twist(theta),M=need?9:5;let co=1,si=0,v0=0,v1=0,v2=0,v3=0,v4=0,v5=0,v6=0,v7=0,v8=0,v9=0,v10=0,v11=0;
  for(let j=0;j<m;j++){const a=9*j,n=3*j;v0+=C[a]*co;v1+=C[a+1]*co;v2+=C[a+2]*si;v3+=C[a+3]*co;v4+=C[a+4]*si;
    if(need||half){v6+=C[a+6]*co;v7+=C[a+7]*si;}
    if(need){v5+=C[a+5]*co;v8+=C[a+8]*si;if(half){v9-=n*C[a+6]*si;v10+=n*C[a+7]*co;v11+=n*C[a+8]*co;}}
    const nc=co*c0-si*s0;si=si*c0+co*s0;co=nc;}
  const v=[v0,v1,v2,v3,v4,v5,v6,v7,v8],dv=[v2,v4,v3,v7,v6,v8,v9,v10,v11];
  return v.slice(0,M).map((v,k)=>{
   const eps=1e-10*(absSum[k]+1e-30)+rad[k]+half*(Math.abs(dv[k])+radDer[k]+1e-10*(385*absSum[k]+1e-30))+.5*half*half*second[k];
   return bd(v-eps*(1+1e-12),v+eps*(1+1e-12));
  });
 };
}
function makeStage(pre,radial,twist,t,lambda){
 const m=radial.query(t[0],t[1],lambda),z=fieldBox(scalarBand(pre,t,radial.S),twist);
 return {sample:z,w2:f128(m.w2),u:f128(m.u),k:f128(m.k),kp:f128(m.kp)};
}
function speedEnclosure(stage,center,radius,need){
 const {u,k,kp,w2}=stage,[v,p,va,vaa,pa,q,paa,vaaa,qa]=stage.sample(center,radius,need);
 const C=ss(aa(vaa,mm(u,p)),w2),M=ss(pa,mm(u,va)),D=ss(ss(sc(mm(v,w2),2),square(p)),square(va));
 C[1]=Math.min(C[1],(-.43917)*w2[0]);D[0]=Math.max(D[0],.62988*w2[0]);
 if(C[0]>C[1]||D[0]>D[1]||k[1]>=0)throw Error('wave domain '+JSON.stringify([C,D,k]));
 const G=rt(mm(nn(k),D)),f=dd(ss(G,M),C);
 if(!need)return f;
 const dv=aa(p,mm(f,va)),dva=aa(pa,mm(f,vaa)),dp=aa(q,mm(f,pa)),dw2=sc(mm(u,w2),2);
 const dC=ss(aa(aa(paa,mm(f,vaaa)),ss(mm(u,dp),mm(k,p))),dw2),dM=ss(aa(aa(qa,mm(f,paa)),mm(k,va)),mm(u,dva));
 const dD=sc(ss(ss(aa(mm(dw2,v),mm(w2,dv)),mm(p,dp)),mm(va,dva)),2);
 const dG=dd(nn(aa(mm(kp,D),mm(k,dD))),sc(G,2)),df=dd(ss(ss(dG,dM),mm(f,dC)),C);
 return [f,df];
}
function boundedStep(x,h,{whole,first,mid,last},dir){
 const f0=speedEnclosure(first,x,0,false),initial=Math.max(1,ab(f0)+.15);
 let B=initial,df;
 for(let it=0;it<7;it++){const v=speedEnclosure(whole,x,h*B+1e-14,true);
  if(ab(v[0])<B){df=v[1];break;}B=1.03*ab(v[0])+.02;if(!Number.isFinite(B)||B>500)throw Error('Picard width');}
 if(!df)throw Error('Picard iteration');
 const y=aa(aa(iv(x),sc(f0,.5*h)),sc(df,h*h/8)),m=(y[0]+y[1])/2,rad=Math.max(m-y[0],y[1]-m)+opad(m),fm=speedEnclosure(mid,m,rad,false),e=(df[1]-df[0])*h*h/8;
 const v=aa(iv(x),sc(fm,h)),margin=1e-14*(1+Math.abs(x))+1e-14*(1+Math.abs(h)+Math.abs(e));
 if(typeof accuracy!=="undefined" && (v[1]-v[0]+2*e+2*margin)>accuracy*h+1e-12)throw Error("local endpoint price");return dir<0?v[0]-e-margin:v[1]+e+margin;
}function enclosedRays(data,nodes,times,feet,lambdaDecimal,sg,opts={}){
 const n=opts.steps??8192,N=BigInt(n),unit=ONE/(1n<<42n),mesh=ONE/N,fr=radialField(data,8192),pre=makePolynomials(nodes,times),tw=trigonometry(),lambda=I(lambdaDecimal);
 const lowerRoot=I('.0396513')[0],a0=cd(I('.0396516')[1],unit)*unit,b0=fd(fr.cut-ONE/(1n<<27n),unit)*unit,pi=iv(Math.PI),L=bd(2*Math.PI/3-2e-15,2*Math.PI/3+2e-15);
 function endCost(a,b){
  const m=fr.query(a,b,lambda),A=scalarBand(pre,[a,b],fr.S),P=[0,0],M=[0,0];let v=0,va=0,pa=0;
  for(let i=0;i<A.length;i++){v+=ab(A[i][0]);va+=3*i*ab(A[i][0]);pa+=3*i*ab(A[i][1]);}
  const w=f128(m.w2),k=f128(m.k),u=f128(m.u),bound=((pa+ab(u)*va)+rt(iv(2*ab(k)*w[1]*v*(1+1e-12)))[1])/(.43917*w[0])*(1+1e-11);
  return Number(b-a)/2**128*bound*(1+1e-11);
 }
 const e0=endCost(lowerRoot,a0),e1=endCost(b0,fr.cut),pos=feet.map(v=>sg<0?mm(iv(v),L)[0]-e0-1e-14:mm(iv(v),L)[1]+e0+1e-14);
 if(opts.resume){if(opts.resume.sg!==sg||opts.resume.lambda!==lambdaDecimal||opts.resume.positions.length!==pos.length)throw Error("incorrect restart");for(let i=0;i<pos.length;i++)pos[i]=opts.resume.positions[i];}
 let prevH=opts.resume?BigInt(opts.resume.prevH):mesh,t=opts.resume?BigInt(opts.resume.t):a0,first=makeStage(pre,fr,tw,[t,t],lambda),steps=opts.resume?.steps??0;
 const costTick=[],stop=opts.stopAt?hex(floatHex(opts.stopAt))[0]:b0;
 while(t<b0&&t<stop){let h=min(mesh,prevH*2n,(t-lowerRoot)/4n,(fr.cut-t)/4n,b0-t),q=fd(h,unit)*unit;if(q<=0n)q=b0-t;h=q;
 let b=t+h,hal=(t+b)>>1n,whole,mid,last;
 for(let shrink=0;;shrink++){
    const vv={};whole=makeStage(pre,fr,tw,[t,b],lambda);mid=makeStage(pre,fr,tw,[hal,hal],lambda);last=makeStage(pre,fr,tw,[b,b],lambda);
    try{const H=Number(h)/2**128,newpos=pos.map(x=>boundedStep(x,H,{whole,first,mid,last},sg));for(let i=0;i<pos.length;i++)pos[i]=newpos[i];break;}
    catch(err){if(shrink>20||h<=2n*unit)throw err;h=fd(h/2n,unit)*unit;b=t+h;hal=(t+b)>>1n;}
 }
 prevH=h;t=b;first=last;steps++;if(steps%1024===0&&opts.update)opts.update(steps,Number(t)/2**128,pos[0]);
 }
 if(t===b0)for(let i=0;i<pos.length;i++)pos[i]+=sg*(e1+1e-14);
 return {positions:pos,sg,lambda:lambdaDecimal,t:String(t),prevH:String(prevH),steps,endTime:Number(t)/2**128,cutEnd:Number(b0)/2**128,e0,e1,metric:fr.stats()};
}
 function checkPi(){
   for(let j=0;j<=128;j++){const n=3*j;if(n**0!==1||n**1!==n||n**2!==n*n||n**3!==n*n*n)throw Error('integer Fourier weight');}
   const atan=d=>{let s=zero,p=BigInt(d),step=BigInt(d*d);for(let k=0;k<47;k++){const a=qr(1n,BigInt(2*k+1)*p);s=k%2?sub(s,a):add(s,a);p*=step;}const tail=qr(1n,95n*p);return [s[0]-tail[1],s[1]+tail[1]];};
   const pi=sub(mul(I(16),atan(5)),mul(I(4),atan(239))),b=abs(sub(pi,hex(floatHex(Math.PI))));
   if(b[1]>=I('.000000000000001')[0])throw Error('Machin pi verification');
   const L=div(mul(two,pi),I(3));if(L[0]<=hex(floatHex(2.094395102393193))[1]||L[1]>=hex(floatHex(2.094395102393197))[0])throw Error('sector endpoints');
 }
 checkPi();
 if(components)return {radialField,makePolynomials,trigonometry,makeStage,logBump,floatHex,hex,I,ONE,min,f128,sqrt};
 return enclosedRays;
}
export function orderedRayComponents(){return kernel(null,true);}
export function physicalRayEncloser(){return kernel(undefined);}
export async function runOrderedRayProof(side,options={}){
 if(side!=='high'&&side!=='low')throw Error('Select high or low.');
 const load=async n=>JSON.parse(await readFile(new URL('./'+n,import.meta.url),'utf8'));
 const [data,times,nodes,order]=await Promise.all([load('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),
  load('2026-12-06-e68bc6c3-R487-46-scalar-material-time.json'),readScalarNodes(),load('2026-12-06-e68bc6c3-R487-46-scalar-ordered-feet.json')]);
 const high=side==='high',p=high?-91:-55,q=high?139:84,lambda=high?'-.000103':'-.000045',sg=high?-1:1,feet=order.cases.find(c=>c.p===p&&c.q===q).feet;
 if(feet.length!==q||feet[0]!==0||feet.some((v,i)=>!Number.isInteger(v*2**42)||(i>0&&(feet[i-1]>=v||feet[q-i]!==1-v))))throw Error('exact rational ordering');
 const results=kernel(high?.000018:.000012)(data,nodes,times.tau,feet,lambda,sg,{steps:2048,...options});
 if(results.endTime!==results.cutEnd)return results;
 if(!results.positions.every(Number.isFinite))throw Error('nonfinite terminal foot');
 const L=[2.094395102393193,2.094395102393197],sums=[];
 for(let i=0;i<q;i++){
   const k=-i-p,d=Math.floor(k/q),j=(k%q+q)%q;
   const edge=high?(d>0?L[0]:L[1]):(d>0?L[1]:L[0]);
   sums[i]=results.positions[i]+results.positions[j]+d*edge+(high?-3e-14:3e-14);
 }
 if(high?Math.min(...sums)<=.0001214:Math.max(...sums)>=-.0000600)throw Error('rational barrier');
 const old=order.cases.find(c=>c.p===p&&c.q===q).plusEndpointInTurns;
 return {p,q,sg,steps:results.steps,endpointPhysicalRadians:results.positions,completeSignedOneSidedSumsRadians:sums,signedPrice:[Math.min(...sums),Math.max(...sums)],omittedFirstRadians:results.e0,omittedLastRadians:results.e1,sectorLengthBounds:L,trueMetric:results.metric,maximumDifferenceToEightSubdivisionDiagnosticTurns:Math.max(...results.positions.map((x,i)=>Math.abs(x/(2*Math.PI/3)-old[i])))};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(await runOrderedRayProof(process.argv[2]),null,2));
