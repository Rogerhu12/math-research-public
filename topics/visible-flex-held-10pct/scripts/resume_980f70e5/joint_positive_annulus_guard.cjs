"use strict";
/* Full original Darboux subsolution and exact angular period enclosures. */
const SCALE=1n<<240n;
const abs=x=>x<0n?-x:x, lo=(a,b)=>a/b-(a<0n&&a%b?1n:0n),hi=(a,b)=>-lo(-a,b);
const root=n=>{if(n<0n)throw Error("negative root");if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}};
class Q{
 constructor(a,b=1){if(a instanceof Q){this.l=a.l;this.h=a.h;return;}a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}this.l=lo(a*SCALE,b);this.h=hi(a*SCALE,b);}
 static box(l,h){let x=Object.create(Q.prototype);x.l=l;x.h=h;return x;}
 get n(){return this.l||this.h;}
 add(o){return Q.box(this.l+o.l,this.h+o.h);}
 sub(o){return Q.box(this.l-o.h,this.h-o.l);}
 mul(o){let t=[this.l*o.l,this.l*o.h,this.h*o.l,this.h*o.h];return Q.box(lo(t.reduce((a,b)=>a<b?a:b),SCALE),hi(t.reduce((a,b)=>a>b?a:b),SCALE));}
 div(o){if(o.l<=0n&&o.h>=0n)throw Error('interval division at zero');if(o.h<0n)return this.mul(new Q(-1)).div(o.mul(new Q(-1)));return this.mul(Q.box(lo(SCALE*SCALE,o.h),hi(SCALE*SCALE,o.l)));}
 pow(n){if(n<0)return new Q(1).div(this.pow(-n));let a=this,y=new Q(1);while(n){if(n&1)y=y.mul(a);a=a.mul(a);n>>=1;}return y;}
 abs(){return Q.box(this.l>0n?this.l:this.h<0n?-this.h:0n,abs(this.l)>abs(this.h)?abs(this.l):abs(this.h));}
 sqrt(){return Q.box(root(this.l*SCALE),root(this.h*SCALE)+1n);}
}
function dec(s){let neg=s[0]==='-';let [a,b='']=(neg?s.slice(1):s).split('.');return new Q((neg?-1n:1n)*BigInt(a+b),10n**BigInt(b.length));}

const q=(a,b=1)=>new Q(a,b),zero=q(0),one=q(1);
function fl(x){if(!Number.isFinite(x))throw Error('nonfinite word');if(x===0)return zero;const d=new DataView(new ArrayBuffer(8));d.setFloat64(0,x);const bits=d.getBigUint64(0),e=Number((bits>>52n)&2047n),frac=bits&((1n<<52n)-1n),m=(bits>>63n?-1n:1n)*(e?frac+(1n<<52n):frac),shift=(e||1)-1075;return shift>=0?q(m<<BigInt(shift)):q(m,1n<<BigInt(-shift));}
function repr(p){const c=Number(p.l+p.h)/(2*Number(SCALE));const x=fl(c);let err=p.sub(x).abs();if(err.h>dec('.000000000000001').mul(x.abs()).h+(SCALE>>166n))throw Error('inaccurate coefficient');return c;}
function trig(N){const angle={};let c=zero;for(let n=4;n<N;n*=2)c=one.add(c).div(q(2)).sqrt();const s=one.sub(c.mul(c)).sqrt(),C=[],B=[];let u=one,v=zero;for(let j=0;j<N;j++){const uc=Number(u.l+u.h)/(2*Number(SCALE)),vs=Number(v.l+v.h)/(2*Number(SCALE));if(u.sub(fl(uc)).abs().h>dec('.000000000000001').h||v.sub(fl(vs)).abs().h>dec('.000000000000001').h)throw Error('trig');C.push(uc);B.push(vs);let t=u.mul(c).sub(v.mul(s));v=u.mul(s).add(v.mul(c));u=t;}return {C,B};}
const PIUP=355/113;
const wins=[[50,250],[100,280],[100,280],[18,100],[150,285],[200,285],[30,160],[65,220],[45,120],[120,200],[200,250],[30,70],[240,285]];
function metricRange(r,R,W,co,mid){
 const wbase=q(15,8).mul(W).div(R),u=r.div(R).pow(2),w0=wbase.mul(r).mul(one.sub(q(2,3).mul(u)).add(q(1,5).mul(u.pow(2)))),wp0=wbase.mul(one.sub(u).pow(2));
 let w=w0,wp=wp0;for(let k=0;k<wins.length;k++){const [j,d]=wins[k];
  if(!(mid>j/1000&&mid<d/1000))continue;const a=q(j,1000),width=q(d-j,1000),t=r.sub(a).div(width),k1=t.mul(one.sub(t)),b=q(64).mul(k1.pow(3)),bd=q(192).mul(k1.pow(2)).mul(one.sub(q(2).mul(t))).div(width);
  if(k===1){w=w.sub(co[k].mul(w0).mul(b));wp=wp.sub(co[k].mul(wp0.mul(b).add(w0.mul(bd))));}
  else{w=w.add(co[k].mul(b));wp=wp.add(co[k].mul(bd));}
 }
 const E=one.add(w.pow(2)),p=r.mul(w).mul(wp);return [r,E,p];
}
function exactMetric(r,R,W,co,mid){return metricRange(r,R,W,co,mid).map(repr);}
function derivativeRows(left,right,h){
 const M=left[0].length-1,fields=Array.from({length:5},()=>Array.from({length:6},()=>new Float64Array(M+1)));const sgn=q(-1),h2=h.pow(2);
 for(let j=0;j<=M;j++){
  const [z,s,a]=left.map(v=>fl(v[j]).mul(sgn)),[Z,S,A]=right.map(v=>fl(v[j]).mul(sgn));
  const c=h.mul(s),v=h2.mul(a).div(q(2)),D=Z.sub(z).sub(c).sub(v),f=h.mul(S).sub(c).sub(v.mul(q(2))),g=h2.mul(A).sub(v.mul(q(2)));
  const cc=[z,c,v,D.mul(q(10)).sub(f.mul(q(4))).add(g.div(q(2))),D.mul(q(-15)).add(f.mul(q(7))).sub(g),D.mul(q(6)).sub(f.mul(q(3))).add(g.div(q(2)))];
  const k=2*j;for(let i=0;i<6;i++){const b=cc[i];
    fields[0][i][j]=repr((cc[i+1]||zero).mul(q(i+1)).div(h));
    fields[1][i][j]=repr((cc[i+2]||zero).mul(q((i+1)*(i+2))).div(h2));
    fields[2][i][j]=repr(b.mul(q(-k)));fields[3][i][j]=repr(b.mul(q(-k*k)));
    fields[4][i][j]=repr((cc[i+1]||zero).mul(q(-(i+1)*k)).div(h));
  }
 }return fields;
}
function turnRows(fields,N,tab){
 const L=N/2+1;
 return fields.map((F,fi)=>{let size=0;const trig=(fi===2||fi===4)?tab.B:tab.C;
  const vals=F.map(row=>{const xo=new Float64Array(L);for(let m=0;m<row.length;m++){let c=row[m];size+=Math.abs(c);for(let j=0;j<L;j++)xo[j]+=c*trig[(j*m)&(N-1)];}return xo;});return {v:vals,size:(1+1e-10)*size+1e-44};
 });
}
function bounds(varmag){
 const form=(a,e)=>[a*(1+1e-12)+1e-44,e*(1+1e-12)+1e-44];
 const mult=(x,y)=>form(x[0]*y[0],x[0]*y[1]+y[0]*x[1]+x[1]*y[1]+1e-15*x[0]*y[0]);const add=(x,y)=>form(x[0]+y[0],x[1]+y[1]+1e-15*(x[0]+y[0]));
 const [r,E,p,s,a,zt,tt,st]=varmag.map((m,i)=>form(m,(i<3?1e-13:1e-11)*m));
 const r2=mult(r,r),r3=mult(r2,r),rs=mult(r,s),er2=mult(E,r2);
 const bn=add(mult(E,tt),rs),jn=add(mult(r2,a),mult(p,tt)),v=add(mult(r,st),zt);
 const parts=[mult(mult(er2,a),tt),mult(mult(r3,a),s),mult(mult(p,rs),tt),mult(E,mult(v,v)),mult(p,r2),mult(mult(p,zt),zt)];
 return [parts.reduce(add)[1],bn[1],jn[1]];
}
function measure(jets,rat,raw,geo,hex,select,N=1024,J=128){
 const tab=trig(N),rTab=trig(2*J);const R=fl(hex(raw.R_hex)),W=fl(hex(raw.W_hex)),gco=geo.coefficients_hex.map(x=>fl(hex(x))),out=[];
 // N is rows in one material pi-period. In the doubled-angle variable the
 // three signed polynomials have angular degree at most 192 and radial degree at most 40.
 const angularDegree=2*(jets[0][0].length-1);
 if(!Number.isInteger(Math.log2(N))||N<1024||J<128||1/((1-.5*(angularDegree*PIUP/N)**2)*(1-.5*(40*PIUP/(2*J))**2-4e-15*40**2))>=1.5)throw Error('norming grid');
 for(let i of select){const [l0,l1]=rat[i],[h0,h1]=rat[i+1],l=q(l0,l1),h=q(h0,h1),dr=h.sub(l),lf=l0/l1,hf=h0/h1;
  if(wins.flat().some(t=>lf<t/1000-1e-14&&t/1000<hf-1e-14))throw Error('unresolved support');
  const cols=turnRows(derivativeRows(jets[i],jets[i+1],dr),N,tab);
  const outv=cols.map(o=>new Float64Array(N/2+1));
  let Nmax=0,blo=Infinity,bhi=-Infinity,jlo=Infinity,jhi=-Infinity,absP=0;
  for(let j=0;j<=J;j++){
   const t=Math.max(0,Math.min(1,(1-rTab.C[j])/2)),rq=l.add(dr.mul(fl(t)));
   const [r,E,p]=exactMetric(rq,R,W,gco,(lf+hf)/2),r2=r*r,r3=r2*r;
   absP=Math.max(absP,Math.abs(p));
   for(let n=0;n<5;n++){let target=outv[n],c=cols[n].v;for(let k=0;k<target.length;k++){target[k]=c[0][k]+t*(c[1][k]+t*(c[2][k]+t*(c[3][k]+t*(c[4][k]+t*c[5][k]))));}}
   const [sv,av,zv,tv,mv]=outv;for(let k=0;k<sv.length;k++){const s=sv[k],a=av[k],z=zv[k],tt=tv[k],st=mv[k];
    const bn=E*tt+r*s,jn=r2*a-p*tt,v=r*st-z,nv=E*r2*a*tt+r3*a*s-p*(r*s)*tt-E*(v*v)-p*r2+(p*z)*z;
    Nmax=Math.max(Nmax,Math.abs(nv));blo=Math.min(blo,bn);bhi=Math.max(bhi,bn);jlo=Math.min(jlo,jn);jhi=Math.max(jhi,jn);
   }
  }
  const [en,eb,ej]=bounds([hf*1.00000000001,1.01,absP*(1+1e-10)+1e-40,...cols.map(o=>o.size)]);
  // A binary representative of each nearly equispaced Chebyshev node is within 2e-15 in the polynomial variable. Markov costs <=40^2 times that relative to the sup norm.
  const fN=1.5*(Nmax+en)*(1+1e-11),bcn=(blo+bhi)/2,jcn=(jlo+jhi)/2;
  const bN=bcn-1.5*((bhi-blo)/2+eb)-1e-12*(Math.abs(bhi)+Math.abs(blo)+eb+1e-30);
  const jN=jcn+1.5*((jhi-jlo)/2+ej)+1e-12*(Math.abs(jhi)+Math.abs(jlo)+ej+1e-30);
  const EF=fN/(lf**4)*(1+1e-10),bn=bN/(bN>=0?hf**2:lf**2),jn=Math.max(0,jN)/lf**2;
  out.push([i,EF,bn-1e-10*(Math.abs(bn)+1e-30),jn+1e-10*(Math.abs(jn)+1e-30),Nmax/(lf**4),en/(lf**4)]);
 }
 return out;
}function endTurns(jets,rat,raw,geo,hex,values) {
 const n=8,M=jets[0][0].length-1,N=Math.max(4096,2**Math.ceil(Math.log2((4*n+2)*M+1))); if(N<=(4*n+2)*M)throw Error("angular polynomial alias");
 const tab=trig(N),errTrig=dec(".000000000000001"),C=tab.C.map(v=>fl(v).add(Q.box(-errTrig.h,errTrig.h))),S=tab.B.map(v=>fl(v).add(Q.box(-errTrig.h,errTrig.h)));
 const R=fl(hex(raw.R_hex)),W=fl(hex(raw.W_hex)),co=geo.coefficients_hex.map(h=>fl(hex(h)));
 const output=[];
 for(const [ix,deltaWord]of values){
  const [n0,n1]=rat[ix],r=q(n0,n1),mid=ix===0?(rat[0][0]/rat[0][1]+rat[1][0]/rat[1][1])/2:(rat[ix][0]/rat[ix][1]+rat[ix-1][0]/rat[ix-1][1])/2;
  const em=exactMetric(r,R,W,co,mid)[1],small=dec('.000000000000002'),E=fl(em).add(Q.box(-small.h,small.h));
  const [ht,dr]=jets[ix],y=dec(deltaWord),sp=dr.map(v=>fl(v).mul(q(-1)));sp[0]=sp[0].add(y);
  const tp=ht.map((v,j)=>fl(v).mul(q((2*j)**2)).div(r)),t=ht.map((v,j)=>fl(v).mul(q(2*j)).div(r));
  const mag=f=>f.reduce((u,v)=>u.add(v.abs()),zero),xs=mag(sp),xt=mag(t),xv=mag(tp),S0=xs.pow(2).div(E).add(xt.pow(2)),T0=xt.pow(2);
  const er=S0.pow(n+1).div(one.sub(S0)).mul(one.add(xs.mul(xv).div(one.sub(T0)))).add(xs.mul(xv).mul(T0.pow(n+1)).div(one.sub(T0)).div(one.sub(S0)));
  let mean=zero;for(let j=0;j<=N/2;j++){
    let a=zero,b=zero,c=zero;
    for(let m=0;m<=M;m++){const k=(m*j)&(N-1);a=a.add(sp[m].mul(C[k]));b=b.add(t[m].mul(S[k]));c=c.add(tp[m].mul(C[k]));}
    const bb=b.pow(2),D=one.sub(bb).sub(a.pow(2).div(E));
    const o=one.add(a.mul(c).div(one.sub(bb))).div(E.mul(D).sqrt());mean=mean.add(o.mul(q(j&&j<N/2?2:1)));
  }
  const spin=mean.div(q(N)).sub(one).add(Q.box(-2n*er.h,2n*er.h));
  output.push({ix,deltaWord,scaled_lower:spin.l.toString(),scaled_upper:spin.h.toString(),lo:Number(spin.l)/Number(SCALE),hi:Number(spin.h)/Number(SCALE),tail:Number(er.h)/Number(SCALE)});
 }return output;
}function closure(rows,rat,jets){
 let y=dec('-.0000002'),rowsOut=[],grad=zero,minB=q(100),minF=q(1),shift=zero;
 const strict=dec('.0000001');
 for(let i=rat.length-2;i>=0;i--){
  let [ix,FF,BB,JJ]=rows[i];if(ix!==i)throw Error('cell order');
  const l=q(...rat[i]),h=q(...rat[i+1]),w=h.sub(l),F=fl(FF),B=fl(BB),j=fl(JJ),fac=10n**12n;
  let d=zero,word=0n,success=false,v,margin,bc;
  for(let k=0;k<100;k++){
    v=y.sub(d.mul(w)).div(l);bc=B.add(v);
    if(bc.l<=0n)throw Error('tangential support '+i);
    margin=v.mul(j).add(d.mul(bc)).sub(F);if(margin.l>=strict.h){success=true;break;}
    let need=F.add(strict).sub(v.mul(j)).div(bc),next=hi(need.h*fac,SCALE);
    word=next+(next+999n)/1000n+1n;d=q(word,fac);
  }
  if(!success)throw Error('slope '+i);
  const newY=y.sub(d.mul(w));shift=shift.sub(y.add(newY).mul(w).div(q(2)));
  rowsOut.push([i,word.toString(),newY.l.toString(),margin.l.toString(),bc.l.toString()]);
  if(bc.l<minB.l)minB=bc;if(margin.l<minF.l)minF=margin;
  const polys=derivativeRows(jets[i],jets[i+1],w);
  const size=(F)=>{let x=0;for(let p of F)for(let c of p)x+=Math.abs(c);return fl(x*(1+1e-10)+1e-44);};
  const gg=size(polys[0]).pow(2).add(size(polys[2]).div(l).pow(2)).sqrt();
  if(gg.h>grad.h)grad=gg;y=newY;
 }
 const tp=y.abs().div(dec('.00728')),all=grad.add(y.abs()).add(tp.mul(dec('.071')));
 if(all.h>=dec('.1').l)throw Error('gradient over certificate');
 return {scale:SCALE.toString(),minimum_corrected_EB:Number(minB.l)/Number(SCALE),minimum_corrected_EF:Number(minF.l)/Number(SCALE),inner_y:[Number(y.l)/Number(SCALE),Number(y.h)/Number(SCALE)],plus_parameter_upper:Number(tp.h)/Number(SCALE),trial_gradient_upper:Number(grad.h)/Number(SCALE),all_gradient_upper:Number(all.h)/Number(SCALE),original_inner_relative_shift:Number(shift.h)/Number(SCALE),signed_rows:rowsOut.reverse()};
}
function verify(w,rawB,geoB){
 const {hash,words,grid}=require('./joint_positive_height.cjs'),{hex}=require('./raw100_inward_height.cjs');
 const raw=JSON.parse(rawB),geo=JSON.parse(geoB),j=w.jets,rat=w.radial;
 const id={field:hash(words(w.field)),jets:hash(words(j.flat(2))),outer:hash(words([...w.outer.height,...w.outer.radial])),grid:hash(JSON.stringify(rat)+'\n')};
 if(w.raw!==hash(rawB)||w.geometry!==hash(geoB)||w.raw!=='9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7'||w.geometry!=='acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5')throw Error('physical input identity');
 if(JSON.stringify(id)!==JSON.stringify(w.arrays)||JSON.stringify(rat)!==JSON.stringify(grid())||j.length!==314||!j.every(z=>z.length===3&&z.every(q=>q.length===97)))throw Error('scientific arrays');
 if(w.control!=='ecd18c35cfc2ca7716a2a1756e7f919221bac42041e9382547195ea28894d15d')throw Error('R243 joint-16 control identity');
 {
  const original=['b959ca6bbd2c63997c7ca86bfaee06aa000a756c434746f31c088967abdfd5d6','04fd544ed92b1c2016991e381716fa369d67da5c5d00f62f12bf43f17bd8037b','9a056191c89e1046e28203eb60cd13b39966a81eaf213bac671a799761959178','0d923d08dc744d784075b2c2d9978706c7b838bdafcf2480104b6a554cffa7e0'];
  if(Object.values(id).some((h,i)=>h!==original[i]))throw Error('R243 byte identity');
 }
 for(let k=1;k<=96;k++)if(j[0][0][k] !== (w.inner[0][k]||0)||j[313][0][k] !== (w.outer.height[k]||0))throw Error('nonconstant trace');
 const field=measure(j,rat,raw,geo,hex,Array.from({length:313},(_,i)=>i)),cone=closure(field,rat,j);
 const rotation=endTurns(j,rat,raw,geo,hex,[[0,'0'],[313,'-.0000002']]);
 if(BigInt(rotation[0].scaled_lower)<=0n||BigInt(rotation[1].scaled_upper)>=0n)throw Error('no signed period bracket');
 return {control:w.control,raw:w.raw,original_geometry:w.geometry,arrays:id,cell_count:field.length,continuous_cells:field,barrier:cone,rotation};
}
module.exports={verify,measure,closure,endTurns,metricRange,derivativeRows,trig,Q,q,fl,dec,hi,SCALE};
if(require.main===module){const fs=require('node:fs'),[w,r,g,o]=process.argv.slice(2),z=verify(JSON.parse(fs.readFileSync(w)),fs.readFileSync(r),fs.readFileSync(g));fs.writeFileSync(o,JSON.stringify(z)+'\n');}
