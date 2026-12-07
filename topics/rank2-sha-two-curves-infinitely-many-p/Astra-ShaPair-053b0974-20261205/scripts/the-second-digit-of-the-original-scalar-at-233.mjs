// Call with the immutable R108 Brandt certificate as the only file argument.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
const canonical=process.argv[2] || fileURLToPath(new URL('./brandt137-certificate.mjs',import.meta.url));
const source=readFileSync(canonical);
assert.equal(createHash('sha1').update('blob '+source.length+'\0').update(source).digest('hex'),
  'e3e66d78e0f00218e54be153288b3a7fe2c8f5e2');
const [prefix, suffix]=source.toString().split('function pairsByNorm(max)');
assert.ok(suffix && prefix.includes('function evaluateState(state)'));
const prepare=new Function('console',prefix+
  'return {residue,power,legendre,evaluateState,conjugate,canonicalDyadic,dyadicIndex,dimension};');
const {residue,power,legendre,evaluateState,conjugate,canonicalDyadic,dyadicIndex,dimension}=
  prepare({log(){}});
assert.equal(dimension,142);


function reducedLogProbe(q,p,a) {
  const m=p**a;if((q-1)%m||q%8!==1||q*q>Number.MAX_SAFE_INTEGER)throw Error('input bounds');
  for(let k=2;k*k<=q;k++)if(q%k===0)throw Error('prime');
  const fac=[];let num=q-1;
  for(let k=2;k*k<=num;k++)if(num%k===0){fac.push(k);while(num%k===0)num/=k}
  if(num>1)fac.push(num);
  let g=2;while(fac.some(k=>power(g,(q-1)/k,q)===1))g++;
  const ls=new Int32Array(q);let x=1;
  for(let n=0;n<q-1;n++){ls[x]=n%m;x=x*g%q}
  let iq=power(g,(q-1)/4,q);iq=Math.min(iq,q-iq);
  const base=power(g,(q-1)/m,q);
  // For the conjugate quaternion the first old column at 137 is (a-37b,c-37d).
  // Cache exactly the signed value of the canonical vector on that line.
  const special=new Int8Array(256*137*137);
  const oi=new Int16Array(137),quadratic=new Int8Array(137);for(let z=1;z<137;z++){oi[z]=power(z,135,137);quadratic[z]=legendre(z)}
  for(let mask=0;mask<256;mask++){
    const coords=[(mask>>6)&3,(mask>>4)&3,(mask>>2)&3,mask&3];
    if(coords.reduce((sum,a)=>sum+a*a,0)%2!==1)continue;
    const d=dyadicIndex.get(canonicalDyadic(conjugate(coords.map(a=>2*a))));
    for(let A=0;A<137;A++)for(let C=0;C<137;C++)if(A||C){
      const line=A?C*oi[A]%137:137;
      special[(mask*137+A)*137+C]=evaluateState(138*d+line)[1]*quadratic[A||C]
    }
  }
  // Pack nonnegative pairs by their norm; end[n] becomes the start of the n-th bucket.
  const end=new Uint32Array(q+2);let pairs=0;
  const sq=Math.floor(Math.sqrt(q));
  for(let a=0;a<=sq;a++)for(let b=0,lim=Math.floor(Math.sqrt(q-a*a));b<=lim;b++){end[a*a+b*b]++;pairs++}
  for(let n=1;n<=q;n++)end[n]+=end[n-1];end[q+1]=end[q];
  const packed=new Uint32Array(pairs);
  for(let a=0;a<=sq;a++)for(let b=0,lim=Math.floor(Math.sqrt(q-a*a));b<=lim;b++)packed[--end[a*a+b*b]]=65536*a+b;
  // Each nonaxis slope has eight raw norm-q lifts. Four slopes form an angular
  // orbit, and its true exponent is twice the Brandt entry, hence divide by 16.
  let sum=0,mass=0,count=0;
  for(let n=1;n<q;n++){
    if(end[n]===end[n+1]||end[q-n]===end[q+1-n])continue;
    for(let i=end[n];i<end[n+1];i++){
      const a0=packed[i]>>>16,b0=packed[i]&65535;
      for(let a=a0;;a=-a){
        for(let b=b0;;b=-b){
          const Aq=residue(a+iq*b,q), Ao=residue(a-37*b,137);
          const ab=((a&3)*4+(b&3))*16;
          for(let j=end[q-n];j<end[q+1-n];j++){
            const c0=packed[j]>>>16,d0=packed[j]&65535;
            for(let c=c0;;c=-c){
              for(let d=d0;;d=-d){
                const Cq=residue(-c+iq*d,q),Co=residue(c-37*d,137);
                const h=special[((ab+(c&3)*4+(d&3))*137+Ao)*137+Co];
                sum+=h*(ls[Aq]-ls[Cq]);mass+=h;count++;
                if(d<=0)break;
              }
              if(c<=0)break;
            }
          }
          if(b<=0)break;
        }
        if(a<=0)break;
      }
    }
  }
  if (3*(m-1)*8*(q-1)>=Number.MAX_SAFE_INTEGER) throw Error('log sum precision');
  if(count!==8*(q-1)||mass!==0||!Number.isSafeInteger(sum))throw Error('sum count/mass');
  let iv16=1;while(16*iv16%m!==1)iv16++;
  const logB=residue(sum,m)*iv16%m;
  return{q,p,m,g,iq,fac,count,mass,logB,Bpow:power(base,logB,q),base}
}

function millerCheck(q){
 const mod=(a)=>((a%q)+q)%q;
 function pw(a,n){a=mod(a);let r=1;for(;n;n=Math.floor(n/2),a=a*a%q)if(n%2)r=r*a%q;return r}
 function div(a,b){if(!mod(b))throw Error("nonunit");return mod(mod(a)*pw(b,q-2))}
 let iq=1;while(iq*iq%q!==q-1)iq++;
 let A,B;for(let a=1;a*a<q;a+=2){let b=Math.floor(Math.sqrt(q-a*a));if(a*a+b*b===q){A=a%4===1?a:-a;B=mod(A+b*iq)===0?b:-b;break}}
 let N=q+1-2*A,x=div(-3136,25),y=div(77112,125),u=div(38025,289),v=div(2151240*iq,4913),c=div(1073-840*iq,1073+840*iq);
 function line(R,S){if(!R||!S)return[R||S,1];let [a,b]=R,[d,e]=S;if(a===d&&mod(b+e)===0)return[null,1];let slope=a===d?div(3*a*a-137**2,2*b):div(e-b,d-a),z=mod(slope*slope-a-d),w=mod(slope*mod(a-z)-b),constval=mod(b+slope*mod(u-a));return[[z,w],div(v-constval,-v-constval)]}
 const P=[x,y];let R=null,h=1;
 for(const bit of N.toString(2)){let z=line(R,R);R=z[0];h=h*h%q*z[1]%q;if(bit==="1"){z=line(R,P);R=z[0];h=h*z[1]%q}}
 if(R!==null)throw Error("NP nonzero");
 return {iq,A,B,N,mm:h,Z:pw(c,N)*h%q};
}
function geom(q,exp){
 const p=233,m=p**exp;
 function mod(x){x%=q;return x<0?x+q:x}
 function pow(x,e){x=mod(x);let res=1;for(;e;e=Math.floor(e/2),x=x*x%q)if(e%2)res=res*x%q;return res}
 function iv(x){if(!mod(x))throw Error('zero inverse');return pow(x,q-2)}
 function d(x,y){return mod(mod(x)*iv(y))}
 const chi=new Int8Array(q);chi.fill(-1);chi[0]=0;for(let t=1;t<=(q-1)/2;t++)chi[t*t%q]=1;
 let i=1;while(i*i%q!==q-1)i++;
 let A,B;for(let a=1;a*a<q;a+=2){let b=Math.round(Math.sqrt(q-a*a));if(a*a+b*b===q){A=a%4===1?a:-a;B=(A+b*i)%q===0?b:-b;break}}
 const dE=137,N=q+1-2*A;
 const u=d(38025,289),v=d(2151240*i,4913),x=d(-3136,25),y=d(77112,125);
 const r1=d(v-y,u-x),r2=d(-v-y,u-x),der1=d(d(3*u%q*u-dE*dE,2*v)-r1,u-x),der2=d(d(-(3*u%q*u-dE*dE),2*v)-r2,u-x);
 const c=d(1073-840*i,1073+840*i);
 let num=1,den=1;
 for(let r=0;r<q;r++){if(r===r1||r===r2)continue;let t=r*r%q;let disc=mod(t*t%q-(6*x%q)*t%q+(8*y%q)*r%q+4*dE*dE-3*x*x%q),j=chi[disc];if(!j)continue;if(j===1){num=num*mod(r-r1)%q;den=den*mod(r-r2)%q}else{num=num*mod(r-r2)%q;den=den*mod(r-r1)%q}}
 const Z=mod(mod(-pow(c,N)*pow(d(der1,der2),2))*d(num,den));
 let xi=1;const ee=mod(A+37*B);let at=((A+37*B)%137+137)%137;xi=Array.from({length:69},(_,x)=>x*x%137).includes(at)?1:-1;
 const e=(q-1)/m,zt=pow(Z,e);
 return {q,m,i,A,B,N,c,xi,Z,zt,unit:pow(zt,m/p)!==1}
}
const p=233, exponent=2, m=p**exponent, q=8686241;
const b=reducedLogProbe(q,p,exponent), r=millerCheck(q), e=(q-1)/m;
assert.equal(e,160);
assert.ok(r.iq===b.iq && r.iq===1839141 && r.A===1705 && r.B===2404);
assert.equal(legendre(r.A+37*r.B),-1);
assert.equal(legendre(q),1);
assert.ok(r.N===8682832 && r.N%p!==0);
assert.deepEqual([b.count,b.mass,b.g,b.logB,b.Bpow],[69489920,0,3,41288,2534126]);
assert.ok(r.mm===3138386 && r.Z===6693937);
const reference=geom(q,exponent);
assert.equal(reference.Z,r.Z);
const z=power(r.Z,e,q);
assert.equal(z,2865268);
assert.equal(power(z,m,q),1);
assert.notEqual(power(z,m/p,q),1);
let order=0, running=1;
while (running!==b.Bpow && order<m){running=running*z%q; ++order;}
assert.equal(order,13572);
const c=(m-order)%m;
assert.equal(c,40717);
assert.equal(c*4%m,1);
console.log(JSON.stringify({p,m,q,degree:e,A:r.A,B:r.B,N:r.N,xi:reference.xi,g:b.g,
  nonaxis:b.count,augmentation:b.mass,logB:b.logB,Bpower:b.Bpow,
  lineRatio:r.mm,geom:r.Z,quartic:reference.Z,base:z,discreteLog:order,cp:c}));
