# The residues of the Hankel–Padé matrices and the full quadratic limit at an active first layer

Keep the actual signed or ordinary bounded ratio $\mathcal F$ for the two degree-ninety sections on the integer subgrid of the original $E_{225}/E_{5625}$ comparison. Fix a good $p>3$ outside the finite normalization set, its marked unramified coefficient ring $\mathcal O$ with $v(p)=1$, and $90\mid L$. Write $r=p-\chi_K(p)$ and take the subgrid multiplier $r/\gcd(r,L)$, prime to $p$, if needed. The exponential parameter is $\lambda$ with $\tau=v(\lambda)=1+v_pL$. Write $\mu$ for the actual Amice measure. Assume the whole usual primary group is infinite, so its two lower moments vanish. Define, in the given characteristic-zero marking,
$$
 b_j=\int_{j+p\mathbf Z_p}d\mu,\qquad
 a_j=\int_{j+p\mathbf Z_p}t\,d\mu,\qquad j\in\mathbf F_p .
$$
If at least one of these $2p$ quantities is nonzero, the numerator ideal of the [original positive tail](2026-12-10-a-quadratic-upper-bound-for-the-actual-hankel-numerator-ideals-from-a-cyclotomic-pole-of-the-native-measure.md) satisfies
$$
 \limsup_{m\to\infty}\frac{v_{\mathfrak p}J_m(L)}{m^2}\le\tau .
 \tag{1}
$$
If $r\mid L$, its native lower bound gives the limit, exactly $\tau$. In particular the same sequence of *all* integer matrix sizes works at every one of the finitely many places in the fixed-stride ideal with an active first layer. The hypotheses hold whenever the physical ratio is nonzero at a first primitive character. They also allow a first derivative on that layer with all its masses zero. No condition on the number of nonzero tame Fourier coefficients is required.

The [first-layer pencil](2026-12-10-the-finite-first-layer-hankel-pencil-and-recurring-large-minors-of-the-original-physical-ratio.md) read the top two diagonals modulo $p$ for a small block of fixed size $a$. Here $a$ can be arbitrarily large for each fixed $p$. Denominators in the matrix of these blocks can have any valuation down to $-\lfloor\log_p(2a+p)\rfloor$. The gain comes from a left inverse integral on the Gauss disk, provided we allow at most $p-1$ additional block rows. Its proof uses the separately marked residues of a rational derivative.

## A rectangular matrix of divided endpoint moments

Let $K$ be a complete discretely valued field of characteristic zero, with uniformizer $p$. Let $\xi$ range over $d$ units with distinct residues. Give them integral weights $w_\xi$, at least one of which is a unit. Write
$$
 h_i=\frac{\sum_\xi w_\xi \xi^{i+1}}{i+1},\qquad
 S(X)=\sum_{i\ge0}h_i X^{i+1},\qquad
 S'(X)=\sum_\xi\frac{w_\xi\xi}{1-\xi X}.
$$
For each $a\ge1$, put $R=a+d$. The $R$-by-$a$ matrix $H=(h_{i+j})_{0\le i<R,\ 0\le j<a}$ has a left inverse integral over the valuation ring, allowing the entries of $H$ itself to have denominators. Equivalently, for every integral column $x$ with a unit coordinate, some coordinate of $Hx$ has valuation at most zero.

For the latter assertion put $Q(X)=\sum_{j<a}x_j X^{a-1-j}$, of Gauss norm one, and let $P$ be the truncation of $SQ$ through degree $a-1$. The next $R$ coefficients of $SQ$ are the coordinates of $Hx$. If they all belonged to $p\mathcal O_K$, then $E=SQ-P$ would have integral coefficients divisible by $p$ through degree $a+R-1$, with its first $a$ coefficients zero. With $D=\prod_\xi(1-\xi X)$,
$$
 D(E'Q-EQ')=D\bigl(Q^2 S'-P'Q+PQ'\bigr)
 \tag{2}
$$
is a polynomial of degree at most $2a+d-3$. Its entire list of coefficients belongs to $p\mathcal O_K$, since the derivative on the left costs at most one known degree and preserves divisibility. No integrality was needed for $P$ itself.

Consider an open residue disk centered at $X_0=\xi_0^{-1}$ with $w_{\xi_0}$ a unit. The sum of the residues of $S'-(P/Q)'$ inside this disk is $-w_{\xi_0}$. A derivative of a rational function has zero residue at each geometric pole, including poles of any multiplicity. On the other hand this rational function is (2) divided by $DQ^2$. In the coordinate $X-X_0$ take radii $\rho<1$ increasing to one, large enough to enclose all poles in the disk, and avoiding their radii. In a completed algebraic closure one can use radii in its value group. The coefficient of $(X-X_0)^{-1}$ in the resulting Laurent expansion is precisely the sum of those residues, by partial fractions. Its norm is at most $\rho$ times the Gauss norm at $\rho$. Translation by $X_0$ preserves the radius-one polynomial Gauss norm. Therefore both polynomial denominator norms tend to one, while the numerator norm is at most $|p|$. Passing to the limit contradicts the unit residue. This proves the assertion. Applying Smith normal form to an integral multiple of $H$ gives the integral left inverse.

In the application take $K$ to be the completion of the rational function field in $Z$ for its $p$-adic Gauss valuation; its residue field is $k(Z)$, where $k$ is the marked residue field. The endpoint variable $X$ in (2) remains independent of $Z$. If a polynomial matrix approximates $H$ entrywise with error in $p\mathcal O_K$, the same primitive-column assertion applies to that matrix. For a polynomial matrix this yields a left inverse already over the Gauss valuation ring inside the rational function field, before completion: perform Smith reduction in the discrete valuation ring $\mathcal O[Z]_{(p)}$, after clearing the one scalar power of $p$. Thus one can choose a polynomial matrix $B(Z)$ and a polynomial $V(Z)$ with integral coefficients, $\bar V\ne0$, such that
$$
                       B(Z)\widetilde H(Z)=V(Z) I_a
 \tag{3}
$$
for the approximating polynomial matrix $\widetilde H$. These polynomials can depend on $a,p,L$.

## The actual symbol on the first layer

Both total lower moments vanish, so some nonzero residue $j$ has $(a_j,b_j)\ne(0,0)$. Set
$$
 \kappa=\min_{j\ne0}\{v(a_j),v(b_j)\},\qquad
 y(t)=(\exp(\lambda t)-1)/\lambda,\qquad
 \vartheta(Z)=\log(1+\lambda Z)/\lambda .
$$
For $\omega_j$ the Teichmüller lift of $j\ne0$, put
$$
 w_{\omega_j}(Z)=
       \frac{a_j-\vartheta(Z)b_j}{p^\kappa(1+\lambda Z)}.
 \tag{4}
$$
We may take all $d=p-1$ endpoints. The weights are integral in the Gauss ring, and at least one is a unit because $\bar\vartheta(Z)=Z$. In particular the mass and first moment at the same endpoint are retained separately even if their reductions there are proportional as scalars. Let $H(Z)$ be the rectangular matrix above with weights (4).

For the genuine double-primitive functional $\nu(P)=\int I^2P(t)\,d\mu(t)$ define $c_n=\nu(y^n)$. In the [exact moment expansion, (4)](2026-12-10-the-finite-first-layer-hankel-pencil-and-recurring-large-minors-of-the-original-physical-ratio.md) its term for $\ell$ is
$$
 \frac{\int (A_\ell t+B_\ell)y(t)^{n+\ell+1}\,d\mu(t)}
      {n+\ell+1},\qquad
 \sum_{\ell\ge0}(A_\ell t+B_\ell)Z^\ell
                 =\frac{t-\vartheta(Z)}{1+\lambda Z}.
 \tag{5}
$$
All $A_\ell,B_\ell$ are integral, including at $\ell=1$. Their valuations grow at least $(\ell-1)\tau-\lfloor\log_p\ell\rfloor$ for $\ell\ge1$. Fix $a$ and $R=a+d$. Write $q=p^h$ and take $h\to\infty$ with $0\le n<(R+a)q$. The entries to be approximated now are $q c_n/p^\kappa$, without assuming that they are integral. The following reductions are all in the additive sense of an error belonging to $p\mathcal O$.

First truncate (5) at a fixed $J=J(p,a,\kappa)$ with error in $p\mathcal O$ after the indicated scaling, uniformly in $n$ for sufficiently large $h$. For $\ell\le q$ one has $v(n+\ell+1)\le h+\log_p(R+a+2)$, which together with the coefficient bound proves the assertion past a fixed $J$. For $\ell>q$ use $v(n+\ell+1)\le\log_p((R+a+2)\ell)$ and the same coefficient decay. Enlarge $J$ if necessary so that truncating the symbol $H(Z)$ at $Z^J$ also has Gauss error in $p\mathcal O_K$. This is possible because all its finitely many divisors $i+j+1$ are fixed.

For the finitely many $\ell\le J$ put $N=n+\ell+1$. If $q\nmid N$ and $v(N)\le h-\kappa-1$, the factor $q/(p^\kappa N)$ already has positive valuation. If $q\nmid N$ and $v(N)>h-\kappa-1$, the integer $N$ is divisible by an unbounded power of $p$. Uniformly on units, $y(t)^N$ can be replaced by $\omega_{\bar t}^{N}$ to precision higher than $\kappa+1$ for large $h$, since $y(t)\equiv t\bmod p$. Off the units the integrand is negligible to the same precision. The resulting integral is divisible by $p^\kappa$ by the definition of $a_j,b_j$. Since $v(q/N)\ge1$, this entire term again lies in $p\mathcal O$. This also covers exact positive first-layer depths when every endpoint quantity was initially divisible by $p$.

If $N=u q$, then $u$ ranges through a fixed finite set of positive integers. The same Teichmüller replacement to precision $\kappa+v(u)+1$ gives the entry
$$
  \frac{1}{u p^\kappa}
     \sum_{j\ne0}(A_\ell a_j+B_\ell b_j)\omega_j^u
              \pmod {p\mathcal O}.                                   \tag{6}
$$
Here $\omega_j^{q}=\omega_j$, since the endpoints come from the rational residue classes $\mathbf F_p$. The storage of the section coefficients in the unramified marked ring does not change this identity. Formula (6) is exactly the coefficient of degree $\ell$ of the $(I,J')$ block of $H(Z)$ for $u=I+J'+1$.

## Transfer of the integral inverse to growing actual minors

Order the rows of the $(Rq)$-by-$(a q)$ matrix $(q c_{i+j}/p^\kappa)$ by writing $i=I q+s$, and the columns by $j=J'q+q-1-t$, with $0\le s,t<q$, $0\le I<R$, $0\le J'<a$. In the ordinary band $t=s+\ell$ in (6) one has $u=I+J'+1$. For $q>J$ the only other band comes from wrapping across the end of this ordering. It is supported on at most $J$ terminal residue blocks of rows, so its rank over the coefficient field is bounded independently of $h$. With $S_q$ the nilpotent one-step shift in the indicated ordering and $\widetilde H$ the polynomial truncation through $J$, the matrix has the form
$$
              \widetilde H(S_q)+p\,E_q+C_q ,
 \tag{7}
$$
where $E_q$ is integral entrywise and $\operatorname{rank}C_q=O_{p,a,\kappa}(1)$. This assertion uses the complete set of original indices. The wraparound entries themselves can have denominators.

Multiply (7) on the left by the integral operator $B(S_q)$ of (3). The result is $V(S_q) I_a$ plus a multiple of $p$ with integral coefficients and a bounded-rank perturbation. To remove the latter, use a unimodular row operation putting all of its potentially nonzero rows into the first $\operatorname{rank}C_q$ rows, then discard those rows. Such a transformation exists even when its entries had denominators, by saturation of the left annihilator over a DVR. The remaining integral matrix has residual rank at least
$$
                     a q-a\,\operatorname{ord}_0(\bar V)
                            -O_{p,a,\kappa}(1).
$$
Indeed multiplication by $\bar V$ on $k[Z]/Z^q$ has cokernel of dimension $\min(q,\operatorname{ord}_0(\bar V))$. Left multiplication by an integral matrix cannot decrease the minimum valuation of all minors of a given size, by Cauchy–Binet. Consequently the original matrix in (7) has a minor of size $m_h=a q-O_{p,a,\kappa}(1)$ of valuation at most zero. For the unscaled $c_{i+j}$ its valuation is at most $(\kappa-h)m_h$.

On the integer grid, finite differences in both indices take $f(i+j)$, for $f(s)=\mathcal F(\exp(\lambda s)-1)/s^2$, to $\lambda^{i+j+2}c_{i+j}$. These differences are integral row and column operations on the full rectangle. The sum of the selected row and column indices plus $2m_h$ is at most $m_h^2+d q m_h+O_{p,a,\kappa}(m_h)$, by using the largest $m_h$ indices in $0,\ldots,Rq-1$ and in $0,\ldots,a q-1$. Write $E_m^{\rm an}$ for the minimum valuation of a nonzero $m$-minor on the entire analytic grid. This proves
$$
 E_{m_h}^{\rm an}\le \tau(1+d/a)m_h^2+
                            O_{p,L,a,\kappa}(m_h\log(2m_h)).           \tag{8}
$$
The analytic grid is integral because $\mathcal F$ is integral with a double zero and $(\exp(\lambda s)-1)/s$ is integral. Its determinantal minima are nondecreasing, by expansion of minors. Every true tail exponent is at most the corresponding analytic minimum by shifting the integer arguments to infinity through $p$-adically vanishing displacements. In the split case the omitted inner-ball term has valuation at least $L(r/\gcd(r,L))s-2v_p(s)-O_{p,L}(1)$ on these shifts, as in the original comparison.

Finally fix $A\ge1$. For each large $m$, choose $h$ so $Aq\le m<pAq$, and take $a=\lfloor m/q\rfloor+2$. Only finitely many $a$ occur while $m$ tends to infinity with $A$ fixed. Thus the witness in (8) has $m_h\ge m$ eventually and $m_h/m\le1+2/A$. Bound $v_{\mathfrak p}J_m(L)$ by $E_m^{\rm an}\le E_{m_h}^{\rm an}$, then let $A\to\infty$ to obtain (1).

For a fixed stride the original numerator ideals have support in a common finite set outside their fixed normalization set. On a finite subset of active places, (1) bounds the limsup of the sum of their local contributions by the sum of $\tau\log N\mathfrak p$ there. At native active places with the whole usual primary group infinite this sum has the asserted actual limits. A prime whose first level has no mass or first moment needs a deeper-disk argument. The result does not bound the total weighted size of the support as $L$ varies or settle infinitude of study primes.