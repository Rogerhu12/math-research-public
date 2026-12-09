import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {scalarParts} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';

const read=f=>readFileSync(new URL(f,import.meta.url),'utf8');
const sha=s=>createHash('sha256').update(s).digest('hex');
const baseline=read('./2026-12-09-e68bc6c3-R626-a-finite-phase-reset-inside-the-height-margin.mjs');
if(sha(baseline)!=='ae9ecacc58e30c705e321bb7b2f438b2d0b127d538b72ddf902afedf101a43e5')throw Error('changed R626 fixed-clock and scalar reader');
const start=baseline.indexOf('const files='), end=baseline.indexOf('function groupW(');
if(start<0||end<=start)throw Error('reader boundaries');
// Reuse the SHA-verified input decoding and original fixed-point constructors, before
// the independent R626 envelope experiment. The exported snapshots here are the
// seven signed physical Fourier-jet banks, 848 scalar clock, real metric, and old
// 96 closed radial windows in their original order.
const {inputs,ONE,I,qr,one,two,zero,point,min,max,add,sub,mul,div,sq,abs,neg,hull,sqrt,ex,hex,mag,union,scalarExact,hermite,halves,chartJets,cliGate}=
 Function('read','sha','scalarParts',baseline.slice(start,end)+';return {inputs,ONE,I,qr,one,two,zero,point,min,max,add,sub,mul,div,sq,abs,neg,hull,sqrt,ex,hex,mag,union,scalarExact,hermite,halves,chartJets,cliGate};')(read,sha,scalarParts);
function price(parts,clock,metric,rec) {
 const times=clock.nodes.map(hex), Y=scalarExact(parts,times), root=neg(times[0]),P=chartJets(metric),A=chartJets(metric.amplitude.minus),B=chartJets(metric.amplitude.plus);
 const dl=[['-2.2','-.03',0],['2.15','3.1',0],['1.75','1.94',1],['2.06','2.70',1]].map(([l,r,j],i)=>[I(l),I(r),j,i%2?-1:1]);
 const res=[zero,zero],gs=Array(4).fill(0n),hs=Array(4).fill(0n),quad=Array(3).fill(0n);
 let both=0n,n=0;
 const buf=new ArrayBuffer(8),dv=new DataView(buf);const fx=x=>{dv.setFloat64(0,x);return hex(dv.getBigUint64(0).toString(16));};
 const rg=rec.groups.map(fx),ww=rec.upper.map(r=>[div(one,fx(r[8]))[0]-I('.000001')[1],fx(r[7])[1]+I('.000001')[1]]);
 function W(l,r){let box=null;for(let g=0;g<ww.length;g++)if(rg[g+1][1]>=l[0]&&rg[g][0]<=r[1])box=box?hull(box,ww[g]):ww[g];if(!box)throw Error('radius missing');return box;}
 const symmetry=x=>[-mag(x),mag(x)];
 function cell(i,l,r,b,depth){if(!dl.some(v=>r>v[0][0]&&l<v[1][1]))return;
 if(depth>0){let h=halves(b),m=(l+r)>>1n;cell(i,l,m,h[0],depth-1);cell(i,m,r,h[1],depth-1);return;}
 let z=[l,r],wp=W(sub(add(point(l),root),I('.000000000002')),add(add(point(r),root),I('.000000000002'))),clockZ=[l-I('.000000000002')[1],r+I('.000000000002')[1]],jet=P.jet(clockZ),[u,up]=jet, p=add(union(b),symmetry(mul(wp,I('.000113'))));
 if(clockZ[0]>=I('1.74')[1] && clockZ[0]<=I('2.125')[1]){let g=cliGate(clockZ,I(2),I('2.125'),true,false),lo=A.jet(clockZ),hi=B.jet(clockZ),v=sub(hi[0],lo[0]),vp=sub(hi[1],lo[1]),e=mul(I(16384),I('.000004063'));
  u=add(u,symmetry(mul(e,mul(g[0],v))));up=add(up,symmetry(mul(e,add(mul(g[1],v),mul(g[0],vp)))));}
 u=add(u,symmetry(I('.00000030')));up=add(up,symmetry(I('.00000030')));
 const K=div(neg(up),sq(wp)),A0=add(mul(I(-2),u),mul(I(3),mul(K,p))),v=[zero,zero];
 for(let a=0;a<4;a++){let [lo,hi,j,sign]=dl[a];let ll=max(l,lo[0]),rr=min(r,hi[1]);if(ll>=rr)continue;
  let len=sub(hi,lo),x=div(sub([ll,rr],lo),len);x=[max(0n,x[0]),min(ONE,x[1])];let dx=div(mul(I(30),mul(sq(x),sq(sub(one,x)))),len);if(sign<0)dx=neg(dx);
  let ddx=div(mul(I(60),mul(mul(x,sub(one,x)),sub(one,mul(two,x)))),sq(len));
  let wx=div(dx,wp),hess=div(add(abs(ddx),abs(mul(u,dx))),sq(wp));
  gs[a]=max(gs[a],mag(wx));hs[a]=max(hs[a],mag(hess));v[j]=add(v[j],dx);
  // Length intersection with actual decimal endpoints (not the Q128 outward endpoints).
  let dw=[max(0n,min(r,hi[0])-max(l,lo[1])),max(0n,min(r,hi[1])-max(l,lo[0]))];
  res[j]=add(res[j],mul(dw,mul(A0,dx)));
 }
 let dt=point(r-l),Q=mul(I('1.5'),mul(abs(K),dt));
 quad[0]+=mag(mul(Q,sq(v[0])));quad[1]+=mag(mul(Q,mul(two,mul(v[0],v[1]))));quad[2]+=mag(mul(Q,sq(v[1])));
 both=max(both,mag(div(add(mul(I('1.97'),abs(v[0])),mul(I('1.50'),abs(v[1]))),wp)));n++;
 }
 for(let i=0;i<times.length-1;i++){const dt=sub(times[i+1],times[i]),b=hermite(Y[i][0],Y[i+1][0],dt);
 if(times[i][0]!==times[i][1]||dt[0]!==dt[1]||dt[0]%32n!==0n) throw Error('inexact dyadic scalar subdivision');
 let d=b.slice(1).map((x,k)=>div(mul(I(5),sub(x,b[k])),dt));cell(i,times[i][0],times[i+1][1],d,5);}
 return {n,D:res.map(x=>x.map(String)),gs:gs.map(String),hs:hs.map(String),quad:quad.map(String),both:String(both)};
}

const measured=price(inputs.slice(0,7),inputs[7],inputs[8],inputs[9]);
const [D,B]=measured.D.map(pair=>pair.map(BigInt));
function check(label,value){if(!value)throw Error(label);}
check('cell count',measured.n===5703);
check('negative chi derivative',D[0]>I('-4.632')[1]&&D[1]<I('-4.432')[0]);
check('positive phi derivative',B[0]>I('7.533')[1]&&B[1]<I('8.174')[0]);
check('quadratic whole form',measured.quad.every((z,i)=>BigInt(z)<I(['1.587','.557','25.7'][i])[0]));
check('two radial Hessians',measured.hs.slice(0,2).every(v=>BigInt(v)<I('19.32')[0])&&measured.hs.slice(2).every(v=>BigInt(v)<I('59.64')[0]));
check('two true radii',BigInt(measured.both)<I('8.783')[0]);
const E=I('.00000001080157'), mass=I('6.061'), k=I('10.001'), oldGrad=I('1.691'), slope=I('.000000000092'), log=I('.000000000002447');
const ra=I('.002'),rb=I('.00187'),r0=I('.0018');
const rr=div(r0,add(r0,mul(I('1.01'),ra)));
const grad=add(mul(E,sqrt(div(qr(22n,7n),mul(I(3),mul(ra,mul(rb,rr)))))),mul(I('.001'),add(ra,rb)));
check('full lift included in the meridian rectangle',grad[1]<I('.000012198144')[0]);
const ann=add(mul(E,add(mul(two,sqrt(mul(I('14.65'),mass))),mul(mul(I(3),oldGrad),sqrt(mul(k,mass))))),mul(I('1.5'),mul(k,sq(E))));
const cap=add(mul(two,I('.00000000001496')),add(mul(mul(I(3),oldGrad),I('.000000001766')),I('.00000000000003')));
const change=sub(ex(mul(two,log)),one), scale=ex(mul(two,log));
const met=add(mul(change,add(I(70),mul(I('1.5'),mul(mass,sq(oldGrad))))),mul(mul(slope,I(12)),add(mul(I('2.4'),add(mul(two,oldGrad),mul(I(3),mul(scale,mul(oldGrad,I('14.75')))))),mul(mul(I(3),slope),mul(sq(oldGrad),scale)))));
check('closed reference mean',add(I('.000000000001952'),add(ann,add(cap,met)))[1]<I('.00000086')[0]);
const e24=mul(mul(two,I('1.222896')),mul(I('1.01011'),add(mul(I('1.08378'),mul(I('12.90'),mul(sqrt(I(53)),I('.000000007480287')))),I('.00000003056446'))));
check('independent actual locking bracket',div(e24,I('1.4184'))[1]<I('.00000138')[0]);
check('closed-neighborhood locking bracket',add(I('.000000014'),div(add(e24,I('.000000174')),I('1.4183')))[1]<I('.00000153')[0]);
for(const [d,cp,sp,mu] of [[0,'.00000138','.00000099','.000001'],[1,'.00000153','.00000114','.00000144']]){
 const a=I(cp),e=I(sp),s=mixed=>mul(I(mixed),mul(a,e));
 const row=add(mul(I('1.587'),sq(a)),add(s('.557'),mul(I('25.7'),sq(e))));
 const lower=d?'7.532':'7.533',upper=d?'4.633':'4.632';
 const slack=sub(mul(I(lower),e),add(I(mu),add(row,mul(I(upper),a))));
 check('strict mean bracket',slack[0]>0n);
 if(d)check('all receiver means through 5e-8',slack[0]>I('.0000000579519')[1]);
 check('strict mean slope',sub(I(lower),add(mul(I('.557'),a),mul(I('51.4'),e)))[0]>I('7.531')[1]);
}
console.log(JSON.stringify({denominator:String(ONE),measure:measured,annulus:ann.map(String),disks:cap.map(String),metric:met.map(String),energyReadout:e24.map(String),fullLiftGradient:grad.map(String)},null,2));
