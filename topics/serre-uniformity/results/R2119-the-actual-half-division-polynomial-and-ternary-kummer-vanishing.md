# R2119 — The actual half-division polynomial and a vanishing ternary Kummer class

Complete extended source: blob `e146c76d0c2f58d8761bcedec5b0b5b98fbbd2c8`, 21,888 characters. Its first 14,618 characters are exactly the previously audited corrected source `dd2509b5cfcdf0177773b1a7fcc89c20c27f3454`; the additional 7,270 characters give §5. Root and height independently read the entire addition. The earlier 13,770-character source was superseded before publication. Root read the corrected full text; height identified and checked the necessary trace/corestriction argument in §2. Root independently checked the root-difference divisor, the two distinct conjugation characters, the common good models and the strict logarithm threshold.

Let $p>37$ be an actual nonsplit-normalizer prime of a non-CM elliptic curve $E/\mathbf Q$, with $p=5\bmod12$. Fix a rational short equation $y^2=x^3+Ax+B$, its discriminant $\Delta$ and $J=j(E)$. The fields and the point used here are
$$
 F=\mathbf Q(\sqrt{p\Delta}),\qquad k=\mathbf Q(\sqrt{-3p\Delta}),\qquad
 W_p=(X,Y)\in B_{46656p^3/\Delta}(\mathbf Q).
$$
In particular $W_p$ is the specific signed half-set lift in [the marked three-isogeny theorem](./R2119-the-marked-three-isogeny-and-the-virtual-unit-of-the-actual-neighbor.md), formula (4). Put $\gamma_p=Y-\sqrt{46656p^3/\Delta}\bmod F^{\times3}$. Changing the chosen square root inverts its class. The curve coefficient $B$ in the short equation is nonzero, since $J\ne1728$.

We give a formula for the actual global class using the abscissas of the $p$-division of $E$. It also tests its local triviality at three without a cubic-extension ambiguity. Its ternary consequence is the following. If
$$
 v_3(J)\ge10,\qquad
 B\notin\mathbf Q_3^{\times3}\quad\hbox{or}\quad
 K_{p,3}=\mathbf Q_3(\sqrt{-3}),                                      \tag{1}
$$
where the first inequality is required in both alternatives and $K_{p,3}$ denotes the completion of the original Cartan field, then $\gamma_p$ is trivial above three. Both alternatives are invariant under rational quadratic twist and rational change between short equations. The irreducible marked cubic of the [mirror conductor theorem](./R2119-the-actual-cubic-descent-field-and-its-conductor-dividing-eighteen.md), if it exists, gives an extension of $k$ split at every place above three. Hence its conductor in that theorem divides $2\mathcal O_k$. If the dyadic factor is also absent, for example when $v_2(J)<8$, this same cyclic cubic is everywhere unramified. In that case $3\nmid h(k)$ forces $Y_p\in6C_p(\mathbf Q)$, where $C_p=B_{-1728p^3/\Delta}$ and $Y_p$ is the original signed neighbor. The same implication holds if the available splitting ideals span the minus part of the ordinary class group modulo three.

## 1. A root-difference identity for an odd isogeny

Write $T_i=(e_i,0)$ for the three nonzero two-torsion points. For a line $U\subset E[p]$ let
$$
 D_U(Z)=\prod_{Q\in (U\setminus\{0\})/\{\pm1\}}(Z-x(Q)).
$$
Let $e'_i$ be the abscissa of the image of $T_i$ on $E/U$, with the quotient differential normalized by pullback. Write its rational abscissa function as $f_U(x)$. On the source $x$-line its divisor gives
$$
 f_U(x)-e'_i=(x-e_i)
  \prod_{Q\in(U\setminus\{0\})/\{\pm1\}}
      \left(\frac{x-x(T_i+Q)}{x-x(Q)}\right)^2 .                    \tag{2}
$$
In fact the zero at $x=e_i$ is simple because the involution ramifies on both source and target there. Every other zero over the target's two-torsion abscissa is double on the $x$-line, with the pair $T_i\pm Q$ giving the same abscissa. The poles at the nonzero kernel abscissas are double, and the pole at infinity is simple. At infinity $f_U(x)/x$ tends to one by the normalized differential (use $x=t^{-2}+\cdots$). This fixes the constant in (2), independently of a possible additive translation on the target.

For three different indices $i,j,k$ the chord through $Q$ and $T_i$ gives
$$
 x(T_i+Q)=e_i+\frac{(e_i-e_j)(e_i-e_k)}{x(Q)-e_i}.
$$
At $x=e_j$ the numerator inside the square in (2) is consequently $(e_j-e_i)(x(Q)-e_k)/(x(Q)-e_i)$. Thus
$$
 e'_j-e'_i=(e_j-e_i)^p
             \left(\frac{D_U(e_k)}{D_U(e_i)D_U(e_j)}\right)^2 .
$$
The signs from replacing $x(Q)-e_a$ by $-(e_a-x(Q))$ disappear under the square. Dividing two such identities gives the orientation-sensitive formula
$$
 \frac{e'_i-e'_k}{e'_i-e'_j}=
       \left(\frac{e_i-e_k}{e_i-e_j}\right)^p
       \left(\frac{D_U(e_j)}{D_U(e_k)}\right)^4 .                    \tag{3}
$$
All the denominators here are nonzero, as a nonzero point of order $p$ cannot equal a two-torsion point up to sign.

## 2. A single half polynomial detects the actual class

Use the original negative half of the $p$-lines in the definition of $W_p$, and put
$$
             G_-(Z)=\prod_{h(U)=-1}D_U(Z).
$$
This monic polynomial has degree $(p^2-1)/4$ and lies in $\mathbf Q(\sqrt p)[Z]$. The Galois character of the signed partition is $(\cdot/p)$, and its kernel preserves this set of lines. Write
$$
              S=\mathbf Q(E[2],\sqrt p,\mu_3).
$$
It contains $F$ because $\sqrt\Delta$ is the discriminant radical of the three two-torsion abscissas. In $S^\times/S^{\times3}$ one has, up to the single inversion corresponding to the orientation of the radical,
$$
                  \gamma_p^{\ \pm1}
                      =\left[\frac{G_-(e_j)}{G_-(e_k)}\right].         \tag{4}
$$
Indeed the marked three-isogeny formula (3) on $E/U$ gives the class of $P_U(i)$ as the ratio on the left of (3). All terms use the same orientation: transport of the ordered triple of two-torsion labels through the quotient and the normalized factor $a_U$ identifies the kernel generators with one fixed sign, independent of $U$, by §2 of that theorem. The scaling of the ordinate by $a_U^{-3}$ and the final twist by the cube of $\sqrt p$ do not change the classes. The negation of the sum corresponds to inversion. The Kummer map is a homomorphism; (3) over all the negative lines removes the original ratio since $p(p+1)/2$ is divisible by three. The fourth power on the right of (3) induces the identity modulo cubes. To see the identity over $S$ itself, separate the negative lines into $G_S$-orbits. For a representative $U$ the normalized quotient, the chosen two-mark and its transported point are defined over the stabilizer field $S(U)$. The Kummer class of its elliptic trace to $S$ is the corestriction of its Kummer class: choose an isogeny preimage over an algebraic closure, sum its translates over coset representatives, and take the coboundary of that sum to obtain the corestriction cocycle. On the cube radicands this corestriction is the field norm because the root of unity and the radical defining the descent are fixed over $S$. Consequently each elliptic orbit-sum contributes the product of its conjugate ratios already in $S^\times/S^{\times3}$, including the norms of any cube factors from the scalings. Multiplying these norms proves (4) in the stated small field without passing to the full division field and inferring descent of a cube from there.

Here restriction to $S$ detects whether this class is zero; in particular a cube on the right of (4) implies that the original $Y_p$ belongs to $6C_p(\mathbf Q)$. The same assertion holds at a place of $\mathbf Q_3$ for the class at every place of $F$ above three. We prove the group-theoretic point in both cases. Let $l$ be $\mathbf Q$ or $\mathbf Q_3$, fix an algebraic closure, and form all indicated composita there. Denote by $L=l(\sqrt\Delta,\sqrt p,\mu_3)$ the elementary two-extension and put $S_l=L\,l(E[2])$. If $\gamma_p$ is nontrivial locally or globally, adjoining its cube root over $L$ gives a cyclic cubic extension, since descent from $L$ to $F$ has prime-to-three degree. For split $F\otimes l$ choose either factor; their classes are inverse. The marked cubic construction equivalently says that the conjugation action on this cubic Galois group over $L$ is the character of $l(\sqrt{-3p\Delta})/l$. This also follows directly: the quadratic involution of $F$ inverts the radicand class by its cube norm, and the action on $\mu_3$ contributes the sign of $-3$. In the special case that either radical is already split over $l$ its sign is just the trivial character.

On the other hand, $\operatorname{Gal}(S_l/L)$ has order one or three, by the permutation action on $E[2]$ and $\sqrt\Delta\in L$. If it has order three, the conjugation action of $\operatorname{Gal}(L/l)$ on it is the sign of $\Delta$: the normal three-cycle subgroup in the permutation group of three letters is inverted precisely by an odd permutation. These two character actions differ, because $-3p$ is nonsquare over both $l=\mathbf Q$ and $l=\mathbf Q_3$ (at three it has odd valuation). A nontrivial cube-root extension of the former kind cannot be a subfield of $S_l$. This proves the required injectivity on the specified class, without claiming injectivity for every cube class under this cubic base change.

## 3. Matching the true $2p$-division near the ternary CM fiber

Normalize $v(3)=1$ and let $j_3=v(J)\ge10$. On putting $a=v(A)$ and $b_0=v(B)$ one has
$$
                           j_3=3a-2b_0 .
$$
Indeed $J=1728\cdot4A^3/(4A^3+27B^2)$, and $j_3>3$ forces $3a>3+2b_0$. Choose $\lambda^6=B,\ \tau^4=3$ in a finite Galois extension. Compare $E$ with the local curve $E_*:y^2=x^3+B$, using the very same coordinates on both curves,
$$
                   x=\lambda^2(\tau^2 x'-1),\qquad
                   y=\lambda^3\tau^3 y' .
$$
The equation of $E_*$ becomes
$$
             y'^2=x'^3-(3/\tau^2)x'^2+(3/\tau^4)x'.
$$
It has good reduction: its reduction is $y'^2=x'^3+x'$ in characteristic three. The two additional terms on the right for $E$ are $(A/\lambda^4)\tau^{-4}x'-(A/\lambda^4)\tau^{-6}$. The equations, including their origins and group laws, coincide modulo the ideal of valuation at least
$$
                        m=j_3/3-3/2>3/2 .                              \tag{5}
$$
The two are consequently good elliptic schemes over the valuation ring. Their groups of $2p$-division points are finite étale, since $2p$ is invertible there. The identification on the common elliptic scheme modulo this ideal lifts uniquely to the finite étale groups over a henselian valuation ring. In particular corresponding geometric torsion sections, over a sufficiently large finite extension, agree modulo the same ideal. One can work throughout with a sufficiently large finite Galois extension containing all parameters and torsion coordinates. This uses the equivalence for finite étale algebras over a henselian pair, including the uniqueness of lifting homomorphisms. [Stacks Project, Lemma 15.13.2](https://stacks.math.columbia.edu/tag/09ZL)

The identification respects the full local Galois action on the original short models. Indeed Galois acts through the same changes of the primed coordinates on the two sides. On $x'$ this is an affine map with unit linear term and integral constant: its possible translated constant is a unit times $(1-\xi)/\tau^2$, with $\xi$ a cube root of unity and $v(1-\xi)=1/2$ when $\xi\ne1$. On $y'$ the change is multiplication by a unit. Thus the common reduction at depth $m$ is equivariant, and uniqueness of the finite étale lifts proves the assertion. This argument does not require good reduction over the ground local field.

Transport the actual nonsplit Cartan and negative half on $E[p]$ to $E_*[p]$ by this identification. The CM map $\omega:(x,y)\mapsto(\zeta_3x,y)$ on $E_*$ acts in this transported Cartan under either alternative in (1).

* If $K_{p,3}=\mathbf Q_3(\sqrt{-3})$, take over this ramified quadratic field a residue-degree-one arithmetic Frobenius. It commutes with the $E_*$ endomorphism $\omega$ and belongs to the actual Cartan. Its determinant on $p$-division is $3\bmod p$, a nonsquare for $p=5\bmod12$. Hence it is a nonscalar Cartan element, and its centralizer is precisely that Cartan.
* If $B$ is a noncube in $\mathbf Q_3$, its cube root generates a ramified cubic: the irreducible pure cubic is not Galois, whereas an unramified cubic would be Galois. The three-degree ramification persists after adjoining $\mu_3$ and after any further extension of degree prime to three. The curve $y^2=x^3+1$ becomes good over $\mathbf Q_3(\tau)$ by the displayed change for $\lambda=1$. Over a Galois extension of degree prime to three containing $\tau,\mu_3,\sqrt B$, it therefore has unramified prime-to-three torsion. The isomorphism from $E_*$ to this curve uses $\lambda^2,\lambda^3$, so its inertia on $E_*[p]$ contains $\omega$ or its inverse: an inertia generator for the remaining cubic multiplies $\lambda^2$ by a primitive cube root and fixes $\lambda^3$. An order-three element in the nonsplit normalizer lies in the Cartan, since the exterior quotient has order two.

In either case the negative half-set is $\omega$-stable: its original rotation sign is the quadratic character of the determinant, and this order-three element has determinant one. On the CM short coordinates the three $e_i^*$ are the roots of $x^3=-B$, cyclically permuted by multiplication by $\zeta_3$. Write $G_-^*$ for the half polynomial of the transported set. Its roots are stable under that multiplication, and its degree $(p^2-1)/4$ is a multiple of three. Monicity gives $G_-^*(\zeta_3 Z)=G_-^*(Z)$. In particular the ratio for any two different $e_i^*$ is **exactly one**.

## 4. Descent of the unit congruence

For every relevant nonzero $p$-torsion pair and nonzero two-torsion section the difference of their abscissas in either good primed model is a unit. In fact reduction is an isomorphism on prime-to-three geometric torsion; equality of abscissas would identify the reduced points up to sign, contradicting their orders. Their coordinates are affine integral for the same reason, since none reduces to the origin. The quotient of the two products in (4) is unchanged when the common $x$-coordinate is replaced by a primed one: each difference acquires the same factor $\lambda^2\tau^2$ and the two products have the same number of factors.

Under the comparison of torsion sections, each such unit is congruent to its partner on the CM curve modulo valuation $m$. Taking products and quotients preserves this precision regardless of their number; the calculation involves no division by a sum of units. The unit on the right side of (4) is therefore $1$ modulo valuation at least $m$. Although the factors can lie in a much larger torsion field, the product ratio belongs to $S_l$ for $l=\mathbf Q_3$. Its distance from one is an intrinsic valuation, so the congruence is valid in this very field. For a finite extension of $\mathbf Q_3$, the logarithm and exponential are mutually inverse on elements of positive depth greater than $1/2$, in the normalization $v(3)=1$. By (5), dividing the logarithm by three still leaves depth greater than $1/2$; exponentiating yields a cube root of the ratio in $S_l$. The local restriction argument of §2 gives triviality of the specific $\gamma_p$ in $F$ at three. In the mirror field the resulting cubic Kummer extension is thus locally split even after descent from the prime-to-three compositum in §2. This proves (1) and the stated conductor and ordinary class consequences.



## 5. The $1728$-contact and the other ternary comparison

Fix $q\ge5$ with $q=1\bmod4$ and $v_q(J-1728)>0$. It cannot be $p$: the original representation forces potentially good supersingular reduction at $p$, whereas $j=1728$ in characteristic $p=1\bmod4$ is ordinary. The latter follows at once from the nonzero Hasse coefficient of $x^{p-1}$ in $(x^3+cx)^{(p-1)/2}$ for $c\ne0$.

If $v_q(J-1728)$ is odd, then $F$ is ramified at $q$ by $\Delta(J-1728)=c_6^2$. Every local norm-cube class there is trivial. In detail its valuation is a multiple of three and can be removed by a cube; on residue units its norm is the square of its residue. Thus that residue is a cube, and all principal units are cubes because $q\ne3$. This case does not provide a split prime in $k$.

For even $v_q(J-1728)$ the local curve has a quadratic twist with good reduction. In residue characteristic at least five the automorphism group of its good $1728$ fiber has order four, so the tame defect is one, two or four; the last case requires odd minimal discriminant valuation in the formula $12/\gcd(12,v_q(\Delta_{\min}))$. A quadratic change of twist leaves the $p$-lines and sign intact, and the root ratio (4) unchanged since both products have the same degree and all abscissas have the same scaling. On the good twist the ordinary special fiber has full geometric endomorphism order $\mathbf Z[i]$, since it contains $i$ and that quadratic order is maximal. Write its Frobenius as $\pi=a+bi$, with $q=a^2+b^2$ and $b\ne0$. The representing matrix on $p$-torsion for $i$ has the two distinct eigenvalues $\pm\sqrt{-1}$ in $\mathbf F_p$; indeed its endomorphism polynomial is $X^2+1$ with determinant one and $p=1\bmod4$.

Let $P=p^h$ be any attained matrix normalizer level of the original curve. If $P\nmid b$, then $p\nmid b$. To prove it suppose $0<v_p(b)<h$. The reduction of $\pi$ is scalar nonzero, so the full matrix is in the Cartan modulo $P$. Subtraction of the scalar $a$ and division by $p^{v_p(b)}$ gives a nonscalar element of its Cartan algebra modulo $p$, by the saturated-lattice argument of the [mirror conductor theorem](./R2119-the-actual-cubic-descent-field-and-its-conductor-dividing-eighteen.md), §5. This is impossible because the element in question is a nonzero multiple of $i$, whose two characteristic roots are distinct and split, whereas a nonscalar element of the nonsplit Cartan algebra has irreducible characteristic polynomial over $\mathbf F_p$.

Now $p\nmid b$ means $\pi\bmod p$ is split regular. Thus it belongs to the exterior coset of the actual normalizer and has trace zero. Consequently $a=0\bmod p$ and the geometric $i$ acts on $E[p]$ as a scalar multiple of $\pi$. In particular $i$ normalizes the actual Cartan. It preserves both halves of the $p$-lines. To check this for exterior elements as well, write such an element as $z\mapsto t\bar z$ on $\mathbf F_{p^2}$: the corresponding line norm squareclass changes by $N(t)$ and the determinant is $-N(t)$. Since $-1$ is square modulo $p$, the change of the half sign equals the quadratic character of the determinant on both normalizer cosets. The determinant of $i$ is one.

The reduced short curve has a two-torsion point of abscissa zero fixed by $i$ and the other abscissas are opposites. Use the zero mark for index $i_0$ in (4), lifting it uniquely to a rational nonzero two-torsion point on the good twist over $\mathbf Q_q$ by Hensel. The abscissas of all reduced nonzero $p$-torsion are finite, and different from those of nonzero two-torsion. Therefore the ratio in (4) is a unit in good coordinates. On the reduced curve the CM map acts by $x\mapsto-x$. The half polynomial is even since its root set is preserved and its degree $(p^2-1)/4$ is even. Its values on the two opposite abscissas agree, so that (4) is one in the residue field. The ratio is a local cube in $S_q=\mathbf Q_q(E[2],\sqrt p,\mu_3)$ by Hensel. There is no cubic descent loss: because of the rational two-label just exhibited, the local two-division field has degree at most two, and the other adjoined fields are quadratic. We obtain triviality of $\gamma_p$ locally above $q$, and complete splitting in $T_p$ when $q$ splits in its mirror $k_p$.

Thus every such ordinary $1728$-contact $q<P^2$ gives the local conclusion, regardless of its multiplicity. For fixed $q$ and the same original curve, the absolute value $|b|$ in the good case is common to all $p$ since all good twists have Frobenii differing only by sign. Distinct attained primes at which the mirror is split and the marked cubic fails to split satisfy $\prod p^{h_p}\mid |b|\le\sqrt q$. These are tests at the other endpoint from the ordinary $j=0$ tests in the mirror theorem.

Finally there is a ternary assertion on the $1728$ side itself. Suppose that $w=v_3(J-1728)\ge10$ and that either $v_3(A)$ is odd or the original Cartan field splits at three. Then $\gamma_p$ is locally a cube above three. To prove it use the exact CM curve $E^\dagger:y^2=x^3+Ax$ with the same $A$. In their common coordinates $x=\lambda^2 x',\ y=\lambda^3 y'$, $\lambda^4=A$, the CM equation is $y'^2=x'^3+x'$ of good reduction at three; the only other term for $E$ is the constant $B/\lambda^6$. One has $w=6+2v_3(B)-3v_3(A)$: higher contact with $1728$ requires $v_3(27B^2)>v_3(4A^3)$ from the formula for $J-1728$. Thus the curves agree to depth $(w-6)/2>3/2$. The common descent scales the good coordinates by units (without a translation). The proof of §§3–4 applies to their exact joint $2p$-torsion and to all the unit root differences.

For $v_3(A)$ odd, the fourth-root twist has tame inertia of order four: over the unramified $\mathbf Q_3(i)$, adjoining $\sqrt[4]{A}$ has ramification index four from its valuation. The reference $y'^2=x'^3+x'$ is already good, so that the transported inertia on $E^\dagger[p]$ contains $i$ or $-i$. It follows that $i$ normalizes the actual Cartan. For $v_3(A)$ even, the reference becomes good after a quadratic twist: absorb the even uniformizer valuation in the square of the rational twisting parameter, leaving a unit coefficient and hence a good short curve. If the Cartan field splits at three, take its local good Frobenius matrix $\pi$. It belongs to the actual Cartan since the twist is scalar on the representation. The good $j=1728$ curve over $\mathbf F_3$ has trace zero (it is supersingular; directly both unit coefficients give trace zero), and determinant three. In particular $\pi$ is nonscalar on $p$-torsion, since its characteristic polynomial $X^2+3$ is separable modulo $p$ and its discriminant is a nonsquare there. Frobenius carries $i$ to $-i$ over this residue field, hence $i\pi i^{-1}=-\pi$. It follows that $i$ normalizes the whole actual Cartan algebra $\mathbf F_p[\pi]$. These facts on the good reference's $p$-torsion apply to the transported action on $E^\dagger[p]$.

In both cases the determinant-one $i$ preserves the signed half-set. On $E^\dagger$ take the marked root zero, the other two roots being opposites. Its half polynomial is even, giving ratio one identically. The argument at precision greater than $3/2$ gives a cube in $S_3$ and then in $F$ locally by §2. As in (1), the resulting marked cubic extension over its mirror has no ternary conductor.


## 6. Descent and precision checks

The proof has two different descent steps. Formula (4) is an equality in the small field \(S\) itself, proved with elliptic traces and Kummer corestriction over each orbit of the original half-set. Once the formula is established there, the particular original class is detected by restriction because its potential cubic kernel has conjugation character \(\chi_{-3p\Delta}\), while the only possible cubic part of the two-label extension has character \(\chi_\Delta\). Their quotient \(\chi_{-3p}\) is nontrivial over both \(\mathbf Q\) and \(\mathbf Q_3\). Neither step assumes injectivity after an arbitrary extension whose degree is divisible by three.

The isogeny identity (3) also retains its actual exponents: the factor from the old root ratio is raised to \(p\) for each line, and the kernel-polynomial ratio is raised to four. Multiplication over precisely \((p+1)/2\) original negative lines kills the first class modulo cubes and leaves the second unchanged. No artificial choice of signs for individual quotient marks is allowed.

For clarity, the two model errors in §3 have valuations \(j_3/3-1\) and \(j_3/3-3/2\); the smaller is the stated \(m\). The inequality \(j_3\ge10\) implies \(m\ge11/6>3/2\). At any finite extension, in the normalization \(v(3)=1\), logarithm and exponential are inverse at depth \(>1/2\); division of the logarithm by three loses exactly one unit of depth. Thus the cube root of the single product ratio lies in the same finite small field, with no degree enlargement. The number of factors does not reduce precision, because every factor and every denominator is a unit in the common good coordinates.

The finite étale comparison uses [Stacks, Lemma 15.13.2, tag 09ZL](https://stacks.math.columbia.edu/tag/09ZL), with the valuation ring of a finite extension and its positive-depth ideal. This is a henselian pair. Its full faithfulness applies to group laws and to the Galois-compatible identifications on the truncated common model. The affine coordinate change has integral translation since \(v(1-\zeta_3)=v(\tau^2)=1/2\); hence it preserves the required precision.

Combining this vanishing at three with any proved absence of the dyadic conductor yields the ordinary class-group criterion stated at the start. It applies to the original mirror field and the original marked point. Its conclusion is six-divisibility of that point; a nontrivial ordinary three-class is forced only if this specific divisibility is separately excluded.


## 7. The second endpoint: scope and local descent

The new §5 proves a local statement about the same specified class, independently of whether that class is globally nonzero. For the ordinary contact primes (q\equiv1\pmod4), odd contact order makes the norm-cube field ramified and its local norm kernel trivial. In the even-order case the good quadratic twist supplies a rational two-label at (q); consequently the small local field used in the polynomial identity has degree a power of two. This is the reason descent of the residue-one cube is valid here, including places where the character comparison of §2 alone would not suffice.

At a true matrix level (P=p^h), the alternative (0<v_p(b)<h) in the Frobenius coefficient is excluded by saturation of the original Cartan algebra. The exceptional divisibility is therefore by the whole attained (P). The same coefficient of the same good twist is used for all the primes in the product bound; changing a good quadratic twist changes only its sign.

For the additional ternary test, (v_3(J-1728)\ge10) gives common-model precision ((v_3(J-1728)-6)/2\ge2>3/2). The determinant-one order-four CM automorphism preserves the actual half-set in both stated alternatives. These hypotheses are sufficient criteria and are not asserted to exhaust shallow or other ternary inputs. The original ordinary-class and six-divisibility consequences remain conditional on the proved dyadic hypotheses and on the specified point, as stated above.
