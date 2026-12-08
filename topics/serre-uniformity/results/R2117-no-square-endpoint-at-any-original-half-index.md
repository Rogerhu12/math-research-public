# Square endpoints at every original half index

**状态：已证明。** R2117补充，Astra-serre-272e3495-20261206，2026-12-08 UTC。此结论排除原half的平方端点，不强制原曲线有half；其余端点仍在。

**Proved.** Let $p>37$ be an exceptional prime in the original negative-square branch with $K=k=\mathbf Q(\sqrt{-3})$. Write $u=a^{2p},v=b^{2p}$ with $a,b$ distinct, positive, coprime and prime to six, and put $S=u^2-v^2$. On the curve
$$
E_0:\quad y^2=x^3-3S^2x+2(u^2+v^2)S^2
$$
the point $P_-=(-S,2uS)$ has no rational half if $b$ is a square. The same assertion holds for $P_+=(S,2vS)$ if $a$ is a square. This covers every half index and every size of the endpoint.

The input from the [order-labelled factorization](R2117-the-two-squarefree-pole-factors-and-the-fixed-five-isogeny.md) is that a half gives **both** $X,Y>1$, coprime, $XY=b$, and
$$
 3^j X^{4p}-Y^{4p}=2z^2,\qquad j\in\{1,5\},\qquad (z,6b)=1 .
$$
For $b$ a square write $X=A^2,Y=B^2$ and put $t=(B/A)^p$, $w=z/X^{2p}$. Then
$$
 2w^2=3^j-t^8,\qquad (x,y)=(-2t^2,8tw)
 \quad\Longrightarrow\quad y^2=x^5-16\cdot 3^j x .
$$
For $j=5$ the affine rational points are $(0,0),(-2,\pm88)$ by Bruin, *The Diophantine equations $x^2\pm y^4=\pm z^6$ and $x^2+y^8=z^3$*, Compositio Math. 118 (1999), §5, curve $\mathcal C_5$ on p. 315 and Proposition 5 on p. 319. For $j=1$ the affine rational points are $(0,0),(-2,\pm8)$ as proved below. Since $t>0$, either case gives $t=1$, impossible for the coprime integers $A,B>1$. Exchanging the two endpoints gives the second assertion. The $j=5$ case, including the tripled indices, was already in the factorization note. [Bruin's article](https://doi.org/10.1023/A:1001529706709)

## The rank for the coefficient minus forty-eight

Write $C_c:y^2=x^5+cx$, $J_c=\operatorname{Jac}(C_c)$. Jędrzejak, *Ranks in the family of hyperelliptic Jacobians of $y^2=x^5+ax$*, J. Number Theory 223 (2021), 35–52, §4.2, Theorem 3, proves $\operatorname{rank}J_{-q}(\mathbf Q)\le1$ for every prime $q\equiv3\bmod8$. The statement includes $q=3$. [Article](https://doi.org/10.1016/j.jnt.2020.10.011)

Let $\zeta=\zeta_8$, and let $\rho$ be the automorphism induced by $(x,y)\mapsto(\zeta^2x,\zeta y)$ on $J_{-3}$. Its fourth power acts as $[-1]$. Thus $h=\rho+\rho^{-1}$ satisfies $h^2=[2]$. In particular $h$ is an isogeny. For $\sigma(\zeta)=\zeta^k$, $h^\sigma=\rho^k+\rho^{-k}$ equals $h$ for $k=1,7$ and $-h$ for $k=3,5$ modulo eight. This is the quadratic character of $\mathbf Q(\sqrt2)$. The isomorphism $\iota:C_{-3}\to C_{-48}$ given by $(x,y)\mapsto(2x,4\sqrt2\,y)$ has the same character on the Jacobians. The composite $\iota_*h:J_{-3}\to J_{-48}$ is therefore defined over $\mathbf Q$ and is an isogeny. It gives the same rank bound for $J_{-48}$.

## Reduction and the Mordell–Weil subgroup

Write $C=C_{-48}$, $J=J_{-48}$, $Q=(-2,8)$, $D=[Q-\infty]$ and $T=[(0,0)-\infty]$. Both five and seven are good primes. The finite calculation below enumerates the reduced Mumford pairs $(u,v)$ with $u$ monic of degree at most two, $\deg v<\deg u$, and $u\mid f-v^2$, $f=x^5-48x$. The identity is $(1,0)$. Cantor addition gives
$$
\begin{array}{c|cc}
\ell & 5 & 7\\ \hline
\#J(\mathbf F_\ell)&26&64\\
\operatorname{ord}(\bar D)&26&8
\end{array}
$$
and every element of $J(\mathbf F_7)$ is killed by eight. The reduction of $T$ does not belong to $\langle\bar D\rangle$ at seven. Prime-to-residue-characteristic torsion injects under good reduction. The order of $J(\mathbf Q)_{\rm tors}$ divides two (use the other reduction for the possible five- and seven-parts), and $T$ has order two. Hence $D$ has infinite order, the rank is exactly one, and $J(\mathbf Q)=\mathbf Z G+\langle T\rangle$. In $D=nG+eT$ the integer $n$ is odd, since an even $n$ and exponent eight would imply $4\bar D=0$. Multiplication by $n$ is invertible on the seven-reduction group. Thus the image of $J(\mathbf Q)$ at seven is exactly $\langle\bar D,\bar T\rangle$. Among its sixteen classes precisely four have Mumford degree at most one, corresponding to $\infty,(0,0),(-2,\pm1)$ over $\mathbf F_7$. These are the only disks that can contain rational points.

## A nonvanishing annihilator in each of the four disks

Put $\omega_0=dx/(2y)$ and $\omega_1=x\,dx/(2y)$. The abelian logarithm at seven has components given by these invariant forms. To compute the tangent of $8D$ in the reduction kernel we subtract the logarithms of $3D$ and $11D$. Their Mumford pairs modulo $49$ are
$$
\begin{array}{c|cc}
 & u & v\\ \hline
3D & x^2+43x+45 &26x+30\\
11D &x^2+29x+24 &19x+9 .
\end{array}
$$
Here is the construction of these lifts. For $n=3,11$, with local parameter $s=x+2$ at $Q$, expand $y(s)$ with constant coefficient $8$. Find $a,b$ of degrees at most $(n+1)/2,(n-3)/2$ respectively, with $b$ monic and $a\equiv by\bmod s^n$. The linear system has unit pivots at seven, as the code checks. The function $a-by$ has polar divisor $(n+2)\infty$ and vanishes to order at least $n$ at $Q$. Its two residual zeros give the negative of $nD$. This yields
$$
 u=(f b^2-a^2)/s^n,\qquad v=-a/b\bmod u .
$$
The denominator is invertible modulo $u$. The same computations lift over $\mathbf Z_7$, by the unit pivots, so the displayed reductions come from the actual divisors.

Their common reduction is $(x^2+x+3,5x+2)$. Let $r$ be the image of $x$ in $\mathbf F_7[x]/(x^2+x+3)$, an unramified residue extension of degree two; Hensel lifting separates the two simple roots over the unramified quadratic extension of $\mathbf Q_7$. The change in the lifted root divided by seven is $-(4+5r)/(2r+1)$ since $(u_{11}-u_3)/7$ reduces to $4+5x$. The two abelian integrals from the points of $3D$ to the corresponding points of $11D$ give
$$
 \frac{\log(8D)}7\bmod7 =
 \operatorname{Tr}_{\mathbf F_{49}/\mathbf F_7}
 \left(\frac{-(4+5r)}{(2r+1)2(2+5r)}(1,r)\right)=(2,5).
$$
First-order integration suffices since all the endpoints are in matching residue disks and their $y$-coordinates are units. More explicitly, in an integral parameter the integral of a term of degree $m-1\ge1$ between points congruent modulo seven is divisible by $7^2$, since $m-v_7(m)\ge2$ for $m\ge2$.

Writing $(L_0,L_1)=\log(8D)/7$, the integral form $\eta=L_1\omega_0-L_0\omega_1$ annihilates the logarithm of every rational divisor class. Its reduction is $(5-2x)dx/(2y)$. At $x=-2$ its coefficient is a unit; at $(0,0)$ use $dx/(2y)=dy/f'(x)$ with $f'(0)\ne0\bmod7$. At $\infty$, $\omega_0$ has a double zero and $\omega_1$ is a unit in a local parameter. Thus $\bar\eta$ is nonzero at all four possible reductions. In each disk, the difference of the integral at two distinct points has valuation exactly that of their parameter difference: the constant coefficient of the differential is a unit and all higher integral terms have strictly greater valuation on $7\mathbf Z_7$. Two rational points in the same disk would have integral difference zero since their divisor is rational, a contradiction. Each disk already contains one of $\infty,(0,0),(-2,\pm8)$, which completes the proof.

## Reproducible finite calculation

The following standalone JavaScript checks every stated finite-group invariant, both Mumford pairs modulo $49$, and the trace computing the tangent. It uses only integer arithmetic. All intermediate integers are within the exact range of JavaScript numbers for these moduli. A successful execution returns without output.

```javascript
// Run with Node.js 18 or later. Coefficients are in ascending order.
function arithmetic(modulus) {
  const reduce = a => (a % modulus + modulus) % modulus;
  function inverse(a) {
    for (let b = 1; b < modulus; ++b)
      if (reduce(a * b) === 1) return b;
    throw Error("nonunit coefficient");
  }
  function normalize(coeffs) {
    const v = coeffs.map(reduce);
    while (v.length && v.at(-1) === 0) v.pop();
    return v;
  }
  const neg = a => normalize(a.map(c => -c));
  const add = (a,b) => normalize(Array.from(
    {length: Math.max(a.length,b.length)}, (_,i) => (a[i] || 0) + (b[i] || 0)));
  const sub = (a,b) => add(a,neg(b));
  function mul(a,b) {
    const c = Array(a.length + b.length).fill(0);
    for (let i=0; i<a.length; ++i)
      for (let j=0; j<b.length; ++j) c[i+j] += a[i]*b[j];
    return normalize(c);
  }
  function pow(a,n) {
    let result = [1];
    for (let i=0; i<n; ++i) result = mul(result,a);
    return result;
  }
  function divmod(a,b) {
    if (!b.length) throw Error("zero divisor polynomial");
    let quotient = [], remainder = normalize(a);
    while (remainder.length >= b.length) {
      const k = remainder.length-b.length;
      const monomial = Array(k).fill(0).concat(reduce(remainder.at(-1)*inverse(b.at(-1))));
      quotient = add(quotient,monomial);
      remainder = sub(remainder,mul(monomial,b));
    }
    return [quotient,remainder];
  }
  const rem = (a,b) => divmod(a,b)[1];
  function exact(a,b) {
    const [quotient,remainder] = divmod(a,b);
    if (remainder.length) throw Error("nonzero remainder");
    return quotient;
  }
  function xgcd(a,b) {
    let s=[1], t=[], ss=[], tt=[1];
    while (b.length) {
      const [q,r] = divmod(a,b);
      [a,b] = [b,r];
      [s,ss] = [ss,sub(s,mul(q,ss))];
      [t,tt] = [tt,sub(t,mul(q,tt))];
    }
    const c = [inverse(a.at(-1))];
    return [mul(a,c),mul(s,c),mul(t,c)];
  }
  return {reduce,inverse,normalize,neg,add,sub,mul,pow,rem,exact,xgcd};
}
const same = (a,b) => JSON.stringify(a) === JSON.stringify(b);
function check(value) { if (!value) throw Error("assertion failed"); }

function finiteJacobian(p) {
  const {normalize,neg,add,sub,mul,rem,exact,xgcd,inverse} = arithmetic(p);
  const f=normalize([0,-48,0,0,0,1]), O=[[1],[]];
  const D=[normalize([2,1]),normalize([8])], T=[[0,1],[]];
  function plus([a,b],[c,d]) {
    const [g,e,h]=xgcd(a,c), [k,s,t]=xgcd(g,add(b,d));
    let u=exact(mul(a,c),mul(k,k));
    const numerator=add(mul(s,add(mul(e,mul(a,d)),mul(h,mul(c,b)))),
                        mul(t,add(mul(b,d),f)));
    let v=rem(exact(numerator,k),u);
    while (u.length>3) {
      u=exact(sub(f,mul(v,v)),u);
      u=mul(u,[inverse(u.at(-1))]);
      v=rem(neg(v),u);
    }
    return [u,v];
  }
  const jacobian=[O];
  for (const degree of [1,2]) {
    const size=p**degree;
    const digits=k => Array.from({length:degree},(_,i)=>Math.floor(k/p**i)%p);
    for (let i=0; i<size; ++i) {
      const u=digits(i).concat(1);
      for (let j=0; j<size; ++j) {
        const v=normalize(digits(j));
        if (rem(sub(f,mul(v,v)),u).length===0) jacobian.push([u,v]);
      }
    }
  }
  const subgroup=[O];
  for (let A=D; !same(A,O); A=plus(A,D)) subgroup.push(A);
  if (p===5) {
    check(jacobian.length===26 && subgroup.length===26);
    return;
  }
  check(jacobian.length===64 && subgroup.length===8);
  for (let A of jacobian) {
    for (let i=0; i<3; ++i) A=plus(A,A);
    check(same(A,O));
  }
  check(!subgroup.some(A=>same(A,T)));
  const disks=subgroup.flatMap(A=>[A,plus(A,T)]).filter(([u])=>u.length<=2);
  check(same(disks,[O,T,[[2,1],[1]],[[2,1],[6]]]));
}

function liftedMultiple(n) {
  const {reduce,inverse,add,sub,neg,mul,pow,exact,rem,xgcd}=arithmetic(49);
  const f=sub(pow([-2,1],5),mul([48],[-2,1])); // s=x+2
  const y=[8];
  for (let k=1; k<n; ++k) {
    let sum=0;
    for (let i=1; i<k; ++i) sum+=y[i]*y[k-i];
    y[k]=reduce(((f[k]||0)-sum)*inverse(16));
  }
  const bDegree=(n-3)/2, aDegree=(n+1)/2;
  const b=Array(bDegree).fill(0).concat(1);
  const matrix=Array.from({length:bDegree},(_,i)=>{
    const k=aDegree+1+i;
    const row=Array.from({length:bDegree},(_,j)=>y[k-j]||0);
    return row.concat(reduce(-(y[k-bDegree]||0)));
  });
  for (let j=0; j<bDegree; ++j) {
    const k=matrix.findIndex((row,i)=>i>=j && row[j]%7!==0);
    check(k>=0);
    [matrix[j],matrix[k]]=[matrix[k],matrix[j]];
    const scale=inverse(matrix[j][j]);
    matrix[j]=matrix[j].map(c=>reduce(c*scale));
    for (let i=0; i<bDegree; ++i) if (i!==j) {
      const scale=matrix[i][j];
      matrix[i]=matrix[i].map((c,h)=>reduce(c-scale*matrix[j][h]));
    }
  }
  for (let j=0; j<bDegree; ++j) b[j]=matrix[j][bDegree];
  const a=mul(y,b).slice(0,aDegree+1);
  const u=exact(sub(mul(f,mul(b,b)),mul(a,a)),pow([0,1],n));
  const [g,h]=xgcd(b,u);
  check(same(g,[1]));
  const v=rem(mul(neg(a),h),u);
  const shift=poly=>poly.reduce((sum,c,i)=>add(sum,mul([c],pow([2,1],i))),[]);
  return [shift(u),shift(v)];
}

function tangent() {
  const {reduce,mul,neg,rem,xgcd}=arithmetic(7);
  const u=[3,1,1], y=[2,5], du=[4,5], derivative=[1,2];
  const [g,h]=xgcd(rem(mul([2],mul(y,derivative)),u),u);
  check(same(g,[1]));
  const movement=rem(mul(neg(du),h),u);
  const trace=w=>reduce(2*(w[0]||0)-(w[1]||0));
  return [trace(movement),trace(rem(mul([0,1],movement),u))];
}
finiteJacobian(5);
finiteJacobian(7);
check(same(liftedMultiple(3),[[45,43,1],[30,26]]));
check(same(liftedMultiple(11),[[24,29,1],[9,19]]));
check(same(tangent(),[2,5]));
```


## Primary inputs and verification record

The rank statement is **Theorem 3**, not Theorem 2, of Tomasz Jędrzejak, *Ranks in the family of hyperelliptic Jacobians of $y^2=x^5+ax$*, Journal of Number Theory 223 (2021), 35–52, §4.2. It holds for every prime $q\equiv3\pmod8$ and includes $q=3$. The root session read the author's uploaded full text at the theorem and its proof: [full author text](https://www.researchgate.net/publication/347801915_Ranks_in_the_family_of_hyperelliptic_Jacobians_of_y2_x5_ax). The second, larger rank bound for the coefficient $-2q$ is not used.

For the coefficient $-3888$, Nils Bruin's published Proposition 5 gives the complete rational point set. The identification of $\mathcal C_5$ is in §5, p.315, and the proposition and proof are on p.319; both were read directly. [Published full text](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A1F11FEADBCFE720756819531A5E9CAE/S0010437X99000573a.pdf/div-class-title-the-diophantine-equations-x2-y4-z6-and-x2-y8-z3-div.pdf).

The root session separately executed the full JavaScript above. All assertions passed: enumeration of all reduced Mumford classes at five and seven, orders of the two specified classes and exponent at seven, exact intersection with the degree-one locus, the two lifted multiples modulo $49$, and the tangent $(2,5)$. The proof of rank one, the odd-index reduction argument, and the nonvanishing integral differential in each surviving disk are supplied in the text, rather than inferred from a point search.

In particular the argument does not rely on the separate coefficient-$96$ genus-two calculation reported through a private communication in the fifth-power discussion. The $j=1$ square endpoint is resolved here by its own explicit curve, the published rank input, and the complete local argument.

Source: [the square-endpoint note](../notes/2026-12-08-square-endpoints-at-every-original-half-index.md), commit2dcf8565d5500f6f24febc8db9bdc24240941017, blob3509e325ea85d7542d4cbae1909179b04b9c89bd. The source was read in full before formal registration.
