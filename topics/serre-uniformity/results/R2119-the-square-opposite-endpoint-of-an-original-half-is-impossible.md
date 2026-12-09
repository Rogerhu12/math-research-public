# The square opposite endpoint of a rational half is impossible at every original prime

Let $p>37$ be an original exceptional prime with signed field $\mathbf Q(\sqrt{-3})$ in the negative-square branch. Use the rational-half normalization $u=a^{2P},v=b^{2P}$, $P=p^h,\ h\ge1$, for a rational half of $P_-$. Thus $b=XY$, $X,Y>1$, and $a,X,Y$ are pairwise coprime positive integers prime to six. Then **$a$ is not a square**. Interchanging ordered endpoints gives the corresponding assertion for a half of $P_+$. This excludes the entire squareclass-one opposite endpoint, including a nontrivial square, without a lower threshold on $p$ beyond 37.

The two plane quartics below are tested at points carrying the actual denominator and the two signed residual comparisons. We do not need a classification of every rational point on the unmarked quartics.

## 1. The three rational points and their denominators

Suppose $a=A^2$, $A>0$. We can take $A>1$ by the previously established exclusion of $a=1$ from $w^2+2=3^{1+2e}X^{4P}$ and de Weger's list. Write $e=(j-1)/4\in\{0,1\}$, $D=3^e,\ s=(-1)^e$, and

$$
        T=(A/Y)^P,\qquad x=D(X/Y)^P,\qquad t=sDT^2.

$$
The ordered two-squarefree-factor identities give

$$
 x^4=6D^2T^4-8sDT^2+3=:V(t),\qquad V(t)=6t^2-8t+3.          \tag{1}

$$
For the sign, $a^P\equiv1\bmod3$. In the first case $t\equiv1\bmod3$ from $V(t)=x^4$; in the second, $t=3v$ and $18v^2-8v+1=x^4/3$ gives $v\equiv-1\bmod3$. This uses the original global sign.

In the notation $[a_2,a_4]$ for $y^2=z^3+a_2z^2+a_4z$, direct substitution in (1) gives three points

$$
\begin{array}{c|l|l}
  i & E_i & Q_i=(z_i,y_i)\\ \hline
 1 &[0,-12] &(6x^2,\ 6x(6sDT^2-4))\\
 2 &[-8sD,18D^2] &(6D^2T^2,\ 6D^2Tx^2)\\
 3 &[0,-6D^2] &(3(x/T)^2,\ 3D(x/T)(4s-3^{1-e}/T^2)).
\end{array}                                                     \tag{2}

$$
For example $6x^4-2=(6sDT^2-4)^2$ and $3x^4/T^4-2D^2=D^2(4s-3^{1-e}/T^2)^2$. Put $d(Q)=\sqrt{\mathrm{den}(z(Q))}$ in lowest terms. The coprimalities give the **exact** values

$$
                 d(Q_1)=d(Q_2)=Y^P,\qquad d(Q_3)=A^P.            \tag{3}

$$
Each point is non-torsion: its denominator has a prime divisor $q\ge2p-1$, at which the curve has good reduction and the formal group on $q\mathbf Z_q$ is torsion-free by its logarithm. Write $Q_i^0$ for (2) evaluated at $(T,x)=(1,D)$. They are

$$
  (6,12),(6,6),(3,3)\quad(e=0),\qquad
  (54,-396),(54,486),(27,-135)\quad(e=1).

$$
Their fixed multiples in (8) below have nonzero formal parameter at 11.

Each $E_i$ has rational rank one. For $E_1$ this is the previously established rank-one curve $y^2=z^3-12z$, with $H=(6,12)$. For completeness it also follows from the usual rational two-isogeny descent: its dual has $[0,48]$, with positive $z$; squareclass 2 is impossible there since $W^2=2u^4+24v^4$ has 2-valuation 1 or 3 for primitive $u,v$. Its dual image is therefore $\{1,3\}$. On $E_1$ the image contains classes $6,-3$ from $H,(0,0)$; class $-1$ gives $W^2=-u^4+12v^4$, impossible modulo 8 for odd $u$, or after dividing by four modulo 4 for even $u$, odd $v$. Thus its image has size 4. In each descent here the rank formula is $2^r=|\alpha(E)|\,|\alpha(E')|/4$, with $\alpha(Q)=[z(Q)]$ and $\alpha((0,0))=[a_4]$.

For $E_2$, $a_2^2-4a_4=-8D^2<0$, so all real $z$ are nonnegative and the descent image lies in $\{1,2,3,6\}$, all attained as a group from $Q_2^0$ and $(0,0)$. Its dual is $[16sD,-8D^2]$ with the class $-2$ from $(0,0)$. Modulo this class, the candidates are $1,-1,3,-3$. For a candidate $b=-1,3,-3$ dividing $8D^2$, the equation $W^2=bu^4+16sD u^2v^2-(8D^2/b)v^4$ gives 7, 3 or 5 modulo 8 for odd $u$; for even $u$, odd $v$, its valuation is 3. For $E_3$, the classes $3,-6$ occur, and $-1$ is impossible since $W^2=-u^4+6D^2v^4$ is 7, 5 or 6 modulo 8 for coprime $u,v$. Its dual is $[0,24D^2]$, has positive $z$, and contains the class 6. The candidate 2 would give $W^2=2u^4+12D^2v^4$; for odd $u$ this is 2 or 6 modulo 8, and for even $u$, odd $v$, division by four gives 3 modulo 8. This proves all the rank statements. No generator or saturation index is used.

## 2. The true 11-disks and the bad-component equalities

The [two simultaneous original residual comparisons](R2119-the-simultaneous-level-384-and-768-comparisons-of-an-original-half.md), at levels 768 and 384, respectively give

$$
 [12t-8,6V(t)][p]\simeq[4,6][p],\qquad
 a_{11}([8t-6,-2t^2])(3/11)^e=a_{11}([2-12e,-2]).

$$
In the second equality, the trace congruence lifts to equality since $4\sqrt{11}<p$, as does the first. At 11 we have $11\nmid6aXYp$, since every prime dividing $aXY$ is at least $2p-1$. Thus $t,V(t)$ are units, all four curves have good reduction, and $(3/11)=1$. For a reproducible disk filter, enumerate all $T,x\in\mathbf F_{11}^\times$, with $t=sDT^2,\ x^4=V(t)$, and evaluate

$$
              a_{11}([b,c])=-\sum_{u=0}^{10} (u(u^2+bu+c)/11).

$$
The fixed traces and all retained points are

$$
\begin{array}{c|rr|c|c|c}
e&a_{11}([4,6])&a_{11}([2-12e,-2])&t&T&x\\\hline
0&0&-4&1&\pm1&\pm1\\
1&0& 4&8&\pm1&\pm3 .
\end{array}

$$
The independent sign changes $T\mapsto -T,\ x\mapsto-x$ only change signs of points in (2); both their denominators and quadratic heights are unchanged, and $\log_{11}(-T)=\log_{11}(T)$. It suffices to use the disk $T=1+11u,\ x\equiv D\bmod11$.

The displayed models are globally minimal. For $E_2,E_3$ their discriminant valuations at 2 and 3 are respectively $(9,4+6e),(9,3+6e)$, all below 12. For $E_1$ they are $(12,3)$. A lowering at 2 would require a translation $z=4z'+r,\ y=8y'+4wz'+v$ with $4\mid v,\ 4\mid3r-w^2,\ 16\mid3r^2-12-2wv$. Then $r\equiv0,3\bmod4$; in the even case the last expression is 4 modulo 8, and in the odd case it is odd. This rules out the lowering.

At $v=2,3$ each $Q_i$ coincides in the geometric component group with one of $\pm Q_i^0$, with each sign allowed to depend on the place and curve. Here is a direct verification. If $z_i=z_i^0$ the claim is immediate. Otherwise it suffices to prove

$$
 v(z_i-z_i^0)>\min\{v(y_i-y_i^0),v(y_i+y_i^0)\};

$$
the addition law then gives negative valuation to the abscissa of one of the two differences. At 2 the abscissa ratio is an odd square, so the left side is at least $v_2(z_i^0)+3$, respectively $4,4,3$. The right side is at most $v_2(2y_i^0)$, respectively $3,2,1$ in each branch. At 3 the squared-unit abscissa ratio gives a lower bound $v_3(z_i^0)+1$, and the right side is at most $v_3(y_i^0)$. For $e=0$ these bounds are $2>1$ on all three curves. For $e=1$ they are $4>2$ on curve 1 and $4>3$ on curve 3. On curve 2 use the exact identity

$$
          (T^2-1)(18(T^2+1)+8)=27((X/Y)^{4P}-1).

$$
The left factor in parentheses is a 3-adic unit and the final difference is in $3\mathbf Z_3$. Thus $v_3(T^2-1)\ge4$ and $v_3(z_2-z_2^0)\ge7>5=v_3(y_2^0)$. All points are integral at both bad places. This verification also applies after the independent sign choices at 11.

## 3. An analytic identity determined by a single rank-one point

Normalize the rational 11-adic logarithm by $\log(11)=0$. On a model $E_i$ write $z$ for its abscissa, $y$ for its ordinate, $w=-z/y$ for the parameter at the identity and $U(w)=\int dz/(2y)$ for the formal elliptic logarithm with leading coefficient 1. Use the odd Bernardi sigma function $\sigma$, normalized by $\sigma(w)/w\to1$ and $(d/dU)^2\log\sigma=-z$. Bernardi's height, with the harmless normalization of $-1/2$ times the conventional height, is

$$
    \mathcal H(Q)=m^{-2}\log\!\left(\frac{\sigma(w(mQ))}{d(mQ)}\right)
                                                              \tag{4}

$$
when $mQ$ lies on the identity components at every bad prime and in the formal group at 11. It is quadratic in the rational point, in both ordinary and supersingular reduction. See [Stein–Wuthrich, §4, definition and Bernardi's quadraticity](https://wstein.org/papers/shark/shark.pdf#page=14). Equivalently, the square law follows from the sigma multiplication formula $\sigma([k]R)=\pm\psi_k(R)\sigma(R)^{k^2}$ on the formal group and $d(kR)=|\psi_k(R)|d(R)^{k^2}$ for points nonsingular everywhere. Either normalization of the quadratic logarithm term in the sigma function gives the same calibrated differences below. An integral translation of the abscissa, if used to put the minimal equation into the conventional reduced form, preserves its rational denominator and changes the Bernardi sigma logarithm only by a constant multiple of the squared elliptic logarithm. Thus the same quadratic-height formula and the calibration apply to the displayed minimal equations.

For $e=0$ use $(m_1,m_2,m_3)=(12,48,12)$ and for $e=1$ use $(12,24,12)$. The group orders at 11 are respectively $(12,16,12)$ and $(12,8,12)$. The exponents of the additive component groups at 2 and 3 divide 12 by the Kodaira tables. The possibly multiplicative curve $E_2$ at 3 has $v_3(\Delta)=4$ in the untwisted case, with multiplicative component order dividing 4, and has additive reduction in the other case. Thus these $m_i$ satisfy the local conditions in (4).

Fix $i$, use $m=m_i,\ Q=Q_i,\ Q_0=Q_i^0$, and abbreviate $w_0=w(mQ_0)$. Since $\mathcal H$ is quadratic, $U(mQ)$ is linear, the rational group has rank one and $U(w_0)\ne0$, we have the exact calibrated equality

$$
 m^2\mathcal H(Q)=C_i\, U(w(mQ))^2,\qquad
 C_i=\frac{\log(\sigma(w_0)/d(mQ_0))}{U(w_0)^2}.                \tag{5}

$$
Indeed nonzero multiples of the two points agree up to torsion, which both quadratic forms kill. This works for any non-torsion $Q_0$, regardless of divisibility in the free group.

Let $\psi_m,\phi_m,\omega_m$ be the usual division polynomials, giving coordinates $(\phi_m/\psi_m^2,\omega_m/\psi_m^3)$. The cancellation integer

$$
  \Gamma_m(Q)=|\psi_m(Q)|\,d(Q)^{m^2}/d(mQ)

$$
depends only on the bad component classes of $Q$ up to sign. In fact at a place $v$ its valuation is $\tfrac12\min(v(\phi_m(Q)),2v(\psi_m(Q)))+m^2 v(d(Q))$. This is zero at nonsingular points and at singular points, where $Q$ is integral, it is one half of $m^2c_v(Q)-c_v(mQ)$ with $c_v$ a correction depending only on the component and unchanged by negation. See [Naskręcki–Verzobio, Theorem 1.1 and Definition 2.3](https://doi.org/10.1017/prm.2024.7). In particular §2 gives $\Gamma_m(Q)=\Gamma_m(Q_0)$; this pays the full bad-place and denominator contributions in (4).

On the selected disk set $v_i=-\phi_m(Q)/\omega_m(Q)$, $w_i=v_i\psi_m(Q)$, with subscript 0 for values at $Q_0$. These $v_i$ are analytic units throughout the disk because $\phi_m,\omega_m$ are 11-units at the base point, as also checked below. Then $w_i=w(mQ)$, and $\sigma(w_i)/\psi_m(Q)=v_i\sigma(w_i)/w_i$ extends across a zero of $\psi_m$. Equations (4) and (5), and the equality of $\Gamma_m$, give

$$
 \begin{split}
 F_i(u)={1\over11m^2}\bigg\{&
       \log(v_i/v_{i0})+
       \log\!\frac{\sigma(w_i)/w_i}{\sigma(w_0)/w_0}\\
       &-C_i\big(U(w_i)^2-U(w_0)^2\big)\bigg\}
       =\frac{\log d(Q_i)}{11} .                                  \tag{6}
 \end{split}

$$
The right equality is required only for the original global points. From (3), they must satisfy simultaneously

$$
        F_2-F_1=0,\qquad F_3-F_1-\log(1+11u)/11=0.               \tag{7}

$$

## 4. Integrality, finite precision, and the two common roots

Work in the ring $\mathcal R=\mathbf Z_{11}\langle u\rangle$ of power series whose coefficients tend to zero. Since $4D^3$ is an 11-unit, Hensel's lemma gives the unique $x(T)$ near $D$ in $\mathcal R$, by solving (1) with $T=1+11u$; its terms of degree $j$ have coefficients divisible by $11^j$, from the implicit solution in $\mathbf Z_{11}[[T-1]]$. The same property holds for each $v_i$ and $w_i$ expanded at this base point, since their rational denominators are units there. In particular $v_i/v_{i0}\in1+11\mathcal R,\ w_i\in11\mathcal R$, and $w_i/11\bmod11$ is affine in $u$.

Here are explicit bounds on the formal functions needed for reduction of (6). With the even Weierstrass equation and $w=-z/y$,

$$
 z=w^{-2}+O(1),\qquad dU/dw=W(w)=1+O(w^2)

$$
with integral coefficients at 11. Consequently $U(11Z)/11\equiv Z\bmod11$ in $\mathbf Z_{11}\langle Z\rangle$, and $U(11Z)/(11Z)\equiv1\bmod 11^2$. Write $g(w)=\log(\sigma(w)/w)$. The constant and linear terms of $g$ vanish. The equation

$$
 (d/dU)^2g=-z-(d/dU)^2\log w
          =-z+1/(w^2 W^2)+W'/(wW^3)

$$
has integral power-series right hand side: the two double poles cancel and there is no simple pole. Each integration against $dU=W\,dw$ loses at most $\lfloor\log_{11} j\rfloor$ digits up to degree $j$. Thus the degree-$j$ coefficient of $g(11Z)$ has valuation at least $j-2\lfloor\log_{11}j\rfloor$ for $j\ge2$. This is at least 2 and tends to infinity. Hence $\log(\sigma(w_i)/w_i)\in 11^2\mathcal R$. These bounds apply unchanged at the supersingular curves $E_1,E_3$.

Write $\tau_i=w_0/11\bmod11,\ H_i=\log(w_0/d(mQ_0))/11\bmod11$. Direct exact integer computations of $mQ_0$ give

$$
\begin{array}{c|c|c}
 e&(m_1,m_2,m_3)&(\tau_i,H_i)_{i=1,2,3}\\\hline
0&(12,48,12)&(5,1),(5,10),(2,4)\\
1&(12,24,12)&(4,9),(1,10),(1,1).
\end{array}                                                       \tag{8}

$$
In every case $\tau_i\ne0$; also $v_{11}(d(mQ_0))=1$. Equation (5) and the formal bounds show that $11 C_i\in\mathbf Z_{11}$ has reduction $k_i=H_i/\tau_i^2$. In particular all of (6) is a restricted integral series, and its reduction is the polynomial of degree at most two

$$
 \overline F_i=m_i^{-2}\left\{
  \frac{v_i/v_{i0}-1}{11}-
  k_i\left[(w_i/11)^2-\tau_i^2\right]\right\}\pmod {11}.          \tag{9}

$$
In the first term the reduction is linear in $u$. The calibration only uses the unit part of $w_0/d(mQ_0)$ modulo 121; for an 11-adic unit $a$ we used $\log(a)/11\equiv (a^{10}-1)/110\bmod11$. The bounds are coefficientwise, so finite evaluation at $u=0,1,2$ determines the reduction as a polynomial, not just as a set of function values.

For the two left sides in (7) the result is

$$
\begin{array}{c|c|c}
e & \overline F_2-\overline F_1
  &\overline F_3-\overline F_1-u\\\hline
0&8u^2+10u&3u^2+10u\\
1&4u^2+7u&8u^2+2u .
\end{array}                                                       \tag{10}

$$
The two polynomials have only the common root $u=0$ over $\mathbf F_{11}$ in each row. The first has unit derivative there. The full analytic functions in (7) vanish at the rational boundary $u=0$, and their coefficients are 11-adic integers. For any $u\in11\mathbf Z_{11}$ the value of the first equals $u$ times a unit by its unit linear coefficient. Hence $u=0$ is the only common 11-adic zero in the entire selected disk. Restoring the sign choices gives $T=\pm1,\ x=\pm D$ for the actual rational point. Equation (1) then entails $X=Y$ by the definition $x=D(X/Y)^P$, contradicting coprimality and $X,Y>1$.

## 5. Reproduction of (8)–(10)

The following JavaScript uses exact integers at the six boundary points, and otherwise arithmetic modulo $11^2$. There is no search over exceptional primes or rational points. The even-division normalization avoids any inversion of the point ordinate at 11.

```js
// Run with Node.js, using BigInt throughout the division-polynomial computation.
const l = 11n, L = 121n;
function mod(x,M) { return (x % M + M) % M; }
function inv(x,M) {
  let a=mod(x,M), b=M, u=1n, v=0n;
  while (b) {
    const q=a/b;
    [a,b]=[b,a%b]; [u,v]=[v,u-q*v];
  }
  if (a!==1n) throw Error("nonunit");
  return mod(u,M);
}
function gcd(a,b) { return b ? gcd(b,a%b) : (a<0n ? -a : a); }
function isqrt(a) {
  if (a<=1n) return a;
  let s=1n << BigInt(Math.ceil(a.toString(2).length/2));
  for (;;) {
    const r=(s+a/s)/2n;
    if (r>=s) return s;
    s=r;
  }
}
// g_j = psi_j for odd j and psi_j/(2y) for even j.
// This normalization also evaluates when y vanishes modulo 11.
function division(A,B,x,y,m,M) {
  const red=z=>M ? mod(z,M) : z;
  const b2=4n*A, b4=2n*B, b8=-B*B, h=red((2n*y)**4n);
  const g=[0n,1n,1n, red(3n*x**4n+b2*x**3n+3n*b4*x*x+b8),
    red(2n*x**6n+b2*x**5n+5n*b4*x**4n+10n*b8*x*x+b2*b8*x+b4*b8)];
  for (let i=5;i<=m+2;i++) {
    const j=Math.floor(i/2);
    if (i%2) {
      g[i]=red((j%2?1n:h)*g[j+2]*g[j]**3n-
               (j%2?h:1n)*g[j-1]*g[j+1]**3n);
    } else {
      g[i]=red(g[j]*(g[j+2]*g[j-1]**2n-g[j-2]*g[j+1]**2n));
    }
  }
  const psi=j=>red((j%2?1n:2n*y)*g[j]);
  const f=psi(m), phi=red(x*f*f-psi(m-1)*psi(m+1));
  const b=red(g[m+2]*g[m-1]**2n-g[m-2]*g[m+1]**2n);
  // All the chosen m are even.
  return [f,phi,M ? red(b*inv(2n,M)) : b/2n];
}
function points(e,T,x,M) {
  const D=e?3n:1n, s=e?-1n:1n;
  // For the exact boundary computation T=1.
  const I=M ? inv(T,M) : 1n, k=x*I;
  return [
    [0n,-12n,6n*x*x,6n*x*(6n*s*D*T*T-4n)],
    [-8n*s*D,18n*D*D,6n*D*D*T*T,6n*D*D*T*x*x],
    [0n,-6n*D*D,3n*k*k,3n*D*k*(4n*s-3n/D*I*I)]
  ];
}
function run(e) {
  const D=e ? 3n : 1n, s=e ? -1n : 1n, ms=[12,e?24:48,12];
  const base=points(e,1n,D,0n).map((P,i)=>{
    const [f,phi,om]=division(...P,ms[i],0n);
    const den2=f*f/gcd(phi,f*f), d=isqrt(den2);
    if (d*d!==den2 || d%l || d%L===0n || f%l || phi%l===0n)
      throw Error("base");
    const v=mod(-phi*inv(om,L),L), ell=mod(v*(f/l),L);
    const unit=mod(ell*inv(d/l,L),L);
    const H=mod((mod(unit**10n,L)-1n)/l*inv(10n,l),l);
    const k=mod(H*inv(ell*ell,l),l);
    return {v,ell:ell%l,H,k};
  });
  const F=[];
  for (let u=0n;u<3n;u++) {
    const T=1n+l*u, rhs=6n*D*D*T**4n-8n*s*D*T*T+3n;
    const x=mod(D-(D**4n-rhs)*inv(4n*D**3n,L),L);
    const f=points(e,T,x,L).map((P,i)=>{
      const [psi,phi,om]=division(...P,ms[i],L);
      const v=mod(-phi*inv(om,L),L), w=mod(v*psi,L);
      const {ell,k}=base[i];
      const a=(mod(v*inv(base[i].v,L),L)-1n)/l;
      return mod((a-k*((w/l)**2n-ell**2n))*inv(BigInt(ms[i]**2),l),l);
    });
    F.push([mod(f[1]-f[0],l),mod(f[2]-f[0]-u,l)]);
  }
  const coefficients=[0,1].map(j=>{
    const b=mod((F[2][j]-2n*F[1][j])*inv(2n,l),l);
    return [Number(b),Number(mod(F[1][j]-b,l))];
  });
  return [base.map(z=>[Number(z.ell),Number(z.H)]),coefficients];
}
console.log(JSON.stringify([run(0),run(1)]));
```
