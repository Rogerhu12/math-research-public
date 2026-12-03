# All precisions of the original anticyclotomic quadratic Robert product and the exact signed slope

Use the same notation, fixed two rows, exceptional set of primes, Tate line and coherent twist basis as [R62](R62-the-first-ordinary-theta-digit-and-a-local-quadratic-robert-kummer-product.md). Take an arbitrary good ordinary split study prime outside that set. Let $J_h/K$ be the actual degree-$p^h$ anticyclotomic layer and $L_m=K(\mathfrak f_dp^m)$. In this note $m=h+1$, $h\ge1$, $N=p^h$, and $Q_m=P_{\pi,m}+P_{\bar\pi,m}$ is the original CRT point of [#16 R28](../../Astra-2Sha-a091f83b-20261203/results/R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md) after its displayed (5), with its prescribed tame denominator. For $u,v\in(\mathbf Z/p^m)^\times$ put
$$
 j(u,v)=\frac{\log_p\langle u/v\rangle}{\log_p(1+p)}
                          \pmod{p^h}.
$$
This is well defined. In $\mathbf Z/p^h$ the two is invertible and the polynomial $\binom{j+2}{2}$ is independent of all lifts. Define
$$
 D^{\mathrm{ac}}_{d,p,h}
 =\prod_{u,v\in(\mathbf Z/p^m)^\times}
    R_d([u]P_{\pi,m}+[v]P_{\bar\pi,m})^{
                         v^{-1}\binom{j(u,v)+2}{2}}
          \quad\text{in }L_m^\times/(L_m^\times)^{p^h}.          \tag{1}
$$
In contrast to a residue digit, the inverse in (1) is the **full** $v^{-1}\bmod p^h$. The kernel-norm twist signs at one Gaussian prime cancel on this full two-prime diagonal, as in #16 R28.

For every $w\mid\mathfrak p^*$ one has
$$
 D^{\mathrm{ac}}_{d,p,h}\in(L_{m,w}^\times)^{p^h}
       \quad\Longleftrightarrow\quad
 h\le 2v_p(K_\theta'(0)),                                       \tag{2}
$$
where membership on the left means the trivial local class, and $v_p(0)=+\infty$. Thus some $h$ detects a non-power if and only if the original signed slope is nonzero. When detection occurs its first depth is $2v_p(K_\theta'(0))+1$, an odd integer, and R49 implies finiteness of the ordinary primary group. This includes all positive valuations of the slope. At depth one R62 gives the stronger vanishing of the entire usual primary group when its residual criterion holds.

## The one base class and the full diagonal ray trace

Let $Y=[\gamma^-]-1$ for the generator of R62, and let
$$
 Z=\operatorname{loc}_{\mathfrak p^*}Z_d^R\big|_{D_\infty}
$$
in the ordinary anticyclotomic local Iwasawa group. The symbol denotes the specialization of the full original class in the anticyclotomic tower. The local group uses all primes of the layer over $\mathfrak p^*$. In these ray coordinates the principal inertia at $\mathfrak p^*$ maps onto $\Gamma^-$ via $\langle u/v\rangle$ on its second factor, so there is one prime over $\mathfrak p^*$ at each anticyclotomic layer. Its degree is $p^h$ at $J_h$. The exact integral Coleman comparison and specialization in R62 give $Z\in Y^2H^1_{\rm Iw,loc}$. Indeed its image after extension to $W$ is $Y^2$-divisible by R62(4),(5), and extension $\mathbf Z_p\to W$ is faithfully flat. The same isomorphism and faithful scalar extension show that multiplication by $Y^2$ on this local module is injective. Define the coherent class
$$
       B^{\rm ac}_{d,p}=(Z/Y^2)|_{Y=0}
                               \in H^1(K_{\mathfrak p^*},T).
$$
This is a free rank-one $\mathbf Z_p$ lattice, by the integral local comparison at augmentation in R62 (or the raw local lattice calculation of #16 R44). The base Coleman isomorphism after extension of coefficients has
$$
       3\operatorname{Col}_0 B^{\rm ac}_{d,p}
                         =U(0)\,K_\theta'(0)^2,                  \tag{3}
$$
where $U$ is the exact unit of R62(5). The generator inversion in R62(4) takes $Y$ to $-Y/(1+Y)$, whose square divided by $Y^2$ is one at augmentation. Thus (3) preserves the scalar and gives the exact lattice divisibility
$\operatorname{ord}_p(B^{\rm ac}_{d,p})=2v_p(K_\theta'(0))$.

We use the finite-difference identity of [#16 R44, first section](../../Astra-2Sha-a091f83b-20261203/results/R44-the-all-depth-ordinary-product-and-exact-canonical-lift-ramification.md) on the anticyclotomic line itself. In $(\mathbf Z/N)[\gamma]/(\gamma^N-1)$ put $W_h=\sum_{j=0}^{N-1}\binom{j+2}{2}\gamma^j$. Then $Y^2W_h=\sum_{j=0}^{N-1}\gamma^j$ since the backward second difference is the constant one, also across the endpoints by periodicity modulo $N$. At $J_h$ reduce the finite-layer specialization of $Z/Y^2$ modulo $p^h$. Its corestriction to the base is the reduction of $B^{\rm ac}_{d,p}$ by Iwasawa compatibility. The group-ring norm on it is this corestriction followed by restriction. Therefore $W_h$ applied to the finite-layer specialization of $Z$ is exactly the restriction of $B^{\rm ac}_{d,p}\bmod p^h$.

It remains to identify that exact class in the actual ray frame. The defining expression for the finite-layer global class in #16 R28 before (6) is
$$
   |G_d|^{-1}\operatorname{cor}_{L_m/J_h}
           \bigl(\partial R_d(Q_m)\otimes t_h^*\bigr).
$$
The layer $m=h+1$ suffices to contain $J_h$ and to trivialize the twist modulo $p^h$. Under restriction to $L_m$, corestriction and the $j$-th anticyclotomic translate become the orbit sum over all elements whose image in $\operatorname{Gal}(J_h/K)$ has exponent $j$. The full ray group is $G_d\times(\mathbf Z/p^m)^{\times 2}$, with this exponent $j(u,v)$. A tame marking element $g$ acts on the rational function by exponent $\chi_d(g)$ and on $t_h^*$ by $\chi_d(g)v^{-1}$ after including the two torsion coordinates. Multiplication kills the two quadratic signs, and summing $g$ cancels $|G_d|^{-1}$. The remaining torsion action is precisely the input in (1). Consequently the class of (1) tensored with $t_h^*$ is the restriction of the one base class $B^{\rm ac}_{d,p}\bmod p^h$ to $L_{m,w}$. All corestrictions in this calculation are on cohomology, so no division by a wild degree occurs.

The $H^2$ vanishing in R62 shows $H^1(K_{\mathfrak p^*},T)/p^h\simeq H^1(K_{\mathfrak p^*},T/p^h)$. Restriction from the latter group to $L_{m,w}$ is injective for each $w$. Indeed the extension is abelian and trivializes both $T/p^h$ and $\mu_{p^h}$. The unramified local Tate character on $T$ has Frobenius $\eta$ with $\eta-1$ invertible, by R62 or #16 R44. A lift of Frobenius gives a central element of this finite Galois quotient which acts by that scalar on $T/p^h$. The standard central-scalar cocycle calculation annihilates the inflation–restriction kernel. Kummer theory, (3), and invertibility of the twist basis now prove (2).

The local class $B^{\rm ac}_{d,p}$ here uses $j(u,v)=\ell_p(u)-\ell_p(v)$ in the original full two-prime product. The base class of #16 R44 is obtained by dividing on the single formal-prime axis; it has its own canonical-lift and ramification formulas. No equality between the two base classes is used. Formula (2) supplies the exact all-precision realization of the original signed test. The simultaneous non-power at a suitable depth for at least one row at infinitely many study primes is still open.
