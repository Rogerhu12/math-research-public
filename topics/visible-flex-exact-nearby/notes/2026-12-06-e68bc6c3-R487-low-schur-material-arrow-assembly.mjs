import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {I,as,ONE,one,two,add,sub,mul,div,sq,zero,absTop,max,ep,upper}=pairedFieldPrimitives();
const pt=n=>[n,n],mx=(x,y)=>(x*y+ONE-1n)/ONE;
function isq(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=x=>[isq(x[0]*ONE),isq(x[1]*ONE)+1n],hi=q=>upper(q[1]);
export function actualFrozenKWBound(harmonic,normalization){
 const columns=Array.from({length:harmonic.degree+1},(_,j)=>harmonic.H.reduce((v,row)=>max(v,absTop(as(row[j]))),0n));
 let imaginary=zero;for(let j=1;j<columns.length;j++){const p=mul(I('.12'),I(j)),ex=ep(p[1]),sh=div(sub(ex,div(one,ex)),two);imaginary=add(imaginary,mul(pt(columns[j]),sh));}
 const a=as(.43),R=ep(I('.045')[1]),rho=div(sub(R,a),sub(one,mul(a,R)));
 if(rho[1]>=ep(I('.12')[0])[0]||imaginary[1]>=I('.78')[0])throw Error('unpaid frozen harmonic/Tanh physical strip');
 const nr=as(normalization.reference),den0=nr[0]>0n?nr[0]:nr[1]<0n?-nr[1]:0n;if(den0<=0n)throw Error('vanishing frozen KW reference');
 const normalizationBound=div(mul(two,pt(absTop(as(normalization.A)))),pt(den0)),
  w2=I('2.966'),vmin=I('.30482508'),Wmax=I('7.000362'),
  amp=div(mul(mul(w2,rt(Wmax)),normalizationBound),mul(I(4),sq(vmin)));
 if(amp[1]>I(1000)[0])throw Error('frozen KW magnitude outside material-source allowance');
 return {mobiusStrip:'.045',physicalHarmonicStrip:'.12',imaginary:hi(imaginary),zeta:hi(normalizationBound),kw:hi(amp)};
}
export function physicalBorderAssembly(grid,m,proj,kwAbs){
 const ne=grid.length-1,e=m+1,n=grid.length*e,tail=proj.tailQ128[m],B=[I('17.582')[1],I('1427.392')[1],as(kwAbs)[1],I('6.630')[1],I('880.741')[1]],
  num=Array.from({length:3},()=>new Float64Array(n)),numError=Array.from({length:3},()=>new Float64Array(n)),
  squares=Array.from({length:3},()=>({bare:0n,radial:0n})),parts=new Uint8Array(ne);
 function put(col,i,v){const center=(v[0]+v[1])>>1n,value=Number(center)/2**128,old=num[col][i],next=old+value;num[col][i]=next;
  numError[col][i]+=upper(v[1]-v[0])+(Math.abs(value)+Math.abs(old)+Math.abs(next))*1e-15+1e-32;}
 function element(idx,points,panel){
  if(parts[idx]++)throw Error('duplicate material forcing panel');
  const h=sub(as(grid[idx+1]),as(grid[idx])),G=rt(add(one,pt(2n*BigInt(e)*proj.tailQ128[2*m]))),fac=rt(I(2*e))[1],
    moments=[],err=[],mag=[];
  for(let q=0;q<5;q++){let delta=0n,absolute=0n;const centered=points[4+q].map(a=>{const v=(a[0]+a[1])>>1n;delta=max(delta,a[1]-v,v-a[0]);absolute=max(absolute,absTop(a));return pt(v);});
   const alias=mx(mx(fac,tail),B[q]);moments.push(proj.project(centered,0n,false));
   err.push(mx(G[1],delta)+alias);mag.push(mx(G[1],absolute)+alias);
  }
  const half=div(h,two),zco=div(pt(panel.bubble),pt(panel.c0))[1];
  for(let j=0;j<e;j++){const left=idx*e+j,right=left+e,force=mul(half,moments[1][j]),kw=mul(half,moments[2][j]);put(0,left,sub(force,moments[0][j]));put(0,right,add(force,moments[0][j]));put(1,left,kw);put(1,right,kw);const pf=mul(half,moments[4][j]);put(2,left,sub(pf,moments[3][j]));put(2,right,add(pf,moments[3][j]));}
  for(let col=0;col<3;col++){const gi=[0,-1,3][col],fi=[1,2,4][col],g=gi<0?0n:err[gi],f=err[fi],v=mag[fi],rad=g+mx(div(h,I(3))[1],v),b=squares[col];
   b.bare+=mx(h[1],mx(g,g)+mx(f,f));b.radial+=mx(h[1],mx(zco,mx(rad,rad)));}
 }
 function finish(m0){
  if(parts.some(v=>v!==1))throw Error('unfinished material forcing panels');
  const price=squares.map((v,k)=>{let round=0;for(const e of numError[k])round+=e*e;
   const rounding=(1+1e-10)*Math.sqrt(round/m0)+1e-26,bare=hi(rt(pt(v.bare))),radial=hi(rt(pt(v.radial)));
   return {bare,radial,rounding,total:(bare+radial+rounding)*(1+1e-14)+1e-28};});
  return {num,price};
 }
 return {element,finish};
}
