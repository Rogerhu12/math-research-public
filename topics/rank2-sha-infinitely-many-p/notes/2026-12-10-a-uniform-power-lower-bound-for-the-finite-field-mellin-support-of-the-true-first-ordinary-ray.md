# A uniform power lower bound for the finite-field Mellin support of the true first ordinary ray

Let $E=E_1$, $L=\mathcal O_E(90[O])$, and take either original section $S=C=s_{225}$ or $S=V=a_{5625}/a_{5625}(0)$. Let $p=\pi\bar\pi$ be a sufficiently large good ordinary split prime, with $\pi$ connected. Work over $k=\overline{\mathbf F}_p$ in this paragraph and throughout the proof. On $G=E[\bar\pi]^\times$, the punctured étale kernel, let $s(P)$ be the actual reduction of the opposite-ray value $S_{\bar\pi}(P)$. These are the values occurring in the [first native digit](2026-12-10-the-ordinary-native-digit-from-special-fibre-data-and-two-cm-divisions-of-square-root-degree.md). Choose one generator $P_*$, so that $G$ is indexed by $xP_*$ for $x\in\mathbf F_p^\times$.

There is a fixed $c_S>0$ with the following property. If a collection of nonzero Eisenstein integers $\alpha$ has distinct norms $N\alpha\le c_S p^{1/3}/(\log p)^{1/6}$, then the functions
$$
                         P\longmapsto s([\alpha]P),\qquad P\in G,      \tag{1}
$$
are linearly independent over $k$. Consequently the finite-field Mellin transform of $x\mapsto s(xP_*)$ has at least $\gg_S p^{1/3}/(\log p)^{7/6}$ nonzero coefficients. All its coefficients are taken in characteristic $p$. No comparison of the complex size of a value with its reduction is needed.

There is also a linear lower bound for the span of the exponents. In the cyclic frequency group of order $m=(p-1)/6$ allowed by the original six rotations, any interval containing the support, after any translation and any choice of cyclic generator, has length $\gg_S m$. The two lower bounds measure different features of the same discrete transform.

## The rigidified lifts on a fixed ruled surface

On $X^\circ=(L^\vee)^\times$ let $f(P,w)=w(S(P))$ be the evaluation function. The symmetric rigidification defines
$$
  \Phi_\alpha(P,w)=([\alpha]P,w^{\otimes N\alpha})
$$
through $[\alpha]^*L\simeq L^{\otimes N\alpha}$. This is the specific rigidified isomorphism for the CM line. Concretely write $S=\sigma^{90}R_S$, and use $\sigma^{90}$ as a meromorphic frame. On its nonvanishing locus the evaluation is $w R_S(P)$, and the map on this fiber coordinate is
$$
               (P,w)\longmapsto
             ([\alpha]P,\psi_\alpha(P)^{90} w^{N\alpha}).             \tag{2}
$$
Here $\psi_\alpha$ is the division function with leading scalar $\alpha$ in the additive parameter. Its divisor is $[\alpha]^*[O]-(N\alpha)[O]$. The reduced sigma distribution gives the rational quotient $\sigma(\alpha z)/\sigma(z)^{N\alpha}$ with this normalization, up to the multipliers already killed by the power $90$. Formula (2) gives the line isomorphism everywhere. For $p\nmid N\alpha$ it reduces to a line isomorphism: multiplication is étale, its kernel has good reduction, and the leading scalar is a unit. The identity for the original $\bar\pi$-adic rigidification is the same division formula, evaluated at the prime-power torsion before reduction.

More explicitly on $G$ take $w_P=\sigma_{\bar\pi}(P)^{90}$ in this frame and then reduce at $\pi$. These coordinates are units: their $p$th powers in $k$ are $(\bar\pi/D\psi_{\bar\pi}(P))^{90}$, where $D$ is the invariant derivative and the étale division zeros are simple. Thus $\widetilde P=(P,w_P)$ belongs to $X^\circ$, $f(\widetilde P)=s(P)$, and
$$
                        \Phi_\alpha(\widetilde P)
                                  =\widetilde{[\alpha]P}              \tag{3}
$$
for $\alpha$ prime to $p$. In particular $\Phi_2$ permutes the $p-1$ lifts. This use of the reduction preserves the old section, the torsion phase and the orientation.

Compactify using $X=\mathbf P(\mathcal O_E\oplus L^\vee)$, with zero and infinity sections as boundary. All the maps extend using the homogeneous coordinate powers on each fiber. Choose a fixed very ample divisor $H$ obtained by twisting the tautological bundle by a sufficiently large fixed power of $L$ from the base. For $\Phi=\Phi_2$ there is an isomorphism $\Phi^*H\simeq4H$ in additive notation. This follows from the fourth powers on the two homogeneous coordinates and $[2]^*L=L^4$. All intersection constants below depend only on this fixed polarization and remain bounded under good reduction.

Suppose a nonzero relation among (1) holds, and set $D_0=\max N\alpha$. The rational function
$$
                        F=\sum_\alpha c_\alpha f\circ\Phi_\alpha
$$
is nonzero on $X$: the summands have distinct degrees on the generic affine fiber and each leading coefficient is nonzero. Its poles are confined to the infinity section with order at most $D_0$, so the closure $Z$ of its zero divisor on $X^\circ$, taken with reduced structure, has $H$-degree $D\ll D_0$. All lifted points lie in $Z$ and, by (3), remain in $Z$ under every iteration of $\Phi$.

## A uniform bound for the number of these lifted points on a curve

Let $C_0$ be any irreducible horizontal component of $Z$, with $H$-degree $e\le D$. For $j\ge0$ put $C_j=\Phi^j C_0$, and take normalizations of both curves. Let $S_j$ denote the inverse image of the zero and infinity sections on the normalization of $C_j$. Then $g(C_j)\ge1$ since the curve dominates $E$. The tautological fiber coordinate is a nonzero meromorphic section of the pullback of $L^\vee$ to this normalization. Its degree is negative, so $|S_j|\ge1$. Moreover the inverse image of $S_j$ under the map from the normalization of $C_0$ is exactly $S_0$.

The restriction on curves is separable, since $\Phi$ is finite étale on $X^\circ$ in characteristic $p>2$. Riemann–Hurwitz, with the full inverse images of the marked points, gives
$$
 \deg(C_0\longrightarrow C_j)\,
             (2g(C_j)-2+|S_j|)
                      \le 2g(C_0)-2+|S_0| \ll e^2.                  \tag{4}
$$
For the last bound, a projective curve of degree $e$ has geometric genus at most $(e-1)(e-2)/2$ by generic projection to a plane. Its number of boundary branches is bounded by its intersection with the fixed boundary divisor, which is $O(e)$ since a sufficiently large fixed multiple of $H$ minus that divisor is ample. The parenthesis on the left of (4) is at least one. The projection formula therefore gives
$$
                 \deg_H(C_j)=\frac{4^j e}{\deg(C_0\to C_j)}
                                           \gg\frac{4^j}{e}.         \tag{5}
$$
The same marked Riemann–Hurwitz argument applies to $\Phi_\alpha$ whenever $p\nmid N\alpha$, and to all its powers. These maps are polarized with factor $N\alpha$, from (2) and the choice of $H$. For each $C_0$, the images $\Phi_\alpha C_0$ corresponding to distinct norms are distinct curves. Indeed if $\Phi_\alpha C_0=\Phi_\beta C_0$, commutation gives $\Phi_{\alpha^j}C_0=\Phi_{\beta^j}C_0$ for every $j$. The ratio of their degrees on the normalization of $C_0$ would be $(N\alpha/N\beta)^j$, by the projection formula. Both degrees are at least one and at most a fixed multiple of $e^2$ for every $j$ by (4), a contradiction. Commutation here also follows directly from the sigma quotient (2).

Choose $Y$ a sufficiently large fixed multiple of $(D^2\log(2D))^{1/2}$. We may assume $p>2Y$ since otherwise the claimed point bound below is immediate. For each split rational prime $Y/2<q<Y$ choose one endomorphism of norm $q$. The sum of the $H$-degrees of their distinct images of $C_0$ is $\gg Y^2/(e\log Y)$, by (5) with $q$ in place of $4^j$ and the fixed-progression prime number theorem. This exceeds $D$ uniformly in $e\le D$. Enlarging the fixed cutoff handles bounded $D$. Thus for each horizontal component some $\Phi_\alpha$ of norm $\le Y$ takes it out of $Z$. Every prescribed point on this component still lies in $\Phi_\alpha^{-1}Z$ by (3). By Bézout its number of such points is at most $e\,\deg_H(\Phi_\alpha^{-1}Z)=e(N\alpha)D$. Each vertical component supplies at most one of the prescribed lifts. Summing over the horizontal components yields
$$
                   p-1\ll D+YD^2\ll D_0^3\sqrt{\log(2D_0)}.         \tag{6}
$$
Choosing $c_S$ smaller than the resulting fixed constant proves (1).

To count the Mellin coefficients, the multiplicative group $\mathbf F_p^\times$ acts semisimply on its function space in characteristic $p$. The dimension of the span of the dilations of any one function is exactly its number of nonzero Fourier coefficients, since the regular character spaces are one-dimensional. Each split rational prime below $c_S p^{1/3}/(\log p)^{1/6}$ has a generator of that norm in the class-number-one Eisenstein ring. The prime number theorem in the fixed progression $1\bmod3$ and (1) prove the stated lower bound. The same independence statement includes every positive rational integer $\alpha$ whose square lies below the norm cutoff.

One obtains joint independence for the two physical sections. At norm $N\alpha$ the top fiber term now contains a pullback of $c_\alpha C+d_\alpha V$. It is identically zero only when both coefficients vanish, since the numerator has positive order at the origin, the reference has value one there, and the numerator retains its nonzero degree-six leading coefficient outside a fixed finite set of primes. The rest of the proof uses the same ruled surface. In particular there is no group-ring relation expressing the whole reduced raw source $s_C(P)$ as a linear combination of $s_V([\alpha]P)$ with one endomorphism of each distinct norm in this range, including the identity as the norm-one representative. This assertion concerns the full prime-to-$p$ angular group before a projection to one character.

## Width in every cyclic ordering

The fixed rational functions
$$
 U(P)=\psi_2(P)^{90}\frac{R_S(2P)}{R_S(P)^4},
                  \qquad V_0(P)=\frac{U(2P)}{U(P)}
$$
give $U(P)=s(2P)/s(P)^4$ on the punctured kernel wherever the quotient is defined. The divisor of $U$ is $[2]^*\operatorname{div}_0(S)-4\operatorname{div}_0(S)$, where $\operatorname{div}_0(S)$ is the zero divisor of the global section. It is nonzero: the finite nonempty support of that divisor cannot equal its full inverse image under an étale map of degree four. Thus $U$ is nonconstant and $V_0$ is nonconstant as well, by degrees. The degrees of these functions are bounded independently of $p$.

If the support in the order-$m$ group is contained in a translated interval of width $w$ in a primitive direction $a$, then
$$
             s(xP_*)=x^{6b}L_0(x^{6a}),\qquad \deg L_0\le w
$$
for some $b$, where $\gcd(a,m)=1$. Put $z=x^{6a}$ and $q=2^{6a}\in k^\times$. On this group,
$$
 V_0(xP_*)=H_0(z),\qquad
 H_0(z)=2^{-18b}\frac{L_0(q^2z)L_0(z)^4}{L_0(qz)^5},
 \qquad V_0(2xP_*)=H_0(qz).                                        \tag{7}
$$
Only a bounded number of base points must be omitted in these identities, since each division by a value of $S$ removes at most its fixed number of zeros and multiplication by two permutes $G$. There are at least $m-O_S(1)$ values of $z$ left. If $H_0$ is constant, (7) contradicts the fixed degree of $V_0$ for all sufficiently large $p$. Otherwise the maps $H_0(z)$ and $H_0(qz)$ have the same positive degree, at most $5w$.

The irreducible curve parametrized by $(V_0(P),V_0(2P))$ has ratio four between the degrees of its second and first projections. Its bidegrees are bounded by the fixed degrees of the two functions. The rational curve parametrized by $(H_0(z),H_0(qz))$ has projection-degree ratio one, so its image is different. Substitution in a bihomogeneous defining equation of the former curve gives a nonzero function of degree $O_S(w)$ on $\mathbf P^1$. Equation (7) gives at least $m-O_S(1)$ distinct zeros. This proves $w\gg_S m$.

For the original numerator the zero-average primitive $Y$ of the first-digit formula satisfies $(T_u-1)Y=s$ for a generator $u$ on the quotient of order $m$. On nontrivial characters this multiplies the corresponding Fourier coefficient by a nonzero scalar, and both trivial coefficients vanish. Thus the same support bounds hold for the actual $Y$. The native digit is a specific pairing of these values with two further weights from the division logarithm and the original section. The support bounds establish nonvanishing in many residue-field modes and do not evaluate that pairing.