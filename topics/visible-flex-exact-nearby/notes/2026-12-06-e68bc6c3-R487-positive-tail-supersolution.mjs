/* Real angular Bernstein transform from the R487 low-chart certificate. Metric secant from the R487 two-control turning certificate. */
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

function floatHex(x){const v=new DataView(new ArrayBuffer(8));v.setFloat64(0,x,false);return v.getBigUint64(0,false).toString(16).padStart(16,'0');}
function stepBox(x,width){x=[max(0n,x[0]),min(ONE,x[1])];if(x[1]<=ONE/32n)return [[0n,I('.00000000000005')[1]],[0n,div(I('.00000000005'),width)[1]]];if(x[0]>=31n*ONE/32n)return [[ONE-I('.00000000000005')[1],ONE],[0n,div(I('.00000000005'),width)[1]]];
 const xm=sub(one,x);if(x[0]<=0n||xm[0]<=0n)return [[0n,ONE],[0n,div(I(8),width)[1]]];const q=sub(div(one,x),div(one,xm));if(q[0]<=-96n*ONE||q[1]>=96n*ONE)return [[0n,ONE],[0n,div(I(8),width)[1]]];const h=div(one,add(one,ex(q))),hd=div(mul(mul(h,sub(one,h)),add(div(one,sq(x)),div(one,sq(xm)))),width);return [h,hd];}
function repairBox(t){const s=div(sub(t,I('.02732')),I('.001'));if(s[1]<=-ONE||s[0]>=ONE)return zero;let a=abs(s);if(a[0]>=I('.99')[0])return mul(I('.00011'),[I('-.000000000001')[0],I('.000000000001')[1]]);if(a[1]>=ONE)return [I('-.03')[0],I('.03')[1]];
 const y=div(one,sub(one,sq(s))),v=ex(sub(one,y)),yp=sq(y);return mul(I('.00011'),mul(v,add(mul(mul(four,sq(s)),sq(yp)),sub(neg(mul(two,yp)),mul(mul(I(8),sq(s)),mul(y,yp))))));}
function chartJets(data,collarBlends=false){
 const P=data.knots.map(row=>row.map(hex)),n=P.length-1,ss=data.seam,d=P.map(p=>p[3]),bb=data.bump.map(hex),gmin=I('.015'),SU=sqrt(sub(one,sq(I('.998'))));
 const pc=P.slice(0,-1).map((p,i)=>{const H=sub(P[i+1][0],p[0]),b=mul(p[2],H),dd=mul(P[i+1][2],H),dif=sub(P[i+1][1],p[1]),c=sub(sub(mul(I(3),dif),mul(two,b)),dd),v=add(add(mul(I(-2),dif),b),dd);return t=>{const x=div(sub(t,p[0]),H);return [add(p[1],mul(x,add(b,mul(x,add(c,mul(x,v)))))),div(add(b,mul(x,add(mul(two,c),mul(I(3),mul(x,v))))),H),div(add(mul(two,c),mul(I(6),mul(x,v))),sq(H))];};});
 function low(t){const q=ex(mul(two,t)),a=add(one,SU),b=mul(sub(one,SU),q),v=div(sub(a,b),add(a,b)),der=sub(sq(v),one);return [v,der,mul(two,mul(v,der))];}
 function high(t){const s=sub(t,P[n][0]),q=ex(mul(two,s)),inv=div(one,q),co=div(add(q,inv),two),si=div(sub(q,inv),two),al=I('.835'),be=I('-.3975'),c=div(al,two),v=add(c,add(mul(sub(one,c),co),mul(I('.75'),si))),up=neg(div(add(mul(sub(one,c),si),mul(I('.75'),co)),v)),x=div(one,v),k=add(mul(al,x),mul(mul(two,be),sq(x)));const kt=mul(up,add(mul(al,x),mul(mul(four,be),sq(x))));return [up,neg(k),collarBlends?neg(kt):zero];}

 const pieces=[],last=P[n][0];const push=(l,h,F,label)=>{if(l[0]>=h[1])return;pieces.push({l,h,F,label});};
 // On x<=1/32 or 1-x<=1/32 the normalized logistic second derivative is bounded by 1e-7.
 // Differentiate exp(32/31-1/x) twice using (x^-2+(32/31)^2)^2+2*x^-3+2*(32/31)^3.
 function blendSecond(x,width){
  const edge=qr(1n,32n),far=sub(one,edge),near=div(I('.0000001'),sq(width))[1];
  let answer=null;
  if(x[0]<=edge[1]||x[1]>=far[0])answer=[-near,near];
  const z=[max(x[0],edge[0]),min(x[1],far[1])];
  if(z[0]<=z[1]){
   const v=cliGate(z,zero,one,false,true)[2],m=div(v,sq(width));answer=answer?hull(answer,m):m;
  }
  return answer;
 }
 const blend=(a,b,L,R)=>(z,s)=>{
  if(s&&!collarBlends)throw Error('turn jet entered blend');
  const width=sub(b,a),x=div(sub(z,a),width),[v,vp]=stepBox(x,width),l=L(z),r=R(z),m=pt(z),
   dif=add(sub(R(m)[0],L(m)[0]),mul(sub(z,m),sub(r[1],l[1])));
  const second=s?add(add(mul(sub(one,v),l[2]),mul(v,r[2])),add(mul(mul(two,vp),sub(r[1],l[1])),mul(blendSecond(x,width),dif))):zero;
  return [add(l[0],mul(v,dif)),add(add(mul(sub(one,v),l[1]),mul(v,r[1])),mul(vp,dif)),second];
 };
 for(let i=0;i<n;i++){
 const a=P[i][0],b=P[i+1][0],A=add(a,d[i]),B=sub(b,d[i+1]);if(i===ss){const c=add(a,div(d[i],I(5)));push(a,c,pc[i-1],'turn');push(c,A,blend(c,A,pc[i-1],pc[i]),'blend');}
 else push(a,A,i?blend(sub(a,d[i]),A,pc[i-1],pc[i]):blend(a,A,low,pc[i]),'blend');
 push(A,B,pc[i],'cubic');
 if(i+1===ss)push(B,b,pc[i],'turn');else push(B,b,i+1<n?blend(B,add(b,d[i+1]),pc[i],pc[i+1]):blend(B,b,pc[i],high),'blend');}
 function jet(z,s=false){
 let out=null;const merge=q=>{out=out?q.map((p,j)=>hull(p,out[j])):q;};
 if(z[0]<P[0][0][0])merge(low([z[0],min(z[1],P[0][0][1])]));if(z[1]>last[1])merge(high([max(z[0],last[0]),z[1]]));
 let l=0,r=pieces.length;while(l<r){const m=(l+r)>>1;if(pieces[m].h[1]<z[0])l=m+1;else r=m;}for(let i=l;i<pieces.length&&pieces[i].l[0]<=z[1];i++){const p=pieces[i],subz=[max(z[0],p.l[0]),min(z[1],p.h[1])];if(subz[0]<=subz[1])merge(p.F(subz,s));}
 if(!out)throw Error('no trace');if(z[1]>bb[0][0]&&z[0]<bb[1][1]){if(s)throw Error('cap adjustment in root');const mag=abs(bb[2])[1],v=div(mul(abs(bb[2]),I(16)),sub(bb[1],bb[0]))[1];out[0]=add(out[0],[-mag,mag]);out[1]=add(out[1],[-v,v]);}return out;}
 return {jet,pieces,seam:P[ss][0],end:last};}
function cliGate(z,l,r,rev,need2){const w=sub(r,l);if(z[1]<=l[0])return rev?[one,zero,zero]:[zero,zero,zero];if(z[0]>=r[1])return rev?[zero,zero,zero]:[one,zero,zero];let x=div(sub(z,l),w),[v,d]=stepBox(x,w),dd=zero;
 if(need2){const y=sub(one,x),h=add(div(one,sq(x)),div(one,sq(y))),hp=mul(two,sub(div(one,mul(y,sq(y))),div(one,mul(x,sq(x)))));dd=add(div(mul(mul(d,sub(one,mul(two,v))),h),w),div(mul(mul(v,sub(one,v)),hp),sq(w)));}
 return rev?[sub(one,v),neg(d),neg(dd)]:[v,d,dd];}
export function radialPositiveCapBounds(controls,times,radii,data,etaValue,signedMetric=null){
 const pairResults=[[],[]],base=chartJets(data),L=chartJets(data.amplitude.minus),H=chartJets(data.amplitude.plus),zg=['.015625','.0625','2','2.125'].map(I),mag=I(16384),etaValueAs=hex(floatHex(etaValue));
 function column(z,order){if(z[1]<=zg[0][0]||z[0]>=zg[3][1])return zero;const l=L.jet(z,order===2),h=H.jet(z,order===2),d=h.map((v,i)=>sub(v,l[i])),u=cliGate(z,zg[0],zg[1],false,order===2),v=cliGate(z,zg[2],zg[3],true,order===2),g=mul(u[0],v[0]),gp=add(mul(u[1],v[0]),mul(u[0],v[1]));
 if(order===1)return mul(mag,add(mul(g,d[1]),mul(gp,d[0])));const gpp=add(add(mul(u[2],v[0]),mul(two,mul(u[1],v[1]))),mul(u[0],v[2]));return mul(mag,add(add(mul(g,d[2]),mul(two,mul(gp,d[1]))),mul(gpp,d[0])));}
 const N=256,P=1n<<21n,unit=ONE/P,as=v=>hex(floatHex(v)),ctIndex=x=>((x%(2*N))+2*N)%(2*N),tab=Array(N+1),qt=x=>[Number(fd(x[0],unit)),Number(cd(x[1],unit))],rad=qr(1n,1n<<48n);
 const A=as(.43),oneMinus=sub(one,sq(A)),dA=div(mul(I(3),add(one,sq(A))),oneMinus),dB=div(mul(I(6),A),oneMinus),halfB=div(dB,two),logPrice=I('.00011536')[1],wInfl=ex([-logPrice,logPrice]),eU=I('.000648')[1];
 tab[0]=one;tab[N]=neg(one);tab[N/2]=zero;
 function co(i){i=ctIndex(i);if(i>N)i=2*N-i;if(tab[i])return tab[i];if(i>N/2)return neg(co(N-i));return tab[i]=sqrt(div(add(one,co(i*2)),two));}
 const CT=Array.from({length:2*N},(_,i)=>qt(co(i))),hullAll=a=>a.reduce(hull);
 function timesJ(v,odd){const out=Array.from({length:v.length+1},()=>zero);for(let j=0;j<v.length;j++){
  out[j]=add(out[j],mul(dA,v[j]));if(odd&&j===0)continue;
  out[j+1]=add(out[j+1],mul(halfB,v[j]));const k=j-1;if(k===0&&odd)continue;out[Math.abs(k)]=add(out[Math.abs(k)],mul(halfB,v[j]));}return out;}
 const da=v=>timesJ(v.map((a,j)=>mul(I(-j),a)),true),dda=v=>timesJ(da(v).map((a,j)=>mul(I(j),a)),false);
 function plus(x,y){return Array.from({length:Math.max(x.length,y.length)},(_,j)=>add(x[j]||zero,y[j]||zero));}
 function angles(v,odd=false){const z=v.map(qt),sec=v.reduce((s,a,j)=>s+BigInt(j*j)*abs(a)[1],0n),err=Number(cd(10n*sec*P,8n*BigInt(N*N)*ONE)),sum=z.reduce((a,x)=>a+Math.max(Math.abs(x[0]),Math.abs(x[1])),0);if(sum*Number(P)>=2**52)throw Error('angular accumulator');
 return Array.from({length:N+1},(_,l)=>{let lo=0,hi=0;for(let j=0;j<z.length;j++){const a=z[j],b=CT[ctIndex(odd?N/2-l*j:l*j)],x=a[0]*b[0],y=a[0]*b[1],q=a[1]*b[0],r=a[1]*b[1];lo+=Math.min(x,y,q,r);hi+=Math.max(x,y,q,r);}return [Math.floor(lo/Number(P))-err,Math.ceil(hi/Number(P))+err];});}
 const lowerTail=I('.0397516')[1],upperTail=I('1.5990589')[0],south=[I('4.63176731631272')[0],I('4.63176731631274')[1]];
 function actualK(z,w2,depth=0){
  if(z[1]<=0n)return sq(I('.998'));
  const baseK=neg(add(add(base.jet(z)[1],repairBox(z)),mul(etaValueAs,column(z,1)))),K=div(baseK,w2);
  // No phase column intersects the two positive regions.
  if(depth<12 && z[1]-z[0]>I('.00001')[0] && K[1]-K[0]>I('.055')[0]){
   const m=pt(z)[0];return hull(actualK([z[0],m],w2,depth+1),actualK([m,z[1]],w2,depth+1));
  }
  return K;
 }
 const en=(data,j)=>[BigInt(Math.min(data[j][0],data[j+1][0]))*unit,BigInt(Math.max(data[j][1],data[j+1][1]))*unit];
 const bounds=[{},{}],polarDet=[null,null],show=([a,b])=>[Number(a)/2**128-1e-12,Number(b)/2**128+1e-12];
 controls.forEachPanel((i,{vals,vel,acc})=>{
  const t0=as(times[i]),t1=as(times[i+1]),h=sub(t1,t0),t=[t0[0],t1[1]],z=sub(t,south);
  if(z[0]>lowerTail&&z[1]<upperTail)return;
  const side=z[0]<=lowerTail?0:1,sg=side?-1n:1n,lo=times[i]-4.63176731631274-1e-12,hi=times[i+1]-4.63176731631272+1e-12,
   metric=signedMetric?.atMaterial(t0,t1),ww=metric?null:radii(lo,hi),uu=metric?null:radii.u(lo,hi),
   w=metric?metric.w:mul([as(ww[0])[0],as(ww[1])[1]],wInfl),w2=sq(w),dU=hi<.015625||lo>2.125?0n:eU,
   u=metric?metric.u:[as(uu[0])[0]-dU,as(uu[1])[1]+dU],K=metric?div(metric.k,w2):actualK(z,w2),
   aw=angles(vals),pp=angles(vel.map(q=>div(q,w))),pa=angles(da(vals).map(q=>div(q,w)),true),
   ctt=plus(dda(vals),vel.map(q=>mul(u,q))).map(q=>div(q,w2)),css=acc.map((q,j)=>div(sub(q,mul(u,vel[j])),w2)),cst=da(vel.map((p,j)=>sub(p,mul(u,vals[j])))).map(q=>div(q,w2));ctt[0]=sub(ctt[0],one);css[0]=sub(css[0],one);
  const tt=angles(ctt),ss=angles(css),st=angles(cst,true),samples=[];
  for(let j=0;j<N;j++){
   const W=sub(mul(two,en(aw,j)),add(sq(en(pp,j)),sq(en(pa,j)))),T=en(tt,j),S=en(ss,j),M=en(st,j);
   if(W[0]<=0n||T[1]>=0n)throw Error('real chart '+i+' '+j);
   const det=sub(mul(T,S),sq(M)),V3=sub(div(mul(I(3),det),W),K),VC=add(mul(two,K),div([I('-.005')[0],I('.005')[1]],W)),d=neg(div(T,mul(W,sqrt(W))));
   if(times[i]<.500001||times[i+1]>times.at(-1)-.500001)polarDet[side]=polarDet[side]===null?det[0]:min(polarDet[side],det[0]);
   const cols=[V3,VC].flatMap(v=>{const a=neg(div(mul(w2,v),T)),b=div(add(mul(u,sub(S,T)),mul(mul(w,en(pp,j)),v)),T);return[a[1],(sg>0n?b:neg(b))[0]];});samples.push(cols);
   for(const [k,v] of Object.entries({W,negativeBtt:neg(T),conormal:d,K,F:sub(det,mul(K,W))})){
    const old=bounds[side][k];bounds[side][k]=old?hull(old,v):v;
   }
  }
  pairResults[side].push({i,h,samples,w2,cutD:[Math.min(...tt.map(x=>-x[1]))/Number(P),Math.max(...tt.map(x=>-x[0]))/Number(P)]});
 });
 function integrate(rows,side,cond){
  if(side)rows=rows.slice().reverse();
  const first=rows[0],last=rows.at(-1),zInitial=16n*first.w2[1],lower=I('.003')[0];
  let z=zInitial,integral=0n,highZ=z,minSlack=null,subdivisions=0;const sample=[];
  for(const row of rows){
   const h=row.h[1],count=Number(cd(h,I('.003')[0])),q=[fd(h,BigInt(count)),cd(h,BigInt(count))],
    // The affine Riccati envelope is convex in z; both ends therefore suffice on each subinterval.
    rhs=t=>cd(t*t,ONE)+row.samples.reduce((v,ab)=>max(v,ab[cond]-fd(ab[cond+1]*t,ONE)),row.samples[0][cond]-fd(row.samples[0][cond+1]*t,ONE)),
    eps=cd(row.w2[1]*lower,ONE)+1n;
   for(let j=0;j<count;j++){
    const lhs=rhs(z);let m=max(0n,lhs+eps),settled=false,z1=z;
    for(let it=0;it<25;it++){
     z1=z+cd(q[1]*m,ONE);const needed=max(lhs,rhs(z1))+eps;if(m>=needed){settled=true;break;}
     m=needed+cd(q[1]*max(ONE,abs([needed,needed])[1]),ONE);
    }
    if(!settled||z1>40n*ONE)throw Error('Riccati envelope escaped at panel '+row.i+', z='+Number(z)/2**128);
    const sl=m-max(lhs,rhs(z1));minSlack=minSlack===null?sl:min(minSlack,sl);integral+=cd(q[1]*(z1+z),2n*ONE);z=z1;highZ=max(highZ,z);subdivisions++;
   }
   if(sample.length===0||row===last||row.i%64===0)sample.push({i:row.i,zUpper:show([z,z])[1]});
  }
  return {panels:rows.length,subdivisions,firstPanel:first.i,lastPanel:last.i,initialZUpper:show([zInitial,zInitial])[1],maxZUpper:show([highZ,highZ])[1],minPositiveF:show(ex([-integral,-integral]))[0],integralUpper:show([integral,integral])[1],minRiccatiMargin:show([minSlack,minSlack])[0],observedIntervals:Object.fromEntries(Object.entries(bounds[side]).map(([k,v])=>[k,show(v)])),sample};
 }
 const conclusions=pairResults.map((rows,side)=>{
  rows.sort((a,b)=>a.i-b.i);
  if(polarDet[side]===null||polarDet[side]<=0n)throw Error('unfixed type at a polar cutoff');
  const upTa=south[1]+lowerTail,lowTb=south[0]+upperTail,trim=I('.24')[0],
   outer=rows.filter(r=>side?as(times[r.i+1])[1]>lowTb+trim:as(times[r.i])[0]<upTa-trim);
  const whole={};
  if(signedMetric){
   try {whole.entireWithoutResidualAssumption=integrate(rows,side,0);}
   catch (err){if(!String(err?.message).startsWith('Riccati envelope escaped at panel '))throw err;whole.unconditionalComparisonStopped=err.message;}
  }
  return {...whole,entireAssumingAbsFAtMostOneOver600:integrate(rows,side,2),remainderOutsideCollarWithoutResidualAssumption:integrate(outer,side,0),
   polarDetLower:show([polarDet[side],polarDet[side]])[0],truncatedAtPhysicalTau:side?times[outer[0].i]:times[outer.at(-1).i+1]};
 });
 return {sides:conclusions,fixedAngleScale:21,angularHalfPeriodCells:N,endpointDefinition:'coefficient enclosures integrated from the published balanced acceleration jets',type:'outwardly rounded radial supersolution for both complete positive slices on the finite scalar domain'};
}

export function positiveReferenceCurvature(data,etaValue,collarBlends=false){
 const base=chartJets(data,collarBlends),L=chartJets(data.amplitude.minus,collarBlends),H=chartJets(data.amplitude.plus,collarBlends),zg=['.015625','.0625','2','2.125'].map(I),mag=I(16384),etaValueAs=hex(floatHex(etaValue));
 function column(z,order){if(z[1]<=zg[0][0]||z[0]>=zg[3][1])return zero;const l=L.jet(z,order===2),h=H.jet(z,order===2),d=h.map((v,i)=>sub(v,l[i])),u=cliGate(z,zg[0],zg[1],false,order===2),v=cliGate(z,zg[2],zg[3],true,order===2),g=mul(u[0],v[0]),gp=add(mul(u[1],v[0]),mul(u[0],v[1]));
 if(order===0)return mul(mag,mul(g,d[0]));if(order===1)return mul(mag,add(mul(g,d[1]),mul(gp,d[0])));const gpp=add(add(mul(u[2],v[0]),mul(two,mul(u[1],v[1]))),mul(u[0],v[2]));return mul(mag,add(add(mul(g,d[2]),mul(two,mul(gp,d[1]))),mul(gpp,d[0])));}

function repairFirst(z){
 const s=div(sub(z,I('.02732')),I('.001'));if(s[1]<=-ONE||s[0]>=ONE)return zero;
 if(abs(s)[0]>=I('.99')[0])return [I('-.00000000000000000000001')[0],I('.00000000000000000000001')[1]];
 if(abs(s)[1]>=ONE)return [I('-.000001')[0],I('.000001')[1]];
 const y=div(one,sub(one,sq(s)));
 return neg(mul(I('.00000022'),mul(s,mul(sq(y),ex(sub(one,y))))));
}
function valid(z){if(!((z[0]>=I('-.023')[0]&&z[1]<=I('.040')[1])||(z[0]>=I('1.5990')[0]&&z[1]<=I('1.662')[1])))throw Error('outside the two R487 positive radial reference collars');}
return {centralBaseSlope(){return base.jet(I('.8'))[0];},u(z){valid(z);return add(add(base.jet(z)[0],repairFirst(z)),mul(etaValueAs,column(z,0)));},k(z){valid(z);return neg(add(add(base.jet(z)[1],repairBox(z)),mul(etaValueAs,column(z,1)))); },rootSlope(z){valid(z);if(z[0]<=I('.02832')[1]&&z[1]>=I('.02632')[0])throw Error('repair slope is outside the two turn brackets');return neg(add(base.jet(z,true)[2],mul(etaValueAs,column(z,2))));}};
}
