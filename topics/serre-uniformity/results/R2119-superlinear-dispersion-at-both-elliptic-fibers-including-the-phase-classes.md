# Superlinear dispersion at the two elliptic fibers, including the phase classes

Assume the same double vanishing at levels two and three for an actual exceptional pair as in [the pole dispersion theorem](R2119-beyond-linear-dispersion-of-true-poles-from-the-two-small-levels-alone.md). Use
$$
       J=j(E)=A/B,\qquad T=A-1728B,\quad H=h(J)
$$
in lowest terms. In particular $H\gg_\epsilon p^{9/4-\epsilon}\log p$ for every fixed $\epsilon>0$, and $\log|A|,\log|T|,\log B\sim H$ by
[simultaneous splitting](R2119-simultaneous-splitting-of-the-main-pole-and-both-elliptic-contact-divisors.md).
For $U=A,T$ and $q\nmid 6p$ dividing $U$, one has
$$
                v_q(U)\log q\ll_\delta H/p^{1+\delta}             \tag{1}
$$
in the following ranges for fixed $\delta>0$.

| Integer | All sufficiently large $p$ | $p\equiv2\bmod3$ |
|---|---|---|
| $A$ | $\delta<1/6$ | $\delta<1/3$ |
| $T$ | $\delta<1/8$ | $\delta<1/4$ |

The same bounds hold for the **total** weight of a single projective residue vector in any one of the finitely many marked charts below, including the zero vector as its own class. In particular each of the two divisors has $\gg_\delta p^{1+\delta}$ different primes and different projective vectors on the main set of the simultaneous splitting theorem. For $A$ we can further require $q\equiv1\bmod 3p$, with trivial binary and ternary Frobenius. For $B$ the analogous bound on each retained projective vector holds with the exponents of the pole dispersion theorem.

## 1. Units and slopes

Use the same bounded-degree field $F=\mathbf Q(E[2],\mathbf P E[3])$ and the same level-two and level-three charts as in the simultaneous splitting theorem. For each center take a list $f_i$ with value one at the center, $f_i(E)=\delta_i^p$ in $F$, and $h(\delta_i)\ll H/p$. Write $z$ for the local parameter used in each chart and $\ell_i$ for the coefficient of $z$ in $\log f_i$. The fixed coefficient field $K$ will be Galois of degree $D$. In the two lists the $\ell_i$ are linearly independent over $\mathbf Q$.

Over $0$ use $z^3=J/1728$, and $\lambda(0)=\theta=1+\omega$ for a primitive cube root $\omega$ (or use its conjugate). Send the distinguished ternary cusp to infinity with the Hesse parameter $X(0)=0$. Take the four units
$$
       \lambda/\theta,\quad (1-\lambda)/(1-\theta),\qquad
             \omega^{-i}(X-\omega^i)/(X-1)\quad (i=1,2).
$$
The constants of normalization have order dividing six. From
$$
 J=\frac{256(1-\lambda+\lambda^2)^3}{\lambda^2(1-\lambda)^2}
        =\frac{27X^3(X^3+8)^3}{(X^3-1)^3}
$$
one obtains, up to independent cube roots of unity,
$\lambda'(0)=3/(\sqrt[3]{4}(2\theta-1))$ and $X'(0)=-1/2$. Thus the first two slopes are $\lambda'(0)/\theta,-\lambda'(0)/(1-\theta)$ and the other two are $(1-\omega^{-i})X'(0)$. They span two disjoint rational planes in $K=\mathbf Q(\omega,\sqrt[3]2)$ of degree six. All series are integral away from six, by solving after extracting the simple local factor in the two cubics.

Over $1728$ use $z^2=J-1728$, $\lambda(0)=-1$. For the four ternary lines take the four values $t_i$ of the coordinate on $X_0(3)$ with
$$
 J=(t+27)(t+243)^3/t^3,\qquad
            J-1728=(t^2-486t-3^9)^2/t^3.
$$
Index the pairs specializing respectively to $\rho_\pm=243\pm162\sqrt3$ by $(1,2)$ and $(3,4)$. Take
$$
                      -\lambda,\qquad t_1/t_2,\quad t_3/t_4 .
$$
The squares of the latter ratios or their inverses are ratios of discriminant units, so the actual ratios themselves are $p$-th powers by Bézout. Under $z\mapsto-z$ the binary value goes to $1/\lambda$ (the nontrivial local involution) and each ternary pair interchanges, so all three logarithms are odd series. The slopes are, up to signs,
$$
          1/36,\qquad 2\sqrt{\rho_+}/(\rho_+-\rho_-),\qquad
                     2\sqrt{\rho_-}/(\rho_--\rho_+).
$$
The second is real irrational (the square has a negative conjugate) and the third imaginary. Take $K=\mathbf Q(\sqrt3,\sqrt{\rho_+},\sqrt{\rho_-})$, of degree eight since the two radicands and their product are nonsquares over the real quadratic field, by signs. The two equations again have integral expansions away from six since the radicands, their difference, and the simple local factors are units there.

In both charts, the argument of (4) in the pole dispersion theorem applies **on the true poles**, with the present list of $d=4,3$ functions. Indeed the chosen cusp divisors in each augmentation space are independent. For the $t$-ratios they are multiples of the two disjoint cusp differences, by pullback from the two cusps of $X_0(3)$ (the pullback has one distinguished cusp of one width and three of the other). Thus for every real vector $h$ and each true pole $l$, some place above it has
$$
                     \sum_i h_i v_l(f_i(E))\ge c\|h\|_\infty n_l,
                \qquad n_l=-v_l J,                               \tag{2}
$$
with an absolute $c>0$ and valuations normalized on $\mathbf Q$.

## 2. The exponent lattice and the Taylor rank

At a place over $q$ reducing to the chosen center, write $\overline{\delta_i}=\zeta^{b_i}$ in the algebraic closure for a common primitive $p$-th root. Let $\Lambda=\{a\in\mathbf Z^d:b\cdot a=0\bmod p\}$. The lattice depends only on the projective vector. Continue to use it if $b=0$, in which case it is the full lattice. With $\ell=(\ell_i)$ choose a prime of $K$ above $p$ where the reduction of $\ell$ is nonzero and, if $b\ne0$, independent of $b$. Indeed the conjugate rows of the slopes span dimension $d$ in characteristic zero by the independence just proved and separability. This persists on reduction away from finitely many primes. Conjugating over a single prime is equivalent to varying the prime since $b$ is rational modulo $p$.

Let $f$ be the residue degree, $\tau=f/D$ and use
$$
       \lambda_*=\max\{(1+\delta)/(d-1),\,1-2\tau+\delta,\,(1/2+\delta)\mathbf 1_{d=3}\},
          \qquad L=\lfloor p^{\lambda_*}\rfloor,\qquad N=Lp^\delta .
$$
For $p\equiv2\bmod3$ both fields contain $\omega$ and $f\ge2$. In the stated ranges
$$
               \delta<\tau,\qquad N=o(p),\qquad
                             N^2\log p=o(LH/p).                   \tag{3}
$$
For the last inequality use $\lambda_*+2\delta<5/4$ and the lower bound on $H$ with sufficiently small $\epsilon$; in the inert case one may use $H\gg_\epsilon p^{7/3-\epsilon}\log p$ instead, requiring $\lambda_*+2\delta<4/3$.

We claim that among exponents in $\Lambda$ of norm $O(L)$ the centered series
$$
                 \mathcal F_a(z)=\prod_i f_i(z)^{a_i/p}
$$
have full Taylor row rank through order $k-1$ for some $k\asymp N$. We will only need $k<p$.

Use the residue $\ell(a)$ as a label. There are $\gg L^d/p$ exponents in the box $[-L,L]^d$ by taking differences in a largest fiber of $b$ on $[0,L]^d$. Let $m$ count distinct labels in this box. Equal-label differences belong to
$$
          \Gamma=\{h\in\Lambda:\ell(h)=0\bmod\mathfrak p\}.
$$
If $b=0$, we may first shrink $\Lambda$ by imposing one arbitrary nonzero linear congruence independent of $\ell$ and run the argument on that sublattice. Thus assume there are two independent constraints. Every nonzero $h\in\Gamma$ has length $\gg p^\tau$, by taking norms of the nonzero algebraic number $\ell(h)$ after clearing fixed denominators. The determinant is at least $p^2$ and every wedge of $d-1$ such vectors is divisible by $p$ as their reductions have rank at most $d-2$.

Write $\lambda_j$ for the successive minima of $\Gamma$ and put $R=\lambda_1\cdots\lambda_{d-1}/p\gg1$. The lattice count of (6) in the pole dispersion proof, applied by dimension in this doubled box, yields
$$
 \frac{L^d}{pm}\ll
   \sum_{j=0}^{d-2}(L/p^\tau)^j+\frac{L^{d-1}}{pR}+\frac{L^d}{p^2}. \tag{4}
$$

In dimension three retain the sharper term $L/\lambda_1$ for $j=1$ in (4). Work throughout modulo degree $\ge 2N+2$ rounded up. At the chosen prime, substituting $z=p x$ gives integral series reducing to $\exp(\ell(a)x)$, since the truncation is below $p$. For $h\in\Gamma$,
$$
 \frac{\mathcal F_h(p x)-1}{p}\equiv
                  (\ell(h)/p)x+B(h)x^2\bmod\mathfrak p,          \tag{5}
$$
with $B$ the second log coefficient, identically zero for $d=3$. These calculations use that $K$ is unramified at $p$.

If $m\gg N$, the ordinary Vandermonde on $k$ distinct labels gives the claim for sufficiently small constant times $N$. Otherwise we seek an integral series $Z$ reducing to $x$, a linear combination over the local field of the centered columns evaluated at $p x$ with shift lengths
$$
                                  \ll Lm/N.                       \tag{6}
$$
Indeed take one $a$ per label, $J_0=\lceil N/m\rceil$, $k=mJ_0$, and the $k$ products $\mathcal F_a(p x)Z^j$, $0\le j<J_0$. These are local linear combinations of columns of length $O(L)$ by (6), reducing to $x^j\exp(\ell(a)x)$. The matrix on degrees below $k$ is invertible, since multiplying rows by factorials gives the transpose of derivative evaluation at the $m$ distinct labels to multiplicity $J_0$, an isomorphism for $k<p$ by divisibility. This proves characteristic zero rank for the original columns.

The last term of (4) gives $m\gg p$ when dominant, and the constant term gives $m\gg L^d/p\gg N$. In dimension four the terms for $1\le j\le2$ also suffice, since $L^2p^{2\tau-1}\gg N$ and the intermediate term is bounded by the larger endpoint. In dimension three, if the sharper term $L/\lambda_1$ dominates then $m\gg L^2\lambda_1/p$. Choose a shortest vector $h_1$. If $\ell(h_1)$ vanishes modulo $p^2$ in the chosen DVR, the norm bound now gives $\lambda_1\gg p^{2\tau}$, enough for $m\gg N$. Otherwise (5) supplies $Z$ using just this vector and zero. Indeed $\lambda_1\ll mp/L^2\ll Lm/N$ as $L^3/p\gg N$.

It remains to treat the term $L^{d-1}/(pR)$, so that $m\gg LR$ and $R\ll p^\delta$ if $m<N$. For vectors $h_i$ attaining the first $d-1$ minima let $D_0$ denote their row matrix. Its oriented vector of maximal minors is $p u$ with $u$ integral and $0<\|u\|\ll R$. Modulo the chosen prime the vector with entries $\ell(h_i)/p$ does not belong to the span of the vector with entries $B(h_i)$. Otherwise for a lift $\gamma$ we would have
$$
             D_0(\ell-p\gamma B)^{\rm tr}\equiv0\bmod p^2.
$$
The Smith valuations of $D_0$ are zeros and a single one, by the maximal minors. Thus a vector killed modulo $p^2$ reduces into the line of $u$, the primitive local kernel vector. Some minor of $\ell,u$ is nonzero in characteristic zero by rational independence, with absolute norm $O(R^D)=o(p^f)$ after clearing fixed denominators, so cannot vanish on reduction. This is the desired contradiction.

For $d=4$ the largest of the $d-1$ lengths is $O(p^{1-2\tau}R)=O(Lm/N)$, and now a linear combination in (5) gives $Z$. For $d=3$, use a shortest vector if $\ell(h_1)/p$ is a unit. Its length is $\le\sqrt{pR}\ll Lm/N$. Otherwise $\lambda_1\gg p^{2\tau}$ again, so $\lambda_2\ll p^{1-2\tau}R\ll Lm/N$, and the second vector has unit linear coefficient by the argument with the minors. This proves (6) and the rank assertion in every case.

## 3. Auxiliary values and summation

The marked series have factorial denominator and archimedean bounds as in Section 5 of the pole dispersion proof. In detail, their parameters solve fixed implicit equations with a simple branch after division by the local vanishing factor, so a common fixed scaling makes the coefficient recursion integral and the archimedean coefficients grow at most exponentially by convergence. Through row $j$ clear $C^{O(j)}p^j j!$ using the binomial expansions, giving log sizes $O(j\log p)$ for $j>0$. The Taylor rank is invariant under simultaneous translation in $\Lambda$ since the extra series is a unit. Choose a vector in $\Lambda$ of length between $L$ and $2L$ by scaling a nonzero box member. Translate all the columns by a sufficiently large fixed multiple of this vector. By (2), for **every** pole $l$ there is a place over it at which all the translated monomials $\delta^a$ have valuation at least $Ln_l/p$.

Cramer's rule now gives coefficients in $K$ with
$$
  1+\sum c_a\mathcal F_a(z)=O(z^k),\qquad
                  h(1:(c_a)_a)\ll k^2\log p=o(LH/p).
$$
At the actual point $\alpha=1+\sum c_a\delta^a$ is nonzero. Otherwise for each true pole at the place just chosen some coefficient has valuation $\le-Ln_l/p$, contradicting the joint height bound after summing, since $\log B\sim H$ and $[FK:\mathbf Q]$ is bounded. Also $h(\alpha)\ll LH/p$, by the tuple height estimate summing the absolute log sizes of only $d$ generators at each place.

At each contact with this projective vector, the chosen monomials equal the centered series values (same $p$-th powers, same reductions, $q\ne p$). These series are integral there since $q\nmid 6p$. Thus
$$
              v_q(\alpha)\ge k v_q(U)/e
                           -\max_a\{0,-v_q(c_a)\},
             \qquad e=3\ (A),\quad e=2\ (T),
$$
at a suitable place of $FK$. For a common chart, including the choices of the local series branches, all these primes use the **same** coefficients and value. Summing with $\log q$ and applying the product formula in bounded degree gives the asserted total bound, and in particular (1). The identical summation in Section 6 of the pole dispersion theorem gives its stated exponents on each retained pole vector. Finite reorderings and choices of roots in the fixed charts cost at most an absolute factor.

Finally, on the main $A$ set, the nonidentity binary Frobenius possibility has $q$ one of two primitive cube roots modulo $p$, and the binary vector is on an eigenline of one of two order-three matrices. For each of these boundedly many lines choose a nonzero integral annihilator of size $O(\sqrt p)$ by pigeonholing. The corresponding binary root monomial minus one is nonzero by (2). It has height $O(H/\sqrt p)$ and valuation at least $v_q(A)/3$ above every such $q$. Their total cost is $O(H/\sqrt p)$. This proves the stronger splitting requirement for the claimed number of primes and vectors on $A$, using the full-mass statement of the simultaneous splitting theorem. The negative sign at $T$ does not impose such a binary eigenline condition in dimension one.
