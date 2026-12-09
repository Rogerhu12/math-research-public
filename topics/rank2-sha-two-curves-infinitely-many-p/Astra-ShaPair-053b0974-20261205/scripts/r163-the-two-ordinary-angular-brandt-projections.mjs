// Checks for the projected angular Brandt transfer. No dependencies.
const mod=(n,p)=>((n%p)+p)%p;
function power(n,k,p) {
  let t=1; n=mod(n,p);
  for(;k;k=Math.floor(k/2),n=n*n%p) if(k%2)t=t*n%p;
  return t;
}
function assert(ok,message) { if(!ok) throw Error(message); }
function times(r,s) {
  const [a,b,c,d]=r,[e,f,g,h]=s;
  return [a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,
          a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e];
}
const bar=q=>[q[0],-q[1],-q[2],-q[3]];
const norm=q=>q.reduce((s,x)=>s+x*x,0);
function generator(q) {
  for(let g=2;g<q;g++) {
    let n=0,x=1;
    do { x=g*x%q; n++; } while(x!==1);
    if(n===q-1)return g;
  }
  throw Error('no generator');
}
function setup(q,p,a,b,g) {
  const I=Array.from({length:q},(_,i)=>i).find(i=>mod(i*i+1,q)===0 && mod(a+b*i,q)===0);
  const Ip=Array.from({length:p},(_,i)=>i).find(i=>mod(i*i+1,p)===0);
  const log=Array(q).fill(-1);
  for(let u=1,j=0;j<q-1;j++,u=u*g%q)log[u]=j%p;
  const J=u=>{const t=log[mod(u,q)];assert(t>=0,'nonzero angular input');return t;};
  const wedge=(x,y)=>mod(x[0]*y[1]-x[1]*y[0],q);
  function matrix([r,i,j,k]) {
    return [mod(r+I*i,q),mod(j+I*k,q),mod(-j+I*k,q),mod(r-I*i,q)];
  }
  const bs=[],limit=Math.floor(Math.sqrt(q));
  for(let r=-limit;r<=limit;r++)if(mod(r,4)===1)
    for(let i=-limit;i<=limit;i++)if(i%2===0)
      for(let j=-limit;j<=limit;j++)if(j%2===0)
        for(let k=-limit;k<=limit;k++)if(k%2===0 && r*r+i*i+j*j+k*k===q){
          const quat=[r,i,j,k],mat=matrix(quat);
          let x,y;
          if(mat[0]||mat[2]) {
            x=[mat[0],mat[2]];
            const t=x[0]?mat[1]*power(x[0],q-2,q):mat[3]*power(x[1],q-2,q);
            y=[mod(t,q),-1];
          } else { x=[mat[1],mat[3]]; y=[1,0]; }
          assert([ -x[0]*y[1],x[0]*y[0],-x[1]*y[1],x[1]*y[0] ]
                 .every((v,j)=>mod(v,q)===mat[j]),'rank-one gauge');
          const h=[i,j,k].reduce((s,x,t)=>s^(mod(x/2,2)?t+1:0),0);
          bs.push({quat,x,y,h,sign:(-1)**mod((j+k)/2,2)});
        }
  assert(bs.length===q+1,'row count');
  const roots=[mod(a+b*Ip,p),mod(a-b*Ip,p)];
  for(const lambda of roots){
    let top=0,bottom=0;
    for(const row of bs){
      const left=lambda-row.sign;
      bottom=mod(bottom+left*(lambda*row.sign-1),p);
      for(const col of bs){
        const z=wedge(row.y,col.x);
        if(z)top=mod(top+left*row.sign*2*J(z)*(lambda*col.sign-1),p);
      }
    }
    const derivative=mod(top*power(bottom,p-2,p),p);
    assert(derivative===mod(2*lambda*J(2*a),p),'CM root derivative');
  }
  console.log(JSON.stringify({q,p,g,I,roots,J2a:J(2*a)}));
  return {q,p,I,J,wedge,matrix,bs,roots};
}
const data=setup(157,13,11,-6,5);
setup(421,5,15,14,generator(421));
setup(613,17,-17,18,generator(613));

const {q,p,I,J,wedge,matrix,bs,roots}=data;
const ca=m=>m.reduce((s,x,j)=>s^([3,5].includes(mod(x,8))?j+1:0),0);
const m0=[-5,5,-13], G=[[1,0,0,0]];
for(const g of [[1,0,0,2],[1,2,0,0],[1,0,0,2]])G.push(times(G.at(-1),g));
const marks=[];
for(let t=0;t<4;t++){
  const m=times(times(bar(G[t]),[0,...m0]),G[t]).slice(1).map(v=>v/norm(G[t]));
  for(let j=0;j<3;j++)for(const e of [-1,1])for(const f of [-1,1]){
    const v=[e*m[j],f*m[(j+1)%3],e*f*m[(j+2)%3]];
    marks.push({t,m:v,c:ca(v)});
  }
}
const zeta=[1,5,12,8];
const coeffs=Array.from({length:3},()=>Array.from({length:4},()=>[0,0,0,0]));
for(let t=0;t<4;t++){
  const u=marks[t*12];
  for(const w of marks)for(const beta of bs){
    const v=w.m.map(x=>-x);
    const n=times(times(bar(beta.quat),[0,...v]),beta.quat).slice(1);
    const r=n.reduce((a,x,j)=>a+x*u.m[j],0),A=(219*q-r)/2;
    assert(A%2===1 && A>0,'physical leg');
    const a=J(A),weight=(u.c^w.c^beta.h)===0?3:-1;
    for(let x=0;x<4;x++)for(let y=0;y<4;y++){
      const f=weight*zeta[mod(t*x-w.t*y,4)];
      [1,a,a*(a-1)/2].forEach((c,h)=>{coeffs[h][x][y]+=f*c;});
    }
  }
}
for(const block of coeffs)for(const row of block)
  for(let j=0;j<4;j++)row[j]=mod(10*row[j],p);
const deg2=[[6,6,8,6],[6,5,2,6],[8,2,4,2],[6,6,2,5]];
assert(String(coeffs[2])===String(deg2),'second raw matrix');
assert(mod(coeffs[2][0][0]*coeffs[0][1][1]-coeffs[1][0][1]*coeffs[1][1][0],p)===2,
       'raw matrix minor');

function W(m,x){
  const N=matrix([0,...m]);
  return wedge(x,[mod(N[0]*x[0]+N[1]*x[1],q),mod(N[2]*x[0]+N[3]*x[1],q)]);
}
const oldSign=c=>c===0||c===1?1:-1;
function derivativeRows(r){
  return bs.map(beta=>mod(marks.reduce((s,u)=>
    s+zeta[mod(r*u.t,4)]*oldSign(u.c)*J(W(u.m,beta.x)),0),p));
}
const f0=derivativeRows(0),f1=derivativeRows(1),f2=derivativeRows(2);
assert(mod(f0.reduce((a,b)=>a+b,0),p)===0,'all lines give zero');
const results=[];
for(const lambda of roots){
  const other=roots.find(x=>x!==lambda);
  const eig=bs.map(b=>mod(lambda*b.sign-1,p));
  const denom=mod(16*eig.reduce((a,b)=>a+b,0),p);
  const quotient=vec=>mod(vec.reduce((a,b,i)=>a+b*eig[i],0)*power(denom,p-2,p),p);
  const r0=quotient(f0),diff=quotient(f2.map((v,i)=>v-f1[i]));
  assert(r0===mod(2*power(16*(lambda-other),p-2,p),p),'original quotient');
  assert(diff===mod(11*power(32*(lambda-other),p-2,p),p),'reference quotient');
  const projected=mod(16*lambda*r0*r0,p);
  results.push({lambda,r0,diff,projected});
}
assert(String(results.map(z=>z.projected))==='8,6','projected second terms');
console.log(JSON.stringify({raw:coeffs[2],results}));
