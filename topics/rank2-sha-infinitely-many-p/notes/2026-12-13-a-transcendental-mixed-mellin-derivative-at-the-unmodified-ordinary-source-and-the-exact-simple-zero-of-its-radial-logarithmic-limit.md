# A transcendental mixed Mellin derivative at the unmodified ordinary source and the exact simple zero of its radial logarithmic limit

Keep the genuine conductor-ninety function $G$ on $E:y^2=x^3+225$, the formal parameter $t=-x/y$, the invariant additive parameter $z$ and the six-unit coordinate $s=x^{-3}$. Write $G=R(s)$ and use $\ell$ for the Mellin weight. Fix a sufficiently large ordinary $p$ and its marked connected Frobenius $a$. With an integral ordinary formal isomorphism $\iota:\widehat{\mathbf G}_m\to\widehat E$ over the completed unramified integers, put $z=\Omega_p\log(1+u)$, $\Omega_p$ a unit. The transform of an integral germ composed with $\iota$ defines its bounded Amice measure. Mellin transforms here integrate $\langle x\rangle^\ell$ over $\mathbf Z_p^\times$ in the trivial tame branch.

For a nonzero integer $n$ use the actual rational source
$$
          G_n(X)=\frac{t([n]X)}{n\,t(X)}G(X),\qquad G_1=G .
$$
Write $L(n,\ell)$ for its Mellin transform. Near $n=1$, $F(n,\ell)=nL(n,\ell)$ is analytic in both variables and $F(n,0)=0$. At the unmodified source one has
$$
       \partial_n\partial_\ell F(1,0)
       =-\frac6p\sum_{T\in(E[a]\setminus0)/\mu_6} H_t(s(T))
                        \ \notin\overline{\mathbf Q},\qquad
                  H_t=\int_0^X G\,d\log t .                             \tag{1}
$$
The primitive on the right is an analytic function of $s$ at zero. In particular the Hessian determinant of $F$ at $(1,0)$ is the negative square of the displayed nonzero mixed entry. If the native derivative $\partial_\ell L(1,0)$ vanishes, this two-variable function has an ordinary double point there. The native second derivative itself remains an independent diagonal entry.

On the residue disc of $n=0$ the first Mellin derivative has the integrated limit
$$
 \begin{split}
       \partial_\ell L(0,0)&=-H_1/p\notin\overline{\mathbf Q},\\
       v_p\big(\partial_\ell L(n,0)-\partial_\ell L(0,0)\big)
                         &\ge6v_p(n)\quad(0\ne n\in p\mathbf Z_p),     \tag{2}
 \end{split}
$$
where $H_1$ is the [first trace of $\int R(s)\,ds/s$](2026-12-13-the-radial-primitive-of-the-original-elliptic-function-has-a-transcendental-connected-trace-at-every-depth-and-an-exact-periodic-shell-law.md). The limiting source is the fixed additive germ $(z/t)G$, with $z/t=1+O(z^6)$. Each positive integer $n$ of sufficiently high $p$-divisibility gives an actual rational source $G_n$ with a simple Mellin zero at the original tame center.

## The second fixed primitive

On the quotient, $t^6=s/(1+225s)^3$ and
$$
                  dH_t=R(s)\left(\frac{ds}{6s}
                            -\frac{225\,ds}{2(1+225s)}\right).
$$
There are no extra poles in this differential. At $O$, $G(O)=0$. The values $G(V)$ are zero at all the nonzero two-torsion points and all the nonzero $\sqrt{-3}$-division points. For example summing $G$ over the two-division kernel distributes the old zeta values to $[2]P$: the old primitive character sums to zero on every fiber of this map on its residue labels. The analogous argument applies at $\sqrt{-3}$. The six units act transitively on the nonzero points in either kernel, and $G$ is invariant. This proves the asserted individual vanishings, eliminating the other poles of $d\log t$. The remaining poles are simple at the old primitive orbits. Writing $P$ for a translation label (pole at $-P$), the residue of the descended differential is $K_P=-r_P\partial\log t(P)$, one per six-unit orbit. Hence
$$
       H_t(s)=\sum_{P/\mu_6} K_P\log(1-x(P)^3s).
$$
The true trace at level $a$ is consequently $\sum_P K_P\log_p(\operatorname{Fr}(W_P)/W_P^p)$ with the same fixed old units as in the linked proof.

To establish its transcendence we verify a primitive coefficient of $K_P$. On the old set write $c(P)=r_P E_1^*(P)$. The divisors of $x,y$ and oddness of the two logarithmic derivatives give the exact formula
$$
 \partial\log t(P)=E_1^*(P)+\kappa E_1^*(\kappa P)-2E_1^*(2P),
                     \qquad \kappa=\sqrt{-3}.
$$
This also follows by summing $E_1^*$ over the $\kappa$- and $2$-kernels. The last two terms after multiplication by $r_P$ have respectively the old residue-character eigenvalue on the last three- and two-primary reduction kernels. It suffices to exhibit a primitive coefficient of $c$ with nontrivial eigenvalues different from the residue character on both.

Use $g_2=1+45\omega$, $g_3=1+90/\sqrt{-3}$, $g_5=1+36$ at level $90$, with $\omega=(-1+\sqrt{-3})/2$. On each of the first two order-three operators use a three-term projector to a nontrivial cubic eigenvalue different from that of the old residue character; on the fifth use a first difference. At $1/90$ on the dimensionless torus this gives eighteen terms of equal coefficient magnitudes. The shifts are sums of one choice from $\{0,\omega/2,\bar\omega/2\}$, one from $\{0,i/\sqrt3,-i/\sqrt3\}$ and one from $\{0,2/5\}$. Mixed CRT terms vanish. The seventeen nonempty shifts have distance at least $1/5$ before adding $1/90$, by the coordinate check in the linked radial theorem and complex conjugation. Four single shifts have distance at least $1/2$. For a centered representative of length $r\le1/\sqrt3$, the principal and antiholomorphic terms of the normalized zeta have combined magnitude $|1/r-r/A_{\mathcal O}|\le1/r$; the remaining terms are bounded by $10r^5/(1-r^6)$. If $17/90\le r\le3/10$ this gives a bound $<5.4$, and if $3/10<r\le1/\sqrt3$ it gives $<4.1$. For the four indicated single shifts after translation the bound is $<3$. The old central entry has magnitude $>89$, whereas the sum of all other upper bounds is $13(5.4)+4(3)<89$. Thus the simultaneous projection is nonzero and detects a primitive slot. The old Green Fourier nonvanishing and multiplicative tensor argument in the linked radial theorem now apply to $K_P$: the fixed denominator point $U$ is rational, and any constant in the archimedean logarithm row disappears on a nontrivial character. Applying $\operatorname{Fr}-p$ and the $p$-adic logarithm independence with $1$ proves the transcendence asserted in (1).

## A unit-supported inverse moment with its constant determined

Let $J$ be either $H=\int R(s)\,ds/s$ or $H_t$. Its pullback to $u$ converges on the open unit disc, has constant zero, and $\mathscr D J$, $\mathscr D=(1+u)d/du$, is a bounded transform: for $H$ it is $6\Omega_pG/t$, and for $H_t$ it is $\Omega_pG\,\partial\log t$, integral since $G$ vanishes to order at least six. If $\nu_J$ is that bounded measure, then
$$
 \int_{\mathbf Z_p^\times}x^{-1}\,d\nu_J
       =-\frac1p\sum_{T\in E[a]}J(s(T)).                               \tag{3}
$$
Indeed subtract from the analytic pullback of $J$ its average under the $p$ multiplicative translates of $1+u$ by $\mu_p$. This is the projection away from $p\mathbf Z_p$ at the transform level. Differentiating gives the transform of the unit-supported part of $\nu_J$. The bounded measure $1_{\mathbf Z_p^\times}x^{-1}\nu_J$ has exactly the same differentiated transform. Their difference before differentiation is constant; both transforms are killed by averaging over $\mu_p$, which forces this constant to be zero. Evaluation at $u=0$ proves (3) without an assumption that the original logarithmic primitive was bounded.

## The two scale discs

Let $\nu=\nu_H$ and let $\lambda$ be the bounded measure of $t\circ\iota$. Then $\int1\,d\lambda=0$ and $\int y\,d\lambda=\Omega_p$. For nonzero positive integers $n$ the measure of $G_n$ is $(6n\Omega_p)^{-1}$ times the additive convolution of $\nu$ with the pushforward of $\lambda$ under $y\mapsto ny$. In the disc $n\equiv1\bmod p$ this gives
$$
 F(n,\ell)=\frac1{6\Omega_p}\iint_{x+y\in\mathbf Z_p^\times}
      \langle x+y\rangle^\ell
       \left(1+\frac{(n-1)y}{x+y}\right)^\ell\,d\nu(x)d\lambda(y).
$$
The binomial expansion converges locally analytically in the two variables. At $\ell=0$ the result is independent of $n$ and equals the unit mass of $G$, zero by $G(0)=0$ and its original connected distribution law. The mixed derivative at $(1,0)$ integrates $y/(x+y)$ in this formula. The product of the transforms of $\nu$ and $y\,d\lambda$, divided by $6\Omega_p$, is precisely $\mathscr D H_t$. Equation (3) proves (1) with its normalization.

For $n\in p\mathbf Z_p$ the unit condition is $x\in\mathbf Z_p^\times$, and $\langle x+ny\rangle=\langle x\rangle(1+ny/x)$. Since $\lambda$ has mass zero, division by $n$ extends analytically to zero. Its value is
$$
          L(0,\ell)=\frac{\ell}{6}
                 \int_{\mathbf Z_p^\times}\langle x\rangle^\ell x^{-1}\,d\nu.
$$
Equivalently multiplication of the transform of $\nu$ by $\log(1+u)/6$ differentiates locally analytic test functions and gives $(z/t)G$. Applying (3) proves the limit in (2). For its first-derivative error, expand $\log(1+ny/x)/n$. The coefficient for order $j$ acquires $\int y^j\,d\lambda=\Omega_p^j\partial^jt(0)$. It vanishes unless $j\equiv1\bmod6$ because $t$ has six-unit weight one. All moments are integral. The first possible error is $j=7$; for sufficiently large $p$ and all $j\ge7$, $(j-1)v_p(n)-v_p(j)\ge6v_p(n)$. This proves the claimed precision and the simple zeros at sufficiently high nonzero rational scales. Neither limiting operation changes the parameter value $n=1$ of the original row.
