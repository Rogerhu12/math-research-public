import {readFileSync} from 'node:fs';
const mother=readFileSync(process.env.BRANDT137_CERTIFICATE || new URL('./brandt137-certificate.mjs',import.meta.url),'utf8').split('const requested=process.argv')[0];
const {neighbors,multiply,action,conjugate,dyadicIdentity,evaluateState,pairsByNorm,power,eigenvalue,legendre,residue}=Function(mother+';return {neighbors,multiply,action,conjugate,dyadicIdentity,evaluateState,pairsByNorm,power,eigenvalue,legendre,residue}')();
const sign=(v,w)=>{if(JSON.stringify(v)!==JSON.stringify(w))throw Error(JSON.stringify([v,w]));};
const z5=neighbors(5);
function mat(h,q,i,t){
  const [a,b,c,d]=h, u=t===q?0:1, v=t===q?1:t;
  const x=residue((a+b*i)*u+(c+d*i)*v,q), y=residue((-c+d*i)*u+(a-b*i)*v,q);
  return x ? y*power(x,q-2,q)%q : (y?q:null);
}
function im(h,q,i){return mat(h,q,i,0)??mat(h,q,i,q);}
function old(h){
  const [j,s]=action(conjugate(h),dyadicIdentity,0);
  return evaluateState(j).map(v=>s*v);
}
function logs(q) {
  for(let g=2;g<q;++g) {
    const v=[]; let a=1, k=0;
    do{v[a]=k++;a=a*g%q;}while(a!==1);
    if(k===q-1)return [g,v];
  }
}
function im25(h) {
  const [a,b,c,d]=h,I=7;
  for(const [xx,yy] of [[a+I*b,-c+I*d],[c+I*d,a-I*b]]) {
    const x=residue(xx,25),y=residue(yy,25);
    if(x%5)return y*power(x,19,25)%25;
    if(y%5)return 25+(x*power(y,19,25)%25)/5;
  }
  return null;
}
function run(q){
  let i=2;while(i*i%q!==q-1)++i;
  const pairs=pairsByNorm(q), star=Array(q+1);
  for(let n=0;n<=q;++n)for(const [a,b] of pairs[n])for(const[c,d] of pairs[q-n]){
    const h=[2*a,2*b,2*c,2*d], x=im(h,q,i);star[x]??=h;
  }
  if(star.filter(Boolean).length!==q+1)throw Error('missing neighbour');
  const [g,dlog]=logs(q), size=(q-1)/4, base=[2,0,0,0], s=(1-2*i)*power(1+2*i,q-2,q)%q, shift=dlog[residue(s,q)]%size;
  function row(h) {
    const R=Array.from({length:size},()=>[0,0]),ends=[];
    for(let x=0;x<=q;++x) {
      const y=mat(h,q,i,x),c=old(multiply(h,star[x]));
      if(y===0||y===q){ends[y===q?1:0]=c;continue;}
      const k=dlog[y]%size;R[k][0]+=c[0];R[k][1]+=c[1];
    }
    return {R,ends};
  }
  const H=row(base), L=Array(6);
  for(const h of z5) L[im(h,5,2)]=row(h);
  for(let z=0;z<=5;++z)sign(L[z].ends,[[0,0],[0,0]]);
  for(let z=2;z<5;++z)sign(L[z].R,L[1].R);
  for(let k=0;k<size;++k) {
    const [a,b]=H.R[k],a1=H.R[residue(k-shift,size)],a2=H.R[residue(k+shift,size)];
    // At 5 the first entry of A=1+2i vanishes (i_5=2).
    sign(L[5].R[k],a1);sign(L[0].R[k],a2.map(x=>-x));
    sign(L[1].R[k].map(x=>4*x),[-4*b-a1[0]+a2[0],4*a-a1[1]+a2[1]]);
  }
  if(q!==3329){console.log(JSON.stringify({q,checked:size}));return;}
  const m=R=>[0,1].map(j=>residue(R.reduce((v,r,k)=>v-k*r[j],0),13));
  sign(m(H.R),[0,0]);for(const b of L)sign(m(b.R),[0,0]);
  const pts=new Map();
  for(const h of z5)for(const k of z5){const n=multiply(h,k),z=im25(n);if(z!==null)pts.set(z,n);}
  sign(pts.size,30);const branches=[1,6,11,16,21].map(z=>[z,...m(row(pts.get(z)).R)]);
  sign(branches,[[1,12,12],[6,6,7],[11,3,0],[16,6,6],[21,12,1]]);
  console.log(JSON.stringify({q,i,g,jp:dlog[13]%13,branches}));
}
for(const q of [41,73,89,97,233,313,617,3329])run(q);
