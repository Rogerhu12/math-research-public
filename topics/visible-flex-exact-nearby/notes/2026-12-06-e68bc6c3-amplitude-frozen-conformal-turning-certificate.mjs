import {readFileSync} from 'node:fs';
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
function cert(data){
 const P=data.knots.map(row=>row.map(hex)),n=P.length-1,ss=data.seam,d=P.map(p=>p[3]),bb=data.bump.map(hex),gmin=I('.015'),SU=sqrt(sub(one,sq(I('.998'))));
 const pc=P.slice(0,-1).map((p,i)=>{const H=sub(P[i+1][0],p[0]),b=mul(p[2],H),dd=mul(P[i+1][2],H),dif=sub(P[i+1][1],p[1]),c=sub(sub(mul(I(3),dif),mul(two,b)),dd),v=add(add(mul(I(-2),dif),b),dd);return t=>{const x=div(sub(t,p[0]),H);return [add(p[1],mul(x,add(b,mul(x,add(c,mul(x,v)))))),div(add(b,mul(x,add(mul(two,c),mul(I(3),mul(x,v))))),H),div(add(mul(two,c),mul(I(6),mul(x,v))),sq(H))];};});
 function low(t){const q=ex(mul(two,t)),a=add(one,SU),b=mul(sub(one,SU),q),v=div(sub(a,b),add(a,b)),der=sub(sq(v),one);return [v,der,mul(two,mul(v,der))];}
 function high(t){const s=sub(t,P[n][0]),q=ex(mul(two,s)),inv=div(one,q),co=div(add(q,inv),two),si=div(sub(q,inv),two),al=I('.835'),be=I('-.3975'),c=div(al,two),v=add(c,add(mul(sub(one,c),co),mul(I('.75'),si))),up=neg(div(add(mul(sub(one,c),si),mul(I('.75'),co)),v)),x=div(one,v),k=add(mul(al,x),mul(mul(two,be),sq(x)));return [up,neg(k),zero];}
 if(!data.weakLeft||ss!==28||n!==60||d[ss][0]<=5n*I(".0001")[1])throw Error("wrong analytic turning germ");
 let count=0,dep=0,weak=0n,southMin=ONE,controlMin=ONE,repairAt=repairBox(I('.02732'));let certRegions=0;
 const mix=(t,a,b,L,R)=>{let [h,dh]=stepBox(div(sub(t,a),sub(b,a)),sub(b,a)),l=L(t),r=R(t),m=pt(t),diff=add(sub(R(m)[0],L(m)[0]),mul(sub(t,m),sub(r[1],l[1])));return add(add(mul(sub(one,h),l[1]),mul(h,r[1])),mul(dh,diff));};
 const aa=I('.0396513'),zz=I('.0396514'),seam=P[ss][0],rad=I('.0001'),xa=sub(seam,rad),xb=add(seam,rad);
 function check(l,r,drv,positive,part,south=false){if(l[0]>=r[1])return;certRegions++;const ctlL=I('.133'),ctlR=I('1.568');
 const go=(z,k)=>{dep=Math.max(dep,k);let uu=drv(z);if(z[1]>bb[0][0]&&z[0]<bb[1][1]){const c=div(mul(abs(bb[2]),I(16)),sub(bb[1],bb[0]));uu=add(uu,[-c[1],c[1]]);}if(south)uu=add(uu,repairBox(z));
 let val=(positive?neg(uu):uu)[0],inControl=z[1]>=ctlL[0]&&z[0]<=ctlR[1],target=inControl?gmin[1]:south?I('.00015')[1]:0n;if(val>target){count++;if(inControl)controlMin=min(controlMin,val);if(south)southMin=min(southMin,val);return;}
 if(k>35)throw Error(JSON.stringify({part,t:z.map(y=>Number(y)/Number(ONE)),val:Number(val)/Number(ONE),target:Number(target)/Number(ONE)}));const m=(z[0]+z[1])>>1n;go([z[0],m],k+1);go([m,z[1]],k+1);};go([l[0],r[1]],0);}
 for(let i=0;i<n;i++){
 const a=P[i][0],b=P[i+1][0],ca=add(a,d[i]),cb=sub(b,d[i+1]);if(ca[1]>=cb[0])throw Error('overlap');
 const cuts=[a,ca,cb,b];if(!i)cuts.push(aa,zz);if(i===ss-1)cuts.push(xa);if(i===ss)cuts.push(xb,add(a,div(d[i],I(5))));cuts.sort((a,b)=>Number(a[0]-b[0]));for(let j=0;j+1<cuts.length;j++){
 let lt=cuts[j],rt=cuts[j+1],t=pt([lt[0],rt[1]]);if(!i&&t[0]>aa[1]&&t[1]<zz[0])continue;if(t[0]>xa[0]&&t[1]<xb[1])continue;let positive=t[0]<aa[1]||t[0]>seam[1],fn;
 if(i===ss&&t[1]<ca[1])fn=t[0]<add(a,div(d[i],I(5)))[1]?v=>pc[i-1](v)[1]:v=>mix(v,add(a,div(d[i],I(5))),ca,pc[i-1],pc[i]);
 else if(i+1===ss&&t[0]>cb[0])fn=v=>pc[i](v)[1];
 else if(t[1]<ca[1])fn=i?v=>mix(v,sub(a,d[i]),ca,pc[i-1],pc[i]):v=>mix(v,a,ca,low,pc[i]);
 else if(t[0]>cb[0])fn=i+1<n?v=>mix(v,cb,add(b,d[i+1]),pc[i],pc[i+1]):v=>mix(v,cb,b,pc[i],high);
 else fn=v=>pc[i](v)[1];check(lt,rt,fn,positive,[i,j],i===0&&t[1]<ca[1]);}}
 const q=pc[0]([aa[0],zz[1]]),d2=pc[ss-1]([xa[0],xb[1]])[2];if(pc[0](aa)[1][1]>=0n||pc[0](zz)[1][0]<=0n||q[2][0]<I(20)[0]||q[2][1]>I(21)[1]||d2[1]>=I('-2.2')[1]||d2[0]<I('-2.4')[0])throw Error('simple roots');
 const pre=mix(I('.02732'),zero,d[0],low,pc[0]);if(pre[0]<=I('.000026')[0]||pre[1]>=I('.000027')[1])throw Error('missed original negative island');
 return {count,dep,regions:certRegions,dyadicScalePower:128,southMin:String(southMin),controlMinusK:String(controlMin),oldKAt02732:neg(pre).map(String),firstTime:['.0396513','.0396514'],firstKSlope:[-21,-20],secondTimeHex:data.knots[ss][0],secondKSlope:[2.2,2.4]};}

const target=new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url);
console.log(JSON.stringify(cert(JSON.parse(readFileSync(target,'utf8')))));
