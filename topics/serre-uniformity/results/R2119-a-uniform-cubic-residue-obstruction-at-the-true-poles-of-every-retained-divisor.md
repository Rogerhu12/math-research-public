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

## 5. Comparing all retained prefixes on the same denominator

Keep the hypotheses and notation of §§1–4. Suppose that $m_J$ is an integer cube. The first version may be read just with the prime occurrences $p=1\bmod3$ retained in $m=P/b$, which automatically supply this cube condition whenever at least one occurs. To state the more general version, call a divisor $a\mid m$ admissible if $a=1\bmod6$ and every $\ell\mid(a,m_J)$ has $3\mid v_\ell(a)$. Include $a=1$. For each admissible $a$ put

$$
 z_a=u^{1/a},\qquad R_a=\frac{1-z_a^a}{1-z_a},\qquad
 \xi_a=z_a^{(a-1)/6}\,D_a(z_a+\bar z_a)^{1/3}.

$$
Use the unique global $a$-th root for the chosen $u$, and the real rational cube root in the last expression as proved in §4. Then $\xi_a\in F,\ \xi_a^3=R_a$; in particular $z_1=u,\ \xi_1=1$. The positive place of $F$ above each true pole $q$ is always the one with $v(u)>0$, independent of $a$. Define

$$
       L_q(a)=\xi_a\bmod\mathfrak q_+ \ \in\mu_3(\mathbf F_q).

$$
It is well defined by the geometric sum at the positive place. At every $q=2\bmod3$ its sole value is one. We compare the entire vectors of actual residues, with the $q$-coordinates labeled by the same fixed rational primes throughout.

Let $a<a'$ be **nested** admissible divisors, $a\mid a'$. Their quotient $n=a'/a$ is $1\bmod6$; any prime in $(n,m_J)$ has exponent divisible by three, since the two exponents being subtracted are multiples of three (allowing zero). In fact no second application of the own-coefficient test with a different original $j$ is needed. The root relation $z_a=z_{a'}^n$ follows from uniqueness, and, as exact equalities inside the one field $F$,

$$
 Z=z_{a'},\qquad Y=\xi_{a'}/\xi_a,\qquad
 Y^3=\frac{1-Z^n}{1-Z},\qquad
 \bar Y=Z^{-(n-1)/3}Y .                                             \tag{4}

$$
The last relation follows from $\bar\xi_a=z_a^{-(a-1)/3}\xi_a$ at both indices. Thus $Y$ is integral at every nonpole, is a unit at $\mathfrak q_+$, and has valuation $-(n-1)e_q/3$ at $\mathfrak q_-$, where this time $e_q=-v_q(J)/a'$. Its value at either complex embedding is bounded by $n^{1/3}$ directly from $|Z|=1$ and (4). At $\mathfrak q_+$ it reduces to the actual quotient $L_q(a')/L_q(a)$. Consequently (4) has exactly the input used in the Padé estimate §§2–3, with denominator $c_{a'}=H^{1/a'}$. We may use **the same absolute constant** for every such pair. In terms of original valuations this gives

$$
 \sum_{q:\, L_q(a')\ne L_q(a)}
       (-v_qJ)\log q\ \ge\ \tfrac13\log H-11a'.                     \tag{5}

$$
The right side need not be positive for a small level. If the two full vectors were equal, (4) and (3) would instead give $c_{a'}\le e^{33}$. A true pole $q\mid c_{a'}$ exists, and at it the product $P_{\rm all}$ of **all** original attained powers of this curve divides $q^2-1$. Thus equality of vectors for even one nested pair forces $P_{\rm all}<e^{66}$, regardless of the weights at all other pairs. This proves actual pairwise distinctness along every chain when $P_{\rm all}>e^{66}$. Moreover $\log H/a'\ge\log q>\tfrac12\log P_{\rm all}$ for any pole; thus the loss relative to $\log H$ in (5) is at most $22/\log P_{\rm all}$.

Let $S$ be the set of true poles $q=1\bmod3$; let $S'\subset S$. If

$$
  \sum_{q\in S\setminus S'}(-v_qJ)\log q
      <\left(\tfrac13-\frac{22}{\log P_{\rm all}}\right)\log H ,
                                                                    \tag{6}

$$
then two nested indices cannot agree even on $S'$, because no other prime can supply the lower bound in (5). If $P_{\rm all}>e^{66}$, the choice $S'=S$ always works. Every chain of distinct admissible divisors thus has at most $3^{|S'|}$ vertices. In particular write $m_1=\prod_{p=1\bmod3}p^{v_p(m)}$. Its consecutive prefixes, obtained by inserting one prime occurrence at each step starting with $1$, are admissible by [R15](../results/R15-ramification-splitting-and-cube-numerator.md). For $P_{\rm all}>e^{66}$,

$$
                  1+\Omega(m_1)\le 3^{|S|}.

$$
One may replace $|S|$ by $|S'|$ under (6). Thus with only one true pole $q=1\bmod3$ the entire loss of $1\bmod3$ layers from the order $b$ is at most two, across all the original primes and all their depths, without a CM comparison. More generally define $C$ as in §4 (the number of available $2\bmod3$ blocks consisting of $p$ if $p\nmid m_J$ and of $p^3$ if $p\mid m_J$). Form $\lfloor C/2\rfloor$ disjoint pairs of those blocks. Taking successive products of one such pair or one occurrence counted in $\Omega(m_1)$ gives a chain of admissible divisors of length $1+\Omega(m_1)+\lfloor C/2\rfloor$. The same upper bound $3^{|S'|}$ holds for this length; the leftover unpaired block is not counted.

There is an additional consequence when the imaginary quadratic base field of the ordinary pole ideal is $F=\mathbf Q(\sqrt{J(J-1728)})=\mathbf Q(\sqrt{-3})$. Here the roots of unity $\mu_3$ themselves belong to $F$. For each $\zeta\in\mu_3(F)$ replace $Y$ in (4) by $\zeta^{-1}Y$. Its cube, complex absolute values and all finite valuation bounds in §3 are unchanged; the proof in §3 only needs these quantities and its actual residue at $\mathfrak q_+$. Denote by $[\zeta]_q$ the reduction at the chosen positive place. All the true poles split in this $F$ and are outside three, so every such reduction identifies $\mu_3(F)$ with $\mu_3(\mathbf F_q)$. We have, separately for each $\zeta$,

$$
 \sum_{q:\, L_q(a')\ne[\zeta]_q L_q(a)}
               (-v_qJ)\log q\ \ge\ \tfrac13\log H-11a'.             \tag{7}

$$
Consequently no nested pair of vectors on $S$ differs by a common global cube root of unity when $P_{\rm all}>e^{66}$. Under (6) the same statement holds on $S'$, provided $S'\ne\varnothing$. The global action is free on any nonempty such coordinate set, giving $3^{|S'|-1}$ orbits. This improves every preceding chain bound by a factor three in this case. In particular if there is just **one true pole**, any two vectors would differ by one global root. The class number of $\mathbf Q(\sqrt{-3})$ is one, so $b=1$ regardless of the pole multiplicity. Any actual coefficient $p=1\bmod3$ supplies $a=1,\ a'=p$ with no assumption on $m_J$ beyond [R15](../results/R15-ramification-splitting-and-cube-numerator.md). It follows that on this single-pole stratum the existence of any such coefficient forces

$$
                          P_{\rm all}<e^{66}.

$$
With an integer cube numerator and no $1\bmod3$ coefficient, the same conclusion holds whenever the indicated two-block construction yields an admissible divisor $>1$. The residue argument proves distinctness along nested indices and uses the specified positive place. It does not require independent choices of cube roots at the various poles.
