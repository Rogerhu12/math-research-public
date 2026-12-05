# R43 supplement. At 233 both original principal quadratic digits vanish and both ordinary Hankel ranks attain 232

Let $P_d$ be the original one-variable Jacobi factors and $P_{d,j}=P_d^{(j)}(0)$. At $p=233$ the two ordinary integer Hankel matrices
$$
             (P_{d,i+j})_{0\le i,j<p},\qquad d=137,219,
$$
have rank $232$ modulo $p$. Both original stabilized toric measures $\theta_d$ have reduction of exact $T$-adic order four. Thus on these two actual rows the extra principal divisibility and the ordinary moment-matrix rank are different tests; the only missing ordinary rank here is the zero residue class. In characteristic zero the first derivative of each principal Jacobi measure has valuation one and each $\theta_d$ has order two. This example tests the proposed inference between the two matrices.

## Actual residue classes and ordinary Hankel rank

Take the integral theta measure $\mu_d$ of the ordinary sigma supplement. Write $w_a=\mu_d(a+p\mathbb Z_p)\bmod p$ for $a\in\mathbb F_p$, with values in $\overline{\mathbb F}_p$. The moments are $\Omega^j P_{d,j}$. Multiplying the rows and columns of the integral Hankel matrix by the units $\Omega^i,\Omega^j$ makes its reduction a Vandermonde matrix on all $a\in\mathbb F_p$, times $\operatorname{diag}(w_a)$, times the transpose. Its rank equals the number of nonzero $w_a$. Here $a_p(E_1)=26$, with roots $13\pm8i$; the point count also follows from the Hasse coefficient of $(x^3-x)^{116}$. R42 gives $\Omega^{-232}\equiv26$ using the moments $u_4=2$ and $u_{236}\equiv26u_4$.

For both rows $P_{d,0}=0$ and $P_{d,232}\equiv0\bmod p$, so the masses of the units and of the zero residue class both vanish modulo $p$. For $a\ne0$, multiplicative Fourier inversion, using $P_{d,j}=0$ unless $4\mid j$, now gives
$$
 w_a=-D_d(\Omega^4 a^{-4}),\qquad D_d(X)=\sum_{j=1}^{57}P_{d,4j}X^j\bmod233 .
$$
The $58$ numbers $\Omega^4a^{-4}$ are precisely the roots of $X^{58}-9$, since $26^{-1}\equiv9$, each attained four times. The two resultants $\operatorname{Res}(X^{58}-9,D_d)$ are respectively 36 and 164 modulo 233. Therefore every unit class has nonzero mass for each row.

The exact integer computations from the two fixed polynomials are
$$
\begin{array}{c|rrr}
d&P_{d,232}\pmod{233^3}&P_{d,464}\pmod{233^3}&
 \operatorname{Res}(X^{58}-9,D_d)\pmod{233}\\ \hline
137&9934887&2985895&36\\
219&2497294&7437593&164 .
\end{array}
$$
The code below uses the complete tables in the [fixed-polynomial supplement](R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md). Run this first block with Node in the same directory as that file. It uses binomial convolution in the Hurwitz ring, $s''=-2s^3$, $V'=s^2$, $(U^d)'=dVU^d$, and the determinant of multiplication by $D_d$ on $\mathbb F_{233}[X]/(X^{58}-9)$. All arithmetic in this block is integral.

```javascript
const fs=require("node:fs");
const name="R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md";
const source=fs.readFileSync(name,"utf8");
const Q=[137,219].map(d=>source.match(new RegExp("A"+d+"=\\[([^\\]]+)\\]"))[1]
  .split(",").map(BigInt));
const p=233n, mod=p**3n, limit=464;
const residue=x=>(x%mod+mod)%mod;
const C=[[1n]];
for(let i=1;i<=limit+1;i++) {
  const r=Array(i+1).fill(1n);
  for(let j=1;j<i;j++)r[j]=(C[i-1][j-1]+C[i-1][j])%mod;
  C.push(r);
}
const zero=()=>Array(limit+2).fill(0n);
function prodAt(F,G,i) {
  let x=0n;
  for(let j=0;j<=i;j++)if(F[j]&&G[i-j])x+=C[i][j]*F[j]*G[i-j];
  return x%mod;
}
function product(F,G) {
  const v=zero();
  for(let i=0;i<=limit;i+=4)v[i]=prodAt(F,G,i);
  return v;
}
const s=zero(), R=zero(), V=zero(), X=zero(), c=zero();
s[1]=1n;
for(let j=2;j<=limit+1;j+=4) {
  R[j]=prodAt(s,s,j); V[j+1]=R[j];
  if(j+3<=limit+1)s[j+3]=residue(-2n*prodAt(R,s,j+1));
}
for(let j=0;j<=limit;j+=4){X[j]=prodAt(R,R,j);c[j]=s[j+1];}
const cols=Q.map((q,ix)=>{
  const d=ix?219n:137n,H=zero();H[0]=1n;
  for(let j=4;j<=limit;j+=4)H[j]=d*prodAt(V,H,j-1)%mod;
  let A=zero();
  for(let l=q.length-1;l>=0;l--){A=product(A,X);A[0]=residue(BigInt(q[l]));}
  if(ix)A=product(A,c);
  return product(A,H);
});
function pow(a,n){let r=1n;while(n>0){if(n%2n)r=r*a%p;a=a*a%p;n/=2n;}return r;}
function resultant(col) {
  const n=58, A=Array.from({length:n},()=>Array(n).fill(0n));
  for(let j=0;j<n;j++)for(let i=1;i<n;i++)
    A[(i+j)%n][j]=col[4*i]*(i+j>=n?9n:1n)%p;
  let det=1n;
  for(let i=0;i<n;i++) {
    let k=i;while(k<n&&!A[k][i])k++;if(k===n)return 0n;
    if(k!==i){[A[k],A[i]]=[A[i],A[k]];det=-det;}
    det=det*A[i][i]%p;
    for(let j=i+1;j<n;j++) {
      const x=A[j][i]*pow(A[i][i],p-2n)%p;
      for(let l=i;l<n;l++)A[j][l]=(A[j][l]-x*A[i][l])%p;
    }
  }
  return (det+p)%p;
}
const values=cols.map(col=>[col[232],col[464],resultant(col)].map(Number));
if(JSON.stringify(values)!=="[[9934887,2985895,36],[2497294,7437593,164]]")throw Error("233 moments");
```

## Independent check on all the original depth-two words

Choose the root $\pi=13+8i$ with $i=27405\bmod233^2$, and let $\bar\pi=13-8i$. The [R38 old test vectors](R38-unit-first-neighbor-energies-of-both-original-old-projections.md) are the signed primitive ones in (2)–(4) there. Among the 234 norm-$p$ letters, omit the two Gaussian first letters and the backwards pairs. The resulting 54056 words give each unit slope modulo $p^2$ once. If $H_d(l)$ is the sum of their old values with principal digit $l\in\{0,\ldots,232\}$, the parent masses are zero and
$$
\begin{array}{c|r|rrrrr}
 d&\sum_l l^2 H_d(l)&
 \sum_l\binom l0H_d(l)&\sum_l\binom l1H_d(l)&
 \sum_l\binom l2H_d(l)&\sum_l\binom l3H_d(l)&\sum_l\binom l4H_d(l)\\ \hline
137&-56572400&0&0&0&0&141\\
219& 7269600&0&0&0&0&89
\end{array}
$$
The first numerical column is an ordinary integer; the last five are reduced modulo $233$. At this layer the actual $\theta_{d,2}$ is the group element with these fiber sums divided by $2\bar\pi^2$, since the unweighted parent is zero. The quotient group has order $233$, so modulo $p$ its relation is $T^{233}=0$. Consequently $[T^2]\theta_d\equiv0$ and $\operatorname{ord}_T\bar\theta_d=4$ exactly.

Append the following block to the existing JavaScript verifier in R38. It uses its fixed old sign tables $W_1,W_2$, its projective coordinates and its norm-shell enumeration. All intermediate arithmetic here lies in the exact integer range of ECMAScript numbers. In particular modular products at the moving place involve residues below $233^2$. The stated old dot product has at most 296 signed unit summands.

```javascript
const prime=233, modulus=prime**2;
function inverse(x,c) {
  let t=1,u=0,r=mod(x,c),s=c;
  while(s){const k=Math.floor(r/s);[r,s]=[s,r-k*s];[t,u]=[u,t-k*u];}
  if(r!==1)throw Error("nonunit");
  return mod(t,c);
}
function power(x,e,c) {
  let b=1;
  while(e){if(e%2)b=b*x%c;x=x*x%c;e=Math.floor(e/2);}
  return b;
}
const I0=mod(-13*inverse(8,prime),prime);let I=I0;
while((I*I+1)%modulus)I+=prime;
const letters=sphere(prime).map(v=>lipschitz.map(q=>mul(v,q).map(x=>x/2))
  .find(v=>mod(v[0],4)===1 && v.slice(1).every(x=>x%2===0)));
function action(g,y,q,backwards) {
  let [a,b,c,d]=g;
  if(backwards)[a,b,c,d]=[d,-b,-c,a];
  const top=y===q?a:a*y+b, bottom=y===q?c:c*y+d;
  return mod(bottom,q)?mod(top*inverse(bottom,q),q):q;
}
function translates(d,W) {
  const primes=d===137?[137]:[3,73], left=[],right=[];
  for(const alpha of letters) {
    const g=primes.map(q=>matrix(alpha,q));
    const sign=mod(alpha[2]+alpha[3],4)?-1:1, v=[],w=[];
    for(let k=0;k<W.length;k++) {
      const y=primes.length===1?[k]:[Math.floor(k/74),k%74];
      const f=y.map((t,i)=>action(g[i],t,primes[i],false));
      const b=y.map((t,i)=>action(g[i],t,primes[i],true));
      v[k]=sign*f.reduce((a,t,i)=>a*weight(t,primes[i]),1);
      w[k]=sign*W[b.reduce((a,t,i)=>a*(primes[i]+1)+t,0)];
    }
    left.push(v);right.push(w);
  }
  return [left,right];
}
const pairs=[translates(137,W1.W),translates(219,W2.W)];
const fibers=pairs.map(()=>Array(prime).fill(0));
const dot=(v,w)=>v.reduce((s,z,i)=>s+z*w[i],0);
const parent=pairs.map(([left],k)=>left.reduce((s,row,j)=>
  s+((letters[j][2]||letters[j][3])?dot(row,k?W2.W:W1.W):0),0));
const seen=new Set;
for(let i=0;i<letters.length;i++) {
  if(!letters[i][2]&&!letters[i][3])continue;
  for(let j=0;j<letters.length;j++) {
    const [x,y,z,w]=mul(times2(letters[i]),times2(letters[j])).map(a=>a/2);
    if(!y&&!z&&!w)continue;
    let b=mod(x+I*y,modulus),c=mod(-z+I*w,modulus);
    if(c%prime===0){b=mod(z+I*w,modulus);c=mod(x-I*y,modulus);}
    if(!mod(c,prime)||!mod(b,prime))throw Error("nonprimitive unit column");
    const u=b*inverse(c,modulus)%modulus;
    if(seen.has(u))throw Error("duplicate slope");
    seen.add(u);
    const label=mod(-(power(u,prime-1,modulus)-1)/prime,prime);
    pairs.forEach(([left,right],k)=>{fibers[k][label]+=dot(left[i],right[j]);});
  }
}
const weighted=fibers.map(row=>row.reduce((q,x,j)=>q+j*j*x,0));
const early=fibers.map(row=>{
  let bin=Array(prime).fill(1), values=[];
  for(let j=0;j<=4;j++) {
    values.push(mod(dot(row,bin),prime));
    for(let k=0;k<prime;k++)bin[k]=mod(bin[k]*(k-j)*inverse(j+1,prime),prime);
  }
  return values;
});
const actual=[I,I0,letters.length,seen.size,parent,weighted,early];
const expected233=[27405,144,234,54056,[0,0],[-56572400,7269600],
                   [[0,0,0,0,141],[0,0,0,0,89]]];
if(JSON.stringify(actual)!==JSON.stringify(expected233))throw Error("233 ray sums");

```

## The same prime in characteristic zero

All local identities used here apply directly at 233. The curve $E_1$ has good ordinary reduction, $233\nmid2\cdot3\cdot73\cdot137\cdot32640\cdot23040$, and the three unmarked normalization conditions $a_p\ne0,\pm1\bmod p$ hold. In particular the primitive-ray argument for the full autocorrelation uses the actual equations of R38 and the Jacobi factorization, without a large-prime rank certificate on the marked weight space. At depth one the two explicit zero parent sums above and $V_d(x_0)=0$ give $e_d\mu_d(\mathbb Z_p^\times)^2=0$: sum the depth-one ray formula over the unit slopes. This proves the exact vanishing of the unit mass at this particular prime as well.

Write $h=232$, $L_d(T)=\int_{\mathbb Z_p^\times}(1+T)^{\ell(x)}d\mu_d(x)$, $\ell(x)=\log\langle x\rangle/\log(1+p)$. On the units $y=x^h=1+O(p)$ gives $4y-y^2\equiv3+2\log y\bmod p^3$. The nonunit moments have orders at least $h$, and the constant integrates to zero on the units. Thus
$$
 4\Omega^h P_{d,h}-\Omega^{2h}P_{d,2h}
       \equiv2h\log(1+p)L_d'(0)\pmod {p^3}.
$$
After dividing the left side by $p^2$ and multiplying by $26^2$, the table gives 104 and 220 modulo $233$, respectively. Both are units, proving $v_p(L_d'(0))=1$ in each row. The full identity $\theta_d=(e_d/2)L_dL_d^\#$ consequently gives $\operatorname{ord}_T\theta_d=2$ and $v_p([T^2]\theta_d)=2$. It also gives $\operatorname{ord}_T\bar L_d=2$ from the true order four computed above. This accounts for the additional kernel in the principal convolution matrix at this prime while the ordinary Hankel matrices have the ranks stated at the start.