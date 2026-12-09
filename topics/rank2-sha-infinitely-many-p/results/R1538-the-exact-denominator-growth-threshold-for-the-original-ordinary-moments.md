# R1538 — 原普通矩内容的准确公分母增长阈值

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-exact-common-denominator-exponent-of-the-original-ordinary-moments-after-removing-the-horizontal-factors.md)。以下保留全部证明正文。

# The exact common-denominator exponent of the original ordinary moments after removing the horizontal factors

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and use the original 648-element orbit $\mathcal A$ of the conductor-90 point. Put
$$
 G(P)=\sum_{A\in\mathcal A}\left(Z_A-
      \frac{x(A)^2 y(A)}{x(P)^3-x(A)^3}\right),\qquad
 G(\exp_E z)=\sum_{n\ge1}a_n z^n
$$
in the additive parameter for $dx/(2y)$. The marked completed torsion zeta values satisfy $\sum_A Z_A=0$. Only $6\mid n$ occur. For these indices $a_n/\delta$ is a nonzero rational number, with
$$
              a_n=(90/\Omega)^{n+1}L(\bar\psi^{\,n+1},n+1).
$$
Use a fixed positive model denominator $D$ such that
$$
                  A_n=D^{n+1}\,\frac{n!a_n}{\delta}\in\mathbf Z.     \tag{1}
$$
The fixed-model argument for this choice acts with the invariant derivation on the affine Weierstrass neighborhood of $O$ on which $G$ is regular; see [the denominator proof after (1)](../notes/2026-12-09-the-horizontal-cost-and-the-actual-new-denominator-primes-of-a-fixed-specialization-of-the-elliptic-difference-equation.md). Thus these are original invariant derivatives, with their factorials retained. The germ and the lattice sum use the mark with purely imaginary $\Omega$; simultaneous negation has no effect on any denominator below.

Fix a prime cutoff so that the marked ordinary comparison holds at all larger split primes prime to $D$. Throughout let $\mathscr P$ be **all** rational primes above this cutoff with $p\equiv1\bmod3$ and $p\nmid D$. Changing finitely many primes in this convention cannot change the infinitude question. For each $6\mid n$, $n>0$, form the positive integer and the rational number
$$
       d_n=\prod_{\substack{p\in\mathscr P\\p-1\mid n}}
                     p^{1+v_p n},\qquad b_n=\frac{A_n}{d_n^4}.       \tag{2}
$$
Both depend only on the one index $n$ and the fixed initial data. The finite product is explicit: test the numbers $d+1$ for divisors $d$ of $n$. In [the universal difference equation, (2)](../notes/2026-12-09-two-fixed-integrality-tests-at-all-ordinary-primes-and-the-inert-radii-of-the-marked-elliptic-function.md) the indicated factors with fourth powers are the **exact split vertical contents** of its eigenvalue $\tau_n$. There is no evaluation of any horizontal numerator in (2).

Let $Q_p=p-1$, $\gamma_p=1+p$ and let $C_p(X)$ be the multiplicative Iwasawa series of the trivial tame part of the **restricted** elliptic measure, with $[\gamma_p]=1+X$. The complete comparison with the usual primary group gives
$$
 h_p:=\operatorname{ord}_{X=0} C_p(X)\ \ge\
                 2+\operatorname{corank}_{\mathbf Z_p}
                                  \Sha(E/\mathbf Q)[p^\infty].
$$
A positive corank is at least two for this curve. We allow $h_p=\infty$. The scalar normalizations and the parity are in [the ordinary marked comparison, (2)–(3)](../notes/2026-12-09-the-ordinary-teichmuller-average-of-the-original-marked-elliptic-function-and-its-rank-in-fixed-cm-jet-matrices.md) and [Coates–Liang–Sujatha, §2](https://arxiv.org/pdf/0901.3832#page=6).

For each $p\in\mathscr P$ one has the exact equivalence
$$
      b_n\in\mathbf Z_p\text{ for all }6\mid n
                 \quad\Longleftrightarrow\quad h_p\ge4.              \tag{3}
$$
All $b_n$ are integral at **every** prime outside $\mathscr P$. Unconditionally $d_n^2$ divides $A_n$.

Indeed if $p-1\mid n$, then in the ordinary Néron normalization
$$
 C_p(\gamma_p^n-1)=
           \Omega_p^n(1-\pi^{n+1}/p)\,n!a_n,                       \tag{4}
$$
where $\pi=\psi(\mathfrak p)$ has valuation one and $\Omega_p$ is a unit. Since $n>0$, the full factor $1-\pi^{n+1}/p$ is a unit. Equation (4) follows by taking the $n$-th moment of $G^\circ=(1-(\pi/p)\rho_\pi)G$ and using $z=\Omega_p\log(1+u)$. The factor $D^{n+1}/\delta$ is a unit at the same prime. It follows that
$$
       v_p(b_n)=v_p C_p(\gamma_p^n-1)-4(1+v_p n)
                                           \quad(p-1\mid n).        \tag{5}
$$
For $p-1\nmid n$ integrality follows from (1). The lower bound $h_p\ge2$ in (4) proves $d_n^2\mid A_n$. If $h_p\ge4$, (5) is nonnegative. If $h_p<4$, let $s_p=v_p([X^{h_p}] C_p)\ge0$. For $v_p x>s_p$ the leading term of $C_p(x)$ strictly dominates its entire tail, because all Iwasawa coefficients are integral. Along $n=Q_p p^j$ we have $6\mid n$ and $v_p(\gamma_p^n-1)=j+1$. Thus for $j+1>s_p$,
$$
              v_p(b_{Q_p p^j})=s_p-(4-h_p)(j+1).                  \tag{6}
$$
This proves (3) without needing a uniform first detection level.

## A polynomial threshold with an integer exponent

For $N\ge6$ let
$$
 \mathcal D(N)=\operatorname{lcm}_{1\le n\le N,\;6\mid n}
                    \operatorname{den}(b_n),
$$
where each denominator is positive and in lowest terms. Every contributing prime is a true ordinary prime with $h_p<4$. For a fixed such prime put $k_p=4-h_p$, so $k_p=1$ or $2$. Eventually, as $N\to\infty$ with this prime fixed,
$$
 v_p\mathcal D(N)=
   k_p\left(1+\left\lfloor\log_p\left(\frac{N}{p-1}\right)
                       \right\rfloor\right)-s_p .                  \tag{7}
$$
Indeed if $1+v_p n>s_p$ the same dominance proof as for (6) applies to **every** $n$ with $Q_p\mid n$. For the other such $n$ the denominator exponent is bounded above by $k_p(1+v_p n)\le k_p s_p$ by $C_p\in X^{h_p}I[[X]]$. For large $N$ the maximum from the first range exceeds this bound, and is attained at $Q_p p^{\lfloor\log_p(N/Q_p)\rfloor}$. Primes outside (3) cannot enter as accidental divisors of another eigenvalue or of the model denominator.

Write $\mathscr P_{<4}=\{p\in\mathscr P:h_p<4\}$. The exact alternative is
$$
 \begin{array}{ll}
  \mathscr P_{<4}\text{ finite}:&
       \displaystyle\log\mathcal D(N)=
           \left(\sum_{p\in\mathscr P_{<4}}(4-h_p)\right)\log N+O(1),\\[4pt]
  \mathscr P_{<4}\text{ infinite}:&
       \displaystyle\lim_{N\to\infty}\frac{\log\mathcal D(N)}{\log N}
                       =+\infty .
 \end{array}                                                       \tag{8}
$$
For a finite set sum (7), with the empty product giving $\mathcal D(N)=1$. For an infinite set, choose any finite subset, take $N$ sufficiently large for all of its formulas (7), and then increase the size of the fixed subset. Thus there are infinitely many ordinary primes with $h_p<4$ precisely when this one concrete LCM exceeds every polynomial bound. Each such prime has finite usual primary group. This argument does not assert the converse implication from usual finiteness to $h_p<4$.

There is also a direct connection with the scalar specialization at $Z=1/2,W=0$. For $p\in\mathscr P$, $p>5$, $Q_p\mid n$, equation (6) of the universal difference equation gives
$$
             v_p\big(\tau_n(1/2,0)\big)=4(1+v_p n).
$$
The reduced rational function there is nonzero at $1/2$: its quadratic factor is $1+10/2+1/4=25/4$, and all other numerator and denominator factors are units for $p>5$. Hence on the genuine tame indices the valuation of $A_n/\tau_n(1/2,0)$ equals (5) exactly. At the other indices (2) discards the moving roots altogether. In particular the proof producing unlimited new denominator primes of that scalar specialization yields an original certificate only when the prime and its index pass this actual tame test.

For scale, $\log d_n\le \tau(n)\log(n+1)+\log n$, where $\tau(n)$ here denotes the divisor-counting function. Indeed there is at most one candidate $p$ per divisor of $n$, and $\sum_{p\mid n} v_p(n)\log p=\log n$. This bound is $n^{o(1)}$. The underlying Archimedean numerator still has factorial size: $\log|A_n|=n\log n+O(n)$ on $6\mid n$. Dividing out the content has removed the moving horizontal height and the inert primes. The remaining unresolved arithmetic statement is a superpolynomial lower bound for the LCM in (8), or another infinitude of primes for the original usual primary criterion.


## 补证：原Hankel矩阵的实际非零、临界高度和普通完整块

完整补证原稿见 [来源笔记](../notes/2026-12-09-shifted-hankel-matrices-of-the-actual-elliptic-moments-and-their-ordinary-diagonal-blocks.md)。以下保留全部证明正文。

# Shifted Hankel matrices of the actual elliptic moments and their ordinary diagonal blocks

Keep the original function $G$ on $E:y^2=x^3+225$ formed with all 648 conductor-90 points, the marked purely imaginary period $\Omega$, $\delta^2=-3$, and $z=\log_E(t)$ for $t=-x/y$. Write $G(\exp_E z)=\sum_{n\ge1}a_nz^n$ and use the invariant derivation $\partial_z$. For $n>0$ divisible by six one has the exact nonzero value
$$
 a_n=B^{\,n+1} L_n,\qquad B=90/\Omega,\quad
 L_n=L(\bar\psi^{\,n+1},n+1).
$$
The fixed denominator sequence formed from $\partial_z^nG(0)$ after dividing out just its common ordinary contents is the one in [the common-denominator criterion](../notes/2026-12-09-the-exact-common-denominator-exponent-of-the-original-ordinary-moments-after-removing-the-horizontal-factors.md). Here we keep the two different matrices
$$
 H_{m,s}=\det[a_{6(s+i+j)}]_{0\le i,j<m},\qquad
 J_{m,s}=\det[(6(s+i+j))!\,a_{6(s+i+j)}]_{0\le i,j<m}.            \tag{1}
$$
The old orbit and both factorial conventions matter. We establish actual nonvanishing of the second family throughout a linear range, a critical Archimedean bound for the first, and an exact ordinary reduction of the first at dimensions $m=kp$. The latter includes unbounded choices of $k$ held fixed as $p$ varies.

## Nonvanishing for the shifted invariant derivatives

For any fixed $1<\rho<\sqrt7$ the Euler product gives $L_n=1+O_\rho(\rho^{-n})$. Indeed the summands of its absolutely convergent ideal series have absolute value $(\mathrm N\mathfrak a)^{-(n+1)/2}$ and the least norm of a nontrivial ideal prime to 90 is seven. Conjugation pairs the nonreal Euler terms, so these $L_n$ are real; only their distance to one is needed below.

Put $L=6s$, $j_i=6i$ and $d=6(m-1)$. After factoring the powers of $B$ and dividing each row and column by $\sqrt{(L+2j_i)!}$ at its respective index, the matrix of $J_{m,s}$ is a perturbation of
$$
 C_{ij}=\frac{(L+j_i+j_j)!}{\sqrt{(L+2j_i)!(L+2j_j)!}} .
$$
This is the Gram matrix of $x^{j_i}/\sqrt{(L+2j_i)!}$ with weight $x^L e^{-x}dx$ on the positive real axis. Its entries have absolute value at most one, so the operator norm of the error is $O_\rho(m\rho^{-6s})$.

An explicit bound for the least eigenvalue follows by using all monomials $0\le j\le d$. The orthonormal polynomials for that complete Gram matrix are
$$
 \sqrt{\frac{k!}{(L+k)!}}\sum_{j=0}^k
                    (-1)^j\binom{L+k}{k-j}\frac{x^j}{j!},
                  \qquad 0\le k\le d.
$$
This normalization follows from the Rodrigues expression
$x^{-L}e^x(d/dx)^k(e^{-x}x^{L+k})/k!$: integration by parts gives orthogonality to degrees below $k$ and squared norm $(L+k)!/k!$. The squared coefficient of the $j$-th normalized monomial in the $k$-th orthonormal polynomial is precisely
$$
             \binom{k}{j}\binom{L+k}{k-j}\binom{L+2j}{j}.
$$
If $L\ge d\ge1$, this is at most $[2e^2(2+L/d)^2]^d$, by the elementary binomial estimates. The change-of-basis matrix therefore has squared norm at most $(d+1)^2[2e^2(2+L/d)^2]^d$. Its inverse controls the least eigenvalue of the full Gram matrix, and the same lower bound for the eigenvalue holds on the selected principal submatrix $C$.

Consequently for one absolute sufficiently large $C_0$ and all $s\ge C_0 m$, conjugating the perturbation by $C^{-1/2}$ makes its norm $O(e^{-c s})$ for a fixed $c>0$. This follows since $s$ dominates $m(1+\log(2+s/m))$ by an arbitrarily large factor when $s/m$ is large. The case $m=1$ is already the single nonzero Euler value. Enlarging $C_0$ once gives the nonvanishing $J_{m,s}\ne0$ throughout this range. In the same normalization the ratio of its determinant to the Gamma Gram determinant is $1+O(e^{-c' s})$ for some $c'>0$. No positivity assumption on the individual old residues entered.

## The two leading size estimates for the undifferentiated coefficients

There is an absolute constant $K_0$ such that for $s\ge m\ge2$
$$
 \log |H_{m,s}|
  \le -3m(s+m)\log m+K_0 m(s+m).                                   \tag{2}
$$
A zero determinant is allowed in this upper bound. Each ideal $\mathfrak a$ prime to 90 has its unique primary generator $\alpha=\psi(\mathfrak a)$ selected by the old finite character. The absolutely convergent series reads $L_{6b}=\sum_\mathfrak a \alpha^{-1}(\alpha^{-6})^b$. Two distinct ideals give distinct nodes $u_\mathfrak a=\alpha^{-6}$, since equality would give generators differing by a sixth root of unity. Order these nodes by decreasing modulus. The planar lattice point bound gives $|u_j|\le C j^{-3}$ and $|\alpha_j^{-1}|\le C j^{-1/2}$: the number of generators of modulus at most $R$ is $O(1+R^2)$. Factoring the powers of $B$ costs only $O(m(s+m))$ in logarithmic size.

Apply Cauchy–Binet first to a finite initial set of nodes and then pass to the absolutely convergent sum. Each increasing tuple $k_1<\cdots<k_m$ contributes the product of $\alpha_{k_i}^{-1}u_{k_i}^s$ and the square of its Vandermonde. For $i<j$ use $|u_{k_i}-u_{k_j}|\le 2C k_i^{-3}$. Up to $\exp(O(m(s+m)))$ the resulting upper sum is at most
$$
 \prod_{i=1}^m \sum_{k\ge i} k^{-1/2-3s-6(m-i)}.
$$
For $A>1$, $\sum_{k\ge i}k^{-A}\le i^{-A}(1+i/(A-1))$. Now $\sum_{i\le m}\log i=m\log m+O(m)$ and $\sum_{i\le m}(m-i)\log i=\frac12 m^2\log m+O(m^2)$. This proves (2).

For $s$ between fixed positive multiples of $m$, the elementary place-by-place denominator allowance for $H_{m,s}$ has the opposite leading term $+3m(s+m)\log m$. More precisely, put $M=6(s+2m)$ and $L_*=6m(s+m-1)$, the sum of all indices in **any** term of the determinant. At a good ordinary $p$, the inequality $v_p(a_n)\ge-v_p(n!)$ follows from the integral invariant derivative, and the factorial denominator is absent for $p>M$. Thus the total ordinary allowance is at most
$$
 L_* \sum_{\substack{p\le M\\p\equiv1\bmod3}}
           \frac{\log p}{p-1}
   = \frac{L_*}{2}\log M+O(L_*).
$$
The bounded-error prime sum here is the usual Mertens estimate in the two reduced classes modulo three, equivalently partial summation of the prime number theorem for this fixed progression with its classical error term. At a sufficiently large inert prime, the integral formal CM identification with a height-two Lubin–Tate group gives $v_p(a_n)\ge-n/(p^2-1)$. For instance in the strict Honda parameter the logarithm is $\sum_{j\ge0}(-1)^j T^{p^{2j}}/p^j$. After scaling by any element of valuation $1/(p^2-1)$ the logarithm and its compositional inverse are integral with unit linear term. All strict integral coordinate changes preserve the resulting coefficient bound. The differential unit from an unramified extension does not affect the estimate. Composing the inverse with the integral $G$ proves the assertion. This is the same original curve and parameter comparison used in [the positive-weight division norm](../notes/2026-12-09-the-hamilton-shell-as-a-division-norm-on-the-original-curve-and-its-positive-weight-harmonic-coefficients.md). The total inert allowance is $O(L_*)$ since $\sum_p\log p/(p^2-1)$ converges. The finitely many excluded places cost $O(L_*)$ by (1) of the common-denominator proof and the bound on $v_p(n!)$. One can divide all entries by $\delta$ to apply the rational product formula; this changes only a fixed-place and exponential factor. These upper bounds do not determine the term of order $m^2$ remaining after (2).

## How much is forced by the individual tame entries

For an ordinary $p$ outside the fixed exclusions write $Q=p-1$, $n_{ij}=6(s+i+j)$. For $e=0,2,4$ define the following explicit valuation bound
$$
 B_p(e)=\min_{\sigma\in S_m}\sum_{i=0}^{m-1}
       \left(-v_p(n_{i,\sigma(i)}!)
          +e\,{\bf1}_{Q\mid n_{i,\sigma(i)}}(1+v_p n_{i,\sigma(i)})\right).
$$
The bound $v_p(H_{m,s})\ge B_p(2)$ holds unconditionally. At a prime with $C_p(X)\in X^4 I[[X]]$ the bound improves to $B_p(4)$ by the actual moment formula (4) of the linked common-denominator proof. For every fixed $c_2\ge c_1>0$ and $c_1m\le s\le c_2m$ one has
$$
          \sum_{p\ {\rm ordinary}}(B_p(4)-B_p(2))\log p
                                      =O_{c_1,c_2}(m^{3/2}).        \tag{3}
$$
The result estimates the improvement of this *particular lower bound* on the genuine determinant. It leaves open any further divisibility due to cancellation inside the determinant.

For $p\le2\sqrt M$, even on an arbitrary minimizing permutation for $B_p(0)$ the increment of the sum is at most $4m(1+\log_p M)$. The prime number bound $\#\{p\le x\}=O(x/\log x)$ gives a total $O(m\sqrt M)$ after weighting by $\log p$. For $p>M+1$ there is no tame entry. On the remaining range $p>2\sqrt M$, one has $v_p(n!)=\lfloor n/p\rfloor$ and any tame index $n=k(p-1)$ has $1\le k\le M/(p-1)<p$, so $v_p n=0$.

For these primes define two multisets of residues $A_i=-6(s+i)\bmod p$, $B_j=6j\bmod p$. Since the sum of the $n_{i,\sigma(i)}$ is constant, maximizing the factorial sum is precisely the problem of minimizing the sum of forward circular distances from $A_i$ to $B_{\sigma(i)}$. Choose a cut after a minimum of the running difference between the number of row and column residues. Starting at this cut all prefix counts of rows dominate those of columns; at a shared residue arrivals and departures may be matched at distance zero. In the resulting linear order, sorting the row and column multisets gives a pairing $A'_i\le B'_{\sigma(i)}$ with no wraparound. Its total forward distance is $\sum B'_j-\sum A'_i$. Any pairing adds $p$ for each wraparound in this same interval and hence cannot do better. We have thus chosen a genuinely minimizing permutation for $B_p(0)$.

A tame index $k(p-1)$ in this pairing has forward distance $p-k$. This is possible only if $A'_i$ is among the first $O(M/p+1)$ residues after the cut. Each residue occurs at most $\lceil m/p\rceil$ times since six is invertible. On this minimizing permutation the increment from $e=0$ to $e=4$ is at most $O((M/p+1)(m/p+1))$. It also bounds $B_p(4)-B_p(2)$. The sums of $\log p/p^2$ above $2\sqrt M$, of $\log p/p$ up to $M+1$, and of $\log p$ up to $M+1$ are respectively $O(1/\sqrt M), O(\log M), O(M)$ by partial summation. Together with the small-prime bound this proves (3), including the actual factorial carries.

## Exact ordinary blocks on a prime-sized index square

There is also a case in which the **valuation of the genuine determinant**, including all cancellations, can be determined. Let $k,C\ge1$ be fixed integers and set $m=kp$, $s=Cp$ at an ordinary split prime $p$ sufficiently large compared with $k,C$. Write $H_{k,C}$ and $H_{k,C+1}$ for the fixed undifferentiated minors in (1). With $\mathcal H_p$ the scalar of $\partial_z^p=\mathcal H_p\partial_z$ on the special fiber and $L_*=6kp(Cp+kp-1)$, one has, up to the sign of sorting rows and columns,
$$
 p^{L_*/p}H_{kp,Cp}\equiv
 (-\mathcal H_p)^{L_*/p}\,H_{k,C}\,H_{k,C+1}^{p-1}\pmod p.         \tag{4}
$$
The left side is integral. Ordinary reduction makes $\mathcal H_p$ a unit: the restricted $p$-th power of the invariant derivation is again invariant, and its scalar is the ordinary Hasse invariant for the chosen differential. For each fixed $0<h<p$ the invariant derivative and Wilson's theorem give
$$
                p^h a_{ph}\equiv(-\mathcal H_p)^h a_h\bmod p.       \tag{5}
$$
Indeed the reduction of $\partial_z^{ph}G(0)$ is $\mathcal H_p^h\partial_z^hG(0)$, while $(ph)!/p^h\equiv(-1)^h h!\bmod p$. All evaluations use the regular original marked function at the origin.

For the matrix in (4) take $A_i=-6i\bmod p$, $B_j=6j\bmod p$ in $\{0,\ldots,p-1\}$. Each residue occurs $k$ times among the rows and the columns. Put $u_i=(6(Cp+i)+A_i)/p$ and $v_j=(6j-B_j)/p$. Multiplying the $(i,j)$ entry by $p^{u_i+v_j}$ is a row and column scaling. The total determinant exponent is $L_*/p$, since the row and column residue sums are equal. We have
$$
 n_{ij}=p(u_i+v_j)+(B_j-A_i).
$$
Here $n_{ij}<p^2$. If $B_j<A_i$ the scaled entry vanishes modulo $p$, since its factorial denominator has valuation only $u_i+v_j-1$. Thus the sorted scaled matrix is upper block triangular. In a diagonal block, represent $i=i_0+p r$, $j=j_0+p t$ with $0\le r,t<k$. Either $i_0=j_0=0$, or $i_0+j_0=p$. The respective value of $h=n_{ij}/p$ is $6(C+r+t)$ or $6(C+1+r+t)$. Equation (5) on the diagonal blocks proves (4), since the powers of $-\mathcal H_p$ separate into row and column factors there. No interpolation in a negative weight, or independence assumption on the tame measures, is used.

For $k=1$ both small determinants are single nonzero Euler values. Thus for **all** sufficiently large split $p$,
$$
                v_p H_{p,Cp}=-6(Cp+p-1).                            \tag{6}
$$
There are also unbounded choices of fixed $k$ for which (4) is a unit after scaling, with $C$ fixed sufficiently large in terms of $k$. In the complex node enumeration above choose $k$ to be the count after a complete norm shell, so $|u_k|>|u_{k+1}|$. The term of largest modulus base $\big|\prod u_{k_i}\big|$ in the Cauchy–Binet expression for $H_{k,C}$ is then attained at just the tuple of first $k$ ideals. Its coefficient is nonzero by distinctness of the nodes. For a fixed absolutely convergent starting shift, the sum of the other terms is smaller relative to this leading term by $O_k((|u_{k+1}|/|u_k|)^{C-C_1})$, with fixed starting $C_1\ge k$. Thus $H_{k,C}$ and $H_{k,C+1}$ are both nonzero for every sufficiently large $C$. They are fixed algebraic numbers, so are units at all but finitely many primes. This proves the asserted exact valuations $-L_*/p$ for these unbounded families.

In (4) the relevant high indices on the diagonal are positive multiples of $p$ smaller than $p(p-1)$ once $p$ is sufficiently large, so none is a multiple of $p-1$. The identity explains why, on this actual family, a higher zero of the *trivial* ordinary tame branch cannot change the determinant's leading $p$-valuation. It does not transfer this conclusion to the remaining block sizes, to other rank-sensitive projections, or to the common-denominator LCM itself. The estimates and exact block calculation do not prove that the latter grows faster than every polynomial.
