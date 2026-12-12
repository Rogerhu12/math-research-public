# R2471 — Inert auxiliaries prescribe the original ordinary angular row and detect the complete cubic derivatives

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-inert-auxiliaries-prescribe-the-original-ordinary-angular-row-and-detect-the-complete-cubic-derivatives.md)。以下保留全部证明正文。

# Inert auxiliaries prescribe the original ordinary angular row and detect the complete cubic derivatives

Put $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+225$, $B:y^2=x^3+2025$, $E_1:y^2=x^3+1$. Fix independent $P_1,P_2\in A(\mathbf Q)$ and $Q=(-9,36)\in B(\mathbf Q)$. Let $r$ be a sufficiently large strong split study prime, split completely in the fixed old Galois field $F$ of the [integral angular rows](../notes/2026-12-12-simultaneous-integral-kummer-control-of-the-exact-angular-rows-with-one-digit-separation-from-the-old-points.md). Enlarge $F$ once to contain the old cubic ring class field, $\mu_{120}$, and the real sixth roots giving the identifications of $A,B$ with $E_1$. Include the ordinary old marking and the original coefficients of its differential. The enlargement only restricts the progression of study primes. Use the same nonzero original shifted component, available at these sufficiently large strong primes by [wild specialization](../notes/2026-12-11-every-finite-wild-character-in-the-exponent-one-ordinary-component-of-the-original-marked-abel-logarithm.md), or simply retain nonvanishing of the original shifted component as a hypothesis.

Write $e=r-1$, $\Delta=(\mathbf Z/r)^\times$, and let $\alpha$ be the originally marked prime above $r$, $\rho=\bar\alpha$. Set
$$
 I=\{b\in(\mathbf Z/e)^\times:b\equiv1\bmod6\},\qquad d=|I|=\varphi(e)/2 .
$$
For $b\in I$ take the genuine divided angular point $Z_b=\alpha^{-m_b}e_b\sum_i d_i(v_b)f_i(P_{\zeta_r})$ in the $\alpha$-primary completion of the orbit-point group. Here $e_b$ is the positive exponent-$b$ idempotent, $m_b$ is maximal global division, and $b=1$ uses the original coefficient embedding. Choose one complex conjugation $c$. For the reflected row use the actual conjugate $cZ_b$, with its conjugated marking and coefficients. It is on the $\rho$-line at exponent $-b$, since $c$ inverts $\Delta$. Identify its Tate coordinate with the first by $c$. This convention makes the reflection identities literal, including any change in the old test vector.

Let $S=\operatorname{Sel}_r(A/\mathbf Q)$ and $s=\dim_{\mathbf F_r}S$. At an inert auxiliary $\ell\equiv-1\bmod120r$ use the finite local Kummer coordinates of $S$ and of $Q$ at arithmetic $\ell^2$-Frobenius. Each rational input gives a point on the positive reflection line. Denote the resulting linear form and scalar by $y\in S^*$ and $z\in\mathbf F_r$, using the $\alpha$ coordinate and the real isomorphism for each curve. These are coordinates on the two lines. In particular, for the old rational points the values represent $-[(\ell+1)/r]$ times reduction, including when $r^2\mid\ell+1$.

**The joint image.** For any $a,j\ge1$ there is a finite Chebotarev problem at inert auxiliaries $\ell\equiv-1\bmod120r^a$ on which the true $Z_b$ readings $x_b\bmod r^j$ can be prescribed arbitrarily and their actual reflected readings are equal to them. Together with $(y,z)$ the image is either
$$
 (\mathbf Z/r^j)^I\times S^*\times\mathbf F_r
$$
or the entire subgroup cut out by the single congruence
$$
                   x_1\bmod r=L(y,z),                              \tag{1}
$$
where $L$ is a fixed nonzero $\mathbf F_r$-linear form. The alternative and $L$ are independent of $a,j$. If $\delta=0$ in the full case and $\delta=1$ in the case (1), every admissible set of values has conditional density
$$
                         r^{-jd-s-1+\delta} .                       \tag{2}
$$
We specify the orientation and the conditioning field below. For ordinary rational primes without labels each admissible prescription occurs with positive density.

In particular there exist two fresh inert auxiliaries at which all nonoriginal oriented rows are zero to precision $r^j$, both original rows equal the same prescribed unit to precision $r^j$, $Q$ is detected at both, and the two finite $A$-rows on $P_1,P_2$ are independent. Each of the two actual one-factor cubic derivatives, and the singular value at the second prime of their two-factor continuation, is nonzero if and only if $\Sha(A/\mathbf Q)[r]=0$. The unit here is the auxiliary Kummer reading of the globally primitive $Z_1$; the actual undivided row has the additional factor $\alpha^{m_1}$. The ordinary central criterion still requires a reading at the study prime.

## Reflections of the genuine Kummer functions

Let $H=G_{F^{\rm ab}}$. On $H$ each $Z_b$ has a surjective integral Kummer function $\phi_b:H\to T_\alpha E_1=\mathbf Z_r$. Its reflected function is $\phi_b^c(h)=\phi_b(chc)$, using the chosen identification of Tate coordinates. With $\Psi_\alpha,\Psi_\rho$ the two Tate characters and $\eta$ the Teichmüller lift of $\bar\Psi_\alpha/\bar\Psi_\rho$ on $G_F$, the characters of these functions under conjugation of inputs are
$$
                  \Psi_\alpha\eta^{-b},\qquad \Psi_\rho\eta^b .
$$
These follow directly from the eigenpoint formula in the integral angular-row proof, and from $c$ exchanging the two Tate characters. All $2d$ residual characters are distinct. Within each orientation use the two independent ordinary inertia factors. A cross collision requires $b+b'\equiv1\bmod e$, impossible since $b,b'$ are odd. Thus the residual image of the $2d$ functions is the full product, by the idempotents of the prime-to-$r$ split Cartan. Applying Nakayama to the closed integral image gives the full integral product as well. In this argument the negative rows were selected by conjugating the actual positive ones.

For a rational class $t\in S$ restrict to $H$ after projecting to the $\rho$-coordinate. Do the same for $Q$ on $B$. Write $v(h)$ for the vector of these evaluations in $S^*\times\mathbf F_r$, and $u(h)=v(chc)$ for the corresponding $\alpha$ evaluations. Rationality of the classes gives exactly this formula: a change of cocycle by a coboundary has no effect on $H$, and the two isomorphisms using real sixth roots commute with $c$.

The map $v$ is surjective. In fact a rational class on $A$ with vanishing $\rho$ restriction to $H$ also has vanishing $\alpha$ restriction by conjugation. Restriction to $G_F$ from $\mathbf Q$ is injective for large $r$ by restriction-corestriction. Inflation from $\operatorname{Gal}(F^{\rm ab}/F)$ has zero degree-one cohomology on either line, since it is abelian and contains a diagonal scalar acting as $-1$. Thus the restrictions of a basis are independent. The same argument shows that the nonzero Kummer class of $Q$ survives. Over $G_K$ the old $\rho$ functions of $A$ and $B$ transform by their respective CM characters before the two curves are identified over $F$. These characters differ modulo $r$ by the nontrivial cubic twist, since $2025/225=9$ is not a sixth power in $K$ and the quotient of the sextic characters has order three. This separates $Q$ from the entire $A$ subspace. The argument concerns the full Selmer space and requires no lifting of its classes to an integral Tate module.

Under $G_F$ the residual old characters are $\bar\Psi_\rho$ for $v$ and $\bar\Psi_\alpha$ for $u$. Among the new functions only $\bar\phi_1$ can meet the former, and only its conjugate can meet the latter. In the former block the image of $(\bar\phi_1,v)$ surjects separately onto the line and the old space. Its kernel over the old space is either the whole line or zero. In the latter case its image is the graph of a nonzero $L$; in the former it is the full product. Conjugation carries exactly the same alternative and the same $L$ to the latter block, in the specified coordinates. Distinct blocks split by Cartan idempotents. This defines $\delta$ and $L$ intrinsically at the residual level.

At the degree-two Frobenius of an auxiliary specified by $g=ch$, $h\in H$, the original new reading is
$$
           \phi_b(g^2)=\phi_b(chc)+\phi_b(h)=\phi_b^c(h)+\phi_b(h).
$$
The reflected reading has the identical value. The rational old pair is $u(h)+v(h)$. The two distinct character blocks can be added freely subject only to their common graph relation, when present. Thus the residual image on squares is precisely as claimed, and it projects onto the whole angular space integrally by the surjectivity for all $2d$ angular functions. More explicitly the map from $h$ to the readings on $(ch)^2$ is a homomorphism, being a sum of homomorphisms. Multiplying its image by $r$ kills the old data and yields the entire $r$-multiple of the angular product. This lifts every admissible first digit to every angular precision without any further relation, proving the joint image.

## The Frobenius conditions and their density

Choose a finite normal extension $D/\mathbf Q$ containing $F$, $\mu_{120r^a}$, the conductor-$r$ orbit field, the indicated finite torsion and enough division and cocycle data to see all readings at precision $j$. The original shifted points in completions have finite-level representatives. The field may include the conjugates of every prescribed datum. Put $D_0=D\cap F^{\rm ab}$ and $D_+=D_0^{\langle c\rangle}$. Restriction of $H$ onto $\operatorname{Gal}(D/D_0)$ is surjective. The coset above $c$ in $\operatorname{Gal}(D/D_+)$ therefore consists exactly of the finite images of $ch$, and has uniform counting measure from $h$. The joint data on its squares factor through the preceding homomorphism on $H$. They are invariant under conjugacy within $\operatorname{Gal}(D/D_+)$: conjugating a square by an element from $H$ preserves all its additive readings, and conjugating by $c$ interchanges the two summands. Hence Chebotarev over $D_+$ gives (2) among the primes inert in $D_0/D_+$. Primes of absolute residue degree above one have density zero there. Degree-one prime ideals of $D_+$ give the indicated oriented rational auxiliary places; their underlying rational primes have positive density for each admissible condition, also directly by taking the corresponding conjugacy classes over $\mathbf Q$.

At such a place the old field has residue degree two and $\ell$ is inert in $K$. The presence of $\mu_{120r^a}$ gives the required congruence. The square of the rational Frobenius acts trivially on the finite orbit and torsion data used for evaluation. This also follows from the CM identity $\operatorname{Frob}_\ell^2=-\ell$ on the rational CM curves at good inert primes, with the torsion precision included in the abelian part of $D$. These level statements identify the prescribed values with genuine unramified Kummer readings.

## Two witnesses for the old derivatives

Fix a unit reading $x_1$ and put $x_b=0$ for $b\in I\setminus\{1\}$. In the full case choose $z\ne0$ and any two $y$ with independent restrictions to $P_1,P_2$. In the graph case take a basis of $S$ beginning with $P_1,P_2$; these remain independent for large $r$. If $L$ uses any of the other $S$ coordinates, adjust that coordinate separately after prescribing the first two and fixing $z\ne0$. If $L$ uses only $z$, its unique required value is nonzero. In the remaining case the first two coordinates have a nonzero coefficient row, with a possible additional coefficient $c_0$ on $z$. Choose $z\ne0$ with $x_1\bmod r-c_0z\ne0$. The resulting affine line of allowed first two coordinates does not pass through the origin and contains two linearly independent vectors. Thus two positive-density prescriptions exist in all cases.

The [finite-to-singular calculation for the complete cubic derivatives](../notes/2026-12-11-one-residual-scalar-for-the-complete-self-cm-derivatives-and-the-rank-one-companion.md) applies at these exact auxiliaries. Its one-factor form on $S$ is a nonzero scalar multiple of $y$ whenever $z\ne0$: the positive Frobenius line pairs perfectly with the $\sqrt{-3}$-multiple of the companion positive line. Hence each one-factor derivative $\beta_\ell$ is a fixed unit times the common scalar $c_r$ times a nonzero vector on the $P_1,P_2$ plane. The singular value of $\gamma_{\ell_1,\ell_2}$ at $\ell_2$ is likewise nonzero precisely when $c_r\ne0$, by the independence of the two finite rows and the finite-to-singular rule. The [exact companion coefficient](../notes/2026-12-11-the-exact-usual-primary-in-the-first-split-coefficient-of-the-actual-companion-quotient.md) gives $c_r\ne0$ exactly when $\Sha(A/\mathbf Q)[r]=0$. This links the two systems at the same inert primes while retaining the unknown global scalar.
