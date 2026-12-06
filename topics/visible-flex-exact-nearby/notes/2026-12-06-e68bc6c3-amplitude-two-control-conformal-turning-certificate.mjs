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
function stepBox(x,width){x=[max(0n,x[0]),min(ONE,x[1])];if(x[1]<=ONE/32n)return [[0n,I('.00000000000005')[1]],[0n,div(I('.00000000005'),width)[1]]];if(x[0]>=31n*ONE/32n)return [[ONE-I('.00000000000005')[1],ONE],[0n,div(I('.00000000005'),width)[1]]];
 const xm=sub(one,x);if(x[0]<=0n||xm[0]<=0n)return [[0n,ONE],[0n,div(I(8),width)[1]]];const q=sub(div(one,x),div(one,xm));if(q[0]<=-96n*ONE||q[1]>=96n*ONE)return [[0n,ONE],[0n,div(I(8),width)[1]]];const h=div(one,add(one,ex(q))),hd=div(mul(mul(h,sub(one,h)),add(div(one,sq(x)),div(one,sq(xm)))),width);return [h,hd];}
function repairBox(t){const s=div(sub(t,I('.02732')),I('.001'));if(s[1]<=-ONE||s[0]>=ONE)return zero;let a=abs(s);if(a[0]>=I('.99')[0])return mul(I('.00011'),[I('-.000000000001')[0],I('.000000000001')[1]]);if(a[1]>=ONE)return [I('-.03')[0],I('.03')[1]];
 const y=div(one,sub(one,sq(s))),v=ex(sub(one,y)),yp=sq(y);return mul(I('.00011'),mul(v,add(mul(mul(four,sq(s)),sq(yp)),sub(neg(mul(two,yp)),mul(mul(I(8),sq(s)),mul(y,yp))))));}
function chartJets(data){
 const P=data.knots.map(row=>row.map(hex)),n=P.length-1,ss=data.seam,d=P.map(p=>p[3]),bb=data.bump.map(hex),gmin=I('.015'),SU=sqrt(sub(one,sq(I('.998'))));
 const pc=P.slice(0,-1).map((p,i)=>{const H=sub(P[i+1][0],p[0]),b=mul(p[2],H),dd=mul(P[i+1][2],H),dif=sub(P[i+1][1],p[1]),c=sub(sub(mul(I(3),dif),mul(two,b)),dd),v=add(add(mul(I(-2),dif),b),dd);return t=>{const x=div(sub(t,p[0]),H);return [add(p[1],mul(x,add(b,mul(x,add(c,mul(x,v)))))),div(add(b,mul(x,add(mul(two,c),mul(I(3),mul(x,v))))),H),div(add(mul(two,c),mul(I(6),mul(x,v))),sq(H))];};});
 function low(t){const q=ex(mul(two,t)),a=add(one,SU),b=mul(sub(one,SU),q),v=div(sub(a,b),add(a,b)),der=sub(sq(v),one);return [v,der,mul(two,mul(v,der))];}
 function high(t){const s=sub(t,P[n][0]),q=ex(mul(two,s)),inv=div(one,q),co=div(add(q,inv),two),si=div(sub(q,inv),two),al=I('.835'),be=I('-.3975'),c=div(al,two),v=add(c,add(mul(sub(one,c),co),mul(I('.75'),si))),up=neg(div(add(mul(sub(one,c),si),mul(I('.75'),co)),v)),x=div(one,v),k=add(mul(al,x),mul(mul(two,be),sq(x)));return [up,neg(k),zero];}

 const pieces=[],last=P[n][0];const push=(l,h,F,label)=>{if(l[0]>=h[1])return;pieces.push({l,h,F,label});};
 const blend=(a,b,L,R)=>(z,s)=>{if(s)throw Error('turn jet entered blend');const [v,vp]=stepBox(div(sub(z,a),sub(b,a)),sub(b,a)),l=L(z),r=R(z),m=pt(z),dif=add(sub(R(m)[0],L(m)[0]),mul(sub(z,m),sub(r[1],l[1])));return [add(l[0],mul(v,dif)),add(add(mul(sub(one,v),l[1]),mul(v,r[1])),mul(vp,dif)),zero];};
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
function certifyAmplitudes(data){
 const p=chartJets(data),L=chartJets(data.amplitude.minus),H=chartJets(data.amplitude.plus),aa=I('.0395513'),bb=I('.0397514'),rad=I('.0001'),cc=sub(p.seam,rad),dd=add(p.seam,rad),
 ctrl=[I('.133'),I('1.568')],lambdaErr=I('.004429'),eta=I('.000010'),zg=[I('0.015625'),I('.0625'),I(2),I('2.125')],mag=I(16384),arr=[];
 function column(z,order){if(z[1]<=zg[0][0]||z[0]>=zg[3][1])return zero;const l=L.jet(z,order===2),h=H.jet(z,order===2),d=h.map((v,i)=>sub(v,l[i])),u=cliGate(z,zg[0],zg[1],false,order===2),v=cliGate(z,zg[2],zg[3],true,order===2),g=mul(u[0],v[0]),gp=add(mul(u[1],v[0]),mul(u[0],v[1]));
 if(order===1)return mul(mag,add(mul(g,d[1]),mul(gp,d[0])));const gpp=add(add(mul(u[2],v[0]),mul(two,mul(u[1],v[1]))),mul(u[0],v[2]));return mul(mag,add(add(mul(g,d[2]),mul(two,mul(gp,d[1]))),mul(gpp,d[0])));}
 const cuts=[...p.pieces.flatMap(x=>[x.l,x.h]),...zg,aa,bb,cc,dd,...ctrl,I('.02632'),I('.02832')].sort((a,b)=>Number(a[0]-b[0])),dy=arr=>[-arr[1],arr[1]],eu=I(1);let accepted=0,maxDepth=0,control=ONE,guard=I('.0095'),maxColumn=0n,last=cuts[0];
 const get=(z)=>neg(add(add(p.jet(z)[1],repairBox(z)),dy(mul(eta,abs(column(z,1))))));
 for(const x of cuts.slice(1)){if(last[0]>=x[1]){last=x;continue;}const z=[last[0],x[1]],m=pt(z)[0];last=x;if(m>aa[0]&&m<bb[1]||m>cc[0]&&m<dd[1])continue;const negZone=m>bb[0]&&m<cc[1];
 const go=(z,k)=>{maxDepth=Math.max(maxDepth,k);const d=column(z,1);let q=neg(add(add(p.jet(z)[1],repairBox(z)),dy(mul(eta,abs(d)))));const inside=z[1]>=ctrl[0][0]&&z[0]<=ctrl[1][1];if(inside)q=add(q,dy(lambdaErr));const val=(negZone?neg(q):q)[0];if(val>(inside?guard[1]:0n)){accepted++;if(inside)control=min(control,val);maxColumn=max(maxColumn,abs(d)[1]);return;}if(k>=38)throw Error(JSON.stringify({z:z.map(t=>Number(t)/Number(ONE)),k,val:Number(val)/Number(ONE)}));const t=pt(z)[0];go([z[0],t],k+1);go([t,z[1]],k+1);};go(z,0);}
 const slope=(z)=>neg(add(p.jet(z,true)[2],dy(mul(eta,abs(column(z,2)))))),s1=slope([aa[0],bb[1]]),s2=slope([cc[0],dd[1]]),signs=[get(aa),get(bb),get(cc),get(dd)];
 if(!(s1[1]<I(-19)[0]&&s1[0]>I(-22)[1]&&s2[0]>I('2.1')[1]&&s2[1]<I('2.5')[0]&&signs[0][0]>0n&&signs[1][1]<0n&&signs[2][1]<0n&&signs[3][0]>0n))throw Error(JSON.stringify({s1:s1.map(t=>Number(t)/Number(ONE)),s2:s2.map(t=>Number(t)/Number(ONE)),signs:signs.map(v=>v.map(t=>Number(t)/Number(ONE)))}));
 return {accepted,maxDepth,scalePower:128,amplitudeBound:'.000010',logColumnBound:'.000103',mainZoneLower:String(control),firstSlope:s1.map(String),secondSlope:s2.map(String),rootEndCurvatures:signs.map(v=>v.map(String)),maxAcceptedColumn:String(maxColumn)};}

function baselineCurvatureRange(data){
 const chart=chartJets(data);let leaves=0,peak=I(1)[1];
 function cover(z,depth){const E=abs(add(chart.jet(z)[1],repairBox(z)))[1];
  if(E<I(32)[0]){leaves++;peak=max(peak,E);return;}
  if(depth===24)throw Error('unbounded baseline curvature');const m=pt(z)[0];cover([z[0],m],depth+1);cover([m,z[1]],depth+1);
 }
 for(const p of chart.pieces)cover([p.l[0],p.h[1]],0);
 return {strictUpper:Number(peak)/2**128+1e-12,accepted:leaves,scope:'entire unperturbed bridge; the two analytic caps have |k|<=1'};
}
const {readFileSync}=await import('node:fs');const input=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url),'utf8'));console.log(JSON.stringify(process.argv.includes("--base-k-range")?baselineCurvatureRange(input):certifyAmplitudes(input)));
