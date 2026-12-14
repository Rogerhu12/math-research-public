# R4575 — The full marked inert Fermat differential descends through an old Fricke correspondence before the Lang trace

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-full-marked-inert-fermat-differential-descends-through-an-old-fricke-correspondence-before-the-lang-trace.md)。以下保留全部证明正文。

# The full marked inert Fermat differential descends through an old Fricke correspondence before the Lang trace

Let $q=19$ or $37$, let $p$ be a sufficiently large inert prime of $K=\mathbf Q(\sqrt{-3})$, and put $N=p+1$. On $E=X_0(27):y^2=x^3-432$, take $O=\infty$ and $\omega=dx/(2y)$. Keep the genuine [proper trace](../notes/2026-12-14-a-single-fixed-proper-modular-parametrization-traces-the-true-inert-fermat-differential-to-its-original-rubin-derivative.md)
$$
 f\omega=\sum_{d=1,q,q^2}e_d(\pi_d)_*\alpha,\qquad
 \alpha=\frac{\mathcal H_{q,p}}{p\delta}\frac{dQ}{Q},\qquad
 (e_1,e_q,e_{q^2})=(q,-a_q(f_0),1),\quad\delta=\sqrt{-3}.
$$
Here the elliptic target parametrizes itself and the fixed differential normalization is the one in the [division averages](../notes/2026-12-14-division-averages-of-the-original-inert-fermat-differential-interpolate-one-elliptic-function-on-a-fixed-global-point-lattice.md). The three maps are the degeneracies $z\mapsto dz$. All identities below keep the original signed color and the full $p$-depletion. The function whose beta period is the entire native derivative is
$$
 F(Z(P))=\frac{1}{6N^2}\sum_{\zeta\in\mu_6}\ \sum_{[N]R=[\zeta]P} f(R),
 \qquad Z(P)=x(P)^3/432.
$$
See the [beta and Frobenius formula](../notes/2026-12-14-one-fixed-positive-beta-functional-on-the-unit-disc-recovers-the-entire-inert-fermat-derivative-and-its-first-digit-is-a-three-isogeny-difference-on-one-frobenius-line.md) for its domain and normalization.

## A correspondence of fixed modular curves

Write $3^vM$ for the fixed tame source level, with $(3,M)=1$ and $q^2\mid M$. If $v>3$, first trace $\alpha$ by the common forgetful map to $Y=X_0(27M)$ and call its trace $\alpha_0$. All three original degeneracies factor through this map, so no old projector or division by its degree is made. For $v=3$ take $\alpha_0=\alpha$. Write
$$
 Y^+=X_0(3M)/\langle W_3\rangle,\qquad X^+=X_0(3)/\langle W_3\rangle.
$$
Here $W_3$ means the partial Fricke involution at $3$. The diagrams below are on compact curves. On $Y$ and $E$ let $S$ be $z\mapsto z+1/3$ and $W$ the respective partial Fricke involution at $27$. The normalized quotient maps $b:Y\to Y^+$ and $b_0:E\to X^+$ are induced by $w=3z$. Write $\bar\pi_d:Y^+\to X^+$ for the degeneracy $w\mapsto dw$. There is a unique analytic function $h$ on the applicable ordinary locus of $Y^+$ such that
$$
 b^*h=\frac1{18}\sum_{g\in\langle S,W\rangle}
              g^*\!\left(\frac{\alpha_0}{\pi_1^*\omega}\right).
$$
Ratios of differentials are interpreted meromorphically at cusps with tame ramification. Define a genuine trace on the Fricke line by
$$
 H(J)=\sum_{d=1,q,q^2} e_d\,\operatorname{Tr}_{\bar\pi_d}(h\,r_d),\qquad
 r_d(w)=\frac{\eta(w)^2\eta(3w)^2}{d\,\eta(dw)^2\eta(3dw)^2},\qquad
 J=t+3^6/t,\quad t=(\eta(w)/\eta(3w))^{12}.                         \tag{1}
$$
Each $r_d$ is a fixed rational modular unit on the marked source. There is a rational map $\mathcal L_N:X^+\to E/\mu_6$ of degree $N^2/3$ characterized by
$$
 \mathcal L_N(b_0(R))= Z([N]R).
$$
With the unnormalized algebra trace on the right one has
$$
                       F=\frac{3}{N^2}\operatorname{Tr}_{\mathcal L_N} H.
                                                                         \tag{2}
$$
In particular the underlying old-level operations before this last trace are actual finite modular correspondences on a fixed Fricke curve. The $p$-dependent operation left in (2) is the indicated isogeny quotient. The formulas apply on the finite $Z$-disc of the beta formula, with equality on branch fibres by analytic continuation or scheme-theoretic multiplicity.

To prove these assertions, first work on $E$. The tangent character $\varepsilon$ on $\omega$ sends $S$ to a primitive cube root of unity and $W$ to $-1$. The first follows at the width-one cusp from $f_0=\eta(3z)^2\eta(9z)^2$, whose indices are $1\bmod3$. The second follows from the transformation under $z\mapsto-1/(27z)$, which multiplies $f_0$ by $-27z^2$. Thus $S(P)=[\zeta_3]P$ with the marking fixed by the differential, and $W(P)=B-P$, where $B$ is the rational cusp $0$ in the group law with origin $\infty$. It is one of $(12,\pm36)$. Indeed the two cusps differ, their difference is torsion by Manin–Drinfeld, and $E(\mathbf Q)_{\mathrm{tors}}$ has order three. For the last assertion the good inert primes $5,11$ give point counts $6,12$, rational two-torsion would require a rational cube root of $432$, and $(12,36)$ has order three by the tangent law. It follows that
$$
 U=WSW^{-1}S^{-1}:\ P\longmapsto P+(1-\zeta_3)B
$$
generates the group of translations by $E[\delta]$. In fact $(1-\zeta_3)^2$ is an associate of three, and $B$ does not belong to $E[\delta]$, whose nonzero points are $(0,\pm12\delta)$. The derivative group of $\langle S,W\rangle$ is $\mu_6$. Modulo $\langle U\rangle$ its two generators commute and have orders three and two, respectively. The group therefore has order eighteen. Each of its elements is $P\mapsto [\varepsilon(g)]P+B_g$ with $B_g\in E[3]$, using the elliptic endomorphism with the specified pullback multiplier.

In the variable $w=3z$ the image of $\Gamma_0(27M)$ is the subgroup of $\Gamma_0(3M)$ with upper right entry divisible by three and lower left entry divisible by $9M$. It has index nine. This follows from the indices in $\mathrm{PSL}_2(\mathbf Z)$, or by the two independent unipotent entries locally at three. The two lifted normalizers belong in the $w$ coordinate to $\Gamma_0(3M)$ and its $W_3$ coset, respectively. For the latter choose the local Fricke matrix with its usual upper triangular unit level at primes dividing $M$ (a matrix for $W_{27}$ has the form $(27a,b;27Mc,27d)$ of determinant $27$). The resulting group modulo $\Gamma_0(27M)$ maps onto the eighteen-element group downstairs by the forgetful map. Since the full index in $\Gamma_0(3M)^+$ is eighteen, this is an isomorphism and its quotient is $Y^+$. The same proof with $M=1$ gives $X^+$. The normalized eta quotient $t$ is a coordinate on $X_0(3)$, with a simple pole at infinity and a simple zero at the other cusp. This follows from the eta transformation law and its cusp expansions. The Fricke involution sends $t$ to $3^6/t$, giving the coordinate $J$ in (1).

On the open modular source an object consists of an elliptic curve with its cyclic $27$- and $M$-subgroups. For $d\mid M$ first divide by the unique order-$d$ subgroup and transport the complementary prime-to-three data as prescribed by the degeneracy. Reversing the $27$-isogeny by the partial $W_{27}$ before or after this operation gives the same final elliptic curve, since the two subgroup quotients commute, and the same dual $27$-subgroup, since a $d$-isogeny induces an isomorphism on the $27$-primary group. This proves equivariance as an equality of open modular maps; properness extends it to cusps. Equivariance for $S$ follows directly from $d(z+1/3)=dz+d/3$ and $d=1\bmod3$, including $d=q^2$ for either original mark. Equivalently the map $dw$ on the middle modular curves descends through their partial $W_3$. The two averaging groups map isomorphically, so finite trace of an invariant function commutes with passage to these quotients. One can check at a generic geometric fibre, where one representative over each orbit above an unramified basepoint gives precisely the downstairs fibre. The ratio $\pi_1^*\omega/\pi_d^*\omega$ is $r_d$ by the eta expression and the factor $d$ in the pullback of the differential by $z\mapsto dz$. Both differentials have the same group character, in particular the partial $W_3$ phase of their ratio on the $w$-curve is $(-1)/(-1)=1$. For completeness, $\eta(w)^2\eta(3w)^2$ alone has $T$-multiplier $\exp(2\pi i/3)$. For its quotient in $r_d$ the two eta congruence sums at level $3M$ are $8(1-d)$ and $8(M/d)(d-1)$, both divisible by $24$, and the eta character product is $d^{-4}$, a square. Thus $r_d$ is a weight-zero function with trivial character already on $X_0(3M)$. Its Fourier series is rational and it has zeros and poles only at cusps. Applying the differential trace term by term proves
$$
                 b_0^*H=\frac1{18}\sum_{g\in\langle S,W\rangle}g^*f.
                                                                         \tag{3}
$$
On differentials this is the character projector $\tfrac1{18}\sum\varepsilon(g)^{-1}g^*$. No invariance of the original unprojected $\alpha$ under Fricke is needed. All modular changes use only primes different from $p$ and preserve the ordinary moduli locus.

Since $N=p+1$ is divisible by three, $[N]gR=[\varepsilon(g)][N]R$. The eighteen terms in (3) group into six triples after taking the $[N]$-trace. For generic $P$ the $6N^2$ lifts over its six rotations split into orbits of size eighteen. This gives both the degree and the exact normalization of (2). The ordinary domain required for the last trace is the one already verified for $F$: all excluded moduli centres on $E$ belong to $E[N]$, and map to the output point $O$. This assertion uses supersingularity of $E$ for the torsion calculation and modular ordinarity for evaluating $f$.

One can see the isogeny quotient explicitly. Let $\mu:E\to A=E/E[\delta]$ and $v:A\to E$ be dual so that $v\mu=[3]$. Take $C=-\mu(B)$, which satisfies $2C=\mu(B)$ and $v(C)=O$. In coordinates $P\mapsto\mu(P)-C$, the two normalizers now act by the actual rotations $[\zeta_3]$ and $[-1]$ on $A$. Thus $X^+=A/\mu_6$, and $\mathcal L_N$ comes from $(N/3)v:A\to E$ without an output translation.

## The complementary Frobenius colours

There is a second modular realization of the compact elliptic Jacobian $A$. Take the kernel of the order-three diamond character of conductor nine in $\Gamma_0(27)$. The corresponding degree-three cover of $E$ is unramified, including at the cusps: for a cusp with denominator $c=1,3,9,27$, the product $c$ times its width is divisible by nine. The cusp stabilizer therefore has trivial diamond character. There are no elliptic stabilizers on the base modulo the centre. The deck group is constant of order three over $\mathbf Q$ and acts by translations, since a nontranslation elliptic automorphism has a geometric fixed point. The Jacobian isogeny to $E$ consequently has dual kernel $\mu_3$ in $E[3]$. This is the unique such line, since all $E[3]$ are defined over $K$ and its negative complex-conjugation eigenspace is exactly $E[\delta]$. This identifies the two Jacobian maps with $v,\mu$. The diamond cover can have a translated cusp origin and has eighteen cusps. The intermediate quotient $E/\langle U\rangle$ has two cusps, since the original six cusps form free translation orbits. Their identifications here concern the compact elliptic curves.

At an inert $p$ the cokernel $E(\mathbf F_p)/vA(\mathbf F_p)$ is cyclic of order three and $vA(\mathbf F_p)=[3]E(\mathbf F_p)$. Indeed the Vélu model of $A$ is $y^2=x^3+11664$, the $(-3)$-twist of $E$. It has $p+1$ points, and $\ker(\mu)$ has no nonzero $\mathbf F_p$-points. The character of the cokernel, up to globally exchanging the two cubic labels, is
$$
       \rho_p(P)=
       \left(\frac{y(P)-12\delta}{y(P)+12\delta}\right)^{(p+1)/3},
                     \qquad \rho_p(O)=1.                                \tag{4}
$$
Over $\mathbf F_{p^2}$ the function $y-12\delta$ has divisor $3(T)-3(O)$ for $T=(0,12\delta)$ and leading coefficient a cube at $O$. Its Kummer cover is connected since $(T)-(O)$ is nonprincipal. The unramified cover corresponds to the line generated by $T$ under the principal polarization, hence is the scalar extension of the preceding isogeny. Evaluating its cubic character gives $(y-12\delta)^{(p^2-1)/3}$, the inverse of the displayed expression. Passing from rational Frobenius to its square only exchanges the two nontrivial labels. This argument also calibrates the identity coset at $O$; using an actual nonrational cusp above infinity instead requires its own arithmetic Frobenius translation. For every $[N]R=P\in E(\mathbf F_p)$ the additive isogeny colour is precisely $[(N/3)]\mu((\operatorname{Fr}-1)R)$ in $\ker v$. Replacing $R$ by another lift changes it by $(\operatorname{Fr}-1)$ of a point of this constant group, hence leaves it unchanged.

Let $G(P)=(F(Z(P))-F(0))/x(P)$ as in the beta formula, with $G=0$ at the two points with $x=0$. For $p\equiv2,5\bmod9$, $B$ generates $E(\mathbf F_p)/3E(\mathbf F_p)$, since at $(12,36)$ the inner ratio in (4) is $(1-\delta)/2$. Put $D=3E(\mathbf F_p)$. The native plus-minus Frobenius sum, with $O$ omitted on both lines, then equals
$$
 2G(B)+
 \sum_{\substack{Q\in D\\Q\ne O}}
 \left\{G(Q)+G(Q+B)+G(Q-B)-\sum_{[\delta]R=Q}G(R)\right\}.             \tag{5}
$$
Indeed $[\delta]$ maps the minus group onto $D$ with kernel $\{O,\pm T\}$, because it maps the plus group isomorphically to the minus group and $[\delta]^2=[-3]$. Every geometric preimage of a point of $D$ lies in that minus group. At $Q=O$ the two finite terms from the minus side vanish individually. The plus cosets give the other three terms. Formula (5) is inserted with the known nonzero multiplier from the beta formula. For $p\equiv8\bmod9$ the character and (1)–(4) still apply; $B$ then has trivial cubic colour.

Thus the three original degeneracies and their scalar weights have been retained before the last isogeny trace. Formula (5) isolates a genuine value at one fixed rational cusp, but the remaining signed terms have no established vanishing or uniform valuation bound. Finiteness of the entire usual primary group for infinitely many study primes still requires nonvanishing of the full original period.
