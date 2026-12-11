# R2034 — The fixed square of the two directed Selmer coefficients and the full wild companion norm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-fixed-square-of-the-two-directed-selmer-coefficients-and-the-full-wild-companion-norm.md)。以下保留全部证明正文。

# The fixed square of the two directed Selmer coefficients and the full wild companion norm

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and write $E_d:y^2=x^3+d$. Use the four fixed curves
$$
       A=E_{225},\qquad B=E_{2025},\qquad C=E_{25},\qquad R=E_{5625}.
$$
Take a sufficiently large inert prime $p$, the common arithmetic anticyclotomic group $\Gamma$, a generator $\gamma$, $T=\gamma-1$, and $Z=\delta T/(2+T)$. For the angular period choose the generator and Artin marking of [the corrected definite and unary comparison](../notes/2026-12-10-a-fixed-rational-scalar-in-the-complete-convolution-of-the-original-quaternionic-and-theta-rows.md). Changing generator on all rows pulls the identities back under the same automorphism.

Write $\iota\gamma=\gamma^{-1}$, keeping coefficients fixed. Write $\sigma$ for conjugation on $\mathcal O=\mathcal O_{K_p}$ at fixed $\gamma$, and $^{\dagger}=\sigma\iota$. In particular $\iota Z=-Z$, $\sigma Z=-Z$, and $Z^\dagger=Z$. The genuine normalized arithmetic unary quotient is $F_0=D_{225}/D_{R_0}$, with $R_0=a_{5625}/a_{5625}(0)$ the section on the degree-ninety line. The original integral quotient $F=D_{225}/D_{\rm frame}$ satisfies $F=U F_0$, $U(0)=1$, $F(0)=0$. Its derivative in $Z$ is therefore $F'_{0,Z}(0)$. All point quotients below use the actual marked maps to $B$ and their fixed old factors.

Let $\Theta$ be the integral quotient of [the two wild companion systems](../notes/2026-12-11-the-integral-wild-companion-quotient-and-its-exact-norm-at-every-odd-layer.md), in the arithmetic Galois action of that calculation. There is one algebraic constant $b_*\ne0$, fixed independently of the study prime, with
$$
   c(p)^2=b_*\,s_{\rm nat}(p)^2 .                                    \tag{1}
$$
Here $c(p)$ is the coefficient of [the actual oriented auxiliary point rows](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md) and $s_{\rm nat}(p)$ is the coefficient of [the original integral single-theta endomorphism](../notes/2026-12-11-an-integral-single-theta-annihilator-and-the-two-rational-mordell-weil-directions-in-the-complementary-signed-lattice.md). The embeddings of fixed algebraic constants are the ones in the CM period formulas. There is no choice of a new unit on the right at each prime. The formula includes the case in which both coefficients vanish.

We give the full-series equality yielding (1). Fix the complex CM types so that the arithmetic Hecke character $\psi_D$ of $D$ has $\psi_D^c=\bar\psi_D$, and $L(\psi_D,1)=L(D/\mathbf Q,1)$. Keep the complex normalization $d_2$ in equation (3) of the corrected unary comparison, namely
$$
        L(\bar\psi_A\eta,1)
             =d_2 F_0(\eta)^2 L(\bar\psi_R\eta,1).
$$
Use its indicated matched algebraic specializations. Here $\eta$ ranges over the characters of exact order $p^{2h-1}$, $h\ge1$. The fixed constant incorporates the two original old test vectors and the scalar of the rational numerator. It uses $R_0$ before the unary period is evaluated. Write $D_0$ for the positive fixed constant of [the primitive point norm](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md). It includes the norm of the old exchanged-map normalization, both old toric pairings and the adjoint ratio. Put
$$
    b=D_0d_2\,\frac{L(R/\mathbf Q,1)}{L(C/\mathbf Q,1)}.
                                                                    \tag{2}
$$
The two rank-zero values are nonzero by the original reference calculation and [the coefficient-25 calculation, §1](../notes/2026-12-11-exchanging-the-cm-source-and-target-and-comparing-the-two-cyclic-point-indices.md). The CM algebraicity of the normalized primitive values used in the two period formulas shows that (2) is algebraic. More explicitly the ratios of the Betti periods of these three curves are algebraic, by their fixed isomorphisms over $\overline{\mathbf Q}$ and the pullback of the fixed differentials. The adjoint ratio in $D_0$ is an algebraic multiple of a ratio of their squared Betti periods, as proved at the end of the primitive point norm calculation. For $d_2$ one may choose one high primitive character at which both original unary readings are nonzero, and use the indicated algebraic unary quotient, the CM critical-value formula for the two finite character twists, and the algebraic Betti period ratio. Thus (2) uses a single complex and algebraic value determined before varying $p$.

## The rank-zero quotient with prescribed augmentation

For $D=R,C$, write $\mathscr L_D$ for the signed Rubin series on its positive-root-number branch. Choose the two local generators by transport as follows. For inert $p>5$, let $u^3=15$ in $\mathbf Q_p$. Such a unit exists by Hensel's lemma since cubing is bijective on $\mathbf F_p^\times$. The isomorphism
$$
          E_{25}\longrightarrow E_{5625},\qquad(x,y)\longmapsto(u^2x,u^3y)
$$
is defined over $\mathbf Q_p$, identifies the same marked CM action, preserves the canonical principal polarizations, and induces an isomorphism on integral local Tate modules through the same local anticyclotomic extension. Transport a generator of the positive line for $C$ to the corresponding generator for $R$, using the dual transport for the module $T^{\otimes-1}(1)$. To verify that this maps the positive lines integrally, for a level-$n$ class $v_n$ use the defining evaluation
$$
      \delta_{D,\tau}(v)=\sum_{g\in\Gamma/\Gamma^{p^n}}
                       \exp^*_{\Psi_n,D}(v_n^g)\tau(g).
$$
The dual exponential is functorial and the two chosen invariant differential coordinates differ by one nonzero unit of $K_p$; indeed the pullback of $dx/(2y)$ on $R$ is $u^{-1}dx/(2y)$ on $C$. The transport commutes with every $g$. The ratio of the two displayed evaluations on transported vectors is consequently the same scalar at every $\tau$, including the trivial character when the evaluations are nonzero. Their vanishings define the signed lines. The inverse integral isomorphism proves that a generator maps to a generator. This is a comparison of linear functionals, so it involves no character-dependent choice of Lubin–Tate torsion generator. See Burungale–Kobayashi–Ota, *p-adic L-functions and rational points on CM elliptic curves at inert primes*, equations (1.2), (1.5), (2.9) and Lemma 3.14. [Journal article](https://doi.org/10.1017/S147474802300021X)

Define an element of the fraction field of $\mathcal O[[T]]$, regular with value one at the origin, by
$$
             V_p=
       \frac{\mathscr L_R\,\mathscr L_C(0)}
            {\mathscr L_C\,\mathscr L_R(0)}.                        \tag{3}
$$
Both constant terms are nonzero. Indeed the trivial character is on the interpolation branch for root number $+1$, where the dual exponential of its generator is nonzero, and the central values in (2) are nonzero. A simultaneous change of the transported generator on both sides cancels in (3), including at the augmentation.

For every character $\chi$ of exact order $p^{2h-1}$ the conductor exponent is $2h$. This character and its inverse are on the same interpolation branch as the trivial character. In the notation of (1.5) of the journal article the Hecke character in the deleted value is $\overline{\psi_D\chi}=\bar\psi_D\chi^{-1}$. Conjugating ideals changes it into $\psi_D\chi$, with identical $L$-series. At a primitive study character the deleted study Euler factor was already one. At the trivial character the same deletion multiplies both primitive central values by $1+1/p$, since $\psi_D((p))=-p$ and $N((p))=p^2$. The two original CM finite conductors have support $2,3,5$. At any of these places deletion of an actually ramified character costs no factor, and an unramified anticyclotomic $p$-power character on the full local torus is trivial there. At three its value on the ramified uniformizer has square one. Thus no differing auxiliary Euler factor remains. If a common imprimitive smoothing is used instead, its complete factor must first be restored as in (1.5). The two Betti factors and the ratio of the two dual exponentials cancel between the primitive and trivial readings of (3). We have proved the exact normalization
$$
   V_p(\chi)=
     \frac{L(\psi_R\chi,1)}{L(\psi_C\chi,1)}
           \frac{L(C/\mathbf Q,1)}{L(R/\mathbf Q,1)}.               \tag{4}
$$
The denominator at every character used in (4) is nonzero by the wild companion point norm. Fraction field notation in (3) avoids any need to deduce a bounded inverse from a nonzero augmentation.

## The full wild norm and the marked coefficient

The companion point norm gives $(\Theta\Theta^\dagger)(\chi)=D_0L(\psi_A\chi,1)/L(\psi_C\chi,1)$. Its complex conjugation is exactly as written: the two primitive specialized classes are scalar multiples of the actual projected points on $B$, the scalar belongs to $K(\chi)$, and complex conjugation both conjugates its CM coefficient and inverts the roots of unity. The unramified coefficient extension at $p$ and the totally ramified cyclotomic extension give the indicated commuting actions. Apply the unary formula with $\eta=\chi^{-1}$ and conjugate the ideals. The identity $L(\bar\psi_D\chi^{-1},1)=L(\psi_D\chi,1)$ then gives
$$
      \boxed{\quad \Theta\,\Theta^\dagger
                   = b\, (F_0^\iota)^2 V_p .\quad}               \tag{5}
$$
Indeed the equality holds at all of the displayed primitive characters by (4); clearing (3) gives an equality of bounded power series after a fixed scalar adjustment over a finite coefficient extension. A nonzero bounded power series over a finite extension of $\mathbf Q_p$ has only finitely many zeros in the open unit disc by Weierstrass preparation. This proves (5) with its single fixed $b$. Simultaneously inverting the Artin marking reverses all three series. Dividing the angular test by its unit frame before using the primitive formula would insert $U^\iota$ on the right of (5).

Let $a=[Z]\Theta$. Since $\Theta(0)=0$, the coefficient of $Z^2$ on its norm in (5) is $a\bar a$, even if $a=0$. The sign from inversion of the group variable is cancelled by conjugation on $\delta$. Also $V_p(0)=1$, $F_0(0)=0$ and $[Z]F_0^\iota=-F'_Z(0)$. We obtain
$$
                  a\bar a=b\,F'_Z(0)^2.                           \tag{6}
$$
Write $\xi\in K^\times$ for the genuine old multiplier in the marked $A,B$ point formulas, and $H=h_Z(P_1,P_2)$ in the ordered basis $P_1=(-6,3),P_2=(6,21)$. The strict supersingular comparison gives $H\in\mathbf Q_p^\times$. The [one-auxiliary global lift and the strict second argument](../notes/2026-12-11-the-exact-wild-linear-term-of-the-companion-quotient-from-the-original-inert-rows.md) give $a=2\delta\bar\xi\,c(p)H$ in the local signed frame of (5). The [single-theta calculation](../notes/2026-12-11-an-integral-single-theta-annihilator-and-the-two-rational-mordell-weil-directions-in-the-complementary-signed-lattice.md) gives $F'_Z(0)=-s_{\rm nat}(p)H$ with the same Weil pairing and orientation. Since $N(\delta)=3$, substitution into (6) proves (1) with
$$
                        b_*=\frac{D_0d_2}{12\,N_{K/\mathbf Q}\xi}
                                      \frac{L(R/\mathbf Q,1)}{L(C/\mathbf Q,1)} .
                                                                    \tag{7}
$$
Only $H^2\ne0$ has been cancelled. The native derivative or either of the two Selmer coefficients may vanish.

For every retained prime with finite usual primary group, the quotient of the two coefficients belongs to the two roots of the fixed equation $x^2=b_*$ under the prescribed embedding. At a prime with infinite usual primary group, both coefficients in (1) vanish and (5) still holds. Formula (7) therefore reduces the possible comparison factors to one fixed pair. Proving nonvanishing at infinitely many study primes still requires an input on either coefficient itself.
## Descent of the comparison constant to the rational field

In fact $b$ and $b_*$ are rational. This descent uses specializations of arbitrarily high order at each of two primes, and then the first nonzero term of a series at every inert prime. None of those terms is assumed to be linear.

Give both rank-zero curves $R,C$ their definite Jacquet–Langlands vectors for the trivial torus character. Here are the inputs for the extra curve $C$. Locally the two base-change factors of its CM induction are dual in unitary normalization. Hence the distinction signs select the same quaternion algebra ramified at three and infinity, as in Burungale–He–Kobayashi–Ota, Lemma 3.2. At the old places $2,3,5$ the trivial torus invariant exists and is unique, including its full uniformizer action at three. Choose this line and the good spherical vectors with rational normalization. Indeed the definite class space is rational, the automorphic eigenvalues are rational, and all the invariant conditions at the compact old tori are rational. One may first fix a sufficiently deep rational level fixing the vector, then impose the toric equations, multiplicity one and the good Hecke eigenvalues. The common eigenline is rational. Class number one makes its conductor-one period equal a fixed volume times $f_C(1)$, nonzero by $L(C,1)\ne0$ and the nonzero old projected local pairings. Rational conjugation preserves this root value, so the product of the signs under the normalizer $j$ is $+1$. The identical construction for $R$ is the original one.

Denote their centered signed rows on the even spheres by $P_C,P_R$, and the original rank-two row by $P_A$. The elementary sphere recurrence, integral cyclotomic division and root computation in [the even sphere calculation](../notes/2026-12-10-an-integral-quadratic-moment-on-every-even-sphere-of-the-original-definite-table.md) use only $a_p=0$, the full torus invariant, and the stated normalizer sign. They therefore apply to $C$ as well. At order $p^{2h-1}$ the three values $P_D(\chi)$ lie in $\mathbf Q(\zeta_{p^{2h-1}})^+$: they are the reciprocal Laurent rows divided by the same nonvanishing reciprocal cyclotomic product. At the origin $P_D(0)=-(p+1)f_D(1)/6$. In particular the rank-zero product at the origin is nonzero.

For these two rank-zero vectors,
$$
      V_p(\chi)V_p(\chi^{-1})=
       \left(\frac{P_R(\chi)P_C(0)}{P_C(\chi)P_R(0)}\right)^2.   \tag{8}
$$
For clarity, the ratio of squared primitive period sums equals a fixed constant times the ratio of the products of the two inverse-character central values. The same constant works for the ratio of squared conductor-one periods relative to the two untwisted products. Indeed the moving local integral, the counting and the signed divisor cancel across the two curves at the primitive conductor, because their inert spherical representations are identical. At conductor one, use the actual spherical vector on each curve and its compact torus period; the local factors at $p$ again agree across the curves. At the old places the twisting character is trivial; the fixed vectors and their local normalizers agree with their own conductor-one choices. Every other spherical normalized factor is one in the primitive convention of the period formula. The two fixed automorphic norms and archimedean factors are consequently the same in the primitive and untwisted ratios. The radius-two root formula converts the ratio at conductor one to $P_R(0)/P_C(0)$. Dividing the two ratios and applying (4) twice proves (8). This is the definite period formula of [Burungale–He–Kobayashi–Ota, §§3–4](https://arxiv.org/pdf/2408.13932), with signed values here normalized by the actual spheres. Nonvanishing at high primitive orders follows also from the nonzero constant terms and boundedness.

At high primitive order all the factors we now divide by are nonzero, since $F$ is nonzero as a series and the original signed comparisons hold. Evaluating the corrected definite and unary comparison (4) gives
$$
           F_0(\chi)F_0(\chi^{-1})=
                  \kappa_p^{-1}P_A(\chi)/P_R(\chi),
                \qquad \kappa_p\in\mathbf Q^\times .
$$
The two companion readings are Galois-compatible in $K(\zeta_{p^{2h-1}})$. For a direct verification, express the two actual points in a $K$-basis of $B(L_{2h-1})\otimes\mathbf Q$ under its CM action. Their $\chi$-components have coordinates in $K(\zeta_{p^{2h-1}})$; evaluating a nonzero denominator coordinate gives the scalar $\Theta(\chi)$. Keeping that basis and replacing $\chi$ by $\chi^{-1}$ applies the automorphism inverting roots of unity and fixing $K$. Thus the product of the left sides of (5) at $\chi,\chi^{-1}$ is the norm of $\Theta(\chi)$ from $K(\zeta_{p^{2h-1}})$ to $\mathbf Q(\zeta_{p^{2h-1}})^+$. The two quadratic actions are independent since $p>3$. Equation (8) and the last definite ratio therefore show
$$
                         b^2\in\mathbf Q(\zeta_{p^{2h-1}})^+ .
$$
This conclusion concerns the original fixed algebraic constant under the common complex embedding. Choose another sufficiently large inert prime and another high order there. Cyclotomic fields of coprime conductors have trivial intersection, giving $b^2\in\mathbf Q^\times$.

At each sufficiently large inert $p$, let $m=\operatorname{ord}_Z F$, which is finite. The nonzero series $F$ belongs to $\mathbf Z_p[[Z]]$ by the real descent in the single-theta calculation. Thus $f_m=[Z^m]F_0=[Z^m]F$ lies in $\mathbf Q_p^\times$, since $U(0)=1$. Formula (5) and $V_p(0)=1$ give $\operatorname{ord}_Z\Theta=m$, and its first nonzero coefficient $a_m$ satisfies
$$
                         a_m\bar a_m=b f_m^2.                        \tag{9}
$$
In particular an image of $b$ is in $\mathbf Q_p$ for every such $p$. If $\mathbf Q(b)$ were a nontrivial quadratic field, there would be infinitely many primes inert in it and in $K$. For distinct quadratic fields this follows by taking the automorphism nontrivial on both in their biquadratic compositum. For equal fields every inert prime works. This contradicts (9), so $b\in\mathbf Q^\times$. Equation (7) gives $b_*\in\mathbf Q^\times$. In particular a retained prime at which the original primary group is finite must admit a root of $X^2-b_*$ in $\mathbf Q_p$. Equation (9) imposes the norm relation on the very first surviving coefficient for every inert prime, however large $m$ is.
