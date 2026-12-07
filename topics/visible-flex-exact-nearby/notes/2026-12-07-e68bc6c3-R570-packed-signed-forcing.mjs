// Fourier-Laurent in y and ordinary powers of scaled material time.
// A real odd f is represented by the real coefficients of i*f.
const P=136n,S=1n<<P;
const abs=x=>x<0n?-x:x, up=(x,d)=>(x+d-1n)/d, top=a=>abs(a[0])>abs(a[1])?abs(a[0]):abs(a[1]);
const fixed=q=>{const l=q[0]>>24n,h=-((-q[1])>>24n),c=(l+h)>>1n;return[c,h-c]}; 
function make(rows,m,degree,err=0n,trim=true){
 let norm=0n,maxm=0,tmax=0;
 for(let k=0;k<rows.length;k++){const row=rows[k];for(let i=0;i<row.length;i++){let v=abs(row[i]);if(!v)continue;
  if(trim&&v<(1n<<26n)){err+=v;row[i]=0n;continue;}
  norm+=v;if(k>tmax)tmax=k;const a=Math.abs(i-m);if(a>maxm)maxm=a;
 }}
 if(maxm<m||tmax+1<rows.length)rows=rows.slice(0,tmax+1).map(row=>row.slice(m-maxm,m+maxm+1));
 return {rows,m:maxm,degree,t:tmax,norm,err};
}
function blank(t,m){return Array.from({length:t+1},()=>Array(2*m+1).fill(0n));}
function integer(n){return make([[BigInt(n)*S]],0,0,0n);}
function cosine(input,fees=[],dy=0){const degree=input.length-1,t=Math.max(...input.map(x=>x.length))-1,rows=blank(t,degree);let er=0n;
 for(let j=0;j<=degree;j++){for(let k=0;k<input[j].length;k++){const [c,e]=fixed(input[j][k]);if(!j){rows[k][degree]=c;if(dy)rows[k][degree]=0n;else er+=e;}
  else {const v=c>>1n,z=dy===0?1n:dy===1?-BigInt(j):-BigInt(j*j);
   rows[k][degree+j]=z*v;rows[k][degree-j]=(dy===1?-z:z)*v;er+=abs(z)*(e+abs(c-2n*v));}}
  if(fees[j])er+=BigInt(j**dy)*up(top(fees[j]),1n<<24n);
 }return make(rows,degree,degree,er);
}
const coeff=(a,k,j)=>k>=0&&k<=a.t&&Math.abs(j)<=a.m?a.rows[k][j+a.m]:0n;
function linear(a,b,s=1n){const m=Math.max(a.m,b.m),t=Math.max(a.t,b.t),rows=blank(t,m);for(let k=0;k<=t;k++)for(let j=-m;j<=m;j++)rows[k][j+m]=coeff(a,k,j)+s*coeff(b,k,j);return make(rows,m,Math.max(a.degree,b.degree),a.err+abs(s)*b.err);}
function deriv(a,sign){const rows=a.rows.map(r=>r.map((x,i)=>BigInt(sign*(i-a.m))*x));return make(rows,a.m,a.degree,BigInt(a.degree)*a.err);}
function pack(a,stride,bits){const vals=[];let borrow=0n;const base=1n<<BigInt(bits),width=bits/4;
 for(let k=0;k<=a.t;k++){let end=k===a.t?2*a.m+1:stride;for(let i=0;i<end;i++){
  const v=(a.rows[k][i]??0n)+borrow;borrow=v<0n?-1n:0n;vals.push((v-borrow*base).toString(16).padStart(width,'0'));
 }}return BigInt('0x'+vals.reverse().join(''))+(borrow<<BigInt(bits*vals.length));
}
function product(a,b){
 const m=a.m+b.m,t=a.t+b.t,rows=blank(t,m),stride=2*m+1;
 let er=up(a.norm*b.err+b.norm*a.err+a.err*b.err,S);
 if(!a.norm||!b.norm)return make(rows,m,a.degree+b.degree,er);
 // The sum of all absolute unscaled center products bounds every digit.
 const bound=a.norm*b.norm,bits=4*Math.ceil((bound.toString(2).length+2)/4);
 if(!a.m||!b.m||!a.t&&!b.t&&Math.min(a.m,b.m)<4){
 for(let k=0;k<=a.t;k++)for(let l=0;l<=b.t;l++)for(let i=0;i<=2*a.m;i++)if(a.rows[k][i])
  for(let j=0;j<=2*b.m;j++)if(b.rows[l][j])rows[k+l][i+j]+=a.rows[k][i]*b.rows[l][j];}
 else {
  const val=pack(a,stride,bits)*pack(b,stride,bits),count=(t+1)*stride,w=bits/4,
   digits=BigInt.asUintN(count*bits,val).toString(16).padStart(count*w,'0'),base=1n<<BigInt(bits),half=base>>1n;let c=0n,off=count*w;
  for(let k=0;k<=t;k++)for(let j=0;j<stride;j++){let v=BigInt('0x'+digits.slice(off-w,off))+c;off-=w;c=v>=half?1n:0n;rows[k][j]=v-c*base;}
 }
 for(const row of rows)for(let j=0;j<row.length;j++){let v=row[j];if(!v)continue;let c=(v+(S>>1n))>>P;er+=abs(v-c*S)?1n:0n;row[j]=c;}
 return make(rows,m,a.degree+b.degree,er);
}
function physicalFields(v,p,q,u,k,wi,J,material=null){
 const vy=material?material.vy:deriv(v,-1),va=product(J,vy),pa=product(J,material?material.py:deriv(p,-1)),up=product(u,p);
 const vaa=material?product(J,linear(product(J,material.vyy),product(deriv(J,-1),vy),-1n)):product(J,deriv(va,1));
 const ss=linear(product(wi,linear(q,up,-1n)),integer(1),-1n),tt=linear(product(wi,linear(vaa,up)),integer(1),-1n);
 const st=product(wi,linear(pa,product(u,va),-1n)),W=linear(linear(v,v),product(wi,linear(product(p,p),product(va,va),-1n)),-1n);
 const F=linear(linear(product(ss,tt),product(st,st)),product(product(k,wi),W),-1n);
 return {F,W};
}
// Keep full signed cancellation at every computed time power before making a
// small binary64 enclosure for the angular quadrature. The global remainder
// is an unrestricted real-time Wiener remainder and has no further derivative.
function output(a,order=8){const m=a.m,lo=Array.from({length:order+1},()=>new Float64Array(m+1)),hi=lo.map(r=>r.slice()),error=new Float64Array(m+1);let er=a.err;
 for(let k=0;k<=a.t;k++)for(let j=0;j<=m;j++){const n=coeff(a,k,j)+(j?coeff(a,k,-j):0n);if(k>order){er+=abs(n);continue;}
  const c=Number(n)*2**-136,g=5e-16*Math.abs(c)+1e-300;lo[k][j]=c-g;hi[k][j]=c+g;
 }
 error[0]=(Number(er)*2**-136)*(1+5e-16)+1e-300;return {degree:m,parity:0,l:lo,h:hi,error};
}
export {S,make,blank,integer,cosine,linear,deriv,product,physicalFields,coeff,output};
