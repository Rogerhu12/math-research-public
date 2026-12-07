import {accurateCoreRow} from './2026-12-07-e68bc6c3-R562-audit-banded-residual.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {I,as,ONE,one,two,zero,add,sub,mul,div,sq,upper}=pairedFieldPrimitives();
function root(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=x=>[root(x[0]*ONE),root(x[1]*ONE)+1n],abs=Math.abs;
export function putPolarRows(sys,anchor){
 const {e,n,lo,hi}=sys,m=e-1,pole=[['.225620999','.000948544'],['.143429934','.000083152']],
  gauges=[new Float64Array(n),new Float64Array(n)],a=as(.43),factor=sub(one,sq(a)),power=[one];
 for(let j=1;j<=m;j++)power[j]=mul(power[j-1],a);
 for(let j=0;j<=m;j++){const norm=j?div(one,two):one,weight=rt(I(1+9*j*j));for(let i=0;i<2;i++){
  const h=mul(norm,mul(I(pole[i][0]),I(3*j))),err=mul(norm,mul(I(pole[i][1]),weight)),row=(i?n-e:0)+j;
  lo.put(row,row,sub(h,err));hi.put(row,row,add(h,err));
 }
 if(j){const c=mul(mul(I(j),factor),power[j-1]);gauges[1][anchor*e+j]=Number((c[0]+c[1])>>1n)/2**128;}
 }
 gauges[0][0]=1;gauges[0][n-e]=-1;return gauges;
}
function pairDot(n,fn){
 const sums=[],magnitudes=[];let at=0;
 for(let j=0;j<n;j+=32){let s=0,a=0;for(let k=j;k<Math.min(n,j+32);k++){const x=fn(k);s+=x;a+=abs(x);}sums[at]=s;magnitudes[at++]=a;}
 while(at>1){let d=0;for(let i=0;i<at;i+=2){sums[d]=sums[i]+(i+1<at?sums[i+1]:0);magnitudes[d++]=magnitudes[i]+(i+1<at?magnitudes[i+1]:0);}at=d;}
 return [sums[0]??0,(magnitudes[0]??0)*(1+1e-10)+1e-270];
}

function oneCore(band,mass,coupling,sg,shift,m0,auditRows=false){
 const {a,n,w}=band,t=w+1,M=mass.a,L=new Float64Array(a.length),D=new Float64Array(n),p=coupling.length,
   rows=Array.from({length:p},()=>new Float64Array(n)),err=new Float64Array(n),bottomError=new Float64Array(p);
 let negative=0,minPivot=Infinity,bad=-1;
 for(let i=0;i<n;i++){const low=Math.max(0,i-w),off=i*t;
  for(let j=low;j<=i;j++){let v=sg*a[off+i-j]-shift*M[off+i-j];
   for(let k=low;k<j;k++)v-=L[off+i-k]*D[k]*L[j*t+j-k];
   if(i===j){if(!Number.isFinite(v)||!v){bad=i;break;}L[off]=1;D[i]=v;if(v<0)negative++;minPivot=Math.min(minPivot,abs(v));}
   else L[off+i-j]=v/D[j];
  }
  if(bad>=0)break;
  for(let q=0;q<p;q++){const col=rows[q];let v=coupling[q][i];for(let k=low;k<i;k++)v-=L[off+i-k]*D[k]*col[k];col[i]=v/D[i];}
 }
 if(bad>=0)return {bad};
 const scale=Math.sqrt(m0);let normalizedCoreRow=0;
 for(let i=0;i<n;i++){const low=Math.max(0,i-w),off=i*t;
  for(let j=low;j<=i;j++){
   let r=sg*a[off+i-j]-shift*M[off+i-j],sum=abs(a[off+i-j])+abs(shift*M[off+i-j]);for(let k=low;k<=j;k++){
    const v=L[off+i-k]*D[k]*L[j*t+j-k];r-=v;sum+=abs(v);}
   const d=(abs(r)+(w+9)*4e-16*sum+1e-270)/m0;err[i]+=d;if(i!==j)err[j]+=d;
  }
  for(let q=0;q<p;q++){
   let r=coupling[q][i],sum=abs(r);for(let k=low;k<=i;k++){const v=L[off+i-k]*D[k]*rows[q][k];r-=v;sum+=abs(v);}
   const d=(abs(r)+(w+12)*4e-16*sum+1e-270)/scale;err[i]+=d;bottomError[q]+=d;
  }
 }
 let auditedRows=0;
 for(let i=0;i<n;i++){
  let upper=err[i];if(auditRows&&upper>.000025){upper=Math.min(upper,accurateCoreRow(i,band,mass,coupling,L,D,rows,sg,shift,m0));auditedRows++;}
  normalizedCoreRow=Math.max(normalizedCoreRow,upper+(band.error[i]+abs(shift)*mass.error[i])/m0);
 }
 const lower=Array.from({length:p},()=>new Float64Array(p)),size=Array.from({length:p},()=>new Float64Array(p));
 for(let q=0;q<p;q++)for(let r=0;r<=q;r++){const [x,a]=pairDot(n,i=>rows[q][i]*D[i]*rows[r][i]);lower[q][r]=lower[r][q]=x;size[q][r]=size[r][q]=a;}
 return {negative,minPivot,bottomError,normalizedCoreRow,lower,size,auditedRows};
}
function smallLDL(a){
 const n=a.length,L=Array.from({length:n},()=>new Float64Array(n)),D=new Float64Array(n);let negative=0;
 for(let i=0;i<n;i++)for(let j=0;j<=i;j++){let x=a[i][j];for(let k=0;k<j;k++)x-=L[i][k]*L[j][k]*D[k];
  if(i===j){if(!x||!Number.isFinite(x))return null;D[i]=x;L[i][i]=1;if(x<0)negative++;}else L[i][j]=x/D[j];}
 return {L,D,negative};
}
export function priceMaterialBorderedInertia(sys,forcing,gauges,scales,shift,young){
 const {n,lo,hi,mass}=sys,m0=sys.minH*(1-1e-13)/12,r=4,goal=n+2,cs=1/Math.sqrt(2),
  params=forcing.price.slice(0,2).map((v,k)=>(v.total+(k===0?.000011165:0))*scales.params[k]*(1+1e-13)+1e-13),
  fixedField=2e-8,gaugeRound=1e-12,
  make=(sg)=>[...gauges.map((v,k)=>Float64Array.from(v,x=>sg*scales.gauges[k]*cs*x)),...forcing.num.slice(0,2).map((v,k)=>Float64Array.from(v,x=>scales.params[k]*cs*x))],
  plus=oneCore(lo,mass,make(1),1,shift+young+fixedField,m0,scales.auditRows),minus=oneCore(hi,mass,make(-1),-1,shift+young+fixedField,m0,scales.auditRows);
 if(plus.bad!==undefined||minus.bad!==undefined)return {shift,young,unfactored:[plus.bad??null,minus.bad??null]};
 const tail=Array.from({length:r},()=>new Float64Array(r)),diag=Array.from({length:r},(_,k)=>-shift-(k>=2?2*params[k-2]**2*(1+1e-12)/young:0));
 for(let i=0;i<r;i++)for(let j=0;j<r;j++)tail[i][j]=(i===j?diag[i]:0)-plus.lower[i][j]-minus.lower[i][j];
 const f=smallLDL(tail);if(!f)return {shift,young,unfactoredSmall:true};
 let posterior=Math.max(plus.normalizedCoreRow,minus.normalizedCoreRow);
 for(let i=0;i<r;i++){
  let row=plus.bottomError[i]+minus.bottomError[i];for(let j=0;j<r;j++){
   let x=(i===j?diag[i]:0)-plus.lower[i][j]-minus.lower[i][j],total=(i===j?abs(diag[i]):0)+plus.size[i][j]+minus.size[i][j];
   for(let k=0;k<=Math.min(i,j);k++){const v=f.L[i][k]*f.D[k]*f.L[j][k];x-=v;total+=abs(v);}
   row+=abs(x)+(100+Math.ceil(Math.log2(n)))*4e-16*total+1e-265;
  }
  posterior=Math.max(posterior,row);
 }
 posterior=posterior*(1+1e-9)+gaugeRound*(1+Math.max(...scales.params,...scales.gauges));
 const negative=plus.negative+minus.negative+f.negative;
 return {shift,young,goal,negative,excess:negative-goal,posterior,certifiedPhysicalH1Gap:negative===goal?Math.max(0,shift-posterior):0,
  coreNegatives:[plus.negative,minus.negative],...(scales.auditRows?{auditedRows:[plus.auditedRows,minus.auditedRows]}:{}),minPivots:[plus.minPivot,minus.minPivot],borderPivots:[...f.D],normalizedColumnError:params};
}

export function finiteH1DualUpper(sys,forces){
 const {n,e,mass}=sys,span=mass.w+1,m0=sys.minH*(1-1e-13)/12;
 return forces.num.map((rhs,q)=>{
  const x=new Float64Array(n),z=new Float64Array(n),d=new Float64Array(n),L=new Float64Array(n);
  for(let i=0;i<n;i++){const a=mass.a[i*span];if(i<e){d[i]=a;z[i]=rhs[i];}else{const c=mass.a[i*span+e];L[i]=c/d[i-e];d[i]=a-L[i]*c;z[i]=rhs[i]-L[i]*z[i-e];}if(!(d[i]>0))throw Error('material mass failed');}
  for(let i=n-1;i>=0;i--)x[i]=z[i]/d[i]-(i+e<n?L[i+e]*x[i+e]:0);
  let r2=0;for(let i=0;i<n;i++){let y=mass.a[i*span]*x[i],a=Math.abs(rhs[i])+Math.abs(y),umu=Math.abs(x[i]);for(const j of [i-e,i+e])if(j>=0&&j<n){const c=mass.a[Math.max(i,j)*span+e]*x[j];y+=c;a+=Math.abs(c);umu=Math.max(umu,Math.abs(x[j]));}
    const r=Math.abs(rhs[i]-y)+a*4e-15+mass.error[i]*umu+1e-265;r2+=r*r;}
  const res=Math.sqrt(r2/m0)*(1+1e-9)+1e-260,[dot,dotMass]=pairDot(n,i=>rhs[i]*x[i]),upperDot=dot+dotMass*5e-14+1e-265,
    dual=(res+Math.sqrt(Math.max(0,res*res+4*upperDot)))/2;
  return {nominalDirectedUpper:dual*(1+1e-14)+1e-27,trueReducedNodalDualUpper:(dual+forces.price[q].total+(q===0?.000011165:0))*(1+1e-13)+1e-26};
 });
}
