# An exact dyadic localization and a nonzero Beilinson–Kato class for negative prime twists of the coefficient-225 curve

Let $E:y^2=x^3+225$, $P=(-6,3)$, $Q=(6,21)$ and $V=E[2]$. In the fixed joint half-division field $\mathcal M$ of $P,Q$ write Frobenius as $(a,b,g)\in V^2\rtimes S_3$. Consider primes
$$
         q\equiv-1\bmod12,\qquad
               a\ne0\quad\text{in }V/(g-1)V.                          \tag{1}
$$
Here $g$ is a transposition and the quotient has order two. The primes in (1) have relative density $1/2$ in every fixed invertible progression contained in $-1\bmod12$, or density $1/8$ among all primes. Put $D=-q$, and use the twist $E^{(D)}$ and its $2$-adic Tate module $T_D$. For each such prime, away from the fixed old bad set, localization induces an isomorphism of discrete groups
$$
       \operatorname{Sel}_{2^\infty}(E^{(D)}/\mathbf Q)
          \ \xrightarrow{\ \sim\ }\
       E^{(D)}(\mathbf Q_2)\otimes\mathbf Q_2/\mathbf Z_2
          \simeq \mathbf Q_2/\mathbf Z_2.                            \tag{2}
$$
The specialization of the Beilinson–Kato element of this twist has nonzero localization in $H^1_f(\mathbf Q_2,T_D[1/2])$. In particular its Bloch–Kato logarithm for a Néron differential is nonzero. This supplies a dyadic cohomology class for the actual quadratic genus twist, at its additive reduction prime $2$.

## The free coordinate in the dyadic Kummer image

The [complete quadratic genus calculation](2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md) gives $\operatorname{Sel}_2(E)=\langle P,Q\rangle$ and $\operatorname{Gal}(\mathcal M/\mathbf Q)=V^2\rtimes S_3$, with maximal abelian subextension $\mathbf Q(\sqrt{-3})$. It also shows that for these twists the local Kummer image in $H^1(\mathbf Q_\ell,V)$ agrees with the original one away from $q$. At $q$ the original local image and its twisted counterpart are disjoint lines. When $a\ne0$ the original Selmer group maps onto the original local line, and the strict kernel is already the whole twisted Selmer group. In particular, the generator is $Q$ if the image of $b$ in the coinvariants is zero and $P+Q$ if that image is nonzero. These descriptions use cohomology classes under $E^{(D)}[2]=V$ and make no claim that the same affine points belong to $E^{(D)}(\mathbf Q)$. The stated densities follow from the joint field: in the relevant congruences all three transpositions are equidistributed and, over each, the first translation has nonzero coinvariant in exactly two of its four choices. The second translation is unrestricted.

To locate these two classes in the dyadic free coordinate, let $s=\sqrt[3]{15}\in\mathbf Q_2$ and $\alpha=-s^2$. The point $T=(\alpha,0)$ generates $E[2](\mathbf Q_2)$. The local minimal model has type IV with component group of odd order. Its nonsingular reduction has additive group $\mathbf F_2$, with $T$ reducing to the nonidentity point $(1,0)$. Write $E_1$ for the formal subgroup and $E_0$ for the inverse image of the nonsingular reduction. Then
$$
                      E_0(\mathbf Q_2)=\langle T\rangle\oplus E_1(\mathbf Q_2).
$$
The formal parameter $t=-x/y$ has values in $2\mathbf Z_2$ on $E_1$. The logarithm gives an isometry there. For instance $w=x^{-1/2}$ is related to $t$ by $t=w(1+225w^6)^{-1/2}$ on the formal disc with the sign of $w$ chosen at zero. The integral formal group in $t$ has its doubling series $[2]t=2t+O(t^3)$ since $a_1=0$. Hence if $v_2(t)\ge1$ then $v_2([2]t)=v_2(t)+1$; the formal logarithm is isometric by taking repeated doubles inside its isometry disc. Consequently the image of $R\in E_0(\mathbf Q_2)$ in the free local coordinate modulo two is nonzero exactly when the translate into the formal subgroup has parameter valuation one.

For an integral point $R=(x_R,y_R)$ reducing to $(1,0)$ and distinct from $T$, the elliptic addition formula gives
$$
 x(R-T)=\alpha+\frac{3\alpha^2}{x_R-\alpha},\qquad
 y_R^2=(x_R-\alpha)(x_R^2+\alpha x_R+\alpha^2).
$$
The second factor is odd. Hence $v_2(x_R-\alpha)=2v_2(y_R)$ and $v_2(t(R-T))=v_2(y_R)$. We compute the necessary values for $R=3P,3Q$ directly. Doubling $P$ gives $(336,-6159)$ and the slope from $P$ to $2P$ is $-1027/57\equiv1\bmod4$. Thus $x(3P)\equiv3$ and $y(3P)\equiv0\bmod4$. For $Q$ the doubling slope is $18/7$, giving $x(2Q)=-264/49\equiv0$ and $y(2Q)\equiv7\bmod8$. The slope from $Q$ to $2Q$ is therefore $1\bmod4$, giving $x(3Q)\equiv3$ and $y(3Q)\equiv2\bmod4$. Multiplication by three preserves the mod-two coordinate. It follows that
$$
     P\longmapsto0,\qquad Q\longmapsto1,\qquad P+Q\longmapsto1
                                                                   \tag{3}
$$
in the quotient of the local Kummer image by the Kummer image of the dyadic torsion.

We verify that the same quotient reads (3) after twisting. The dyadic character $\chi_D$ is trivial or unramified quadratic, since $D\equiv1\bmod4$. The twisted curve again has a minimal type IV model with odd component group (an unramified twist preserves the geometric type), and its unique nonzero rational two-torsion point reduces to the nonsingular nonidentity point. Indeed its abscissa is $D\alpha$, an odd unit, on $y^2=x^3+225D^3$. Its formal doubling series has the same valuation property. Hence the full dyadic two-primary torsion on either curve has order two. For a chosen half $S$ of $T$ over $\overline{\mathbf Q}_2$, the two Kummer cocycles of the respective rational two-torsion points differ by $\chi_D T$: under the twist, the two actions on $S$ differ at $\sigma$ by $( (-1)^{\chi_D(\sigma)}-1)\sigma S=\chi_D(\sigma)T$. The $G_{\mathbf Q_2}$-module $V$ is unramified since $\mathbf Q_2(E[2])=\mathbf Q_2(\zeta_3)$, with Frobenius a transposition $\tau$. If $\chi_D$ is nontrivial, then $T$ generates $(\tau-1)V$ and $\chi_DT$ is an unramified coboundary. The local torsion classes thus agree in $H^1(\mathbf Q_2,V)$, as do the two full Kummer images. This proves that either generator of the twisted line in (1) has nonzero image in the free dyadic quotient.

## Localization and the characteristic-zero Kato element

There is no global rational two-torsion. The mod-two Selmer group therefore identifies with the subgroup killed by two in $\operatorname{Sel}_{2^\infty}$. Its dimension is exactly one. The finite quotient of the two-primary Tate–Shafarevich group by its maximal divisible subgroup has an alternating perfect pairing, so the finite direct summand of the discrete Selmer group has an even number of cyclic factors. Its corank must be one and this finite summand is zero. Localization is thus a homomorphism between two copies of $\mathbf Q_2/\mathbf Z_2$; equation (3) says it is nonzero on the subgroup of order two. Its multiplier is a $2$-adic unit, proving (2). In particular, the strict dyadic Selmer group is zero.

Let $V_D=T_D[1/2]$, with the usual self-duality. Rationally the compact finite Selmer group maps isomorphically onto $H^1_f(\mathbf Q_2,V_D)$ by taking Tate modules in (2). At each finite $v\ne2$, $H^0(\mathbf Q_v,V_D)=H^2(\mathbf Q_v,V_D)=0$: the torsion in $E^{(D)}(\mathbf Q_v)$ has bounded $2$-part and the representation is self-dual up to Tate twist. The local Euler characteristic therefore gives $H^1(\mathbf Q_v,V_D)=0$ there. At $2$ the torsion is also finite, giving $H^2(\mathbf Q_2,V_D)=0$. The positive-degree real cohomology vanishes with rational $2$-adic coefficients.

Take the global complex unramified outside the bad places and $2$. By Poitou–Tate, the image of its global $H^1$ at $2$ annihilates the finite local line, because the global finite classes already map onto it. The finite line is its own annihilator. All the relaxed global classes are therefore finite, and $H^1$ is the one-dimensional Selmer line in (2) after rationalization. The strict kernel is zero. Poitou–Tate and the vanishing local $H^2$ now give $H^2=0$ globally as well. Allowing the finite bad primes in this computation agrees with the minimal cohomology of the Tate module used in Kato's theorem at the specialization: the bad primes here have potentially good additive reduction, no weight-one Frobenius eigenvalue equal to $1$ on inertia invariants, and zero rational local cohomology. 

Use the rational cyclotomic CM main conjecture proved in [Burungale–Tian, Theorem 2.6](https://annals.math.princeton.edu/2026/203-1/p01). Their proof of Theorem 3.1, equations (3.1)–(3.2), gives the specialization step that we need. At the weight-two specialization, vanishing of the rational global $H^2$ gives zero for the localized Iwasawa $H^2$ by base change and Nakayama. In the localized cyclotomic cohomology the characteristic-ideal equality then makes the Beilinson–Kato class of the appropriate nonzero Betti sign a generator of $H^1$. Its reduction at the specialization spans the global $H^1(\mathbf Q,V_D)$ unramified outside the fixed places for this twist. The nonzero Betti normalization specifies a basis over $\mathbf Q_2$. Its integral valuation depends on that normalization. By (2) its localization belongs to the finite line and is nonzero, which also gives the claimed nonzero Bloch–Kato logarithm.

The prime in (2) is $2$, at which this curve has additive, potentially supersingular reduction. Passing from this nonzero local Kato element to a simple complex zero would require an applicable Perrin–Riou formula at that prime. The good supersingular hypothesis in [Burungale–Skinner, Appendix A, Theorems A.1 and A.8](https://arxiv.org/pdf/2210.10730#page=51) is not satisfied. Consequently the use of analytic rank one in the [negative tame transfer for the original Hankel ideals](2026-12-10-the-negative-tame-elliptic-unit-line-and-prime-exclusion-in-every-original-hankel-size.md) remains conditional on this family.
