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
 if(!out)throw Error('no trace');if(z[1]>bb[0][0]&&z[0]<bb[1][1]){if(s)throw Error('cap adjustment in root');const mag=abs(bb[2])[1],v=div(mul(abs(bb[2]),I(16)),sub(bb[1],bb[0]))[1];const vv=div(sub(z,bb[0]),sub(bb[1],bb[0])),zzArg=[max(0n,vv[0]),min(ONE,vv[1])],y=mul(zzArg,sub(one,zzArg));let e;if(y[1]<=0n)e=zero;else if(y[0]<=0n)e=[0n,ex(sub(four,div(one,[y[1],y[1]])))[1]];else e=ex(sub(four,div(one,y)));out[0]=sub(out[0],mul(bb[2],e));out[1]=add(out[1],[-v,v]);}return out;}
 return {jet,pieces,seam:P[ss][0],end:last};}
function cliGate(z,l,r,rev,need2){const w=sub(r,l);if(z[1]<=l[0])return rev?[one,zero,zero]:[zero,zero,zero];if(z[0]>=r[1])return rev?[zero,zero,zero]:[one,zero,zero];let x=div(sub(z,l),w),[v,d]=stepBox(x,w),dd=zero;
 if(need2){const y=sub(one,x),h=add(div(one,sq(x)),div(one,sq(y))),hp=mul(two,sub(div(one,mul(y,sq(y))),div(one,mul(x,sq(x)))));dd=add(div(mul(mul(d,sub(one,mul(two,v))),h),w),div(mul(mul(v,sub(one,v)),hp),sq(w)));}
 return rev?[sub(one,v),neg(d),neg(dd)]:[v,d,dd];}
export function certifyMass(data){const L=chartJets(data.amplitude.minus),H=chartJets(data.amplitude.plus),m=I(16384),za=[I('0.015625'),I('.0625'),I(2),I('2.125')],target=I('.08'),bounds=[0n,0n];let leaves=0,maxDepth=0,total=zero,area=zero,pathBound=0n,peak=0n,where=null;
function cell(z,depth){const y=pt(z),l=L.jet(z),h=H.jet(z),v=add(sub(H.jet(y)[0],L.jet(y)[0]),mul(sub(z,y),sub(h[1],l[1]))),gate=mul(cliGate(z,za[0],za[1],false,false)[0],cliGate(z,za[2],za[3],true,false)[0]),c=mul(m,mul(gate,v));if(c[1]-c[0]>target[1]){if(depth>34)throw Error('mass division');cell([z[0],y[0]],depth+1);cell([y[0],z[1]],depth+1);return;}if(abs(c)[1]>peak){peak=abs(c)[1];where=z.map(String);}const dt=[z[1]-z[0],z[1]-z[0]],dv=mul(c,dt);pathBound=max(pathBound,abs(add(total,hull(zero,dv)))[1]);total=add(total,dv);area=add(area,mul(abs(c),dt));leaves++;maxDepth=Math.max(maxDepth,depth);}
cell([za[0][0],za[3][1]],0);if(pathBound>I('1.235')[0]||area[1]>I('2.85')[0])throw Error(JSON.stringify({path:Number(pathBound)/Number(ONE),area:Number(area[1])/Number(ONE)}));return {pointBound:String(peak),pointWhere:where,scalePower:128,leaves,maxDepth,primitiveBound:String(pathBound),fullIntegral:total.map(String),absoluteIntegral:area.map(String)};}

if(typeof process!=='undefined'&&process.argv[1]){
 const {pathToFileURL}=await import('node:url');
 if(pathToFileURL(process.argv[1]).href===import.meta.url){
  const {readFileSync}=await import('node:fs');
  console.log(JSON.stringify(certifyMass(JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url),'utf8')))));
 }
}
