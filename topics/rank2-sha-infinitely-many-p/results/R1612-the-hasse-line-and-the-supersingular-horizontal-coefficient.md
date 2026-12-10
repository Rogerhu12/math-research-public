# R1612 — The Hasse line and the supersingular horizontal coefficient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-conjugate-hasse-line-and-a-fixed-pole-set-for-the-supersingular-horizontal-coefficient.md)。以下保留全部证明正文。

# The conjugate Hasse line and a fixed pole set for the supersingular horizontal coefficient

Keep the fixed compact old Shimura curve $X$, maximal-order CM point $x$, Néron differential $\omega_C$ and projected map $\phi:X\to C=E_{225}$ with $\phi(x)=O$ from [the ordinary Kummer calculation](../notes/2026-12-10-two-global-kummer-functions-and-the-ordinary-horizontal-coefficient-on-the-original-shimura-curve.md). We now work at a sufficiently large **inert** prime, over an algebraic closure $k$ of its residue field. At this prime both the marked one-dimensional quaternionic factor and $C$ are supersingular. Write $T$ for the fixed rational parameter at $x$ in the [horizontal residue formula](../notes/2026-12-10-one-horizontal-residue-in-an-algebraic-parameter-for-all-primes-on-the-original-heegner-curve.md). There $Z=T+O(T^2)$ is the horizontal period coordinate, $G=\log_C\phi$ has order seven, and
$$
             H_{p+2}\equiv[T^{p-1}]\,G\,\frac{Z'}{Z^3}\pmod p.
                                                                    \tag{1}
$$
We give a global rational differential on the original $X_k$ whose Cartier value at $x$ is a nonzero scalar times (1). It can be chosen with poles in a fixed finite set independent of $p$, with bounded orders except possibly at one fixed auxiliary point, where the bound is $O_X(p)$.

## The global Hasse differential

Choose a fixed rational generator $g$ of the Hodge line on $X$, regular and nonzero at $x$. For the split quaternionic idempotent in characteristic $p$ put
$$
        H=\mathrm{Ha}/g^{p-1},\qquad \Omega=\mathrm{KS}(g^2),
$$
using the same polarization for the Hasse invariant and Kodaira–Spencer. A fixed scalar change of the polarization can be absorbed in the definition of $\Omega$; use the Serre–Tate normalization. On the first Igusa curve over the ordinary locus the framed Hodge differential is $a=g H^{1/(p-1)}$. The rational differential $\eta=\mathrm{KS}(a^2)$ is $d\log u$ for the universal first marked Kummer extension, as proved in the ordinary calculation. Therefore $\operatorname{Cart}(\eta)=\eta$. The quotient of $\Omega/H^2$ by $\eta$ is $(H^{-2/(p-1)})^p$. Cartier semilinearity gives on the fixed base
$$
                         \operatorname{Cart}(\Omega/H^2)=\Omega.      \tag{2}
$$
This calculation on the dense ordinary locus gives an equality of rational differentials, including at supersingular points. The prime-to-$p$ separable Igusa pullback is injective on differentials and commutes with Cartier.

We explain why $\Omega/H^2$ computes the correct inverse horizontal period at the supersingular marking. On the rank-two de Rham bundle let $g^\vee$ be the class in the quotient by the Hodge line pairing to one with $g$. The image $s$ of $(g^\vee)^{(p)}$ under the de Rham Frobenius is horizontal. The conjugate filtration identifies the Frobenius pullback of this quotient with the image line, so $s(x)\ne0$. The adjunction of Frobenius and Verschiebung under the polarization gives $\langle g,s\rangle=H$: indeed $V^*g=H g^{(p)}$. At a supersingular point the conjugate line is the Hodge line, since this pairing is zero there. These identifications also follow from the [Hodge and conjugate filtrations for a Barsotti–Tate group](https://stephane-bijakowski.perso.math.cnrs.fr/dual.pdf#page=3). The quasilocal factor here has height two and dimension one.

In characteristic zero write the moving Hodge generator in the two horizontal axes as $g=Y_0e_0+Y_1e_1$, with $e_0$ spanning the initial Hodge line, and $Z=Y_1/Y_0$ in the specified normalization. The bases have unit determinant after the fixed exclusions. Reduction of the horizontal lift $e_0$ through degree $p-1$ is a nonzero constant times $s$: they have the same initial value after scaling and solve the same regular first order system through degrees for which $1,\ldots,p-1$ are units. Hence $Y_1$ to that order is proportional to $H$. Moreover $\Omega=\langle g,\nabla g\rangle$ is a nonzero constant times $Y_0\,dY_1-Y_1\,dY_0$. It follows that the Laurent coefficients of $d(1/Z)$, in the range below degree $p-3$, agree with those of a nonzero constant multiple of $\Omega/H^2$. The loss of three comes from comparing two inverse squares of order-one zeros that agree modulo $T^p$. This only uses integral coefficients in that range. In particular $H$ has a simple zero at $x$. The same first-order Kodaira–Spencer argument works at every supersingular point with a local nonvanishing Hodge frame, by taking the horizontal initial Hodge line there.

## Rational primitives and the marked coefficient

The separating parameter $T$ gives $\Omega=f\,dT$. Equations (2) and $\operatorname{Cart}(T^{p-1}dT)=dT$ give
$$
        D=\Omega/H^2-f^p T^{p-1}dT,\qquad \operatorname{Cart}(D)=0.
$$
The kernel of Cartier on rational differentials of a smooth curve over the perfect field $k$ is the space of exact differentials. Thus $dB=D$ for a rational function $B$ on $X_k$. At $x$ the correction to $\Omega/H^2$ starts in degree $p-1$. Normalize $B$ by the nonzero scalar in the preceding comparison and by adding a $p$-th power so it has the same simple polar term and constant as $1/Z$ at $x$. We also scale $D$ by that scalar when writing $dB=D$ below. With this normalization $B$ equals $1/Z$ through all Laurent coefficients needed in (1): integration of the difference of their derivatives only divides by nonzero integers of absolute value below $p$ here. The choice of a global primitive with no other negative terms at $x$ is justified by the pole construction below.

On the fixed target choose a fixed point $Q\ne O$ and an algebraic parameter $w$ there. There is a rational function $v$ with sole principal part a nonzero scalar times $w^{-p}$ at $Q$ and $dv=\omega_C$, $v(O)=0$. Indeed the residue obstruction to the principal part $w^{-p}$ is $\mathrm{Res}_Q(w^{-p}\omega_C)=0$ since $\operatorname{Cart}(\omega_C)=0$ on the supersingular elliptic curve. The genus-one principal-parts criterion gives the function. Its derivative is holomorphic and nonzero: a $p$-th power would require a rational function with a solitary simple pole on a genus-one curve. Scale and subtract the constant at $O$. For an algebraic uniformizer on $C$ at $O$, $v$ agrees with the reduction of the elliptic logarithm through degree $p-1$, by differentiating and comparing constants. Since $\operatorname{ord}_x\phi^*w_O=7$ for a uniformizer $w_O$ at $O$, the reduction $V=v\circ\phi$ computes $G$ through degree $p+2$. Denominators in the target logarithm through that source degree only involve integers at most $\lfloor(p+2)/7\rfloor$.

Put
$$
                    \Theta=\operatorname{Cart}(V B\,dB),\qquad
                    \Gamma=\operatorname{Cart}(V\,dB).
$$
Here the second form is used only to adjust poles. The integrand defining $\Theta$ is regular at $x$ since $V$ has order seven and $B$ a simple pole. By $Z'/Z^3\,dT=-(1/Z)\,d(1/Z)$ and the local Cartier coefficient rule,
$$
                 \Theta_x(\partial/\partial T)^p=-H_{p+2}.           \tag{3}
$$
The scalings of $v$ and $B$ above realize the displayed normalization; for the unit criterion any of their nonzero residual scalings works. The two comparisons are sufficient through the coefficient in (3). The issue of reducing the full infinite horizontal solution does not enter it.

## Removing all moving poles

Let $g_X$ denote the genus. Away from a fixed finite support (the divisors of $g,T,dT,\Omega$, and any chosen auxiliary points) the poles of $D$ are double poles at supersingular points. There are $O_X(p)$ of these: the divisor of the Hasse section has degree $(p-1)\deg\omega_X^{\rm Hdg}$, and its zeros are simple as above. At the fixed support the pole orders of $D$ are $O_X(p)$ from its formula. In particular its total pole degree is $O_X(p)$.

We record the pole control on a rational primitive. At a pole of order $d$ of an exact differential a local Laurent primitive has a representative of pole order at most $d-1$, obtained by omitting all polar terms whose exponents are multiples of $p$. At regular points its polar terms can all be dropped. The discarded terms are $p$-th powers. Start with any global primitive and choose the principal parts of a single rational $h$ agreeing with their $p$-th roots at all these finitely many points (including any poles of the initial primitive away from $D$). Allow a further pole of order $2g_X+1$ at a fixed auxiliary point $Q_0\ne x$. This is possible by Riemann–Roch, since $H^1(\mathcal O((2g_X+1)Q_0))=0$. At $Q_0$ this means matching the high terms modulo allowed pole order $2g_X+1$. After subtracting $h^p$, the primitive $B$ has the asserted simple poles at all moving supersingular points and total pole degree $O_X(p)$, with all higher poles in fixed support. Set the constant at $x$ last. This argument also applies on any fixed normal extension used for the marking.

Before Cartier, both $VB\,dB$ and $V\,dB$ have pole degree $O_X(p)$ because $\deg(v)=p$ and $\phi$ is fixed. Away from the fixed support, enlarge which by $\phi^{-1}Q$ and the zeros of the fixed $\nu=\phi^*\omega_C$, write at a moving supersingular point in a uniformizer $z$
$$
       B=c/z+c_0+O(z),\qquad V=v_0+v_1 z+v_2 z^2+O(z^3)
                    \quad(c v_1\ne0).
$$
The two integrands have respective pole orders at most three and two. Their Cartier outputs have at most a simple pole, since a pole of order $d$ gives pole order at most $1+\lfloor(d-1)/p\rfloor$ under Cartier. The residue of $V\,dB$ is $-cv_1\ne0$, so $\Gamma$ has nonzero residue at every such point. Replacing $B$ by $B+h^p$ changes $\Theta$ to $\Theta+h\,\Gamma$ and preserves $dB$. Choose the value of $h$ at each of these points to be $-\mathrm{Res}(\Theta)/\mathrm{Res}(\Gamma)$, and set $h(x)=0$. These $O_X(p)$ conditions can be met by a rational function whose only permitted pole is at a fixed auxiliary point $Q_1\ne x$ of order at most the number of conditions plus $2g_X$. The new $\Theta$ therefore has no moving poles. The normalization at $x$ and (3) stay valid. At the originally fixed support the orders of $\Theta,\Gamma$ before this last adjustment were $O_X(1)$ after Cartier. Hence all final orders are bounded independently of $p$ except at $Q_1$, where the bound is $O_X(p)$.

This construction returns the supersingular member of the horizontal test to a rational Cartier form on the same fixed Shimura curve, with controlled global poles. The pole order allowed at $Q_1$ and the rational primitives vary with $p$. A uniform height estimate, or nonzero value at the marked CM point for infinitely many $p$, does not follow from fixing the pole support.