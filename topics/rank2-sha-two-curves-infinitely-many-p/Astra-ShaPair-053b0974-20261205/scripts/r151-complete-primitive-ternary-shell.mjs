// Compare two independent enumerations: sorted absolute ternary triples, and
// the 96 old vectors under each normalized Hamilton representative.
function permutations([x,y,z]) {
  return [[x,y,z],[x,z,y],[y,x,z],[y,z,x],[z,x,y],[z,y,x]];
}

function signedOrbit(v) {
  const points = new Map();
  for (const perm of permutations(v)) {
    for (let mask=0; mask<8; ++mask) {
      const point = perm.map((u,j) => (mask & (1<<j)) ? -u : u);
      points.set(point.join(","),point);
    }
  }
  return [...points.values()];
}

const eta = x => [1,7].includes(Math.abs(x)%8) ? 1 : -1;
const colour = v => v.reduce((h,x,j) => eta(x)<0 ? h^(j+1) : h,0);
const old = [[1,7,13],[5,5,13],[7,7,11]].flatMap(signedOrbit);

function check(q,I,a,b,Bq,Cq,expected) {
  const d=219, norm=d*q*q, bound=Math.floor(Math.sqrt(norm));
  const mod=x=>(x%q+q)%q;
  function power(x,e) {
    let y=1;
    x=mod(x); e=((e%(q-1))+(q-1))%(q-1);
    if (!x) throw Error("zero base");
    for (;e;e>>=1,x=mod(x*x)) if(e&1) y=mod(y*x);
    return y;
  }
  const inv=x=>power(x,-1);
  const chi=x=>!mod(x) ? 0 : power(x,(q-1)/2)===1 ? 1 : -1;
  const z1=mod(mod(14973-37440*I)*inv(121)*inv(d));
  const z2=mod(mod(14973+37440*I)*inv(121)*inv(d));
  const squares=new Map();
  for(let i=1;i<=bound;i+=2) squares.set(i*i,i);

  const shell=new Set();
  let S=1,T=1,totalE=0,zeroColour=0;
  for(let u=1;3*u*u<=norm;u+=2) {
    for(let v=u;u*u+2*v*v<=norm;v+=2) {
      const w=squares.get(norm-u*u-v*v);
      if (w===undefined || w<v || (u%q===0 && v%q===0 && w%q===0)) continue;
      for(const n of signedOrbit([u,v,w])) {
        const [x,y,z]=n, r=-5*x+5*y-13*z;
        const l=13*(x-y)/2-5*z, k=(x+y)/2;
        if(!mod(r) || (l-152*r)%d || (l-k)%2 ||
            l*l+d*k*k!==(d*d*q*q-r*r)/2) throw Error("binary section");
        const cn=colour(n);
        const weight=eta(x)*eta(y)+eta(y)*eta(z)+eta(z)*eta(x);
        if (weight!==(cn===0 ? 3 : -1) || (cn===0)!==n.every(j=>eta(j)===1))
          throw Error("dyadic weight");
        if (!cn) ++zeroColour;
        const eps=-chi(mod(x)*mod(y));
        const x2=mod(x*x),y2=mod(y*y);
        const G=t=>mod(mod((x2+y2)*(x2+y2))-mod(4*t*t)*mod(x2*y2));
        S=mod(S*power(r,weight));
        T=mod(T*power(mod(G(z1)*inv(G(z2))),eps));
        totalE+=eps;
        shell.add(n.join(","));
      }
    }
  }
  const seen=new Set(),box=Math.floor(Math.sqrt(q));
  for(let A=-box;A<=box;A++) {
    if ((A%4+4)%4!==1) continue;
    for(let x=-box;x<=box;x++) for(let y=-box;y<=box;y++) {
      if(x%2||y%2) continue;
      const zabs=Math.sqrt(q-A*A-x*x-y*y);
      if(!Number.isInteger(zabs)||zabs%2) continue;
      for(const z of new Set([zabs,-zabs])) {
        const v=[x,y,z],h=v.reduce((t,s,j)=>(s/2)%2?t^(j+1):t,0);
        for(const m of old) {
          const dot=v.reduce((s,vj,j)=>s+vj*m[j],0);
          const n=m.map((mj,j)=>(2*A*A-q)*mj+2*v[j]*dot-
            2*A*(v[(j+1)%3]*m[(j+2)%3]-v[(j+2)%3]*m[(j+1)%3]));
          const key=n.join(",");
          if(colour(n)!==(h^colour(m))||!shell.has(key)||seen.has(key))
            throw Error("old-labelled bijection");
          seen.add(key);
        }
      }
    }
  }
  const N=q+1+2*a, f0=power(mod(z1*inv(z2)),2);
  const lhs=power(mod(Bq*power(Cq,-12)),96*N);
  const rhs=mod(mod(power(f0,-1152*b)*power(S,48*N))*power(T,6*b));
  const actual=[shell.size,zeroColour,totalE,S,T];
  if (seen.size!==shell.size || shell.size!==96*(q+1) ||
      S!==mod(Bq*Bq) || lhs!==rhs || String(actual)!==String(expected))
    throw Error("incomplete shell or incorrect complete product");
  console.log(JSON.stringify({q,shell:actual[0],zeroColour,totalE,S,T}));
}

check(157,28,11,-6,75,71,[15168,3792,-2112,130,108]);
check(2293,600,23,42,2231,2138,[220224,55056,-4416,1551,1913]);
check(2437,398,-49,-6,682,274,[234048,58512,9408,2094,1062]);
check(3037,281,11,54,65,3011,[291648,72912,-2112,1188,1188]);
