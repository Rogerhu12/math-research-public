'use strict';
// Complete initial world norm with each active spline row retained in the cylindrical frame.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const I = require('./3f95_short_waist_r433_opening_volterra.cjs').fixedPoint;
const support = require('./3f95_strong_waist_closed_bearing_initial_support.cjs');
const {frac:F,scale:S,add,sub,mul,div,sqr,sqrt,power,times} = I;
const zero=F(0),one=F(1),two=F(2),join=F(9,200);
const max=(a,b)=>a>b?a:b, abs=a=>[0n,max(-a[0],a[1])];
const norm=vector=>sqrt(vector.reduce((out,v)=>add(out,sqr(v)),zero));
const dig=buf=>crypto.createHash('sha256').update(buf).digest('hex');
const ids=['ed48d7a8020ee7eb9476977d505ebe6d292dbcc4ac2f9c311621618eab7f49d6','cc67bf3165f05bcf44013f096662665bb20875267ce6fceae96ac310fb04d75f'];
function dyadic(buf,j){
  const b=buf.readBigUInt64LE(j*8),e=Number((b>>52n)&2047n);
  if(e===2047)throw Error('nonfinite coefficient');
  let m=b&((1n<<52n)-1n);
  if(e)m=(m+(1n<<52n))<<BigInt(e-1);
  return b>>63n?-m:m;
}
const fromDyadic=m=>[m>>962n,-((-m)>>962n)];
function marker(raw){
  // sum +/- X((2j+1)pi/4)/4 kills all modes except the odd multiples of 2.
  // Its absolute value per surviving sine or cosine mode is at most one;
  // the actual values follow from these eight exact trigonometric entries.
  const root=sqrt(F(1,2));const cosine=[one,root,zero,times(-1,root),F(-1),times(-1,root),zero,root];
  const ends=[0,1].map(t=>{
    const vector=[zero,zero,zero];
    for(let f=0;f<207;f++){
      const k=Math.ceil(f/2),phase=f%2===0&&f>0?-2:0;
      let factor=zero;
      for(let j=0;j<4;j++)factor=add(factor,times(j%2?-1:1,cosine[(k*(2*j+1)+phase+8)%8]));
      factor=div(factor,F(4));
      for(let ax=0;ax<3;ax++){
        let coeff=0n;for(let l=0;l<17;l++)coeff+=BigInt(t&&l%2?-1:1)*dyadic(raw,((l*3)*3+ax)*207+f);
        vector[ax]=add(vector[ax],mul(factor,fromDyadic(coeff)));
      }
    }
    return norm(vector);
  });
  return sub(ends[1],ends[0]);
}
function profile(v,outer,early){
  const sign=outer?1:-1,base=outer?F(28,25):one;
  const beta=outer?[F(-3883029695,1e10)[0],F(-3883029692,1e10)[1]]:F(1,5);
  const w=sqrt(sub(two,sqr(v))),y=times(sign,mul(v,w)),t=sub(one,sqr(v));
  const yp=times(2*sign,div(t,w));
  const ypp=times(sign,sub(times(2,div(mul(v,t),power(w,3))),times(4,div(v,w))));
  const r=add(add(base,mul(F(3,4),y)),mul(beta,power(y,6)));
  const ry=add(F(3,4),times(6,mul(beta,power(y,5))));
  const rv=mul(ry,yp),rvv=add(mul(ry,ypp),times(30,mul(mul(beta,power(y,4)),sqr(yp))));
  const H=mul(F(5,4),add(sub(one,join),mul(F(2,7),sqr(join))));
  let f,fp,fpp;
  if(early){
    const x=div(v,join);f=mul(mul(sqr(join),power(x,5)),add(sub(one,x),mul(F(2,7),sqr(x))));
    fp=mul(mul(join,power(x,4)),add(sub(F(5),times(6,x)),times(2,sqr(x))));
    fpp=mul(power(x,3),add(sub(F(20),times(30,x)),times(12,sqr(x))));
  }else{f=add(sub(sqr(v),mul(join,v)),mul(F(2,7),sqr(join)));fp=sub(times(2,v),join);fpp=two;}
  return [[r,sub(H,mul(F(5,4),f))],[rv,mul(F(-5,4),fp)],[rvv,mul(F(-5,4),fpp)]];
}
function difference(row,r,z){
  const bound=row.map((axis,a)=>axis.reduce((s,q,f)=>{
    const ref=(a===0&&f===1)||(a===1&&f===2)?r:(a===2&&f===0)?z:zero;
    return add(s,abs(sub(q,ref)));
  },zero));
  return norm(bound);
}
function fieldCorrection(raw,level){
  const [spans,modes,degree]=level,nr=spans-1,nf=2*modes+1;
  if(raw.length!==8*(degree+1)*nr*nf*3)throw Error('wrong field byte count');
  let top=0n;
  for(let i=0;i<nr;i++){
    const xyz=[zero,zero,zero];
    for(let f=0;f<nf;f++)for(let a=0;a<3;a++){
      let coeff=0n;for(let l=0;l<=degree;l++)coeff+=dyadic(raw,((l*nr+i)*nf+f)*3+a);
      xyz[a]=add(xyz[a],abs(fromDyadic(coeff)));
    }
    top=max(top,norm(xyz)[1]);
  }
  return [0n,top];
}
function rootTable(size){
  let c=zero;
  for(let i=0;i<Math.log2(size)-2;i++)c=sqrt(div(add(one,c),two));
  const t=sqrt(sub(one,sqr(c))),out=[[one,zero]];
  for(let k=1;k<size;k++){
    const [x,y]=out[k-1];out.push([sub(mul(c,x),mul(t,y)),add(mul(t,x),mul(c,y))]);
  }
  return out;
}
function angularRows(buf,level,cells){
  const [spans,m,td]=level,nr=spans-1,nf=2*m+1,R=rootTable(2*cells);
  const half=F(22,7*cells),rows=[];
  for(let i=0;i<nr;i++){
    const cf=Array.from({length:nf},(_,f)=>[0,1,2].map(a=>{
      let v=0n;
      for(let l=0;l<=td;l++)v+=dyadic(buf,((l*nr+i)*nf+f)*3+a);
      return fromDyadic(v);
    }));
    const l1=d=>[0,1,2].map(a=>cf.reduce((v,q,f)=>add(v,times(Math.ceil(f/2)**d,abs(q[a]))),zero));
    const C=l1(0),D=l1(1),xy=mul(half,add(norm(C.slice(0,2)),norm(D.slice(0,2)))),ez=mul(half,D[2]);
    const expand=(v,del)=>[v[0]-del[1],v[1]+del[1]];
    const angles=[];
    for(let k=0;k<cells;k++){
      const j=2*k+1,[co,si]=R[j],xyz=[0,1,2].map(a=>cf.reduce((v,q,f)=>
        add(v,mul(q[a],R[(Math.ceil(f/2)*j)%R.length][f&&f%2===0?1:0])),zero));
      angles.push([expand(add(mul(co,xyz[0]),mul(si,xyz[1])),xy),
                   expand(sub(mul(co,xyz[1]),mul(si,xyz[0])),xy),
                   expand(xyz[2],ez)]);
    }
    rows.push(angles);
  }
  return rows;
}
function arcPanels(end,panels){
  let total=zero;const outer=[];
  for(const isOuter of [true,false])for(const early of [true,false]){
    const lo=early?zero:join,hi=early?join:isOuter?end:one,step=div(sub(hi,lo),F(panels));
    for(let i=0;i<panels;i++){
      const a=add(lo,times(i,step)),b=add(lo,times(i+1,step));
      const speed=norm(profile([a[0],b[1]],isOuter,early)[1]);
      const next=add(total,mul(step,speed));
      if(isOuter)outer.push([total[0],next[1]]);
      total=next;
    }
  }
  const outerLength=[outer[outer.length-1][0],outer[outer.length-1][1]];
  // The lower endpoint of the last cell's accumulated interval is also
  // a lower bound for the entire outer arc.
  const L=times(2,add(F(3,25),total));
  return outer.map(range=>div(sub(outerLength,range),L));
}
function certificate(dir,rawField,level,keep,expected,panels=1024){
  if(!Number.isSafeInteger(keep)||keep<1||keep>65)throw Error('span count');
  if(!level.every(n=>Number.isSafeInteger(n)&&n>0)||!Number.isSafeInteger(panels)||panels<16)throw Error('levels');
  if(dig(rawField)!==expected)throw Error('field SHA mismatch');
  const raw=[-1,1].map((side,i)=>{const b=fs.readFileSync(path.join(dir,'trace-'+side+'.bin'));if(dig(b)!==ids[i])throw Error('unregistered trace');return b;});
  const labels=marker(raw[0]),rows=raw.map(b=>support.endpoints(b));
  // This is the original upper bound for the union of the two complete native
  // wings. The attached portions are actual subsets of those same trace polynomials.
  const wing=BigInt(support.certify(rows[0],rows[1],16).wing_norm.numerator);
  const end=F(25*65-9*keep,25*65),edge=profile(end,true,false),[r,z]=edge[0],[rv,zv]=edge[1],[rvv,zvv]=edge[2];
  // Keep the signed radial first harmonic and the signed constant axial
  // component throughout the transport. Their cancellation is substantial.
  const er=Array.from({length:3},(_,a)=>Array.from({length:207},(_,f)=>(a===0&&f===1)||(a===1&&f===2)?one:zero));
  const ez=er.map((axis,a)=>axis.map((_,f)=>a===2&&f===0?one:zero));
  const lin=(...terms)=>er.map((row,a)=>row.map((_,f)=>terms.reduce((v,[q,t])=>add(v,mul(q,t[a][f])),zero)));
  const trup=rows[0][keep],trlo=rows[1][keep];
  const A=lin([F(1,2),trup[0]],[F(1,2),trlo[0]],[times(-1,r),er]);
  const B=lin([div(one,times(2,z)),trup[0]],[div(F(-1),times(2,z)),trlo[0]],[F(-1),ez]);
  const split=T=>[T[0][1],T[2][0],difference(T,T[0][1],T[2][0])];
  const a=split(A),b=split(B);
  const A1=times(2,div(rv,r)),A2=times(2,add(sqr(div(rv,r)),div(rvv,r)));
  const B1=add(zv,mul(z,div(rv,r))),B2=add(zvv,add(times(2,mul(zv,div(rv,r))),mul(z,div(rvv,r))));
  function residual(sgn,tr){
    const J1=lin([one,tr[1]],[times(-1,rv),er],[times(-sgn,zv),ez],[times(-1,A1),A],[times(-sgn,B1),B]);
    const J2=lin([one,tr[2]],[times(-1,rvv),er],[times(-sgn,zvv),ez],[times(-1,A2),A],[times(-sgn,B2),B]);
    return [split(J1),split(J2)];
  }
  const jumps=[residual(1,trup),residual(-1,trlo)];let shell=0n;
  const correction=fieldCorrection(rawField,level),control=angularRows(rawField,level,64),qpan=arcPanels(end,panels),spans=level[0];
  function enclose(v,p,q,sgn,outer,flat,idx){
    const ratio=div(p,r),weightA=sqr(ratio),weightB=times(sgn,mul(q,ratio)),terms=[[weightA,a],[weightB,b]];
    if(outer){
      const y=div(v,end),cube=power(y,3),diff=sub(one,y);
      // h1=-y^3(1-y)(4-3y), h2=y^3(1-y)^2/2.
      const h1=times(-1,mul(mul(cube,diff),sub(F(4),times(3,y))));
      const h2=mul(F(1,2),mul(cube,sqr(diff)));const J=jumps[sgn===1?0:1];
      terms.push([mul(end,h1),J[0]],[mul(sqr(end),h2),J[1]]);
    }
    let rPart=p,zPart=times(sgn,q),err=zero;
    for(const [w,t] of terms){rPart=add(rPart,mul(w,t[0]));zPart=add(zPart,mul(w,t[1]));err=add(err,mul(abs(w),t[2]));}
    let n=add(add(norm([rPart,zPart]),err),correction);
    if(flat)n=add(n,F(3,1e6));
    if(outer&&n[1]>F(183,100)[0]){
      const range=sgn===1?qpan[idx]:sub(one,qpan[idx]);
      let bound=add(sqr(rPart),sqr(zPart))[1];
      for(let i=0;i<control.length;i++){
        if(F(i-2,spans)[0]>range[1]||F(i+4,spans)[1]<range[0])continue;
        for(const [dr,dt,dz] of control[i]){
          const squared=add(add(sqr(add(rPart,dr)),sqr(dt)),sqr(add(zPart,dz)));
          bound=max(bound,squared[1]);
        }
      }
      const tight=add(sqrt([bound,bound]),err);
      if(tight[1]<n[1])n=tight;
    }
    shell=max(shell,n[1]);
  }
  for(const outer of [true,false])for(const early of [true,false]){
    const l=early?zero:join,h=early?join:outer?end:one;
    for(let i=0;i<panels;i++){
      const x=add(l,mul(F(i,panels),sub(h,l))),y=add(l,mul(F(i+1,panels),sub(h,l))),v=[x[0],y[1]];
      const [p,q]=profile(v,outer,early)[0];for(const sign of [-1,1])enclose(v,p,q,sign,outer,false,(early?0:panels)+i);
    }
  }
  for(const sgn of [-1,1])enclose(zero,[one[0],F(28,25)[1]],profile(zero,true,true)[0][1],sgn,false,true);
  const D=2n*max(wing,shell);
  const ratio=div(labels,[D,D]);const dec=(a,upper)=>String(upper?(a*10n**12n+S-1n)/S:a*10n**12n/S);
  return {input:expected,keep,level,panels,D_upper_1e12:dec(D,true),material_lower_1e12:dec(labels[0],false),ratio_lower_1e12:dec(ratio[0],false),wing_radius_upper_1e12:dec(wing,true),closed_return_radius_upper_1e12:dec(shell,true),field_correction_upper_1e12:dec(correction[1],true)};
}
if(require.main===module){const [dir,file,sha,keep,nr,nu,nt]=process.argv.slice(2);console.log(JSON.stringify(certificate(dir,fs.readFileSync(file),[nr,nu,nt].map(Number),Number(keep),sha)));}
module.exports={profile,dyadic,fromDyadic,fieldCorrection};
