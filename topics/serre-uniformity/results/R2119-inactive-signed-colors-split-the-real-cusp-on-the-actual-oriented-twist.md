# Inactive signed colors split the real cusp on the actual oriented twist

**Theorem (proved).** Let $p\equiv3\bmod4$ be a sufficiently large nonsplit-normalizer prime of an actual non-CM rational point. Write $J=A/B^p$ reduced with $B$ square, $-d$ the fundamental discriminant of its Cartan field, $s=(p-1)/2$, $G=\mathbf F_p^\times/\{\pm1\}$, $F=\mathbf Q(\zeta_p)^+$. Use $U$ and the actual real parameter $a_0=c^2/2^t$ of [the splitting calculation](R2119-splitting-the-cusp-on-simultaneous-lifts-selected-by-the-actual-odd-ordinary-point.md), with no assumption on the reduction of $J$ at two. Take a nontrivial character $\psi$ over $\overline{\mathbf F}_2$, of Frobenius orbit size $f$, with
$$
              \widehat U(\psi)\ne0,\qquad \psi(a_0)=1 .                 \tag{1}
$$
The transform is the coefficient of $\psi$ in the character expansion. Suppose
$$
                   \boxed{\quad \psi(q)\ne1\quad(q\mid d).\quad}        \tag{2}
$$
Equivalently no prime in $d$ splits completely in $F^{\ker\psi}$. Then one has $f$ independent split directions on the **actual oriented twist**, with no loss to an order equation. For $B=1$ this gives
$$
                                      H=h(J)\ll p^4.                    \tag{3}
$$
For $B$ square the alternative (3) of [the progression theorem](R2119-a-fourth-power-bound-for-all-integral-points-in-explicit-prime-progressions.md) holds on these signs, and jointly for all orbits satisfying (1)–(2). The constants are absolute and effective, independent of $d$.

## 1. The real cusp field of the twist

Use the oriented double cover in [the trace theorem](R2119-a-rational-conic-pullback-and-a-trace-separating-every-geometric-sheet-at-the-first-correction.md), denoting its rational trace function here by $\mathfrak t$. Twist by the actual quadratic character of $\mathbf Q(\sqrt{-d})$. The resulting curve $C$ is the normalization of
$$
                 pd\,y^2=\mathfrak t^2+4p
$$
over $X=X_{\rm ns}^+(p)$. Indeed its original orientation variable is $\sqrt{-d}\,y$. The point $P$ lifts rationally to $C$ by (2) of [the norm minus p theorem](R2119-an-element-of-norm-minus-p-in-the-real-quadratic-field-of-the-actual-cartan-twist.md). Fix one such lift, still denoted $P$. At each cusp of $X$ divide by $\mathfrak t^2$ to see that the two geometric branches are unramified there and have joint residue field
$$
                         E=F\,T,\qquad T=\mathbf Q(\sqrt{pd}).
$$
Here $p\nmid d$, $[F:\mathbf Q]$ is odd, and $E$ is totally real. Consequently the $2s$ cusps of $C$ are freely permuted by $\operatorname{Gal}(E/\mathbf Q)$ and have width $p$. Every $q\mid B$ splits completely in $E$ by the same norm theorem and the splitting in $F$. At these primes $p d$ is a unit, $q$ is odd and the two expansions above the visited base cusp remain disjoint by the equation just displayed after division by $\mathfrak t^2$. The two real paths use the same real Tate parameter as on $X$.

For clarity on the descent action, on the full-level plane a determinant-one rotation preserves the norm polynomial, whereas a determinant-one outer normalizer element multiplies it by $-1$. Arithmetic transport on $C$ uses a normalizer element of cyclotomic determinant with outer sign the twisting character. This follows from the definition of the quadratic twist, since on the original oriented curve the arithmetic transport is by the Cartan and the outer coset is the deck involution. Hence the multiplier on the norm form is the determinant times that sign. Its square class is the character of $T$, by the quadratic cyclotomic character of $\mathbf Q(\sqrt{-p})$. On fixing $F$ the multiplier lies in $\{1,-1\}$ and it is $+1$ exactly on fixing $E$. Inverting the convention for transport merely inverts the multiplier and leaves the same assertions.

## 2. Products on a single square class of signed norms

Choose the real pairing frame with norm
$$
                             Q_h(x,y)=(D/h)x^2+h y^2.
$$
Here $D$ is a square since the form is anisotropic and $-1$ is nonsquare. On the two axes the nonzero signed norms therefore have the **same** square class. Use only the opposite class, called inactive below. Each unsigned color has one such signed representative. In the indexing of the splitting calculation it is the inactive member of $[4h_0v^2]$, $h_0^2=D$. For each of these signed norms take the opposite pairs of vectors of that norm. There are $(p+1)/2$ pairs, all off the axes. Write the vectors in half coordinates $(2x,2y)$ and choose representatives $1\le x\le s$, pairing $y$ with $-y$.

Let $V$ be the inverse simple input summand to $\psi$, of dimension $f$ in the binary functions of $v$. For $e\in V$ choose integral lifts $b_v\in\{0,\pm1\}$ with sum zero, possible by even support. Form the product
$$
                    W_e=\prod_v\ \prod_{\text{chosen pairs at }v}
                                    g_{(2x,2y)/p}^{\,p b_v}.            \tag{4}
$$
We give the descent details, since using only one of the two signed classes changes the curve.

The full-level criterion and transformation formulas are those in §1 of the norm minus $p$ theorem. The total exponent is zero, the quadratic sums vanish modulo $p$ by the factor $p$, and the even lifts give the parity conditions. In the $p$-th powers the ambiguity from shifts by even integral vectors disappears. Negating a vector changes the sign. One may choose the transversals in (4) by scalar transport from one signed color, since every other norm here is its square multiple. This makes no change to (4): a scalar takes a mirrored pair of representatives to a mirrored pair, with either both or neither negated on restoring the specified range of $x$. In the norm-one stabilizer the permutation signs on a transported transversal are independent of the color, since scalar transport commutes with this stabilizer. Their product in (4) is one by the zero sum. These arguments include norm-preserving reflections. The common modular multiplier cancels, and the determinant action transports the second coordinate as in the norm theorem. Thus (4) gives a modular unit on $C_E$. Conjugacy over $T$ translates the input by square roots of the odd multipliers, without a sign from scalar transport. The nontrivial automorphism $\iota$ over $F$ interchanges the two signed classes.

At the selected cusp **the leading coefficient is one and the order is even**. In fact in each mirrored pair the two initial phases cancel by using $y,-y$, the first coordinates already lying strictly between zero and one after division by $p$. In the parameter $w^p=Q_{\rm Tate}$ their combined order with the power $p$ is
$$
                p^2 B_2(2x/p)=4x^2-2xp+p^2/6 .
$$
The last terms cancel over the product and the others are even. These facts hold unchanged for every conjugate over $T$, since the signed block stays inactive in this frame. On either real path the values of all these products are positive: they have positive leading sign at either sign of $w$, are real there by the paired products, and have no zeros or poles in the upper half-plane.

At every other cusp the leading coefficient is a unit. Indeed on the distinguished line there is either no pair or exactly one pair for each of the chosen signed colors, and the sine contributions in the latter case have equal valuations above $p$ and total weight zero. All remaining phases are roots of unity. The normalized series have integral coefficients with constant one by the Siegel products. Thus $W_e$ and its inverse are integral over the cyclotomic integers adjoined $j$ by taking the monic product over all geometric sheets and removing the successive leading powers of $j$. Equivalently the same argument can be made after adjoining the twisting constants. The orders at true poles are multiples of $v_q(B)$, hence all finite valuations of $z=W_e(P)$ in $E$ are even.

## 3. The square class at the actual point

The norm $z\iota(z)$ is the full unsigned product on the input $e$ up to a sign and squares. To see this, pair (4) with its opposite signed translate and compare the combined opposite pairs with the half products of signed descent. The $p$-th powers remove lift phases. Changing the transversals only changes signs. An integral zero-sum vector of exponents on the unsigned colors is the transpose difference of an integral adjacent vector, and taking $p$-th powers preserves its class modulo squares. In the odd augmentation space this realizes exactly the input $e$.

The value of this unsigned product is a square up to sign in $F$ by (1). Indeed on the selected signature component the formula is $u(\sqrt x)+u(a_0\sqrt x)$, which vanishes identically. We use the one-sided unit and class calculation of §3 of the progression theorem, which only needs odd order of the group of the field in that argument, here $F$. The norm class has no constant ambiguity: (4) modulo squares is a linear map on this input (differences of balanced lifts by twice a zero-sum vector give exact squares), equivariant for the odd action. Its norm has image on the nontrivial simple component $S$ of signature functions spanned by the orbit of $\psi$. A rational sign has trivial action. Therefore
$$
                                 z\iota(z)\in F^{\times2}.
$$

By quadratic Hilbert 90 the class of $z$ comes from $F$. As in §2 of [the first even layer theorem](R2119-split-directions-from-the-first-even-layer-when-the-odd-value-map-vanishes.md), on $S$ its preimage is unique since the only kernel class besides the identity defines $E/F$ and is fixed by the odd action. Let $z_0$ represent this preimage. Its valuations modulo two vanish away from $pd$ by even valuations upstairs and the discriminant $pd$ of $T$. The prime over $p$ contributes nothing on $S$ since it is unique. For $q\mid d$ the permutation module on the primes over $q$ in $F$ has no $S$ component by (2): the decomposition group is generated by $[q]$ and acts trivially on this permutation module. Thus every finite valuation of $z_0$ is even. The one-sided class calculation in $F$ now puts $z_0$ in the unit component modulo squares. Every real embedding of $F$ extends to one fixing $T$, where (4) was positive. Signature injectivity on $S$ proves
$$
                                  W_e(P)\in E^{\times2}.                 \tag{5}
$$

The square roots in (5) are geometrically independent. The mod-two first Fourier coefficient test of §2 of [the circular-unit theorem](R2119-no-loss-to-the-class-group-on-the-signature-components-and-a-lift-criterion-with-arbitrary-poles.md) works for this signed weight function on the punctured plane: it is even under negation of a vector, and the factor $p$ in (4) is odd. If the product is a geometric square, that test forces the function to be constant on every affine line missing zero and hence on every nonzero vector. It vanishes on the unused class and is nonzero somewhere for every nonzero input. This proves independence also for sums across orbits.

## 4. Uniform estimates on the twisted curve

For each nonzero input use $Z^2=W_e$ on $C_E$. Its initial coefficients at the chosen cusp are $\pm1$. The roots at $P$ and signs of local branches at this cusp give labels just as in [the mass argument](R2119-a-fifth-power-height-bound-and-simultaneous-balance-of-the-masses-on-the-split-lifts.md). At a pole use the unique place of $E$ visiting that cusp, and at infinity the chosen real embedding. In multiplying roots remove the square from changing balanced lifts, whose square root is itself of the form (4) with integral zero-sum exponents, hence has leading coefficient one and even order there.

We verify the size changes to [the character-period argument](R2119-simultaneous-vanishing-on-a-cusp-orbit-and-a-height-bound-by-the-character-period.md) and [its derivative proof](R2119-an-order-p-forced-zero-and-a-fourth-power-height-or-balance-alternative.md). Over $\mathcal K=\mathbf Q(\zeta_p)$ the geometric oriented curve can be used before twisting, since we may evaluate its functions on the chosen point over $\mathcal K E$. Its degree over $j$ is $2sp$. Use the $ps$ previous integral basis functions $g_i$ and their products with $p r$, where $r$ is the line product of the norm minus $p$ theorem. This gives a basis over $\mathcal K(j)$: the geometric deck element inverts $r$, which has a nonzero cusp order. The factor $p$ clears either leading sine constant of modulus $\sqrt p$ or its inverse, and the normalized expansions are integral. These extra factors cost $O(p^2)$ in pole order and in logarithm on the fixed circles. They are modular units up to a constant. All equations at the single selected branch are over $\mathcal K$ since its parameter and the normalized expansions in the full-level frame are cyclotomic and the square root has initial sign one or minus one. In particular the coefficient construction involves **no** height or discriminant cost for $T$. On summation over $\mathcal K E$ the extended embeddings above the selected embedding of $E$ use the same branch, by its real parameter and sign. The other embeddings of $E$ permute the twisted cusps freely as above.

For (4) the crude order bound at any cusp is $O(p^4)$, counting $O(p^2)$ pairs, each with order $O(p)$ before taking the $p$-th power. The absolute exponent sum per positive Fourier index is $O(p^3)$. On the fixed circles this costs $O(p^3)$ after stripping the monomial, in addition to $O(p^2\log p)$ for initial factors. Write $s'=2s$ and set
$$
              M=p\lceil C_1 p^3/\eta\rceil,\qquad
              L=\lfloor(2-4\eta)s'M\rfloor-M,\qquad \eta=\delta/100 .
$$
With $0\le a\le M/p$, use $j^a$ times this basis and either $1$ or $Z$. Each underlying pole allowance is $M+O(p^4)$, at most $(1+\eta)M$ for $C_1$ large. Vanishing to order $L$ at one selected branch leaves surplus $\gg\eta s'M$. The coefficient box estimate gives logarithmic sizes $O(\eta^{-1}s'M)$ exactly as in §2 of the character-period argument, using denominators $4^l$ at normalized index $l$.

Apply $2pj(j-1728)d/dj$ up to $p^3$ times. The oriented congruence cover is unramified off $0,1728,\infty$, and the further square root is étale off the cusps. Integrality follows from the same recursion for $A_h+B_hZ$, since the normalized products in (4) have integral exponents. The shift in each order is at most $p^4$ and the fixed-circle differentiation loss is $O(p^3(p+\log p))$ by taking successive margins of order $1/p^3$. These are within the allowances above. Thus for sign imbalance $>\delta H$ any nonvanishing derivative gives $H\ll\delta^{-2}p^2$ by the same product formula, using $s'$ in place of $s$. Otherwise the norm polynomial has a root of multiplicity at least $p^3+1$ at $J$. Its integral coefficients have logarithmic sizes $O(p^2\eta^{-1}s'M)$ by the circle bound on the $2s'p$ sheets. Dividing by the multiplicity gives $H\ll\delta^{-2}p^4$. This proves the alternative, and for integral points (3) follows by taking $\delta=1/4$.

The restriction (2) concerns the actual Cartan field. The descent proof explains why a ramified prime splitting completely in the indicated subfield can still obstruct the argument.
