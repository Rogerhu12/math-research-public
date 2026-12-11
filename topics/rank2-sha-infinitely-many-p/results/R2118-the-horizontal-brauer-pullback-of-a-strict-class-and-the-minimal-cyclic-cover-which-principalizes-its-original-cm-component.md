# R2118 — The horizontal Brauer pullback of a strict class and the minimal cyclic cover which principalizes its original CM component

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-horizontal-brauer-pullback-of-a-strict-class-and-the-minimal-cyclic-cover-which-principalizes-its-original-cm-component.md)。以下保留全部证明正文。

# The horizontal Brauer pullback of a strict class and the minimal cyclic cover which principalizes its original CM component

Let $D=E_1$, $E=E_{225}$, $C=E_{1/225}$, and $\mathcal O=\mathbf Z[\omega]$. Write $n=p^m$, $p>5$, $L_m=K((\psi/\bar\psi)\bmod n)$. Use the actual conjugate-linear anti-isometry $u_n:E[n]\to C[n]$, its finite graph $\Gamma_n$, and the principally polarized quotient $f:E\times C\to J_n$ of [the fixed modular surface and its Brauer lattice](../notes/2026-12-11-the-fixed-modular-k3-surface-its-degree-eight-correspondence-and-the-original-angular-brauer-lattice.md). All constructions below are geometric or arithmetic and make sense for every $n$; the assertion that an image is locally trivial uses the original strict class.

## The source covering computes the same global class

Write $k_E\in H^1(E,E[n])$ and $k_C\in H^1(C,C[n])$ for the multiplication torsors. On the product the actual cross class is $\alpha=e_{n,C*}(u_{n*}k_E\smile k_C)$. Let $F\supset L_m$ be any field of characteristic zero under consideration and $x\in H^1(F,E[n])$. The $E[n]$-torsor over $E$ of class $k_E-\operatorname{pr}^*x$ is an $n$-cover $\pi_x:X_x\to E$ whose source is an elliptic torsor. With this sign convention
$$
 \pi_x^*k_E=\operatorname{pr}^*x,\qquad
 (\pi_x\times1)^*\alpha=\operatorname{pr}_C^*
      e_{n,C*}(u_{n*}x\smile k_C).                                  \tag{1}
$$
Indeed a torsor becomes trivial on itself. With the canonical identification of $C$ with its dual using this pairing, the second factor of (1) has edge $\beta_n(x)=[u_{n*}x]\in H^1(F,C)[n]$. Over a completion this can equally be checked by evaluating at every point of $C$, giving the local Tate pairing. Reversing the convention for twisting negates the corresponding classes simultaneously. For a flatly compatible original $p$-adic class these formulas commute with reduction and field extension. In particular if $x_m$ is the restriction of a compatible original class at level $m$, then
$$
       \operatorname{res}_{L_j/L_m}\beta_{p^m}(x_m)
                   =p^{j-m}\beta_{p^j}(x_j),\qquad j\ge m .           \tag{2}
$$
For the original strict classes of the common division-field construction these are the actual locally trivial images. Ordinary or signed local conditions must be used to determine which other classes are locally trivial.

Every $L_m$, and any compositum of such fields at study primes $p>5$, is unramified at the old prime five: $D$ has good reduction there and the torsion in question is prime to five. Over any such compositum $F$ one has $\operatorname{Hom}_F(E,C)=0$. In the fixed cubic coordinates this Hom lattice is $\mathcal O$ with a nontrivial cubic character at five. Indeed $b^3=15$ is totally ramified of degree three there and the ratio between the reciprocal scalings acts on Hom through the square of the nontrivial cubic character.

Consequently for any finite product $W$ of torsors under $E$ there is an injection
$$
                         H^1(F,C)\hookrightarrow H^1(F(W),C).        \tag{3}
$$
If a $C$-torsor acquires a point over $F(W)$, the corresponding rational map from the smooth proper $W$ to that torsor extends by the extension theorem for maps to an abelian variety after geometric translation. Its induced homomorphism from $\operatorname{Alb}(\bar W)=\bar E^r$ to $\bar C$ is defined over $F$. It must be zero, so the map is constant and its value is an $F$-point. This argument requires no point of $W$ over $F$. It persists in the directed union of the independent function fields; for nested covers which are themselves torsors under $E$, any point over the union descends to a finite stage, where the same proof applies. In particular the entire source-side geometric division tower creates no extra capitulation beyond the underlying algebraic field tower.

The same argument identifies the kernel for the specific abelian surfaces. Over the fields $F$ just described,
$$
 \operatorname{Hom}_F(J_n,C)=\mathcal O\,\pi_C,\qquad
                  \pi_C(f(P,Q))=[n]Q.                                 \tag{4}
$$
Indeed pullback to the product is of the form $b\,\operatorname{pr}_C$ since $\operatorname{Hom}_F(E,C)=0$. Vanishing on $\Gamma_n$ is equivalent to $b\in n\mathcal O$. For a $J_n$-torsor $Z$ the kernel of $H^1(F,C)\to H^1(F(Z),C)$ is the group of images $h_*[Z]$ for $h\in\operatorname{Hom}_F(J_n,C)$: an equivariant map over the algebraic closure descends precisely when the target torsor has that class, and every rational map arises in this way by Albanese. Thus the kernel is zero for a twist induced from the $E$-axis, as well as for a twist induced from an $n$-torsion class on the $C$-axis. The genus-two theta curve itself has a rational zero-cycle of degree two (its canonical divisor), so its function field also leaves odd-primary classes injective. The last assertion follows by extension of a map to the torsor and restriction–corestriction, or by its Albanese torsor of period dividing two.

## A cover that does principalize the class

There is a symmetric theta curve $H\subset J_n$ over $F$ itself. Indeed $f$ identifies $A[2]$ with $J_n[2]$ symplectically because its polarization multiplier is the odd integer $n$. On $A[2]$ take the product quadratic refinement from the two canonical symmetric origin line bundles. On $J_n[2]$ it corresponds, by the quadratic-refinement description of symmetric rigidified theta bundles, to a Galois-invariant geometric line bundle inducing the principal polarization. It descends because the origin is rational (the obstruction in $\operatorname{Br}(F)$ injects into $\operatorname{Br}(J_n)$). Its unique effective divisor is the required smooth genus-two curve by geometric indecomposability. Equivalently the cubic group giving the entire two-marking over $F(b)$ acts on the ten even refinements and has a fixed point. Thus no auxiliary extension ramified at five is used in (4) or (5).

The curve $V=f^{-1}H$ is smooth and geometrically connected. For instance $H$ is ample, so its effective pullback is ample and connected on the abelian surface by the exact sequence of its divisor (duality and Kodaira vanishing for the ample pullback). It is an étale $\Gamma_n$-cover of degree $n^2$ and genus $n^2+1$. Twist this covering of $H$ by $x$ using its deck group $E[n]\simeq\Gamma_n$. Its two ambient projections descend to the corresponding source and target elliptic torsors: this follows directly by translation by $(g,u_ng)$ on the product. Thus the twisted curve has an actual morphism to the torsor $Y$ of class $\beta_n(x)$ up to the common twisting sign. It principalizes that class on its function field.

There is an exact improvement for the specified component at ordinary $p=\mathfrak p\bar{\mathfrak p}$. Pick a generator $\bar\pi$ of $\bar{\mathfrak p}$ and use the convention that $T_0$ is the $\mathfrak p$-summand. Within the deck group take
$$
             U=\{(j,u_n j):\,u_n j\in C[\bar\pi^m]\}.
$$
It is defined over $L_m$, has order $n$, and $V/U\to H$ is cyclic of degree $n$ geometrically and has genus $n+1$. Twisting by the image of $x$ in $\Gamma_n/U$ gives a curve mapping to $Y/u_n(\operatorname{pr}_E U)$. The scalar $[\bar\pi^m]$ identifies $C/C[\bar\pi^m]$ with $C$, so this is a torsor of class $\bar\pi^m\beta_n(x)$. It kills the opposite component and is a unit on the full desired component over $\mathcal O_{K,\mathfrak p}/p^m$. Multiplying by its inverse modulo that ideal recovers the original $\mathfrak p$-primary class. The cyclic cover therefore principalizes the exact oriented class at its full exponent, including all compatible strict classes, with the twist depending on $x$.

For intermediate quotients of this fixed diagram the degree is optimal if the comparison has to come from an actual ambient homomorphism with unit scalar on the target component. Indeed, over $F$ unramified at five,
$$
 \operatorname{Hom}_F((E\times C)/U,C)
        =\{b\in\mathcal O:\ b\,u_n(\operatorname{pr}_E U)=0\}.         \tag{5}
$$
For a scalar that is a unit at $\mathfrak p$, the subgroup on the right to be annihilated has to lie in $C[\bar\pi^m]$. Thus $[\Gamma_n:U]\ge n$. At inert $p$ a unit on the desired distinguished coefficient line is a unit in the unramified quadratic local ring; it acts invertibly on all $C[n]$. Then (5) forces $U=0$ and hence degree $n^2$. This assertion concerns integral algebraic ambient homomorphisms, rather than all possible rational maps from the covering curve to an elliptic torsor.

## The common invariant divisor degrees

Over an algebraic closure one has the stronger equality
$$
                  \deg\operatorname{Pic}(V)^{\Gamma_n}=n^2\mathbf Z.
 \tag{6}
$$
The two deck characters on $H$ come from $\ker(\hat f)\subset J_n[n]$, the degree-$n^2$ dual isotropic subgroup of the polarized isogeny; indeed $\hat f f=[n]$ and $f^*$ takes the principal polarization to $n$ times the product. The Jacobian principal polarization identifies the cup product of their restrictions to the curve with their Weil pairing. Their cup product is therefore zero. Every character of the geometric fundamental group of $H$ with values in $\mathbf Z/n$ lifts to a character with values in $\mathbf Z/n^2$ since its abelian pro-$p$ quotient is free of rank four over $\mathbf Z_p$; hence the Bocksteins also vanish. The elementary central-extension description of $H^2((\mathbf Z/n)^2,\mu_n)$ uses the commutator of two lifts and their two $n$th powers (equivalently one cup and two Bocksteins, as $n$ is odd). It follows that the entire inflation
$$
 H^2(\Gamma_n,\mu_n)\longrightarrow H^2(H,\mu_n)
$$
is zero.

For any invariant geometric line bundle $L$ on $V$, the obstruction to its linearization belongs to $H^2(\Gamma_n,\overline F^\times)$, which has exponent $n$ by the alternating-commutator description and divisibility of $\overline F^\times$. Thus $L^n$ descends to a line bundle $M$ on $H$. Choose each lift of a deck transformation to $L$ so its tensor power agrees with the chosen linearization of $L^n$; the necessary scalar roots exist. The failures of composition lie in $\mu_n$. Their inflated Čech cocycle on $H$ is the obstruction to descending this root of $M$, namely $c_1(M)\bmod n$ up to the sign convention for the Čech differential. By the previous paragraph this class is zero, so $n\mid\deg M$. The identity $n\deg L=n^2\deg M$ proves the required divisibility of $\deg L$, and the pullback of a degree-one line bundle gives equality. For the intermediate cyclic cover of degree $n$, the corresponding invariant degrees are exactly $n\mathbf Z$, since $H^2(\mathbf Z/n,\bar F^\times)=0$ so every invariant line bundle descends. In particular a divisor that works by deck invariance for every twist has no spare factor of $p$ in either minimal ambient construction. Smaller degrees on an individual twist require arithmetic information about that twist.

## Descent of the middle surface to a single elliptic isogeny

Let $F=L_m$, $F'=F(b)$ with $b^3=15$, and let $N=D/H_+$, $N'=D/H_-$ with $H_\pm$ the eigenlines of complex conjugation on $D[n]$. They are already defined over $F$, since $\psi(g)=\bar\psi(g)\pmod n$ on $G_F$ implies scalar action on $D[n]$. The map $\phi:N\to N'$ induced by $\delta$ has degree three and the reverse map $\phi'$ induced by the same $\delta$ satisfies $\phi'\phi=[-3]$. Use the eigencoordinates $(v+w,v-w)$ on the product, and identify the second target factor with $N$ using $\phi$ in the category up to isogenies with degrees divisible only by $2,3$. Over $F'$ the surface is equivalent to $N^2$. A generator of $\operatorname{Gal}(F'/F)$ acting in the old coordinates by $\operatorname{diag}(\omega,\bar\omega)$, apart from the ordinary Galois action on $D$, now acts by the fixed matrix
$$
                  \begin{pmatrix}-1/2&-3/2\\1/2&-1/2\end{pmatrix}.
 \tag{7}
$$
With the inverse choice of generator this is its inverse. Indeed the signs change the diagonal action to a matrix with diagonal $-1/2$ and the two cross entries $\delta/2$. Transporting the second factor through $\delta$ gives the displayed matrix. It is the matrix of multiplication by $\omega$ in the basis $(1,\delta)$ of the rational two-dimensional representation of the cubic group. The index of this lattice in the integral Eisenstein coordinate lattice contributes only powers of two; the augmentation lattice of $\mathbf Z[C_3]$ identifies with its nontrivial character part over $\mathbf Z[1/3]$. On the source the same computation applies using $D$ and $\delta$, and $\phi q_+=q_-\delta$, so under these **same** identifications $f$ is $q_+:D\to N$ tensored with this fixed augmentation lattice. In particular over $F$ the middle surface is isogenous, with degree prime to $p$, to the connected norm kernel of $\operatorname{Res}_{F'/F}N\to N$. The source similarly uses $D$. An isogeny invertible on $p$-power torsion preserves the actual local Kummer conditions. Shapiro and the direct summand for the norm (as $p\nmid3$) therefore give the corresponding $p$-primary Selmer and usual Tate–Shafarevich groups in the nontrivial old cubic summand. This descent applies to the actual $p^m$-isogeny of the original diagram. It gives no independent bound on the arithmetic classes of the single elliptic neighbor.

## The six marked fibers measure the exact Kummer exponent

Suppose $F=L_m$, and write $G$ for the deck group of the minimal intermediate cover just constructed, so it is cyclic of order $n$ on a specified split component and is $E[n]$ on the full inert cover. Let $x_G\in H^1(F,G)$ be the image of the original covering cocycle, of additive order $p^e$. For each of the six Weierstrass fibers of the genus-two curve, take the index after the fixed field extension $F'=F(b)$. The $p$-part of the index of each of these zero-dimensional schemes is exactly
$$
          p^e\quad(p\text{ split}),\qquad p^{2e}\quad(p\text{ inert}).
 \tag{8}
$$
Moreover a point in each fiber has exactly that degree over $F'$. This gives an upper bound for the $p$-index of the whole twisted curve. The period of the actual target $\beta$ divides that index, and other points of the curve need not have the same degrees as these six fibers.

Indeed $J_n[2]$ is rational over $F'$ because $A[2]$ is; the Weierstrass points are the fixed points of inversion on the symmetric theta divisor and lie in $J_n[2]$. There is a unique two-torsion preimage on $A$ of each. The untwisted fiber is therefore a trivial $G$-torsor at all six points. Twisting gives exactly the $G$-torsor of class $x_G$, up to the common sign.

Let $M=F(G)$, and let $B\subset G$ be the translation image of $x_G|_{G_M}$. The Galois action on $G$ is abelian. Its image contains the scalar from cubic inertia at five. This scalar minus one is invertible on $G$. Hence its group has vanishing $H^1$ with coefficients in $G$ and in every stable quotient $G/B$ (apply the elementary central-scalar homotopy). Restriction to $M$ preserves the order of $x_G$, so $\exp B=p^e$. For the ordinary cyclic deck group this gives $|B|=p^e$. At inert $p$ the translation image is stable under the cubic scalar; as $\mathbf Z_p[\omega]$ is the unramified quadratic integer ring, $B$ is an ideal submodule of a free rank-one $\mathcal O_{K,p}/p^m$-module. Therefore $|B|=p^{2e}$.

The finite extension $M F'/M$ is of degree dividing three, so the translation subgroup after extending from $F$ to $F'$ is still $B$. To see the exact minimal orbit over $F'$, reduce the affine cocycle modulo $B$. This reduced cocycle already factors through the abelian scalar group over $F$ and is a coboundary by the preceding vanishing. There is thus a Galois-invariant translate of $B$ in the geometric torsor over $F$, hence also over $F'$. Translations act transitively on this translate and freely in blocks of size $|B|$ throughout. This proves both claims about the degrees above each Weierstrass point. Since $[F':F]=3$ at most, the marked zeros also give the indicated upper bound for the $p$-part of the index over $F$. Formula (8) keeps the original cohomology class, including a possible loss when it passes from finite-coefficient cohomology to its Weil–Châtelet image.

Finally, the unmarked modular-fiber specializations of classes from the K3 surface over $F$ lie in the trivial cubic component after restriction to $F'$. The norm-kernel projector from (7) kills all of them. To retain the true old component in a fixed motivic realization one can tensor the K3 transcendental motive, twisted by one, with the *opposite elliptic input*. The degree-eight correspondence realizes the transcendental module with the integral anti-linear homomorphism summand. For cohomology or homology with their polarizations consistently applied, the evaluation
$$
               \mathrm{Hom}^{-}(V_C,V_E)\otimes V_C\longrightarrow V_E
$$
has a section given by ordinary coevaluation followed by the anti-CM projector on the Hom factor. Over the two CM embeddings exactly one input basis vector per target survives, so evaluation times this section is the identity. Both morphisms come from the elliptic diagonal, CM endomorphisms and the fixed correspondence, hence from algebraic correspondences with denominators at a fixed finite set of primes. Interchanging $E$ and $C$ gives the companion projection. Thus the original elliptic summand is present in the degree-three motive of the fixed threefold $S\times C$, with its actual old character. On codimension-two homologically trivial cycles this algebraic projection gives a degree-zero divisor class on $E$, so its Abel–Jacobi image belongs to the ordinary global Kummer image. Controlling the other Selmer classes needs additional arithmetic input.
