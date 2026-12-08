# R1307. A fixed connection on the two Heegner modular maps and the three CM slots

Let $K=\mathbf Q(\sqrt{-3})$, $D=K(\sqrt[3]{3})$, and let $A:y^2=x^3-72$. Use the elliptic curves $E:y^2=x^3-648$ and $B:y^2=x^3-8$. Take the common fine tame modular curve $X$ with the two genuine old toric projections of [the integral Heegner comparison](../results/R1290-odd-layer-heegner-derivatives-on-one-fixed-rank-one-curve.md). Work over a fixed number field containing all the old data. All projections are fixed before varying the prime. Clear their fixed denominators, express CM coefficients by actual endomorphisms, and use the cubic isomorphisms to write the resulting maps $P_E,P_B:X\to A$. Constant translations may be fixed once. The arguments below apply to each component on which the maps are nonconstant. They also apply to a further fixed tame cover. Write $e=P_E^*\omega$, $b=P_B^*\omega$, with $\omega=dx/(2y)$.

For every sufficiently large inert rational prime $p$, these two differentials give a fixed connection whose full $p$-curvature is governed by a single holomorphic differential. The function used to evaluate its coefficients needs only indices up to $pn$ for coefficient $n$. We determine its CM slot, and then compute the full curvature of a second fixed connection which uses the mixed slot belonging to $E$. The new central component has poles in two fixed fibers with explicitly prescribed principal parts. Neither curvature is at present identified with the original derivative of R1290.

## The full central component in the all-holomorphic case

Use geometric fibers over a perfect field $k$ of characteristic $p$, and use the absolute Cartier operator $C$, which is inverse-Frobenius semilinear on coefficients. On a curve it has the local formula
$$
 C\left(\sum a_n z^n\,dz\right)=\sum a_{pj+p-1}^{1/p}z^j\,dz.
 \tag{1}
$$
The kernel on rational differentials consists exactly of derivatives of rational functions. Indeed a separating variable $z$ gives the $p$ terms $1,z,\ldots,z^{p-1}$ as a basis over $k(X)^p$. All but the last term times $dz$ have rational primitives. On $A$ one has $C\omega=0$ since the reduction is supersingular. Pullback commutes with Cartier, hence $Ce=Cb=0$.

Put $\nabla=d-e\,e_{12}-b\,e_{23}$ on the trivial rank-three bundle on $X$, where $e_{ij}$ are the elementary matrices. This is a fixed algebraic connection, integrable in dimension one. Choose rational $s_e,s_b$ satisfying $ds_e=e$, $ds_b=b$. Gauge by $I+s_e e_{12}+s_b e_{23}$. The surviving connection entry is $s_b e$ in position $(1,3)$. Its full $p$-curvature vanishes at the generic point exactly when
$$
 H_p(b,e)=C(s_be)=0. \tag{2}
$$
For a separating local coordinate and its derivation $\partial$, the central matrix coefficient of the curvature in this gauge is $(H_p(b,e)(\partial))^p$. This follows by raising the scalar derivative with square-zero central perturbation to the $p$-th power, or from (1) and $\partial^p=0$. A different primitive adds $u^p$, whose contribution is $uCe=0$. Every polar term of $s_b$ is locally a $p$-th power since $ds_b$ is holomorphic. Subtract these terms before applying $C$ to see that $H_p(b,e)$ is holomorphic everywhere. Also $H_p(b,e)+H_p(e,b)=C(d(s_b s_e))=0$.

At a fixed cusp use a tame local parameter $q$ and write $e=\sum_{j\ge1} e_j q^j dq/q$ and $b=\sum_{i\ge1} b_i q^i dq/q$. There are no positive multiples of $p$ in either expansion, by (1). We can discard the local $p$-power part of $s_b$ since $Ce=0$. Thus
$$
 [q^n]\frac{H_p(b,e)}{dq/q}
 =\left(\sum_{\substack{i+j=pn\\i,j>0,\; p\nmid ij}}
        \frac{b_i e_j}{i}\right)^{1/p}. \tag{3}
$$
Equivalently one takes $U_p\big((e/(dq/q))\,\theta^{p-2}(b/(dq/q))\big)$ on expansions and applies inverse coefficient Frobenius; here $\theta=q\,d/dq$. Formula (3) uses the two actual full old vectors. Replacing them by two unmarked newforms would change this test.

## A complete alternating scalar and its CM type

For any holomorphic $\theta_0$ with $C\theta_0=0$, let $ds_{\theta_0}=\theta_0$. Its negative Laurent part $L_{\theta_0,P}$ at a geometric point is a $p$-th power. The principal parts $L_{\theta_0,P}^{1/p}$ represent a class $\partial_C(\theta_0)\in H^1(X,\mathcal O_X)$, with the principal-parts sign convention. A different primitive changes this by global principal parts. It lies in the kernel of Frobenius, because its $p$-th power is the principal-parts class of the rational function $s_{\theta_0}$. Taking residues gives
$$
 T_p(\theta_0,b,e)^p
 :=\langle\partial_C(\theta_0),H_p(b,e)\rangle^p
 =\sum_P{\rm Res}_P\big(L_{\theta_0,P}s_b e\big). \tag{4}
$$
One may sum over geometric points after extension to an algebraic closure. Equation (4) follows term by term from (1), including for Laurent series. It is $k$-linear in all three entries after taking the indicated power. It is alternating in $b,e$ by (2). To interchange $\theta_0,b$, write each primitive as its polar part plus its regular part at each point. In $L_{\theta_0}s_b+L_b s_{\theta_0}$ the difference from $s_{\theta_0}s_b$ is the product of the polar parts minus the product of the regular parts. The latter contributes zero residue against $e$. The former is a $p$-th power and its product with $e$ has zero residue since $Ce=0$. The sum of residues of the global $s_{\theta_0}s_b e$ is zero. This proves full alternation.

For $\theta_0=P_A^*\omega$ with any fixed third modular map in the $A$-space, the test class is $P_A^*\partial_C(\omega)$ by the local primitive description; changing the torsion origins affects no cohomology. The class $\partial_C(\omega)$ on $A$ is nonzero. Otherwise the $p$-th roots of the polar parts of a primitive have a rational function with those principal parts. Subtract its $p$-th power to obtain a global regular primitive of the nonzero $\omega$, which is impossible on a projective curve. Since $H^1(A,\mathcal O_A)$ has dimension one, pairing with this class detects whether $(P_A)_*H_p$ vanishes. A sum of several such traces can be treated termwise with the corresponding Frobenius on its coefficient, or directly by Serre duality with the sum of pullbacks of the test class.

The CM type distinguishes this comparison from the desired one. With the common geometric CM embedding, put $\psi=\varphi_E$, $\varphi_A=\psi\eta$ and $\varphi_B=\psi\eta^2$, where $\eta^3=1$. Precomposing the three input differentials by the CM pullbacks on their targets multiplies the right side of (4) by the product of their three holomorphic eigenvalues. The left scalar before taking the power sees the inverse Frobenius of the entire product. In particular the change from $\theta_0$ to $\partial_C\theta_0$ does not conjugate just the $A$ factor in this calculation. In the characteristic-zero tensor of these three CM realizations the all-holomorphic line belongs to $\varphi_E\varphi_B\varphi_A=\psi^3$, or its simultaneous conjugate with the other embedding. Dividing by the norm character $N=\psi\psi^c$ gives type $(2,-1)$. This determines the slot of the input, without identifying the scalar (4) with a Frobenius eigenvalue of that motive. The mixed line with the original Hecke character is instead $\varphi_E^c\varphi_B\varphi_A/N=\psi$. Flipping just $B$ gives $\varphi_B$ and flipping just $A$ gives $\varphi_A$.

## The mixed connection and its fixed principal parts

To use the mixed line belonging to $E$, keep $b=P_B^*\omega$ as above and put $v=P_E^*(x\omega)$. The second-kind differential $x\omega$ spans the other CM line in $H^1_{\rm dR}(A)$: on $y^2=x^3-72$ the order-three automorphism has opposite eigenvalues on $\omega$ and $x\omega$. On the complement of the fixed poles use $\nabla'=d-b e_{12}-v e_{23}$. Write $Cv=d_p P_E^*\omega$; the scalar $d_p$ is nonzero. Indeed $C(x\omega)$ is holomorphic since $x\omega$ has only a double pole and zero residue. Its coefficient read from the hyperelliptic Cartier formula is the $p$-th root of $[X^{p-1}]X(X^3-72)^{(p-1)/2}$, in the chosen differential normalization. The contributing binomial index $(p-2)/3$ lies between $0$ and $(p-1)/2$.

There is a unique odd rational function $S$ on $A_k$, with only an $O$-pole of order $p$, such that $dS=\omega$. For existence use $z=-x/y$ at $O$. The prescribed single principal part $z^{-p}$ satisfies the unique Riemann--Roch obstruction $\operatorname{Res}_O(z^{-p}\omega)=0$ by $C\omega=0$. A rational function with that principal part has holomorphic derivative. The derivative cannot vanish since its $p$-th root would have one simple pole on an elliptic curve. Rescale and subtract the even constant to make the function odd. An invariant $p$-th power in the difference of two such normalized functions must be constant, again by the one-simple-pole argument. In this parameter, $\omega=(1+O(z))dz$, $x\omega=(z^{-2}+O(1))dz$. Write $S=c_p z^{-p}+R$, so $R=z+O(z^2)$. As $Sx\omega$ has no pole away from $O$, its residue is zero. The coefficient $[z^{p-1}](x\omega/dz)$ is $d_p^p$ by (1); hence
$$
 c_p d_p^p=-1. \tag{5}
$$

Gauge $\nabla'$ by $I+(S\circ P_B)e_{12}$. The two remaining entries are $v e_{23}-(S\circ P_B)v e_{13}$, which commute and have square-zero products. Consequently their entire curvature in the separating-coordinate description is given by $Cv$ and $-H'_p$, with the same $p$-th powers as in (2), where
$$
 H'_p=C\big((S\circ P_B)P_E^*(x\omega)\big).
 \tag{6}
$$
In particular the nonzero $(2,3)$ entry persists independently of any arithmetic hypothesis about the usual Tate--Shafarevich group.

All principal parts of (6) can be described on two fixed fibers. Set $z_i=z\circ P_i$ at each point of $P_i^{-1}(O)$. At a point of $P_B^{-1}(O)$, the part contributed by $c_p z_B^{-p}$ is exactly $-e/z_B$ by (5). After subtracting this contribution the remaining term is regular away from $P_E^{-1}(O)$. At a point of $P_E^{-1}(O)$ the remaining differential, after Cartier, has at most a simple pole with residue
$$
 \big(\operatorname{Res}_P(b/z_E)\big)^{1/p}. \tag{7}
$$
This includes points of intersection of the two fibers. In fact the regular local remainder $R_B$ of $S\circ P_B$ has $dR_B=b$ after the displayed $p$-th power is removed. The principal part on $A$ is $x\omega=-d(1/z)+\text{regular}$. Integration by parts gives $\operatorname{Res}(R_B v)=\operatorname{Res}(b/z_E)$. Its order before Cartier is bounded by $1+$ the ramification index of $P_E$ at the point, independent of $p$. Formula (1) gives (7) for sufficiently large $p$. The possible order of the first term $-e/z_B$ is the fixed ramification index of $P_B$; it need not be one.

These data lift to fixed characteristic-zero differentials on each fixed Frobenius class. The two traces $(P_B)_*e$ and $(P_E)_*b$ vanish: the Rosati-dual correspondences are between two different modular isotypic factors, and the good self-adjoint $T_7$ acts by $4$ on $B$ and by $-5$ on $E$. The cubic transports do not change this identity. The trace-residue formula therefore gives separately
$$
 \sum_{P_B(P)=O}\operatorname{Res}_P(e/z_B)=0,\qquad
 \sum_{P_E(P)=O}\operatorname{Res}_P(b/z_E)=0.
 \tag{8}
$$
Choose a fixed Galois number field $L$ containing the maps, the marked geometric fibers and every required coefficient of their principal parts. Discard finitely many bad primes so these data reduce with the same local orders. For each $\sigma$ occurring as a Frobenius at a chosen prime of $L$, prescribe first the old principal parts of $-e/z_B$, and then a simple-pole part of residue $\sigma^{-1}(\operatorname{Res}_P(b/z_E))$ at each indicated $P$. By (8) their total residue is zero. The principal-parts theorem for differentials gives a fixed meromorphic form $\eta_\sigma$ with precisely the sum of these parts; it is determined up to a holomorphic form. At every prime with this Frobenius, (1), (5) and (7) give
$$
 H'_p-\overline{\eta_\sigma}\in H^0(X_k,\Omega^1).
 \tag{9}
$$
Thus the ambiguity and the remaining unknown lie in one fixed finite-dimensional space. No affine normalization of (9) has been identified with the integral Heegner coefficient.

## Algebraicity and the remaining comparison

Katz's Theorem 5.5 applies to the entire Gauss--Manin connection of a smooth quasi-projective variety over a function field. Its finite-group version, Theorem 5.7, requires the full connections on every constituent of the specified rational conjugacy class. In these theorems vanishing on an infinite rational-prime set is enough when it holds at the generic point of the reduction in the sense of §5.4. In particular §5.4.3.1 quantifies over every finite-field specialization of the chosen model's coefficient ring above the rational primes in question; one chosen prime or Frobenius class in an enlarged coefficient field is insufficient. A single evaluated linear functional on the central entry supplies a different hypothesis. For example $d-\omega e_{12}$ on the fixed elliptic curve has zero curvature at every good inert prime while a global algebraic primitive for $\omega$ over a finite extension in characteristic zero cannot exist. Tracing such a primitive down and dividing by the degree would give a rational primitive, whose absence follows from its pole orders.

In the present arithmetic problem the strict original finite-level form arises from the two different extractions $U_p^2-U_p^4$ applied to the full old theta product with its angular Fermat quotient. Formula (3) instead starts from the two actual old Heegner modular maps. Formula (9) gives a mixed fixed-pole comparison space. The next section computes the actual old torus projection of its equivariantly normalized remainder.

[N. Katz, Algebraic solutions of differential equations, Inventiones Mathematicae 18 (1972), §§5.4--5.7](https://web.math.princeton.edu/~nmk/old/algsoln.pdf).

## The full torus at three annihilates the natural projected readings

The two curves sourcing the modular maps have different good Hecke systems and the original old torus eigencharacters $\xi_B=\eta$ and $\xi_E=\eta^{-1}$, in the convention of R1290; inverse conventions change both simultaneously. At $3$ the relevant compact group is $T=K_3^\times/\mathbf Q_3^\times$. It contains the class of $\delta=\sqrt{-3}$ as well as the classes of the units; $\delta^2=-3$ is central. Enlarge the fixed tame level for this calculation so that the local torus acts on the fine modular curve. For example, take a sufficiently deep open subgroup fixing the old vectors, intersect its conjugates under the units of $K_3$ and under $\delta$. There are finitely many conjugates: modulo the center the conjugating group is compact, and the normalizer of an open compact subgroup in this conjugation orbit is open. The new subgroup is open compact and stable. Use all the resulting connected components, or transfer the calculation between them. Right translation by the full torus now acts through a finite group on the relevant fixed modular data. More explicitly the units have finite image, and the square of the extra translation is central, acting through a finite tame diamond operator. The automorphic representations in question have trivial central character. All these finite group orders can be inverted by omitting finitely many $p$.

On the complete $A$-old subspace in weight two on the split modular curve, the three characters
$$
                 1,\qquad\eta_3,\qquad\eta_3^{-1}                \tag{10}
$$
are absent as characters of the **full** torus. For $\eta_3^{-1}$ this is the local Tunnell--Saito dichotomy applied to the division-algebra test of the [signed quaternionic comparison](../results/R1289-the-signed-quaternionic-first-moment-of-the-original-cubic-cup.md). Inverting the torus character gives the same local sign: both conjugation on $K_3$ and its normalizer give this involution for a character trivial on the center. For the trivial character, the global Rankin root number for $A/K$ is $+1$: its two factors are the $L$-series of $A$ and its quadratic twist by $-3$, which is rationally isogenous to $A$ by the degree-three CM isogeny. The weight-two archimedean datum requires the definite algebra; at $2$ the unramified quadratic inducing field and even conductor exponent six of $\pi_{A,2}$ give the split choice. Indeed the product of the two local root numbers for $\pi_{A,2}$ and its unramified quadratic twist is $(-1)^6=1$, with $\eta_{K,2}(-1)=1$. Every other finite place outside $3$ is good and split in the required quaternion algebra. The local/global epsilon criterion therefore gives the division choice at $3$, also for the trivial torus character. This proves (10) on $\pi_{A,3}$ by dichotomy. Here we use the Rankin epsilon convention at the beginning of Cai--Shu--Tian §2, before (2-1), and the Tunnell--Saito criterion and Lemma 3.1(2),(4) in §3A.

Choose the tangent normalization of the two actual maps equivariantly. A fixed multiple can be rigidified without imposing any condition on $p$. On each orbit of connected components choose a cusp on a representative component, average the cusp divisor under its stabilizer in the finite old group, and transfer to the other components. Clear denominators to get an equivariant divisor of the same positive degree $n$ on each component. Apply the two torus-eigen quotient homomorphisms on the Jacobian to the class of $n[x]$ minus this degree-$n$ divisor on the component of $x$. For the resulting maps, denoted by the same letters, one has
$$
             P_i(xt)=[\xi_i(t)]P_i(x).
 \tag{11}
$$
The Heegner differentials are their original fixed multiples. For the mixed second-kind form this specifies the translation as well; the conclusion below concerning that meromorphic representative uses this choice. The clearing of CM-coefficient old vectors into actual homomorphisms commutes with the right translations because the latter act on the source. Enlarging the field of definition and the fixed tame level for these constructions introduces only finitely many primes to discard.

Naturality of Cartier and (11) imply that $H_p(b,e)$ has old character $(\xi_B\xi_E)^{1/p}=1$. For the mixed differential, $[u]^*S=uS$ for every $u\in\mu_6$: their derivatives agree after this scaling and the unique odd one-pole primitive was fixed above. Also $[u]^*(x\omega)=u^{-1}x\omega$. It follows that $H'_p$ has character $(\xi_B\xi_E^{-1})^{1/p}$, one of the two nontrivial cubic labels in (10). For the fixed Frobenius choice in (9) take the corresponding characteristic-zero lift of this character and apply its ordinary projector on the finite old group to $\eta_\sigma$. The reduced principal parts of $\eta_\sigma$ agree with those of $H'_p$, so they are preserved by that projector. The difference in (9) is still holomorphic, and now has precisely the same torus type as $H'_p$.

Write $P_A^{\rm H}$ for the fixed projector onto the complete $A$-old subspace of the common fine level in weight two. It may be represented by a polynomial in finitely many good Hecke operators, disjoint from $3$. It commutes with the above finite character projections. By (10), its composite with each of these three projectors on the characteristic-zero space of regular differentials is zero. Both sides extend to the common integral lattice after excluding fixed denominators. All regular differentials on sufficiently good special fibers arise by base change from this lattice, by smooth proper duality. Hence the same zero identities hold on the full reduced regular space. In particular
$$
 P_A^{\rm H} H_p(b,e)=0,\qquad
 P_A^{\rm H}\big(H'_p-\overline{\eta_{\sigma,\xi}}\big)=0.      \tag{12}
$$
If an arbitrary holomorphic form is added in (9) without matching the true torus character, its $A$-coefficient merely changes the normalization. The $A$-coefficient obtained from the two fixed connections with the matched old projections vanishes by (12) at all sufficiently large inert primes. In contrast, R1303 starts with an actual theta transfer of a vector on the quaternion algebra ramified at $3$ and then takes the split modular Hecke projector. Identifying those local actions would discard the division-algebra test. The two fixed curvature calculations do not establish the needed nonvanishing of the original $F_p'(0)$.

[Cai--Shu--Tian, Explicit Gross--Zagier and Waldspurger formulae, §§2 and 3A](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf).
