'use strict';

// An independent integer check. Each quaternion represents the matrix
// [[A,B],[-conj(B),conj(A)]]. The common Gaussian denominators cancel.
const mod = (a, n) => ((a % n) + n) % n;
const key = (h) => h.join(',');
const eq = (a, b, message) => {
  if (a !== b) throw Error(message + ': ' + a + ' != ' + b);
};
const add = (t, k, v = 1) => t.set(k, (t.get(k) || 0) + v);
const inverse = (x, q) => {
  let a = mod(x, q), n = q, s = 1, t = 0;
  while (n) {
    const k = Math.floor(a / n);
    [a, n] = [n, a - k * n];
    [s, t] = [t, s - k * t];
  }
  eq(a, 1, 'inverse');
  return mod(s, q);
};
function primary(n) {
  const hs = [];
  const max = Math.floor(Math.sqrt(n));
  for (let x = -max; x <= max; ++x) if (mod(x,4) === 1)
    for (let y = -max; y <= max; ++y) if (!(y%2))
      for (let z = -max; z <= max; ++z) if (!(z%2)) {
        const t = n-x*x-y*y-z*z;
        if (t < 0) continue;
        const w = Math.floor(Math.sqrt(t));
        if (w*w !== t || w%2) continue;
        hs.push([x,y,z,w]);
        if (w) hs.push([x,y,z,-w]);
      }
  return hs;
}
function product([x,y,z,w],[a,b,c,d]) {
  return [x*a-y*b-z*c-w*d, x*b+y*a+z*d-w*c,
          x*c-y*d+z*a+w*b, x*d+y*c+w*a-z*b];
}
const adj = ([x,y,z,w]) => [x,-y,-z,-w];
function defects(q, i, p, ell) {
  const S=primary(q), N=primary(ell), I=mod(i,q);
  const ar=[-2,-3,-1,0,1,2,0,-1,4,2,1,2,0,-3,0,-1,-1],
        ai=[0,2,-4,0,0,-2,-2,0,0,0,0,2,2,0,4,0,-2], dlog=[];
  for(let k=0,z=1;k<136;k++,z=z*3%137)dlog[z]=k;
  function old(h) {
    const [a,b,c,d]=h, A=mod(a-37*b,137), B=mod(c-37*d,137);
    if(!A||!B)return [0,0];
    const v=dlog[A],w=dlog[B], l=mod(w-v,17), ll=mod(v-w,17);
    const odd=(a*a+b*b)%2?(a*a+b*b):(c*c+d*d);
    const dy=mod(odd,8)===1||mod(odd,8)===7?1:-1;
    return [ar,ai].map(t=>dy*((v%2?-1:1)*t[l]+(w%2?-1:1)*t[ll]));
  }
  function act(h,t){
    let [a,b,c,d]=h, x=(t===q?0:1),y=t===q?1:t;
    let X=mod((a+b*I)*x+(c+d*I)*y,q),Y=mod((-c+d*I)*x+(a-b*I)*y,q);
    return X?mod(inverse(X,q)*Y,q):Y?q:null;
  }
  function im(h){const x=act(h,0);return x===null?act(h,q):x;}
  const hs=Array(q+1);
  for(const h of S)hs[im(h)]=h;
  const j=Array(q).fill(0);
  for(let a=2;a<q;++a) {
    let t=1,k=0;do{j[t]=k++%p;t=t*a%q;}while(t!==1);
    if(k===q-1)break;
  }
  function K(t,x){return t===q||x===q||t===x?0:j[mod(x-t,q)];}
let total=[0,0];const jq=new Map();const L=(q-1)/4;let gen=0,exps;
  for(let a=2;a<q;a++){let b=1,k=0, ar=[];while(ar[b]===undefined){ar[b]=k++;b=mod(b*a,q);}if(k===q-1){gen=a;exps=ar;break;}}
  for(let x=1;x<q;x++){
     let u=mod(-exps[x],L),h=hs[x],w=old(h);
     if(jq.has(u)){eq(jq.get(u).join(','),w.join(','),'same original lifts');continue;}
     jq.set(u,w);for(let k=0;k<2;k++)total[k]=mod(total[k]+u*w[k],L);
  }
  return {q,gen,angleLog:total,period16:total.map(v=>mod(16*v,L)),L};}
const q=1801;
const i=mod(35*inverse(24,q),q);
eq(mod(-35+24*i,q),0,'original oriented root');
const z=defects(q,i,5,17);
eq(z.gen,11,'least primitive root');
eq(z.angleLog.join(','),'312,0','actual complete original packet');
eq(z.period16.join(','),'42,0','eight-shell residue');
console.log(JSON.stringify(z));
