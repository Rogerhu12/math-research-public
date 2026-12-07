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
function calc(q, i, auxiliary, p) {
  eq(mod(i*i+1,q),0,'Gaussian root');
  const hs = primary(q), ns = primary(auxiliary);
  eq(hs.length,q+1,'star at q');
  eq(ns.length,auxiliary+1,'auxiliary star');
  function matrix([x,y,z,w]) {
    return [x+i*y,z+i*w,-z+i*w,x-i*y].map(a=>mod(a,q));
  }
  function vector(s) { return s === q ? [0,1] : [1,s]; }
  function frame(e, s) {
    const [a,b,c,d] = e, [u,v] = vector(s);
    const x = mod(a*u+b*v,q), y = mod(c*u+d*v,q);
    return x ? [mod(inverse(x,q)*y,q),x] : y ? [q,y] : [null,0];
  }
  function point(h) {
    const e = matrix(h);
    const s = frame(e,0)[0];
    return s === null ? frame(e,q)[0] : s;
  }
  const roots = Array(q);
  for (let a=2; a<q; ++a) {
    let v=1, k=0;
    do { roots[v]=k++; v=mod(v*a,q); } while(v!==1);
    if(k===q-1) break;
  }
  function log(x) { return roots[mod(x,q)] % p; }
  const star = Array(q+1), distinct = new Set();
  for(const h of hs) {
    const x=point(h); eq(star[x],undefined,'image distinct'); star[x]=h;
    const y=point(adj(h)); distinct.add(y);
    eq(frame(matrix(h),y)[0],null,'adjoint image is kernel');
  }
  eq(distinct.size,q+1,'all kernels');
  const shell = new Set(), center = key([q,0,0,0]);
  for(let x=0;x<=q;++x)for(let y=0;y<=q;++y){
    const h=product(star[x],adj(star[y]));
    if(x===y) { eq(key(h),center,'center'); continue; }
    eq(point(h),x,'left primitive endpoint');
    eq(point(adj(h)),y,'right primitive endpoint');
    shell.add(key(h));
  }
  eq(shell.size,q*(q+1),'two-end shell');
  eq(primary(q*q).length,q*(q+1)+1,'actual norm-square count');
  const left = new Map(), right=new Map();
  for(const n of ns) for(let x=0;x<=q;++x) {
    const h1=product(n,star[x]), h2=product(star[x],n);
    add(left,key(h1)+'@'+frame(matrix(n),x)[0]); add(right,key(h2)+'@'+x);
  }
  eq(left.size,(q+1)*(auxiliary+1),'left factorizations');
  eq(right.size,left.size,'right size');
  for (const [k,v] of left) eq(right.get(k),v,'exact ray');
  eq(primary(q*auxiliary).length,left.size,'complete composite norm');
  function bracket(t,x) {
    const [a,b]=vector(t),[c,d]=vector(x); return mod(a*d-b*c,q);
  }
  function weight(t,u,x) { return x===t || x===u ? 0 : mod(log(bracket(t,x))-log(bracket(u,x)),p); }
  let frames=0;
  for (const [t,u] of [[1,q-1],[0,q],[q,1],[3,5]]) {
    for(const n of ns) {
      const ni=matrix(adj(n)), e=matrix(n);
      const ti=frame(ni,t)[0], ui=frame(ni,u)[0];
      const cc=log(frame(e,ui)[1])-log(frame(e,ti)[1]);
      for(let x=0;x<=q;++x) {
        eq(weight(t,u,frame(e,x)[0]),
           mod(weight(ti,ui,x)+(x===ti || x===ui?0:cc),p),'regularized frame');
      }
      ++frames;
    }
  }
  for (let x=0;x<=q;++x) {
    const [u,v]=vector(x), top=mod(i*(u-v),q), bot=mod(u+v,q);
    const w=(!top||!bot)?0:mod(log(top)-log(bot),p);
    eq(weight(1,q-1,x),w,'original angular quotient');
  }
  return {q,i,auxiliary,p,primitive:shell.size,composite:left.size,frames};
}
for (const row of [[41,9,17,5],[73,27,17,3],[89,34,41,11]]) {
  console.log(JSON.stringify(calc(...row)));
}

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
  for (const h of hs) {
    const H=old(h), z=[0,0];
    for(const u of N){const v=old(product(h,u)); z[0]+=v[0]; z[1]+=v[1];}
    eq(z[0],-2*H[0],'real original T17 eigenvalue');
    eq(z[1],-2*H[1],'imaginary original T17 eigenvalue');
  }
  if(q===3329 && ell===17){
    eq(mod(25+52*i,q),0,'named CM prime');
    eq(mod(25,13),12,'negative-axis real coordinate');
    eq(mod(52,13),0,'negative-axis imaginary coordinate');
    eq(dlog[q%137]%2,1,'old negative coset');
    const eFor=([a,b,z,w])=>!z&&!w?[0,0]:
      a===1?[4,0]:b===0?[-4,0]:b<0?[0,4]:[0,-4];
    const corr=[0,0];
    for(const n of N){
      const es=eFor(n), [a,b,z,w]=n;
      for(const t of [0,q]){
        const sx=act(adj(n),t),e=old(product(n,hs[sx]));
        eq(e.join(','),es.join(','),'fixed original endpoint coefficients');
      }
      const d0=mod(a-i*b,q),dinf=mod(z||w ? -z-i*w : a+i*b,q);
      for(let k=0;k<2;++k)corr[k]+=2*es[k]*(j[dinf]-j[d0]);
    }
    eq(mod(corr[0],p),mod(16*j[18],p),'rational factor 18');
    eq(mod(corr[1],p),mod(32*(j[mod(-3-2*i,q)]-j[mod(-3+2*i,q)]),p),'Gaussian factor');
  }
  const out=[];
  for(const t of [q,0,1,q-1,2,3,4,5,7]) {
    let re=0,ii=0;
    for(const h of N) {
      const s=act(adj(h),t);
      for(let x=0;x<=q;x++) {
        const left=old(product(hs[x],h)),right=old(product(h,hs[x]));
        re+=K(t,x)*left[0]-K(s,x)*right[0];
        ii+=K(t,x)*left[1]-K(s,x)*right[1];
      }
    }
    out.push([t,mod(re,p),mod(ii,p)]);
  }
  return {q,i,p,ell,jp:j[p], data:out};
}
const witness=defects(3329,1600,13,17);
eq(witness.jp,2,'first study logarithm');
eq(JSON.stringify(witness.data),JSON.stringify([[3329,1,10],[0,3,2],[1,9,8],[3328,9,8],[2,8,5],[3,5,4],[4,8,7],[5,12,4],[7,12,1]]),'actual old commutator');
console.log(JSON.stringify(witness));
