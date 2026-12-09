# Shifted Hankel matrices of the actual elliptic moments and their ordinary diagonal blocks

Keep the original function $G$ on $E:y^2=x^3+225$ formed with all 648 conductor-90 points, the marked purely imaginary period $\Omega$, $\delta^2=-3$, and $z=\log_E(t)$ for $t=-x/y$. Write $G(\exp_E z)=\sum_{n\ge1}a_nz^n$ and use the invariant derivation $\partial_z$. For $n>0$ divisible by six one has the exact nonzero value
$$
 a_n=B^{\,n+1} L_n,\qquad B=90/\Omega,\quad
 L_n=L(\bar\psi^{\,n+1},n+1).
$$
The fixed denominator sequence formed from $\partial_z^nG(0)$ after dividing out just its common ordinary contents is the one in [the common-denominator criterion](2026-12-09-the-exact-common-denominator-exponent-of-the-original-ordinary-moments-after-removing-the-horizontal-factors.md). Here we keep the two different matrices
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
The bounded-error prime sum here is the usual Mertens estimate in the two reduced classes modulo three, equivalently partial summation of the prime number theorem for this fixed progression with its classical error term. At a sufficiently large inert prime, the integral formal CM identification with a height-two Lubin–Tate group gives $v_p(a_n)\ge-n/(p^2-1)$. For instance in the strict Honda parameter the logarithm is $\sum_{j\ge0}(-1)^j T^{p^{2j}}/p^j$. After scaling by any element of valuation $1/(p^2-1)$ the logarithm and its compositional inverse are integral with unit linear term. All strict integral coordinate changes preserve the resulting coefficient bound. The differential unit from an unramified extension does not affect the estimate. Composing the inverse with the integral $G$ proves the assertion. This is the same original curve and parameter comparison used in [the positive-weight division norm](2026-12-09-the-hamilton-shell-as-a-division-norm-on-the-original-curve-and-its-positive-weight-harmonic-coefficients.md). The total inert allowance is $O(L_*)$ since $\sum_p\log p/(p^2-1)$ converges. The finitely many excluded places cost $O(L_*)$ by (1) of the common-denominator proof and the bound on $v_p(n!)$. One can divide all entries by $\delta$ to apply the rational product formula; this changes only a fixed-place and exponential factor. These upper bounds do not determine the term of order $m^2$ remaining after (2).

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
