# A cuspidal Tate pairing and Mordell–Weil ranks on the actual twist of the full-level modular Jacobian

Let $E/\mathbf Q$ have full residual nonsplit Cartan normalizer at an odd prime $p>37$. Write $L=\mathbf Q(E[p])$, $F=L^{\{\pm I\}}$, $K=L^C$, $F_0=\mathbf Q(\mu_p)$, and $F_{\rm pr}=L^{\mathbf F_p^\times}$, where $C=\mathbf F_{p^2}^{\times}$. Assume $K$ is unramified at $p$, as in the nonquadratic own-prime cases. Fix a norm-one Cartan element whose signed image $g$ has order $t=2$ or $3$. The norm-one signed Cartan $H=C^1/\{\pm I\}$ has order $b=(p+1)/2$.

Write $X=X_E(p)$ for the compact curve of symplectic identifications $E[p]\simeq E'[p]$, taken up to isomorphism of the target. It has the point $P=(E,\mathrm{id})\in X(\mathbf Q)$. Put $J=\operatorname{Jac}(X)$ and $Z=[gP]-[P]\in J(K)$. Write $J_0=\operatorname{Jac}(X(p)_{F_0})$ with a fixed primitive Weil pairing. Let $T$ be the compositum of the $\mathbf Q$-conjugates of $F_0(J_0[p^\infty])$.

## The residue hypothesis and conclusions

Use the full-level marked cross-ratio modular units $U$ of the preceding results. Thus their labels are signed nonzero $p$-points, and arithmetic Cartan conjugation changes their labels, acting on cyclotomic constants through the determinant. Write $V=(g^*U)/U$, using the convention $(g^*U)(P)=U(gP)$. Let $j$ be an even weight modulo $p^2-1$ with $g^j\ne1$. Over $\mathbf F_{p^2}$, $e_j$ denotes the Cartan character projector and $\bar e=e_j+e_{pj}$ is the corresponding rational projector in $\mathbf F_p[C/\{\pm I\}]$. Use the following two properties.

1. For every marked input under consideration, $\bar e\,\operatorname{div}V=0$ in the geometric cusp divisor group modulo $p$. This is a condition on the universal cusp orders, before evaluation on $E$.
2. At one actual finite place of $F$ away from $p$, where the specified marked units are defined and invertible, the $p$-power residue of the specialized marked packet is nonzero in weight $j$. Equivalently the residue logarithm, extended from $\mathbf F_p$ to $\mathbf F_{p^2}$, is nonzero on at least one $e_j V(P)$. Residue is only taken where the units are defined and invertible.

Let $m=(p+1)/\gcd(j,p+1)$. For the cyclic group $H$, let $e_m\in\mathbf Q[H]$ project onto characters of exact order $m$, set $f_m=b e_m$, and put $A_m=f_m(J)$. Both $f_m$ and $A_m$ are defined over $\mathbf Q$. The points $Z$ and $Z_m=f_m Z$ have nonzero images in

$$
 J(FT)/(pJ(FT)+J(FT)_{\rm tors}).

$$
In particular $Z_m$ is of infinite order and is primitive modulo $p$ and torsion already in $J(K)$. The following are lower bounds for actual Mordell–Weil ranks:

$$
 \operatorname{rank} A_m(K)\ge\varphi(m),\qquad
 \operatorname{rank} J(F_{\rm pr})\ge (p-1)\varphi(m),
 \qquad [F_{\rm pr}:\mathbf Q]=2(p+1).

$$
If $m>2$, $A_m$ and its quadratic twist by $K/\mathbf Q$ each have rational rank at least $\varphi(m)/2$. If $m=2$ the signed order is two and $Z_m$ itself is rational. In the signed order-three case the two explicit rational and anti-rational points $(1+\sigma)Z_m,(1-\sigma)Z_m$ are both primitive modulo $p$ and torsion over $K$, with $\sigma$ the nontrivial automorphism of $K$.

## 1. A rational cusp divisor for the detected value

A symplectic basis over $L$ trivializes $X$ to $X(p)_{F_0}$; changing the basis by $-I$ gives an isomorphic level structure via $[-1]$ on the target. The trivialization descends over $F$, which contains $F_0$ by the Weil pairing. The determinant-one changes of marking are deck transformations. For $\tau\in G_{\mathbf Q}$, conjugation by the projective class of $\rho_{E,p}(\tau)$ gives their descent action, directly by precomposition on the marking. In particular $H$ acts over $K$, and $\sigma$ takes each $h\in H$ to $h^{-1}$. All geometric deck transformations $D_0=\operatorname{PSL}_2(\mathbf F_p)$ act over $F_{\rm pr}$.

Choose an integer group-ring lift $\kappa=\sum n_a a$ of $\bar e$. For some marked $U$ put $u=\prod_a(aU)^{n_a}$ on $X(p)_{F_0}$, where $a$ acts on labels and on coefficients. We may choose $U$ among Cartan translates of a detected input so that $\kappa V(P)$ is nontrivial modulo $p$-th powers. Indeed the residue functional is defined over $\mathbf F_p$. If it killed every translate in the rational paired projection, extending scalars would kill the $e_j$ component too, since $e_j=e_j\bar e$ is a linear combination of Cartan translates of $\bar e$. This also handles cancellation between the two conjugate weights on a single input. The choice of integral lift is immaterial modulo $p$-th powers. Here and below group-ring expressions on units are multiplicative.

The operator $g^*-1$ is invertible on the $\bar e$-space since both conjugate eigenvalues differ from one. As $\bar e\operatorname{div}V=(g^*-1)\bar e\operatorname{div}U=0\bmod p$, every coefficient of $\operatorname{div}u$ is divisible by $p$. We have

$$
 \operatorname{div}u=pB,\qquad
 \alpha=u([gP]-[P])=\frac{u(gP)}{u(P)}=(\kappa V)(P)\in F^\times.

$$
The degree-zero divisor $B$ is $F_0$-rational and supported at cusps. Both terms of the divisor of evaluation are noncuspidal. All constants cancel, including constants arising from different normalizations of a cross-ratio. The nonzero residue makes $\alpha$ a non-$p$-th power in $F$.

For any extension $F'/F$, if $Z=pQ$ in $J(F')$, represent $Q$ by a rational degree-zero divisor $A$ disjoint from the cusps and the support of $Z$. The rational point $P$ gives rational divisor representatives, and moving away from finitely many points follows by Riemann–Roch over the infinite field $F'$. Write $\operatorname{div}v=([gP]-[P])-pA$. Weil reciprocity gives

$$
 \alpha=u(A)^p\,v(B)^p.

$$
The same identity applies to any degree-zero evaluation divisor away from the cusps. This identifies $\alpha\bmod F^{\times p}$ with the Tate evaluation of $Z$ on $[B]\in J_0[p](F_0)$. In particular $[B]\ne0$: otherwise $u=cw^p$ and its degree-zero evaluation would be a $p$-th power.

## 2. Persistence over the standard Jacobian torsion field

The compact full-level curve has smooth proper reduction at every prime of $F_0$ away from $p$, including those above 2 and 3. Its Jacobian has good reduction there. Its $p$-power torsion is unramified there by smooth proper base change (equivalently the good-reduction direction of Néron–Ogg–Shafarevich). As $F_0/\mathbf Q$ is unramified outside $p$, so is the Galois extension $T/\mathbf Q$. For the precise full-level integral model see Cais–Conrad, *Modular curves and Ramanujan's continued fraction*, Theorem 2.2, including its smoothness assertion, [published manuscript](https://math.stanford.edu/~conrad/papers/J5final.pdf).

Complex conjugation has two distinct eigenvalues $1,-1$ and so lies outside $C$. Thus the quadratic field $K$ is imaginary. Since $K$ is unramified at $p$, there is a finite $r\ne p$ ramified in $K$. Some inertia element $s\in G=\operatorname{Gal}(F/\mathbf Q)$ at $r$ lies outside the Cartan. It acts trivially on $F\cap T$. The fiber-product description of the compositum supplies $(s,1)\in\operatorname{Gal}(FT/\mathbf Q)$, which centralizes $\operatorname{Gal}(FT/F)$.

If $\alpha$ became a $p$-th power in $FT$, the Kummer field over $F$ generated by $p$-th roots of its full $G$-orbit would lie in $FT$, as this field contains $\mu_p$ and is Galois over $\mathbf Q$. On its Kummer-character group the Cartan weights of the orbit span lie among $j,pj$, by the original label action and the rational projection. Since $g^j\ne1$ we have $j\ne pj$. Cartan conjugation by $s$ interchanges these distinct weights. Passing to the Kummer Galois group takes the dual with the cyclotomic twist; its two weights are still distinct and interchanged. A nonzero such group cannot have trivial $s$-action. Its nonzeroness follows from $\alpha\notin F^{\times p}$. This contradicts the centralization just proved. Thus $\alpha\notin (FT)^{\times p}$.

Every torsion point of $J(FT)$ is $p$-divisible there. The prime-to-$p$ part is divided within its own cyclic group, and $J[p^\infty]\subset J(FT)$ via the marked isomorphism to $J_0$. The reciprocity identity now excludes $Z\in pJ(FT)+J(FT)_{\rm tors}$.

## 3. The rational exact-order factor and the two signs

For $d\mid m$, the average over $H^d$ projects to characters of order dividing $d$. Möbius inversion yields $e_m=\sum_{d\mid m}\mu(m/d)|H^d|^{-1}\sum_{h\in H^d}h$, so $f_m$ is integral and inversion-invariant. Thus it descends to $\mathbf Q$. The two Cartan weights of $\kappa$ restrict to $H$ with exact order $m$. For the group-ring involution $^*$ inverting $H$, this gives $f_m^*\kappa\equiv b\kappa\bmod p$ coefficientwise. Therefore on the evaluation divisor

$$
 u(f_m Z)=\alpha^b\,w(Z)^p

$$
for a product $w$ of marked modular units: move the group-ring operator to the function and subtract $b\kappa$ in the integral group ring. Either convention for pullback gives the same $f_m$ by inversion-invariance. As $p\nmid b$, this evaluation stays nontrivial over $FT$. Section 1 applies to the actual noncuspidal divisor $f_m([gP]-[P])$, proving the claimed primitivity of $Z_m$.

The $\mathbf Q[H]$-module of $Z_m$ in $J(K)\otimes\mathbf Q$ is a nonzero cyclic module over the field $e_m\mathbf Q[H]\simeq\mathbf Q(\zeta_m)$, so has dimension $\varphi(m)$. We have the exact relations

$$
 \sigma Z_m=-g^{-1}Z_m,\qquad (1+g+\cdots+g^{t-1})Z_m=0.

$$
Indeed $\sigma g=g^{-1}\sigma,\ \sigma P=P$; the second relation telescopes. The $H$-span is $\sigma$-stable. If $m>2$, a generator $h$ of $H$ acts on this span by a primitive $m$-th root and $h-h^{-1}$ is invertible and interchanges the two $\sigma$-signs. Thus each sign has dimension $\varphi(m)/2$; the negative sign gives points on the $K$-quadratic twist up to isogeny (or directly by quadratic descent after tensoring with $\mathbf Q$). For $m=2$ the detected nontrivial action of $g$ forces $t=2$, and $\sigma Z_m=Z_m$. For $t=3$, $(1-\sigma)Z_m=-g Z_m$ and $(1+\sigma)Z_m=(1-g^{-1})Z_m$; multiplication by $1-g$ on the latter gives $3Z_m$. These identities prove primitivity modulo $p$ and torsion on both signs.

## 4. The bound over the original projective torsion field

Write $M=J(F_{\rm pr})\otimes\mathbf Q$. For $h\in H$, let $\tau_h\in\operatorname{Gal}(F_{\rm pr}/K)$ be the element with projective matrix $h$. This is well-defined through the usual inclusion of the signed norm-one group in $C/\mathbf F_p^\times$. The endomorphisms $r_h=h^{-1}\tau_h$ of $M$ form a second $H$-action and commute with every deck transformation in $D_0$, by the conjugation formula of Section 1. On the $K$-rational $H$-orbit of $Z_m$ one has $r_h=h^{-1}$. For a generator $h$, $\Phi_m(r_h)$ therefore kills $Z_m$ and, by commutation, its entire $D_0$-span $W$. Hence $W$ is a nonzero vector space over $\mathbf Q(\zeta_m)$, with a linear $D_0$-action. This action is nontrivial: if it were trivial then $g Z_m=Z_m$ and the norm relation would give $t Z_m=0$ in $W$. The upper and lower elementary unipotents generate $D_0$, so some element of order $p$ acts nontrivially. Its minimal polynomial has factor $\Phi_p$, which stays irreducible over $\mathbf Q(\zeta_m)$ since $(p,m)=1$ and $[\mathbf Q(\zeta_{pm}):\mathbf Q]=\varphi(p)\varphi(m)$. This proves $\dim_{\mathbf Q}M\ge(p-1)\varphi(m)$ over the original field $F_{\rm pr}$.

For clarity, $W$ is contained in the span of the concrete classes $[sP]-[P]$, $s\in D_0$. That span is $D_0$-stable by the identity $a([sP]-[P])=([asP]-[P])-([aP]-[P])$. This argument concerns the specified marked point on the twisted curve.

## 5. The upper cubic at 131

In the certified $p=131$ upper-cubic cases, every listed input weight $j=-k$ has $k=20+130v$, $k\equiv2\bmod 6$, $3(k+132)<2(131^2-1)$. The universal cusp coefficients in these weights are divisible by 131 by the Bernoulli criterion with $B_{22}=131\cdot6523/138$. The good-fibre tabulation gives a nonzero residue for every one of the 726 compatible rows at 787 when 787 is inert in the actual $K$, and all 715 rows at 523 when 523 is inert and is not a true pole. At a potentially good row use the prescribed totally ramified local comparison extension of degree dividing 12 to obtain the good model over the original residue field. As $131\nmid12$, such an extension preserves and reflects the nonzero power class of the original signed cross-ratio. The hypothesis concerns the residue of this original unit, whether or not $E$ itself has good reduction at that place. These inputs apply at every own depth and for arbitrary denominators within those two alternatives. See the [certifying workflow](https://github.com/Rogerhu12/math-research-public/actions/runs/48471510854), its [source](https://github.com/Rogerhu12/math-research-public/commit/350cb1ac), and the [exact shallow-pole criterion](R2119-the-exact-angular-weights-passing-all-shallow-Tate-pole-valuations.md).

In the existing job output, the first-witness exponent field takes only the values $6650,20,800$ at 523 and only $6650,20$ at 787. Their gcds with 132 are respectively $2,4,4$, giving $m=66,33,33$. Thus $\varphi(m)=20$ for every actual row. On the same specified factor $A_m$ and its $K$-quadratic twist both rational ranks are at least ten, and $\operatorname{rank}J(F_{\rm pr})\ge2600$. See the [ordinary 131 consumer and table coverage](R2119-an-ordinary-plane-detected-at-787-for-every-upper-cubic-131-fiber.md). These are necessary ranks of the specified modular Jacobian and its specified factors. Excluding the entire upper-cubic branch still requires control of the ranks or another contradiction, as well as branches where neither inert-prime test applies.


## 6. Persistence after adjoining both full torsion towers

If the detected angular plane is nonstandard in the sense of the [full-tower type criterion](R2119-rotated-frobenius-eigenlines-and-independent-ordinary-planes-outside-the-full-torsion-tower.md), the preceding non-$p$-divisibility statements hold over the larger field

$$
  \mathbf Q(E[p^\infty])\,\mathbf Q^{(p)},

$$
where $\mathbf Q^{(p)}$ is the maximal Galois extension unramified at all finite primes other than $p$. Indeed the actual nonzero Kummer plane $B/F$ generated by the full orbit of $\alpha$ is irreducible and the exterior sign interchanges its distinct weights. The [one-inertia determinant-tower theorem](R2119-one-ramified-sign-inertia-normally-generates-the-entire-determinant-one-tower.md) proves

$$
 B\cap\bigl(\mathbf Q(E[p^\infty])\mathbf Q^{(p)}\bigr)=F.

$$
This is a joint intersection assertion, proved there by centralization by an actual inertia lift. In particular $\alpha$ remains a non-$p$-th power over that compositum. This field contains $F$, $T$, and every $p$-primary torsion point of the actual twisted $J$, so the evaluation argument of Sections 1--3 applies unchanged to $Z,Z_m$, and, for signed order three, both explicit sign points.

All three weights recorded in Section 5 are nonstandard Cartan weights: their negatives modulo $131^2-1$ are neither 2 nor $2\cdot131$. Thus this stronger persistence applies to every one of those certified original fibers. It introduces no extra hypothesis on their denominator, own depth, class number, or rank.

Finally the endomorphism $h+h^{-1}$, for a generator $h$ of $H$, descends to $\mathbf Q$ on $A_m$ and gives the faithful real cyclotomic field $\mathbf Q(\zeta_m)^+$ there. For $m=33,66$ this is the same field of degree ten. The two rational rank bounds each force at least one dimension over this real multiplication field. No upper bound for either of these specified Mordell--Weil groups has been supplied here.


## 7. The two rational sign factors are isogenous

For $m>2$, the $K$-endomorphism $h-h^{-1}$ on the whole $A_m$ is an isogeny, since $X-X^{-1}$ is coprime to $\Phi_m(X)$. Galois conjugation over $\mathbf Q$ negates it, so it descends to a $\mathbf Q$-isogeny from $A_m$ to its $K$-quadratic twist. Their rational ranks are therefore equal. The two sign components used above are independent subspaces of $A_m(K)\otimes\mathbf Q$, and each stated lower bound remains valid, including ten at $p=131$. Their equality means that these are not independent nonvanishing conditions on unrelated factors. The isogeny and the unconditional large-character rank bounds are developed in the [original isogeny-fiber theorem](R2119-primitive-dihedral-characters-of-the-original-isogeny-fiber-in-J0p.md).
