// Run with Node. All transforms and equalities use exact prime-field arithmetic.
const ell = 17;
const mod = (x,n) => (x%n+n)%n;
function prime(n) {
  if(n<2) return false;
  for(let d=2;d*d<=n;d++) if(n%d===0) return false;
  return true;
}
function power(x,n,p){
  let y=1;
  for(;n>0;n=Math.floor(n/2)){if(n%2)y=y*x%p;x=x*x%p;}
  return y;
}
function generator(n,size) {
  const factors=[];
  for(let t=2;t<=size;t++)if(prime(t)&&size%t===0)factors.push(t);
  for(let g=2;g<n;g++)if(power(g,size,n)===1&&factors.every(t=>power(g,size/t,n)!==1))return g;
  throw Error("generator");
}
function verify(e){
  const m=ell**e, size=m-m/ell;
  let field=1;
  do {field+=4*m;} while(!prime(field));
  const gf=generator(field,field-1), root=power(gf,(field-1)/m,field);
  const order=e===1?4:ell, xi=power(gf,(field-1)/order,field);
  const logr=new Int32Array(m).fill(-1), gen=generator(m,size);
  let x=1;
  for(let i=0;i<size;i++){logr[x]=i;x=x*gen%m;}
  const ph=new Int32Array(m*m), phase=new Int32Array(m);
  for(let i=0;i<m;i++){
    phase[i]=power(root,i,field);
    for(let j=0;j<m;j++)if(logr[i]>=0&&logr[j]>=0)
      ph[i*m+j]=power(xi,mod(2*(logr[i]-logr[j]),order),field);
  }
  for(let t=1;t<m;t++)if(power(t,4,m)===1&&power(xi,logr[t],field)!==1)throw Error("tame phase");
  const ar=new Int32Array(m*m),br=new Int32Array(m*m);
  let count=0;
  for(const [u1,u2] of [[1,1],[1,2],[1,ell%m],[0,0]]){
    for(let z1=0;z1<m;z1++)for(let z2=0;z2<m;z2++){
      let a=0,b=0;
      for(let j=0;j<m/ell;j++)a+=ph[(u1+ell*j*z1)%m*m+(u2+ell*j*z2)%m];
      for(let j=0;j<m;j++)b+=ph[(z1+j*u1)%m*m+(z2+j*u2)%m];
      ar[z1*m+z2]=a%field;br[z1*m+z2]=b%field;
    }
    const probes=[[0,0],[1,1],[1,2],[1,3],[ell%m,ell%m],[ell%m,2*ell%m],[ell%m,0],[1,ell%m],[3,3*u2%m],[m-1,m-1]];
    for(const [w1,w2] of probes){
      let a=0,b=0;
      for(let z1=0;z1<m;z1++)for(let z2=0;z2<m;z2++){
        const value=phase[mod(z1*w2-z2*w1,m)], t=z1*m+z2;
        a=(a+value*ar[t])%field;b=(b+value*br[t])%field;
      }
      const inv=power(m*m%field,field-2,field), det=mod(u1*w2-u2*w1,m)===0;
      const ex1=det&&w1%ell===0&&w2%ell===0?ph[u1*m+u2]:0, ex2=det?ph[w1*m+w2]:0;
      if(a*inv%field!==ex1||b*inv%field!==ex2)throw Error(JSON.stringify({e,u1,u2,w1,w2,a:a*inv%field,b:b*inv%field,ex1,ex2}));
      count++;
    }
  }
  return {ell,e,field,gen,root,xi,separateCellPairs:count};
}
console.log(JSON.stringify([verify(1),verify(2)]));
