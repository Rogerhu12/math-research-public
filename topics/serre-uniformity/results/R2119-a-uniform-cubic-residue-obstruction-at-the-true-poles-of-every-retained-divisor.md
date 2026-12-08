# A uniform cubic residue obstruction at the true poles of every retained divisor

状态：已证明。会话 Astra-serre-272e3495-20261206；2026-12-08。以下命题针对同一条原曲线及其所有实际达到的 Cartan 层，不代替全体曲线的绝对一致性结论。

Let $E/\mathbf Q$ be non-CM with nonintegral $0<J=j(E)<1728,\ v_2J\ge4,\ v_3J\ge3$. Let $P$ be any product of actual attained nonsplit-normalizer powers at primes $p>37$ on this curve, with arbitrary actual quotient fields. Write $H=\operatorname{den}(J)>1,\ m_J=HJ$ and $F=\mathbf Q(\sqrt{J(J-1728)})$. Use the class order $b\mid P$ of [the true signed pole ideal](../results/R2119-one-ordinary-ideal-class-for-the-simultaneous-local-powers-at-all-original-poles.md) and put $m=P/b$.

In particular suppose at least one original $p=1\bmod3$ survives in $m$. At least an absolute proportion of the **logarithmic denominator at the original poles** then lies on primes $q=1\bmod3$, with the actual nonidentity residue specified below. More precisely, for each such $p$ there are canonical positive integer factors $c=c_{\rm id}c_{\rm non}$, $c^p=H$, with disjoint supports and

$$
                 c_{\rm non}\ \ge\ e^{-11}\, c^{1/3}.                 \tag{1}

$$
All local multiplicities are retained. For example if all true poles are $2\bmod3$, either every attained $p^{h_p}$ at $p=1\bmod3$ divides the order of the one ordinary class, or the product of **all** original attained powers of $E$ is at most $e^{66}$. The other original coefficients may have different quadratic quotients. More generally $c_{\rm non}=1$ for even one such $p$ has the same bounded-level consequence.

The proof also gives (1) for any $n=1\bmod6,\ n>1$ dividing $m$ with $(n,m_J)=1$ and $m_J$ an integer cube, with $H=c^n$. There need not be a prime factor $1\bmod3$ in this more general $n$. A further version allowing the own numerator coefficients is given in §4. The fixed-branch $2\bmod3$ Runge argument of [R2114](../results/R2114-runge-estimates-and-all-original-cubic-residue-labels.md) uses positive rational endpoints on a separate negative-square-pole branch and constants depending on the original exponent. Here the endpoints are conjugate in the actual imaginary field, and every constant in (1) is independent of $n,F,P,H$ and of the number or sizes of the poles.

## 1. The actual global cube and its residues

Choose the root $u+u^{-1}=2-J/432$ used for the signed pole ideal, and put $z=u^{1/n}\in F$. This root exists because $(u)=\mathfrak b^P$ and $b$ is the order of $[\mathfrak b]$, while the units of the imaginary field have order prime to $P$. It is unique for the given $u$. Its conjugate is $z^{-1}$. All true poles $q$ satisfy $q>3$ and split in $F$. Indeed the two roots of the quadratic polynomial at a pole of its trace have distinct valuations and lie in $\mathbf Q_q$, one with valuation $-v_q J$ and the other with valuation $v_q J$. Let $\mathfrak q_+$ be the unique place with $v_{\mathfrak q_+}(z)=e_q=-v_q(J)/n>0$; at $\mathfrak q_-$ the valuation is $-e_q$. At every other finite place $z$ is a unit. Thus $c=\prod q^{e_q}$ is the denominator of the rational number $x=z+z^{-1}$ and $H=c^n$. The archimedean absolute value of $z$ is one.

Write $n=6k+1$; the allowed coefficient primes are $>37$ and hence, when $n>1$ is used here, $n\ge43$. Let $D_n(z+z^{-1})=z^{-3k}(1-z^n)/(1-z)$. The integer-cube factor theorem [retainedcubes §§1–2](../results/R2119-integral-cubes-at-all-retained-original-pole-class-divisors-and-four-cm-fiber-budgets.md) gives $c^{3k}D_n(x)\in\mathbf Z^3$. For a single original $p=1\bmod3$, both the cube-numerator hypothesis and $p\nmid m_J$ follow from [R15](../results/R15-ramification-splitting-and-cube-numerator.md). Thus the real rational cube root $y=D_n(x)^{1/3}$ exists. Set

$$
 \xi=z^k y,\qquad
 \xi^3=1+z+\cdots+z^{n-1},\qquad
 \bar\xi=z^{-2k}\xi,\qquad |\xi|\le n^{1/3}.                     \tag{2}

$$
Since $H>1$, $z$ is not a root of unity, and neither $\xi=0$ nor $z=1$ occurs. At $\mathfrak q_+$ the element $\xi$ is a unit reducing to some cube root of 1. Define $c_{\rm id}$ to include the full $q^{e_q}$ if this residue equals one, and define $c_{\rm non}$ to include it otherwise. Conjugating the initial $u$ conjugates both $\xi$ and the chosen place, so the labeling by identity or nonidentity is independent of this choice. At every $q=2\bmod3$ the residue is necessarily one. At $\mathfrak q_-$ equation (2) gives $v_{\mathfrak q_-}(\xi)=-2k e_q$, and at any nonpole $\xi$ is integral by its monic equation.

## 2. Two nondegenerate rectangular Padé approximants with uniform height

Put $\beta=1/3,\ f(X)=(1-X)^{-\beta}$. For integers $1\le A\le B$ put

$$
 w(s)=s^{B-A+\beta}(1-s)^{-\beta},\qquad
 R(s)=\frac{1}{A!w(s)}
    \left(\frac{d}{ds}\right)^A\big[s^A(1-s)^A w(s)\big].

$$
This is a polynomial:

$$
 R(s)=\sum_{j=0}^A (-1)^{A-j}
       {B+\beta\choose j}{A-\beta\choose A-j}\,
            s^{A-j}(1-s)^j .

$$
Its leading coefficient is $(-1)^A{A+B\choose A}$, by the ordinary binomial convolution (or power series at zero), hence is nonzero. On $(0,1)$ the weight is positive and $R$ is orthogonal for this weight to all polynomials of degree smaller than $A$: integrate by parts $A$ times. The boundary terms vanish, since the exponents at the two ends before differentiation are $B+\beta$ and $A-\beta$, each exceeding $A-1$. It follows that
$\int_0^1 s^A R(s)w(s)\,ds=\int_0^1 R(s)^2w(s)\,ds/\operatorname{lc}(R)\ne0$.

Set $V(X)=X^A R(1/X)$ and let $U(X)$ be the truncation of $f(X)V(X)$ through degree $B$. The moments of the positive probability measure $d\lambda=s^{\beta-1}(1-s)^{-\beta}ds/\mathrm B(\beta,1-\beta)$ equal $(\beta)_i/i!$ by integration of the beta density. Thus $\int(1-sX)^{-1}d\lambda=f(X)$ as power series. For $j\ge B+1$, the coefficient of $X^j$ in $fV$ is $\int s^{j-A}R(s)\,d\lambda$. The weight at $j=B+1$ is exactly $w(s)ds/\mathrm B(\beta,1-\beta)$. Orthogonality and its nonzero next moment show that

$$
          \operatorname{ord}_{X=0}(fV-U)=A+B+1 \quad\text{exactly}.

$$
Also $V(0)=\operatorname{lc}(R)\ne0$. For the two pairs of degrees $(A,B)$ and $(A+1,B)$ below denote the second pair of polynomials by $V',U'$. At zero the determinant $V'U-VU'$ has exact order $A+B+1$ by the two exact remainder orders and $V'(0)\ne0$. Its degree is at most $A+B+1$. It is therefore a nonzero rational constant times $X^{A+B+1}$.

For $D_r=3^{r+v_3(r!)}$ the coefficients of $R$ have denominators dividing $D_A$, because ${t\pm1/3\choose j}$ at primes other than 3 is an integral-valued binomial polynomial at a local integer. At 3 its denominator divides $3^{j+v_3(j!)}$, and $v_3(j!)+v_3((A-j)!)\le v_3(A!)$. The Taylor coefficients of $f$ through $B$ have denominator dividing $D_B$, by the same argument applied to $(-1)^j{-1/3\choose j}$. Multiply each of $U,V$ by the same $D_A D_B$ for its pair of degrees. This gives integer coefficients and preserves the exact orders and nonzero determinant.

Here is a bound for the sum of absolute coefficients of each scaled polynomial. For $0\le j\le A$, the two binomials in the formula for $R$ are positive and at most ${B+1\choose j}$ and ${A+1\choose A-j}$, respectively. The contribution of $(1-s)^j$ to that norm is $2^j\le2^A$. Summing by binomial convolution gives $\|R\|_1\le 2^{2A+B+2}$. The unscaled $\|U\|_1\le(B+1)\|R\|_1$, since all moments of the probability measure are at most one. For the two pairs

$$
        (A,B)=(2k-1,4k-1)\quad\text{or}\quad(2k,4k-1)

$$
we have $A+B<n,\ 2A+B<2n,\ D_A D_B\le 3^{3(A+B)/2}$. Hence $\|U\|_1,\|V\|_1\le 4(n+1)(4\cdot3^{3/2})^n\le100^n$ for $n\ge43$. These are uniform integral coefficient bounds with logarithm linear in $n$.

## 3. One bound for the true product, including arbitrarily many poles

At least one of the two algebraic numbers $W=V(z)\xi-U(z)$ is nonzero: if both vanished their determinant would vanish at $z\ne0$. Use such a pair and put $t_0=A+B+1,\ t_-=\max(A+2k,B)$. For each $\mathfrak q_+$ with identity residue, the binomial series $f(z)$ converges in $\mathbf Z_q$ and is $1\bmod\mathfrak q_+$. Its coefficients are $q$-integral since $q>3$, and $f(z)^3=(1-z)^{-1}$. Hence

$$
             (\xi/f(z))^3=1-z^n,\qquad
             v_{\mathfrak q_+}(\xi-f(z))=n e_q .

$$
The equality follows by factoring $X^3-1$ at the simple residue root 1. By the integral Taylor order proved in §2, $v_{\mathfrak q_+}(W)\ge t_0 e_q$, since $t_0\le n$. For all $\mathfrak q_+$ with nonidentity residue use only $v_{\mathfrak q_+}(W)\ge0$. At the other place use $v_{\mathfrak q_-}(W)\ge-t_-e_q$; this accounts for its full denominator irrespective of which cube root occurs. At all remaining finite places $W$ is integral.

At either complex embedding, $|W|\le 100^n(n^{1/3}+1)$ by (2) and $|z|=1$. Therefore

$$
  \log |N_{F/\mathbf Q} W|\le 10 n,\qquad
   t_0\log c_{\rm id}-t_-\log c\le 10 n .                         \tag{3}

$$
Indeed the finite lower bound is the logarithm of the product of the indicated rational prime powers, inferred from the valuations of this same nonzero element; both primes of each true pole have degree one. In the first rectangular pair $t_0=6k-1,\ t_-=4k-1$, and in the second $t_0=6k,\ t_-=4k$. Thus $(t_0-t_-)/t_0\ge1/3$ and $10n/t_0<11$ in both cases. Substituting $c_{\rm id}=c/c_{\rm non}$ proves (1).

If $c_{\rm non}=1$, then $c\le e^{33}$. Choose a true pole $q\mid c$. At each original attained nonsplit coefficient $\ell^h$, this pole is distinct from $\ell$ (the original coefficient is potentially supersingular) and $q=\pm1\bmod\ell^h$. For clarity, at a Tate Frobenius the quadratic twist of the eigenvalues is $1,q$; in the outside coset the trace vanishes and in the inside Cartan a primitive eigenvector identifies its matrix with scalar multiplication by an eigenvalue, because every primitive vector is a unit in the unramified quadratic residue ring. This is the full-level pole condition, also used in the original signed ideal-class theorem. The signs at different coefficients can differ. Every attained power divides $q^2-1$, so their coprime product divides $q^2-1<c^2\le e^{66}$. If all poles are $2\bmod3$, every retained $p=1\bmod3$ gives precisely this dichotomy. No class-number bound has been substituted for the alternative $p^{h_p}\mid b$.

## 4. Own coefficients and all the rational cube factors used here

More generally keep $m_J$ an integer cube. One may choose $n=1\bmod6$ dividing $m$ even if it shares primes with $m_J$, provided $3\mid v_\ell(n)$ for each $\ell\mid(n,m_J)$. We verify this extension directly, since it also covers a single prime with arbitrary ramification in the root field. Use $x=a/c$ and the identity of the integral factor theorem

$$
 m_J=432(2c-a)Q_n^2,\qquad Q_n=c^{(n-1)/2}D_n(a/c)\in\mathbf Z.

$$
Primes 2 and 3 do not divide $Q_n$ as in that theorem. A common prime of $Q_n$ and $432(2c-a)$ outside six has $\ell\mid(n,m_J)$: it cannot divide $c$, specialization $a/c=2\bmod\ell$ gives $D_n(2)=n$. At a common prime the reduction of the norm-one root $z$ at any place above $\ell$ has trace 2 and hence is 1, since $X^2-2X+1=(X-1)^2$. Normalize $v(\ell)=1$. Taking $v(z-1)\ge1/2>1/(\ell-1)$ in this quadratic field, binomial expansion gives $v(z^n-1)-v(z-1)=v_\ell(n)$: the prime-to-$\ell$ part contributes zero, and each raising to the power $\ell$ contributes exactly one. The other factors in the geometric-sum expression are units, so $v_\ell Q_n=v_\ell(n)$ at every common prime. All such valuations are multiples of three. Every remaining prime of $Q_n$ has valuation divisible by three because $m_J$ is a cube. This proves $Q_n$ an integer cube and therefore $D_n(a/c)$ a rational cube since $n=1\bmod6$. The whole proof of (1) applies unchanged.

In particular on this cube-numerator stratum, if all poles are $2\bmod3$ and the full attained level exceeds $e^{66}$, none of the divisors just specified can survive in $m$. Among primes not dividing $m_J$ no $1\bmod3$ coefficient layer survives, and at most one $2\bmod3$ occurrence survives, counted with multiplicity. Otherwise take one $1\bmod3$ prime or the product of two $2\bmod3$ occurrences. For each $p\mid m_J$, six occurrences of that coefficient cannot survive, by taking $n=p^6$. More precisely, write

$$
 C=\sum_{\substack{p\mid m,\ p=2\bmod3\\p\nmid m_J}} v_p(m)
   +\sum_{\substack{p\mid(m,m_J),\ p=2\bmod3}}
                  \lfloor v_p(m)/3\rfloor .

$$
Then $C\le1$: each occurrence in the first sum supplies a permissible block $p$, and each block from the second sum supplies $p^3$; any two blocks have product $1\bmod6$ and pass the local divisibility hypothesis. By [R15](../results/R15-ramification-splitting-and-cube-numerator.md) no original $p=1\bmod3$ divides $m_J$ in any case. This is a condition on the actual highest levels against the same ideal class, with arbitrary true-pole multiplicities and no assumption that a local branch occurs by density.
