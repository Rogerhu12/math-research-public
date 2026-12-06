import assert from 'node:assert/strict';
import fs from 'node:fs';
import {fileURLToPath} from 'node:url';

// Independent R136 coefficient construction shared with the branch certificate.
const path = process.argv[2] ?? fileURLToPath(new URL('./r136-isogeny-pencil.mjs',import.meta.url));
const source = fs.readFileSync(path,'utf8');
const stop = source.indexOf('function sylvester');
assert(stop > 0);
const [rawA,rawB] = Function(source.slice(0,stop)+'\nreturn [A,isogenyCoefficients()];')();
const p=73, rootI=27, side=33, n=side*side, maxDegree=34*(p-1);
const mod=x=>(x%p+p)%p;
const reduce=x=>mod(Number(x%BigInt(p)));
const A=rawA.map(([x])=>reduce(x));
const B=rawB.map(([x,y])=>mod(reduce(x)+rootI*reduce(y)));
const C=rawB.map(([x,y])=>mod(reduce(x)-rootI*reduce(y)));
const inverse=new Int32Array(p);
for(let a=1;a<p;++a) for(let b=1;b<p;++b) if(a*b%p===1){inverse[a]=b;break;}

function multiplySmall(f,h,length){
  const a=new Int32Array(length);
  for(let k=0;k<length;++k){
    let value=0;
    for(let j=0;j<=Math.min(k,h.length-1);++j)value+=h[j]*(f[k-j]||0);
    a[k]=mod(value);
  }
  return a;
}
function factorSlots(h){
  let current=Int32Array.of(1);
  for(let k=0;k<p-1;++k)current=multiplySmall(current,h,34*(k+1)+1);
  const slots=[];
  for(let k=0;k<p;++k){
    const s=new Int32Array(n);
    for(let i=1;i<=side;++i)for(let u=1;u<=side;++u)s[(i-1)*side+u-1]=current[p*i-u]||0;
    slots.push(s);
    if(k===p-1)break;
    const next=multiplySmall(current,A,maxDegree+1);
    for(let j=0;j<=maxDegree;++j){
      let c=next[j];
      for(let t=1;t<=Math.min(j,34);++t)c-=h[t]*next[j-t];
      next[j]=mod(c);
    }
    current=next;
  }
  return slots;
}
function hasseMatrix(){
  const xs=factorSlots(C), ys=factorSlots(B);
  const M=Array.from({length:n},()=>new Int32Array(n));
  for(let k=0;k<p;++k){
    const cx=xs[k], cy=ys[p-1-k];
    for(let i=0;i<side;++i)for(let j=0;j<side;++j){
      const row=M[i*side+j];
      for(let u=0;u<side;++u){
        const a=cx[i*side+u];
        for(let v=0;v<side;++v)row[side*u+v]+=a*cy[j*side+v];
      }
    }
  }
  for(const row of M)for(let k=0;k<n;++k)row[k]=mod(row[k]);
  return M;
}
function projectiveFibres(h){
  const counts=new Int32Array(p+1);
  const value=(f,t)=>f.reduceRight((v,c)=>(v*t+c)%p,0);
  for(let t=0;t<=p;++t){
    const a=t===p?A[34]:value(A,t), b=t===p?h[34]:value(h,t);
    assert(a||b);
    counts[b?a*inverse[b]%p:p]++;
  }
  return counts;
}
function determinantShift(M,s){
  const rows=M.map((v,j)=>{const r=v.slice();r[j]-=s;return r;});
  let det=1;
  for(let k=0;k<n;++k){
    let h=k;
    while(h<n&&!mod(rows[h][k]))++h;
    if(h===n)return 0;
    if(h!==k){[rows[k],rows[h]]=[rows[h],rows[k]];det=mod(-det);}
    const pivot=rows[k], pc=mod(pivot[k]);
    det=mod(det*pc);
    for(let j=k+1;j<n;++j)pivot[j]=mod(pivot[j])*inverse[pc]%p;
    for(let i=k+1;i<n;++i){
      const row=rows[i], c=mod(row[k]);
      if(c)for(let j=k+1;j<n;++j)row[j]-=c*pivot[j];
    }
  }
  return det;
}
function characteristic(M){
  const rows=M.map(r=>r.slice());
  for(let k=0;k+2<n;++k){
    let h=k+1;
    while(h<n&&!mod(rows[h][k]))++h;
    if(h===n)continue;
    if(h!==k+1){
      [rows[k+1],rows[h]]=[rows[h],rows[k+1]];
      for(const row of rows)[row[h],row[k+1]]=[row[k+1],row[h]];
    }
    const pivot=rows[k+1], iv=inverse[mod(pivot[k])], u=new Int32Array(n);
    for(let j=k+1;j<n;++j)pivot[j]=mod(pivot[j]);
    for(let i=k+2;i<n;++i){
      const row=rows[i],c=mod(row[k])*iv%p;
      u[i]=c;row[k]=0;
      if(c)for(let j=k+1;j<n;++j)row[j]-=c*pivot[j];
    }
    for(const row of rows){
      let c=row[k+1];
      for(let i=k+2;i<n;++i)c+=row[i]*u[i];
      row[k+1]=mod(c);
    }
  }
  const prefix=[Int32Array.of(1)];
  for(let k=0;k<n;++k){
    const f=new Int32Array(k+2), a=mod(rows[k][k]);
    for(let j=0;j<=k;++j){f[j+1]+=prefix[k][j];f[j]-=a*prefix[k][j];}
    let weight=1;
    for(let i=k-1;i>=0;--i){
      weight=mod(weight*mod(rows[i+1][i]));
      if(!weight)break;
      const c=mod(weight*mod(rows[i][k]));
      for(let j=0;j<=i;++j)f[j]-=c*prefix[i][j];
    }
    for(let j=0;j<f.length;++j)f[j]=mod(f[j]);
    prefix.push(f);
  }
  return prefix[n];
}
function trim(a){while(a.length&&a.at(-1)===0)a.pop();return a;}
function monic(a){return a.length?a.map(x=>mod(x*inverse[a.at(-1)])):[];}
function divide(a,b,quotient=false){
  const v=Array.from(a), d=b.length-1;
  assert(d>=0);
  const q=Array(Math.max(0,v.length-d)).fill(0);
  for(let i=v.length-1;i>=d;--i){
    const c=mod(v[i])*inverse[b[d]]%p;
    q[i-d]=c;
    if(c)for(let j=0;j<d;++j)v[i-d+j]-=c*b[j];
  }
  const remainder=trim(v.slice(0,d).map(mod));
  if(quotient){assert.equal(remainder.length,0);return trim(q);}
  return remainder;
}
function gcd(a,b){
  while(b.length)[a,b]=[b,divide(a,b)];
  return monic(a);
}
function multiplyModulo(a,b,H){
  if(!a.length||!b.length)return [];
  const product=new Int32Array(a.length+b.length-1);
  for(let i=0;i<a.length;++i)for(let j=0;j<b.length;++j)product[i+j]+=a[i]*b[j];
  return divide(product,H);
}
function allowedOrders(bound){
  const limit=8*bound*bound, phi=new Int32Array(limit+1);
  for(let i=1;i<=limit;++i)phi[i]=i;
  for(let i=2;i<=limit;++i)if(phi[i]===i){
    for(let j=i;j<=limit;j+=i)phi[j]-=phi[j]/i;
  }
  const orders=[];
  for(let i=1;i<=limit;++i)if(i%p && phi[i]<=(i%4===0?2:1)*bound)orders.push(i);
  const largest=orders.at(-1), allowed=new Uint8Array(largest+1);
  for(const m of orders)allowed[m]=1;
  return orders.filter(m=>{
    for(let j=2*m;j<=largest;j+=m)if(allowed[j])return false;
    return true;
  });
}
function sieve(H,bound){
  const maximal=allowedOrders(bound), selected=new Set(maximal);
  const x=new Int32Array(n);x[0]=1;
  let product=[1];
  for(let m=1;m<=maximal.at(-1);++m){
    const lead=x[n-1];
    for(let j=n-1;j>0;--j)x[j]=mod(x[j-1]-lead*H[j]);
    x[0]=mod(-lead*H[0]);
    if(selected.has(m)){
      const factor=Array.from(x);factor[0]=mod(factor[0]-1);
      product=multiplyModulo(product,trim(factor),H);
    }
  }
  const common=gcd(H,product);
  let rest=H,g=common,multiplicity=0;
  while(g.length>1){
    multiplicity+=g.length-1;
    rest=divide(rest,g,true);
    g=gcd(rest,g);
  }
  return {largest:maximal.at(-1),count:maximal.length,common,multiplicity};
}
function derivative(v){return trim(v.slice(1).map((c,j)=>mod((j+1)*c)));}
function addScaled(v,w,s){
  return trim(Array.from({length:Math.max(v.length,w.length)},(_,k)=>mod((v[k]||0)+s*(w[k]||0))));
}
function multiply(v,w){
  const a=Array(v.length+w.length-1).fill(0);
  for(let i=0;i<v.length;++i)for(let j=0;j<w.length;++j)a[i+j]+=v[i]*w[j];
  return trim(a.map(mod));
}
function power(a,m){let y=1;for(;m;m>>=1,a=a*a%p)if(m&1)y=y*a%p;return y;}
function resultant(a,b){
  let value=1;
  while(b.length>1){
    if((a.length-1)*(b.length-1)%2)value=mod(-value);
    if(a.length<b.length){[a,b]=[b,a];continue;}
    const r=divide(a,b);
    if(!r.length)return 0;
    value=mod(value*power(b.at(-1),a.length-r.length));
    [a,b]=[b,r];
  }
  return b.length ? mod(value*power(b[0],a.length-1)):0;
}
function branchPolynomial(h){
  assert.deepEqual(gcd(A,h),[1]);assert.deepEqual(gcd(h,derivative(h)),[1]);
  const W=monic(addScaled(multiply(derivative(A),h),multiply(A,derivative(h)),-1));
  assert.equal(W.length,67);
  const evaluate=(v,t)=>v.reduceRight((c,x)=>(c*t+x)%p,0);
  let D=[],basis=[1];
  for(let t=0;t<67;++t){
    const b=resultant(W,addScaled(A,h,-t));
    D=addScaled(D,basis,mod((b-evaluate(D,t))*inverse[evaluate(basis,t)]));
    basis=multiply(basis,[mod(-t),1]);
  }
  assert.equal(D.length,67);return D;
}
const bdB=branchPolynomial(B), bdC=branchPolynomial(C);
assert.deepEqual(gcd(bdB,bdC),[1]);
assert.deepEqual([bdB[0],bdB.at(-1),bdC[0],bdC.at(-1)],[12,63,53,32]);

const M=hasseMatrix(), tr=mod(M.reduce((v,r,k)=>v+r[k],0));
const x=projectiveFibres(C),y=projectiveFibres(B), points=x.reduce((v,c,k)=>v+c*y[k],0);
assert.equal(points,92);assert.equal(tr,55);assert.equal(tr,mod(1+p-points));
let ePoints=1;
for(let u=0;u<p;++u)for(let v=0;v<p;++v)if((v*v)%p===mod(u**3-u))++ePoints;
const aE=1+p-ePoints;assert.equal(aE,-6);
const chis=characteristic(M);
const tests=[1,rootI,-1,-rootI].map(u=>mod(u*aE));
const dets=tests.map(u=>determinantShift(M,u));
assert.deepEqual(dets,[30,62,6,60]);
tests.forEach((u,k)=>assert.equal(chis.reduceRight((z,c)=>(z*u+c)%p,0),mod(-dets[k])));
let scale=1;
const H=monic(Array.from(chis,c=>{const v=mod(c*scale);scale=mod(scale*aE);return v;}));
const first=sieve(H,1089), second=sieve(H,first.multiplicity);
assert.deepEqual(first,{largest:9660,count:701,common:[38,22,45,71,1],multiplicity:4});
assert.deepEqual(second,{largest:24,count:3,common:[1],multiplicity:0});
console.log({points,tr,aE,tests,dets,first,second});
