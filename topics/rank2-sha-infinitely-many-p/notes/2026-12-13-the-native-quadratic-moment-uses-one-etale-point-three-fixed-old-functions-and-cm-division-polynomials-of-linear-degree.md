# The native quadratic moment uses one étale point, three fixed old functions and CM division polynomials of linear degree

Let $A:y^2=x^3+225$ have complex multiplication by $\mathcal O_K$, where $K=\mathbf Q(\sqrt{-3})$. Keep the old primitive conductor-$90$ points $\mathcal U$, residues $r_U$, elliptic function $G$, finite character $t$, and marked ordinary prime $p=\pi\lambda$, $\lambda=\bar\pi$, of the [opposite point formula](2026-12-13-every-additive-residue-of-the-native-amice-measure-is-an-opposite-point-value-and-one-integral-two-variable-family-contains-the-original-mellin-axis.md). In particular $G(O)=0$. All reductions are at $\pi$ for sufficiently large $p$. Write $g$ for $\overline G$, $V=[\lambda]$ on the reduced curve $E$, $VT_2=T_1$ for the specified opposite generators, and $T=[p]T_2=[\pi]T_1$. The invariant derivative $D$ is dual to $dx/(2y)$. Bars on algebraic integers inside $Q_p(\bar a)$ designate complex conjugation followed by the study embedding.

We compute the residual section in the [first étale layer expression for the true second moment](2026-12-13-the-actual-second-moment-modulo-the-study-prime-descends-to-the-first-etale-layer-and-three-traces-with-fixed-old-pole-bounds.md). The [fixed old trace construction](2026-12-13-a-single-integral-opposite-division-trace-of-fixed-multiplicative-degree-recovers-every-digit-of-the-original-ordinary-moment.md) already supplies the low-degree elliptic functions using old values of $E_1^*$. The new inputs here are the simultaneous carry and CM division correction, the linear bound for its division degree, and the resulting formula for the logarithmic moment of the original marked measure.

## An unshifted additive coordinate

Put $b=D\log\overline B_\pi$ for the original quotient $B_\pi=\Psi_\pi/\Psi_\lambda$, reducing after removing a vertical constant. Its divisor before differentiation reduces to $p[O]-\sum_{S\in\ker V}[S]$. Thus $b$ has one simple pole at every member of $\ker V$, all of residue $-1$. Translation by $T$ adds a constant $c_T$, which is nonzero since otherwise $b$ would descend to a function with a single simple pole on the elliptic quotient. Set
$$
             A=b/c_T,\qquad \kappa=-\lambda/c_T \pmod\pi,\qquad
             c=t(\lambda)/\lambda \pmod\pi .
$$
These scalars require only the first layer. The function satisfies $A(X+T)=A(X)+1$. For each $\epsilon\in\mu_6$, $A([\epsilon]X)=\epsilon^{-1}A(X)$, since $B_\pi([\epsilon]X)/B_\pi(X)$ has trivial divisor. Here $\epsilon^{-1}$ at the study embedding is precisely the action of $\epsilon$ on the étale axis.

In characteristic zero the invariant logarithmic derivative is
$$
       D\log B_\pi(X)=\pi E_1^*(\pi X)-\lambda E_1^*(\lambda X).
$$
For an isogeny $[a]$ prime to $p$, the normalized division function with divisor $\sum_{S\in A[a]}[S]-Na[O]$ satisfies
$$
             D\log\Psi_a(X)=aE_1^*(aX)-Na E_1^*(X).
$$
Indeed the right side is elliptic, has the prescribed logarithmic principal parts, and is odd, so its difference from the logarithmic derivative is a zero constant. The divisor is principal since its kernel sum is zero: when $2\mid Na$, the inertness of $2$ in $K$ gives the entire $A[2]$ in the kernel. Normalizing $\Psi_a$ by any nonzero scalar has no effect. Substitution gives, on reduction,
$$
       A([a]X)-\bar a A(X)=(\kappa/a)(D\log\Psi_a)(VX).             \tag{1}
$$
The term suppressed in (1) was $(\pi/a)(D\log\Psi_a)([\pi]X)/c_T$. Its reduction is zero at the generic point: the prime-to-$p$ division function can be scaled to have nonzero rational reduction, its logarithmic derivative is integral there, and $[\pi]$ is dominant on the special fiber. Thus (1) is an identity of rational functions, including for arguments whose characteristic-zero lifts are not prescribed.

For $u\in\mathbf F_p^\times$ let $[u]_2$ be its Teichmüller representative modulo $p^2$ and $\delta_u=A([[u]_2]T_2)/u-A(T_2)$. Choose any $a\in\mathcal O_K$ prime to $p$ acting by $u$ on $T_1$, equivalently $\bar a\equiv u\bmod\pi$. The action on $T_2$ is the image of $\bar a$ modulo $p^2$ in the study copy of $\mathbf Z_p$. Since $[u]_2\equiv\bar a^p\bmod p^2$, the translation needed to get $[[u]_2]T_2$ from $[a]T_2$ is $[(\bar a^p-\bar a)/p]T$. Using (1) and dividing by $u$ gives
$$
  \boxed{\displaystyle
     \delta_u=Q_p(\bar a)+\frac{\kappa}{Na}(D\log\Psi_a)(T_1)
                     \pmod\pi,\qquad Q_p(x)=\frac{x^{p-1}-1}{p}.}   \tag{2}
$$
Both terms exist throughout the formula since $a$ is a unit at the two marks and $T_1$ has order $p$. Formula (2) is independent of the lift. In particular $a=u$ gives the ordinary integer Fermat quotient and $u^{-2}D\log\Psi_u$. Every $u$ can instead be lifted with $Na\ll p$: choose a representative in a centered fundamental parallelogram modulo $\lambda$. Its complex absolute value is $O(\sqrt p)$. If $\pi\mid a$, add $\lambda$ once, which preserves the class and makes it a $\pi$-unit. Thus one true first-layer point and division functions of degree $O(p)$ suffice for all the labels. For a uniform statement on degrees, each $\Psi_a$ has pole degree $Na-1$ and $D\log\Psi_a$ has pole degree at most $Na$. For $a$ a unit the derivative is zero.

## The first traces are reductions of fixed old functions

Define in characteristic zero for $0\le l\le5$
$$
      G_l(Z)=\sum_{U\in\mathcal U} r_U E_1^*(-U)^l E_1^*(Z+U).
$$
The residue sum vanishes by six-unit symmetry unless $l=1$, in which case it is $-G(O)=0$. These functions are elliptic with fixed simple principal parts, and $G_l([\epsilon]Z)=\epsilon^{-l}G_l(Z)$. They are defined over a fixed old field: the algebraic completed zeta values at the old points belong to such a field, the nontrivial character for $1\le l\le5$ determines the additive constant, and $G_0=G$. Discard finitely many primes of old denominators. Set
$$
 F_l(VZ)=\sum_{S\in\ker V} A(Z+S)^l g(Z+S).
$$
We claim the exact identification
$$
                       F_l=c^{-1}\kappa^l\overline G_l
                              \qquad(0\le l\le5).                     \tag{3}
$$
The old trace distribution proves this when $l=0$. At the old pole $-U$ of $g$, reduction of the formula for $D\log B_\pi$ gives $A(-U)=\kappa E_1^*(-VU)$: the completed zeta values of the old prime-to-$p$ torsion points run over a fixed finite set of integral values. The residue of the descended $l$-trace at $-VU$ is thus the residue of the $0$-trace there times $\kappa^lE_1^*(-VU)^l$. The old marks map bijectively under $V$.

The only other possible pole occurs at $O$. Write $H_j(Z)=\sum_{k\bmod p} k^j g(Z+kT)$, holomorphic near $O$. For $1\le j\le5$, $H_j([\epsilon]Z)=\epsilon^{-j}H_j(Z)$ by relabeling the kernel, so the order at $O$ is at least $6-j$. For $j=0$ it is at least six since $H_0=c^{-1}g\circ V$, with $G(O)=0$ and trivial six-unit type. Expanding
$$
        F_l(VZ)=\sum_{j=0}^l {l\choose j} A(Z)^{l-j}H_j(Z)
$$
shows vanishing to order at least $6-l$ there. Thus the only poles are the simple old ones just computed. For $1\le l\le5$ the nontrivial six-unit character of both sides eliminates any additive constant. This proves (3).

## Recovering the original logarithmic moment

Write $L_r=\int_{\mathbf Z_p^\times}\log_{1+p}(\langle x\rangle)^r\,d\nu_G(x)$, where the integrand is the $r$th power of the logarithm. Use one representative per six-unit orbit; $\delta_u$ is constant on each orbit. With the mark and $c$ above define
$$
  C_r=6c\sum_{u\in\mathbf F_p^\times/\mu_6}
     \sum_{l=0}^r {r\choose l}(-\delta_u)^{r-l}
                       (\kappa/u)^l\overline G_l([u]T_1).
$$
For $0\le r\le5$ this equals $\sum_{j=0}^r {r\choose j}A(T_2)^{r-j}\overline L_j$. Indeed the label $[u]_2(1+p)^k$ corresponds to $[[u]_2]T_2+ukT$, where $k\bmod p$ is its native logarithm. Adding $A(T_2)$ to $k$ gives $A([[u]_2]T_2+ukT)/u-\delta_u$. Expand, sum over $k$, and substitute (3). The native measure supplies the factor $c^2$ at layer two, and (3) removes precisely one factor $c$. Each inner expression is six-unit invariant. Since $L_0=L_1=0$, the actual test is
$$
 \boxed{\displaystyle
 \overline L_2=6c\sum_{u\in\mathbf F_p^\times/\mu_6}
       \left[
        (\kappa/u)^2\overline G_2([u]T_1)
       -2\delta_u(\kappa/u)\overline G_1([u]T_1)
       +\delta_u^2 g([u]T_1)
       \right].}                                                    \tag{4}
$$
After a vanishing in (4), $C_3=\overline L_3$, and the same triangular identity detects the first surviving residual moment through degree five. A nonzero value in (4) suffices for finiteness of the entire original usual primary at that prime. The argument gives no lower bound for the occurrence of such a value as $p$ varies.
