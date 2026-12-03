"use strict";
const {Q}=require("./keep_macro_variable_anisotropy.cjs");
const q=(a,b=1n)=>new Q(a,b),zero=q(0),one=q(1),abs=n=>n<0n?-n:n,hi=(a,b)=>a/b+(a%b?1n:0n);
const D0=25n*(1n<<56n),scale=1n<<110n,Jden=2n*scale*D0*D0,Gden=4n*Jden*Jden;
const tick=x=>BigInt(Math.round(x*2**110));
function knot(x){if(x===.28)return D0*7n/25n;if(x===.285)return D0*57n/200n;return BigInt(x*2**56)*25n;}
function signedHex(s){const a=/^(-?)0x([\da-f]+)\.([\da-f]*)p([+-]?\d+)$/.exec(s);if(!a)throw Error("word");const v=(a[1]?-1n:1n)*BigInt("0x"+a[2]+a[3]),n=4*a[3].length-Number(a[4]);return n>=0?q(v,1n<<BigInt(n)):q(v<<BigInt(-n));}
const sum=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,j)=>(a[j]||zero).add(b[j]||zero));
const mul=(a,b)=>{const c=Array(a.length+b.length-1).fill(zero);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=c[i+j].add(a[i].mul(b[j]));return c;};
const times=(a,b)=>a.map(z=>z.mul(b)),prod=(a,n)=>{let c=[one];for(let j=0;j<n;j++)c=mul(c,a);return c;};
const C=(n,j)=>{if(j<0||j>n)return 0n;let v=1n;for(let i=1;i<=j;i++)v=v*BigInt(n+1-i)/BigInt(i);return v;};
function prescribed(raw,geo,low,h){
 const R=signedHex(raw.R_hex),W=signedHex(raw.W_hex),r=[q(low,D0),q(h,D0)],u=times(r,one.div(R)),u2=mul(u,u);
 const base=times(mul(u,sum([one],sum(times(u2,q(-2,3)),times(mul(u2,u2),q(1,5))))),W.mul(q(15,8)));
 const windows=[[50,250],[100,280],[100,280],[18,100],[150,285],[200,285],[30,160],[65,220],[45,120],[120,200],[200,250],[30,70],[240,285]];
 if(geo.metric!=="c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159"||geo.coefficients_hex.length!==13)throw Error("Original metric");
 let w=base;
 for(let j=0;j<windows.length;j++){let [a,b]=windows[j].map(n=>q(n,1000)),end=r[0].add(r[1]);if(r[0].cmp(b)>=0||end.cmp(a)<=0)continue;
   if(r[0].cmp(a)<0||end.cmp(b)>0)throw Error("Unsplit metric window");
   const t=times(sum(r,[a.neg()]),one.div(b.sub(a))),bell=times(prod(mul(t,sum([one],times(t,q(-1)))),3),q(64).mul(signedHex(geo.coefficients_hex[j])));
   w=sum(w,j===1?times(mul(base,bell),q(-1)):bell);
 }
 return [times(sum([one],mul(w,w)),q(h,D0).pow(2)),[zero],mul(r,r)];
}
function hermite(a,b,h){
 const v=2n*D0*D0*tick(a[0]),d=2n*h*D0*tick(a[1]),dd=h*h*tick(a[2]),V=2n*D0*D0*tick(b[0]),D=2n*h*D0*tick(b[1]),DD=h*h*tick(b[2]),g=V-v-d-dd,p=D-d-2n*dd,l=DD-dd;
 return [v,d,dd,10n*g-4n*p+l,-15n*g+7n*p-2n*l,6n*g-3n*p+l];
}
function pack(a,bits){
 const width=bits/4,base=1n<<BigInt(bits);let words=[],carry=0n;
 for(const v of a){let z=v+carry;carry=z<0n?-1n:0n;if(carry)z+=base;words.push(z.toString(16).padStart(width,"0"));}
 const out=BigInt("0x"+words.reverse().join(""));return out+carry*(1n<<BigInt(a.length*bits));
}
function unpack(z,bits,len){
 let s=z<0n?-1n:1n,buf=abs(z).toString(16),ww=bits/4,base=1n<<BigInt(bits),half=base>>1n,carry=0n,a=[];
 for(let j=0;j<len;j++){let end=buf.length-j*ww;let v=(end>0?BigInt("0x"+buf.slice(Math.max(0,end-ww),end)):0n)+carry;
  carry=v>=half?1n:0n;a.push(s*(v-carry*base));}
 return a;
}
function numerator(field,ix){
 const m=field.orders,L=4*m+1,low=knot(field.knots[ix]),h=knot(field.knots[ix+1])-low;
 const groups=[];let max=0n;
 for(let axis=0;axis<3;axis++){const t=Array(5*L).fill(0n),th=Array(6*L).fill(0n),parity=axis===2?0:1,a=field.axes[axis][ix],b=field.axes[axis][ix+1];
    for(let j=0;j<a[0].length;j++){const k=2*j+parity,p=hermite(a.map(z=>z[j]),b.map(z=>z[j]),h);if((axis===0||axis===1)&&k===1){p[0]+=Jden*low/D0;p[1]+=Jden*h/D0;}
      for(let n=0;n<6;n++){const z=p[n],inds=k?[-k,k]:[0];for(let ff of inds){
        const v=axis===1?(ff>0?-z:z):k?z:2n*z,i=ff+m;
        th[n*L+i]=BigInt(ff)*v;if(n)t[(n-1)*L+i]=BigInt(n)*v;
      }}
    }
    for(let v of [...t,...th])if(abs(v)>max)max=abs(v);groups.push([t,th]);
 }
 const bits=4*Math.ceil((2*max.toString(2).length+Math.ceil(Math.log2(24*(2*m+1)))+8)/4);
 const prod=[0n,0n,0n];for(let axis=0;axis<3;axis++){const [t,th]=groups[axis].map(x=>pack(x,bits)),sg=axis===1?-1n:1n;prod[0]+=sg*t*t;prod[1]+=sg*t*th;prod[2]-=sg*th*th;}
 const deg=[8,9,10];return {int:prod.map((z,i)=>unpack(z,bits,(deg[i]+1)*L)),L,m,deg,low,h};
}
function bound(field,i,raw,geo){
 const {int,L,m,deg,low,h}=numerator(field,i),W=prescribed(raw,geo,low,h),ub=[];
 for(let g=0;g<3;g++){
  const n=deg[g],nn=Math.max(n,W[g].length-1),den=Array.from({length:n+1},(_,j)=>C(n,j)).reduce((a,b)=>a*b,1n),ww=Array.from({length:n+1},(_,a)=>Array.from({length:a+1},(_,j)=>C(a,j)*(den/C(n,j))));
  let tot=0n;for(let k=0;k<L;k++){if(k===2*m)continue;const z=Array.from({length:n+1},(_,j)=>int[g][j*L+k]);let pk=0n;
    for(let a=0;a<=n;a++){let v=0n;for(let j=0;j<=a;j++)v+=ww[a][j]*z[j];if(abs(v)>pk)pk=abs(v);}tot+=pk;
  }
  const constant=Array.from({length:nn+1},(_,j)=>q(j<=n?int[g][j*L+2*m]:0n,Gden).sub(W[g][j]||zero));let mx=zero;
  for(let a=0;a<=nn;a++){let v=zero;for(let j=0;j<=a;j++)v=v.add(q(C(a,j),C(nn,j)).mul(constant[j]));if(v.abs().cmp(mx)>0)mx=v.abs();}
  const normal=g===0?q(h,D0).pow(2):g===1?q(h*low,D0*D0):q(low,D0).pow(2);
  ub.push(q(tot,den*Gden).add(mx).div(normal));
 }
 const diag=ub[0].cmp(ub[2])>0?ub[0]:ub[2],B=diag.add(ub[1]);return {entries:ub.map(q=>q.num()),U:B.num(),rational:B.toString()};
}
function sqUp(x){
 if(x.n<0n)throw Error("Negative radicand");const p=1n<<128n,a=hi(x.n*p*p,x.d);let y=1n<<BigInt(Math.ceil(a.toString(2).length/2));while(true){let z=(y+a/y)/2n;if(z>=y)break;y=z;}return q((y*y<a?y+1n:y),p);
}
function min(a,b){return a.cmp(b)<0?a:b;}function max(a,b){return a.cmp(b)>0?a:b;}
function geometry(raw,field,ix){
 const m=field.orders,low=knot(field.knots[ix]),h=knot(field.knots[ix+1])-low,r=q(low,D0),top=q(low+h,D0),width=q(h,D0),polar=signedHex(raw.z_mean_hex),rows=[];
 for(let a=0;a<3;a++){const JA=field.axes[a][ix],JB=field.axes[a][ix+1],nmode=JA[0].length,S=Array.from({length:3},()=>[0n,0n,0n]),den=60n;
  for(let j=0;j<nmode;j++){const p=hermite(JA.map(v=>v[j]),JB.map(v=>v[j]),h),k=BigInt(2*j+(a===2?0:1));let poly=p;
   for(let d=0;d<3;d++){
    const n=5-d;let bd=0n;for(let t=0;t<=n;t++){let z=0n;for(let l=0;l<=t;l++){const w=C(n,l);if(den%w)throw Error("Bernstein denominator");z+=C(t,l)*(den/w)*poly[l];}bd=bd>abs(z)?bd:abs(z);}
    for(let angular=0;angular<=2-d;angular++)S[d][angular]+=bd*k**BigInt(angular);
    poly=poly.slice(1).map((z,l)=>BigInt(l+1)*z);
   }
  }
  rows.push(S.map((v,d)=>v.map(z=>q(z,den*Jden).div(width.pow(d)))));
 }
 const et=rows.slice(0,2).reduce((s,U)=>s.add(U[1][0]).add(U[0][1].div(r)),zero);
 if(et.cmp(one)>=0)throw Error("Nonpositive horizontal differential");
 const shift=rows[0][0][0].add(rows[1][0][0]),xmin=one.sub(et),slope=rows[2][1][0].add(rows[2][0][1].div(r)).div(xmin);
 const H=rows.reduce((z,u)=>z.add(max(u[2][0],u[0][2].div(r.pow(2)).add(u[1][0].div(r)))).add(u[1][1].div(r)).add(u[0][1].div(r.pow(2))),zero);
 const nz=one.div(sqUp(one.add(slope.pow(2)))),rad=top.add(shift),zabs=rows[2][0][0];
 const result={K:H.div(xmin.pow(2)),eta:et,nz,support:polar.sub(zabs).sub(rad.mul(slope)).mul(nz),radius:sqUp(rad.pow(2).add(polar.add(zabs).pow(2))),det:r.mul(xmin).sub(shift.mul(one.add(et)))};
 return Object.fromEntries(Object.entries(result).map(([k,v])=>[k,v.toString()]));
}
/* Exact point readbacks from six separate real Hermite endpoint basis functions. */
function directPoint(field,ix,t){
 const low=knot(field.knots[ix]),h=knot(field.knots[ix+1])-low,H=q(h,D0),r=q(low,D0).add(H.mul(t));
 const funcs=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,1,-3,3,-1],
              [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,1,-2,1]];
 const evalP=(a,order)=>a.reduce((v,z,k)=>k<order?v:v.add(q(z*(order?k:1)).mul(t.pow(k-order))),zero);
 const CC=[1,1,0,-1,-1,-1,0,1],SS=[0,1,1,1,0,-1,-1,-1],dot=[zero,zero,zero];
 for(let d=0;d<3;d++){
  const rr=field.axes[d],par=d===2?0:1;let radial=d<2?H:zero,angular=d===0?r.neg():d===1?r:zero;
  for(let j=0;j<rr[ix][0].length;j++){const k=2*j+par,co=CC[k%8],si=SS[k%8],basis=d===1?si:co,dp=d===1?co:-si;
   for(let a=0;a<6;a++){const v=q(tick(rr[ix+(a>=3?1:0)][a%3][j]),scale).mul(H.pow(a%3)).mul(a%3===2?q(1,2):one);
    radial=radial.add(v.mul(evalP(funcs[a],1)).mul(q(basis)));angular=angular.add(v.mul(evalP(funcs[a],0)).mul(q(k*dp)));}
  }
  const factor=d<2?q(1,2):one;for(const [i,v]of [radial.pow(2),radial.mul(angular),angular.pow(2)].entries())dot[i]=dot[i].add(factor.mul(v));
 }
 const {int,L,m,deg}=numerator(field,ix);
 for(let d=0;d<3;d++){let val=zero;
  for(let j=0;j<=deg[d];j++){let x=0n;for(let k=-2*m;k<=2*m;k++){if(k%2)continue;const l=(k%8+8)%8;x+=BigInt(d===1?-SS[l]:CC[l])*int[d][j*L+k+2*m];}
   val=val.add(q(x,Gden).mul(t.pow(j)));}
  if(val.cmp(dot[d])!==0)throw Error("Direct point mismatch at physical pi/4, row "+d);
 }
 return true;
}
function exactInner(raw,field,r=q(1283,5000)){
 const left=knot(field.knots[0]),h=knot(field.knots[1])-left,H=q(h,D0),t=r.sub(q(left,D0)).div(H);
 if(t.cmp(zero)<0||t.cmp(one)>0)throw Error("Physical radius outside first finite cell");
 const jet=Array.from({length:3},(_,a)=>Array.from({length:3},(_,d)=>field.axes[a][0][0].map((_,j)=>{
  const p=hermite(field.axes[a][0].map(s=>s[j]),field.axes[a][1].map(s=>s[j]),h);
  let value=zero;for(let k=d;k<=5;k++)value=value.add(q(p[k],Jden).mul(q(d===2?k*(k-1):d===1?k:1)).mul(t.pow(k-d)));value=value.div(H.pow(d));
  if(a<2&&j===0&&d===0)value=value.add(r);if(a<2&&j===0&&d===1)value=value.add(one);if(a===2&&j===0&&d===0)value=value.add(signedHex(raw.z_mean_hex));return value.toString();
 })));
 return {exact_radius:r.toString(),stored_left:q(left,D0).toString(),displacement:r.sub(q(left,D0)).toString(),order:"jet[XYZ axis][physical radial derivative 0..2][increasing angular frequency]; x,y odd cosine,sine; z even cosine including zero",jet};
}
module.exports={bound,geometry,directPoint,exactInner,Q,q};
