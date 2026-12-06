# R1220 — Integral classical logarithm lifts and controlled tails of the original trace

**Status: proved intermediate result.** The actual one-puncture differential $\Omega$ of R1214 has an effective bound for its entire coordinate tail, uniform in the large degree of the moving isogeny. No nonvanishing of its residue as $p$ varies follows here.

Use [R1205](R1205-the-full-original-mellin-derivative-on-the-fixed-e289-line.md), [R1207](R1207-the-original-scalar-through-two-fully-depleted-cm-theta-factors.md), [R1216](R1216-an-integral-coordinate-formula-for-the-original-single-puncture-residue.md) and [R1219](R1219-the-constant-coordinate-of-the-actual-elliptic-trace-through-two-digits.md). Use the same good split primes, tame level, old residue selector $f$, roots $\pi,\bar\pi,\alpha,\beta$, old operation $Rf(w)=f(w\bar\pi)$ and positive integer $b$. Put $E:y^2=x^3+B$, $B=289$, $\omega=dx/(2y)$, and $a=[\beta^m-1]\phi$. Write
$$
 \theta=(\mathcal D_M\dot P)\,dq/q,\qquad
 \Omega=a_*\theta=\Big(\sum_{n\ge0}a_nx^n+y\sum_{n\ge0}b_nx^n\Big)\omega .
$$
For every $1\le r\le p-2$ the reduction of this actual differential comes from
$$
 H^0(E_{\mathbf Z/p^r},\,\Omega^1_{E/(\mathbf Z/p^r)}(rO)).
                                                               \tag{1}
$$
Thus $a_n\in p^r\mathbf Z_p$ if $2n>r$, and $b_n\in p^r\mathbf Z_p$ if $2n+3>r$. Only $a_{3j}$ with $6j\le r$ are needed in R1216's integral residue formula modulo $p^r$. For every $r\ge1$, with no upper restriction, we give an explicit replacement $N(r)$ for the pole order in (1), with
$$
 N(r)=\frac{p}{p-1}r+O_p(\log(r+1)).
                                                               \tag{2}
$$
In particular both coordinate sequences satisfy $\liminf_{n\to\infty}v_p(a_n)/n,\ \liminf_{n\to\infty}v_p(b_n)/n\ge 2(p-1)/p$, with $v_p(0)=+\infty$.

## 1. A classical lift from the same two original shells

Write $d=p-1$, $\ell(u)=\log_p(u)/\log_p(1+p)$ at the chosen embedding, and write the R1205 series $k_h$ as
$$
 a_n(k_h)=\sum_{\substack{Nu+Nv=pn\\\pi\nmid uv}}h(u+Jv)(\ell(u)-\ell(v)).
$$
The form in $\theta$ equals
$$
 \mathcal D_M(U^b-1)(U-\beta)(U k_f+k_{Rf}).                 \tag{3}
$$
For every positive multiple $l$ of $d$ let $A_{l,h},B_{l,h}$ be the two fixed-lattice theta series with weights $h(w)u^l,h(w)v^l$ and $w=u+Jv$. These are classical tame cusp forms of weight $l+2$ because the polynomials are homogeneous harmonic of positive degree on the quaternary norm lattice. At every cusp the dual-coset polynomial still vanishes at the origin. The finite residue-vector transform uses the fixed lattice and finite level independently of the harmonic degree, as in R1205 §1. In particular the tame diamond transforms are integral after the original fixed exclusions. Put $h_z(w)=h(zw)$, and in each of the following expressions take the arithmetic $T_p$ at weight $l+2$. Define
$$
 D_l(h)=T_p(A_{l,h}-B_{l,h})-\pi^l A_{l,h_\pi}
 +\bar\pi^l B_{l,h_\pi}-\bar\pi^l A_{l,h_{\bar\pi}}+\pi^l B_{l,h_{\bar\pi}},
$$
$$
 Z_l=\mathcal D_M(T_p^b-1)(T_p-\beta)\big(T_pD_l(f)+D_l(Rf)\big).       \tag{4}
$$
The occurrence of both $f,Rf$, the nonunit root and the polynomial $T_p^b-1$ in (4) is essential for using the original $\theta$.

At an index $n$, $T_p$ differs from extracting the $pn$-th coefficient by a diamond and dilation divisible by $p^{l+1}$. On the shell $Nu+Nv=pn$, put $A'=\{\pi\mid u,\ \bar\pi\mid v\}$ and $B'=\{\bar\pi\mid u,\ \pi\mid v\}$. Multiplication on the left by $\pi$ sends $(u',v')$ to $(\pi u',\bar\pi v')$, and left multiplication by $\bar\pi$ interchanges the two multipliers. Thus the four displayed correction terms remove one copy of $u^l-v^l$ on each of $A'$ and $B'$, with exactly the changed old labels in $D_l(h)$. When exactly one coordinate is a unit at $\pi$, divisibility of the sum of the norms forces exactly one of $A',B'$. When both are units neither condition holds. When both are nonunits the power difference is already divisible by $p^l$, irrespective of overlap. Therefore $D_l(h)$ has, modulo $p^l$, the same two-unit shell as $k_h$ with $\ell(u)-\ell(v)$ replaced by $u^l-v^l$. This is the argument of R1205 §1 before logarithmic normalization, applied to each of the stated positive degrees.

After the remaining integral operators in (4) the same error bound holds, since every replacement of a $T_p$ by the Fourier $U$ costs $p^{l+1}$ on the corresponding integral theta forms. More precisely, at every $n$ there is one finite list of $\pi$-unit pairs $(u_i,v_i)$ and integral coefficients $c_{n,i}$, obtained by expanding exactly (3), such that
$$
 [q^n]Z_l\equiv\sum_i c_{n,i}(u_i^l-v_i^l)\pmod{p^l},\qquad
 [q^n](\mathcal D_M\dot P)=\sum_i c_{n,i}(\ell(u_i)-\ell(v_i)).        \tag{5}
$$
The list and its coefficients are the same for every $l$ at this $p$. Tame depletion in both expressions deletes exactly the same indices. All comparisons below are made after (4), including the Hecke polynomials and tame depletion.

## 2. Logarithm in an integral Hasse lift

Let $H=E_{p-1}$ be the normalized level-one Eisenstein series. Its expansion is $1\bmod p$ by the Bernoulli denominator formula, and its reduction is the Hasse invariant with simple supersingular zeros. Let $v=p/(d\log_p(1+p))\in\mathbf Z_p^\times$.

For $1\le k\le r\le p-2$ define the classical form of weight $kd+2$
$$
 J_k=p^{-k}\sum_{j=1}^k(-1)^{k-j}\binom{k}{j}H^{k-j}Z_{jd}.          \tag{6}
$$
It is integral. In fact apply (5), multiplying the contribution at index $n$ by $q^n$ before multiplying by any Fourier series in $H$. For each unit pair the resulting binomial numerator is
$$
             (u_i^d-H(q))^k-(v_i^d-H(q))^k .
$$
The constant terms in the binomial polynomial cancel between the two entries. Both powers are divisible by $p^k$ as Fourier series since $u_i^d,v_i^d,H(q)$ are $1\bmod p$. The aggregate shell comparison errors are divisible by $p^d$ and $k\le p-2$. Integral Fourier divisibility implies integral classical divisibility at the fixed smooth tame level by reduction on its geometrically integral special fiber, as in R1219. Multiplication by $H$ in (6) follows the norm-shell operators in (4).

For each such unit pair set $X_i=u_i^d/H(q)$ and $Y_i=v_i^d/H(q)$ in $1+p\mathbf Z_p[[q]]$. Then
$$
 \log X_i-\log Y_i=d(\log_p u_i-\log_p v_i).
$$
In the Taylor series for $\log(1+z)$ every term with index $k>r$ has valuation at least $r+1$ because $k-\lfloor\log_p k\rfloor$ is nondecreasing, and $r\le p-2$. Use (5)–(6), including their $p^d$ errors before the division by $p$, to obtain the congruence on the integral formal ordinary locus
$$
 \theta\equiv v\sum_{k=1}^r\frac{(-1)^{k+1}}{k}\,
          p^{k-1}\frac{J_k}{H^k}\,dq/q \pmod {p^r}.                    \tag{7}
$$
Here and below a ratio of weights differing by two means its weight-two differential under Kodaira–Spencer. The notation $dq/q$ specifies its cusp normalization. All numerator forms are cusp forms, so these differentials are regular at cusps. The unitwise Taylor identity initially gives a congruence of entire Fourier series, including their convolutions with $H(q)^{-1}$. Each coefficient of such a convolution uses only finitely many shells. The integral saturation argument of R1219 §1 gives (7) on the formal ordinary model.

## 3. Extension across the supersingular points at finite precision

Trivialize the line of $H$ at a supersingular point and take a local equation $t$ for $O$ on $E$. Since $a$ maps this point to $O$ on the special fiber and $\bar H$ has a simple zero there,
$$
                                  a^*t\in(H,p).
$$
Work over an unramified extension for geometric points if necessary and descend. In (7) each $p^{k-1}(a^*t)^r$ belongs to $(H^k,p^r)$. Indeed a binomial term with $H$-exponent $i<k$ has $p$-exponent at least $k-1+r-i\ge r$. Thus after twisting by $a^*\mathcal O_E(rO)$ the ordinary reduction extends regularly at each supersingular point on $X_{\mathbf Z/p^r}$. Elsewhere it is already regular. These algebraic local extensions agree because the reduction of $H$ is a non-zero-divisor on the smooth curve, so $H$ remains a non-zero-divisor after reduction modulo any $p^r$, and restriction away from it is injective. Apply the finite flat dualizing trace and its projection formula for $\mathcal O_E(rO)$. Reduction commutes with this trace, proving (1) for the actual $\Omega$ on the formal target.

Over $\mathbf Z/p^r$ the basis of the affine functions with pole order at most $N$ at $O$ consists of $x^n$ with $2n\le N$ and $yx^n$ with $2n+3\le N$. This follows directly from the monic Weierstrass equation and the distinct pole orders of the displayed monomials with unit leading Laurent coefficients. Applying this to $(1)$ gives the coordinate claims. All residue weights of R1216 are integral, so deleting the indicated tail loses no precision.

## 4. All precisions at a fixed prime

For any $r\ge1$ set
$$
 R=\max\{k\ge1:k-\lfloor\log_p k\rfloor\le r\},\quad
 s=\lfloor\log_p R\rfloor,\quad
 L_0=\left\lceil\frac{r+1+s}{p-1}\right\rceil,\quad N(r)=r+L_0+s .
$$
In particular $R\le r+s$ and $L_0d\ge r+1+s>R$. We need only degrees $l\ge L_0d$ from (4). Expand
$$
 \log X=X^{L_0}\sum_{k\ge1}c_{L_0,k}(X-1)^k,\qquad
 c_{L_0,k}=[z^k]\frac{\log(1+z)}{(1+z)^{L_0}} .
$$
The second factor $(1+z)^{-L_0}$ has integral coefficients, so $v_p(c_{L_0,k})\ge-\lfloor\log_p k\rfloor$. For $X\in1+p\mathbf Z_p[[q]]$, every $k>R$ therefore costs at least $p^{r+1}$. For $1\le k\le R$ put
$$
 J_{L_0,k}=p^{-k}\sum_{i=0}^k(-1)^{k-i}\binom{k}{i}H^{k-i}Z_{(L_0+i)d}.
$$
This classical form has weight $(L_0+k)d+2$. Its binomial numerator for the unit pair is
$$
 u^{L_0d}(u^d-H(q))^k-v_1^{L_0d}(v_1^d-H(q))^k ,
$$
where $u,v_1$ denote its two entries. This lies in $p^k$, and the comparison error is in $p^{L_0d}\subset p^k$ as well. Hence $J_{L_0,k}$ is integral as in §2. Including the possible denominators of $c_{L_0,k}$ now gives
$$
 \theta\equiv v\sum_{k=1}^R p^{k-1}c_{L_0,k}
             \frac{J_{L_0,k}}{H^{L_0+k}}\,dq/q \pmod {p^r}.            \tag{8}
$$
Specifically, after taking account of the defining $p^{-k}$ and the external $p^{k-1}c_{L_0,k}$, the shell-comparison error has valuation at least $L_0d-1-s\ge r$. Each external coefficient is integral since $k-1-\lfloor\log_p k\rfloor\ge0$. The discarded Taylor tail also has valuation at least $r$ after the normalization by $p$. Thus (8) concerns the same $\theta$ as (3) to the stated precision, without a restriction on $r$.

Use $N=N(r)$ in the extension argument. When a term of $(a^*t)^N$ has $H$-exponent $i<L_0+k$, its $p$-valuation after multiplication by $p^{k-1}c_{L_0,k}$ is at least $N-i+k-1-s\ge r$. All terms with $i\ge L_0+k$ cancel the denominator. This extends (8) after twisting by $a^*\mathcal O_E(NO)$, and the same trace proves
$$
 \Omega\bmod p^r\ \in H^0(E_{\mathbf Z/p^r},\Omega^1_{E/(\mathbf Z/p^r)}(N(r)O)).
$$
Since $R=r+O_p(\log(r+1))$, formula (2) follows. For example, for each $\epsilon>0$ one may take $r=\lfloor (2(p-1)/p-\epsilon)n\rfloor$ for large $n$, for which $N(r)<2n$. This proves both asymptotic coefficient bounds. For a given $r$, R1216's reader requires only $6j\le N(r)$, and one can always use the sharper bound $6j\le r$ in the range of (1).

The bounds estimate the discarded terms of the true trace to every finite precision. They do not establish a nonzero value of the remaining finite sum for infinitely many different $p$.
