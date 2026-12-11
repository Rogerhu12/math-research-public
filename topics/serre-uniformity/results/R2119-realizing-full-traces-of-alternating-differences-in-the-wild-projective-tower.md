# A transfer-compatible second-lift difference and the trace of arbitrary alternating forms over wild fields

Assume the setup of [the principal tower estimate](R2119-a-positive-fraction-of-the-entire-principal-tower-outside-prescribed-rational-supports.md), with $p,r,N$ fixed, $W=W_l/p$ one of the indicated nontrivial auxiliary types and
$$
          F=\mathbf Q(\mathbf P E[r^N]),\qquad
          K=K_m=\mathbf Q(\mathbf P E[p^m]),\quad H=KF,\quad
          \Delta_m=\operatorname{Gal}(K_m/\mathbf Q).
$$
Use the symmetric sibling pairing on $W$ and its integral lift. Let $X_m^0\subset H^1(K_m,W)$ consist of classes unramified over $H$ at every finite place away from $p$. It is the $W$ multiplicity of the corresponding additive characters over $H$, by prime-to-$p$ descent through $H/K$. Let $X_m^f$ denote its subspace satisfying the additive finite condition at $p$. Both carry the action of $\Delta_m$ by transport. All traces below are sums, with no division by the group order.

Fix $i\ge1$. Take admissible receiving primes $t$ splitting in $K_i$ with Frobenius a generator of the unramified nonsplit projective Cartan in $\operatorname{Gal}(F/\mathbf Q)$. Admissibility requires
$$
              t\ne p,r,\qquad d=t\bmod p\ne 0,\pm1,\qquad q_p(t)\ne0.
$$
Remove all primes of bad reduction of $E$. Further fix any attainable conjugacy class on $K_i F K_p$, with $K_p$ the fixed field of [the local second-layer calculation](R2119-a-fixed-frobenius-test-for-the-local-second-layer-at-every-auxiliary-level.md). Here $K_p$ in the compositum means that fixed comparison field, not level $m=p$ of the tower. These sets exist. Indeed the residual projective group is dihedral with full nonsplit rotations and its abelianization has exponent two. The first principal group has Frattini quotient the first trace-zero layer, which has no trivial quotient under the residual normalizer by the rotation and reflection actions. Hence $K_i$ has no cyclic degree-$p$ subfield and its intersection with the cyclotomic field of conductor $p^2$ has degree at most two. Choose a nonzero square $d\ne\pm1$ and a lift with nonzero Fermat quotient. The auxiliary field is independent of this solvable compositum by the same unique quadratic quotient ramified at $r$ as in §2 of [the two-block theorem](R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md). Chebotarev and restriction to one attained class give the assertion.

For each $m\ge i$ let $B_{t,m}$ denote the actual second-lift obstruction pairing over $K_m$ for the fundamental factor of $J_t$ tensored with $W$, restricted to $X_m^f$ via the constant cuspidal line $C$. Take the normalization of [the comparison theorem](R2119-comparing-alternating-second-lift-obstructions-on-a-fixed-field.md), always using the same residual pairing on $M$.

**Theorem.** For any two such primes $t,u$ there is a $\Delta_m$-invariant alternating form $D_{tu,m}$ on the unrestricted $X_m^0$ satisfying
$$
 \begin{split}
       D_{tu,m}|_{X_m^f}&=B_{t,m}-B_{u,m},\\
       D_{tu,m}(\operatorname{res} a,b)&=
                 D_{tu,h}(a,\operatorname{cor}b)\qquad(i\le h\le m).
 \end{split}                                                              \tag{1}
$$
The forms are additive in prime differences. At the one fixed level $i$, for any alternating form $P$ on $X_i^0$ one can choose $t,u$ with
$$
     D_{tu,i}=\operatorname{Tr}_{\Delta_i}P,\qquad
     (\operatorname{Tr}_{\Delta_i}P)(a,b)
                           =\sum_{g\in\Delta_i} P(ga,gb).                  \tag{2}
$$
In fact one can choose a family $t_z$ indexed by $z\in\mathbf F_p$ with differences $(z-z')\operatorname{Tr}_{\Delta_i}P$. Each member may be chosen from a positive-density Chebotarev set. The rank of $B_{t,m}$ is a lower bound on the $W$ multiplicity in
$$
               \Sha(H_m,J_t)[p]\big/p\Sha(H_m,J_t)[p^2]
$$
at the fundamental localization.

## 1. Receiving conditions and a cochain obstruction on unrestricted characters

The projective Cartan acts regularly on the auxiliary sphere at $r^l$ by multiplication on units of the quadratic order modulo scalars. On $W_l$ the eigenvalues of its generator have order divisible by $r^{l-1}$ since the previous sphere accounts for all characters through the smaller quotient. Here $l\ge2$. For $m\ge i$ each residue degree of $K_m$ above $t$ is a power of $p$, since $t$ splits in $K_i$. Raising the Frobenius to this degree preserves the spectral exclusion of $1,d,d^{-1}$. In particular $H^0$ and $H^1$ of $W$ at these places vanish, as do those of $M\otimes W$ by local duality and the Euler characteristic formula. The first Selmer conditions therefore coincide for all the receivers, with $X_m^f$ embedded by $C\otimes W$. This uses the common residual models of [the fixed-field theorem](R2119-exact-fixed-field-variation-of-a-common-actual-selmer-subspace.md) at $p$, over arbitrary local extensions. The additive inclusion is injective since $\mu_p(H_m)=1$.

Write
$$
               \theta=\Lambda_p\big([t]/q_p(t)-[u]/q_p(u)\big)
                                     \in H^1(\mathbf Q,\mu_p)
$$
for the lower-left entry of the difference of the second layers in (1) of the local second-layer calculation. This class is trivial at $p$ and unramified away from $p,t,u$. We use the evaluation identifying the symmetric product of the rational line with the functional on trace-zero endomorphisms paired against that lower-left entry, with the common nonzero sign and scalar of the comparison theorem. Thus if $e_0$ is the chosen generator of $C$, write
$$
   (e_0\otimes w)\star(e_0\otimes w')=\epsilon\,(w,w')\,\lambda,\qquad
                \lambda(y)=y_{21},\qquad \epsilon\in\mathbf F_p^\times ,
$$
in the chosen coordinates, so that $x\cup\lambda$ contracts $x$ by its lower-left entry. The scalar is fixed across primes and levels.

For cocycles $a,b$ representing elements of $X_m^0$, take a global one-cochain $h$ over $K=K_m$ with
$$
                               dh=a\cup_{(\ ,\ )} b .
$$
There is always such a cochain on the **absolute** Galois group. Indeed the class in $H^2(K,\mathbf F_p)$ vanishes locally at $p$ by absence of local $\mu_p$ and local duality, and elsewhere by restriction to $H$ of prime-to-$p$ local degree and unramified cohomology. It vanishes globally by restriction to $K(\mu_p)$ and the Brauer local-global injection, followed by corestriction. We do not assert vanishing for cohomology with a small ramification set.

At finite $v\nmid p$ choose a local primitive $h_v^0$ of the same cup product, unramified after restriction to $H$. At $v$ over $t,u$ specifically take $h_v^0=v_a\cup_{(\ ,\ )} b$ with $a=d v_a$ locally. The element $v_a$ is unique by the spectral exclusion. Define
$$
            D_{tu,m}(a,b)=
                \epsilon\sum_{v\nmid p,\infty}\operatorname{inv}_v
                                 \big(\theta_v\cup(h_v-h_v^0)\big) .       \tag{3}
$$
At other places the unramified primitive exists by factoring the cocycles through the quotient by inertia over $H$. This quotient has finite prime-to-$p$ inertia and procyclic unramified quotient, so its second cohomology vanishes. Continuous cochains have finite data, and the sum is finite.

For details on choices, a convenient description uses the extension $E_a=\mathbf F_p\oplus W$ with action
$$
                g(c,w)=(c+(a(g),gw),gw).
$$
A lift of $b$ as a cocycle of $E_a$ is $(-h,b)$. The local choice above $t,u$ gives the zero cohomology class as lift: the splitting when $a=dv_a$ is $w\mapsto (-(v_a,w),w)$ and $b$ itself is a coboundary. At other places outside $p$ the local lift is unramified over $H$. The difference of the global and local lifts gives the negative of the scalar character used in (3). The ambiguity in that character from $W^{G_v}$ is unramified since $a$ is unramified over $H$, and is absent above $t,u$. A scalar character unramified over $H$ is unramified over $K$ by prime-to-$p$ inertia degree. Differences of local choices elsewhere are likewise unramified after choosing the same representative of $b$. They pair trivially with the unramified $\theta_v$. A change of global lift contributes zero by reciprocity since $\theta$ vanishes locally over $p$. Equivalently one may change $a$ by $dv$ and change $h$ by $v\cup b$, or change $b$ by $dw$ and change $h$ by $-a\cup w$, applying the same changes to the local primitives up to local coboundaries. These give a well-defined bilinear form.

The transpose sum of the two global primitives may be taken to be the one-cochain $g\mapsto -(a(g),b(g))$, by direct differentiation. At the two receiving primes the sum of the local primitives differs from this by zero: the identity
$$
 (gv_a,gv_b)=(v_a,v_b)
$$
expands to the required equality. At other places any discrepancy is unramified. This proves alternation. Transport preserves the scalar cup product and the local invariants, giving $\Delta_m$-invariance. One can specify the special local primitive at every prime in a finite family of receivers without affecting the other comparisons, proving additivity in prime differences.

## 2. Transfer and comparison with the actual second layers

For $a$ at level $h$ the extension $E_a$ at level $m$ is the restriction of the same extension. Corestrict the global and local $E_a$ lifts of $b$ in §1. They lift $\operatorname{cor} b$ and meet the same local choices: the zero class stays zero, and unramified classes remain unramified under corestriction, checked after restriction to the auxiliary field by the double coset formula. For the latter assertion restriction to inertia of a corestriction is a sum from the intersections of inertia with the conjugate local subgroups. Thus the scalar differences may be taken as sums of local corestrictions. Formula (3), the projection formula and compatibility of Brauer invariants with corestriction give the second identity of (1).

The second-lift obstruction of §2 of the comparison theorem is defined over $K_m$ with auxiliary descent through $H_m/K_m$. Only this latter degree is used in descending the local conditions, and it is prime to $p$. The Poitou–Tate argument for the kernel works on the entire residual Selmer space over the number field $K_m$. Thus its left kernel consists of Selmer lifts at height two. For the present restriction to additive classes, $e(a\cup b)$ in the alternation argument of §3 there is identically zero, so one may take the global primitive zero. No assertion about class groups over $K_m$ is needed.

For the comparison of two levels, enlarge the ramification set to include the finite data of $h$. Use the difference cocycle $x$ of the comparison theorem and $\epsilon h\lambda$ as the correcting one-cochain. As in §4 there, the combined local difference after cancellation of the global cochain lift terms is represented by
$$
          e\big((L_u-L_t)/p\ \cup b\big)+x\cup(\epsilon h\lambda),
$$
where $L_t,L_u$ are the respective local Selmer lifts of $a$. At a place above $p$ the strict local isomorphism is available also after conjugation. If $x=dw$ locally, the strict identification from the $u$-action to the $t$-action can be taken as $1-pw$ in the chosen coordinates. Taking corresponding local lifts gives $(L_u-L_t)/p=w a$. The displayed expression is then the coboundary of $w\cup(\epsilon h\lambda)$ by the defining identity for $\star$. This deals with the different conjugate $p$-places without requiring a single global basis choice making $x$ identically zero at all of them.

At $t,u$ take the local lifts as the coboundaries of the same lift of $v_a$ in the constant-line coordinate. Then $(L_u-L_t)/p=-x\cup v_a$, with the natural action, and the expression is exactly the term of (3). At other places outside $p$, replacing $h$ by $h_v^0$ in the combined expression gives zero invariant, by taking unramified choices after restriction to the auxiliary field as in §4 there. The removed term is again precisely that of (3), even at places where the chosen global $h$ has extra ramification. This proves the first identity of (1).

Finally any class mapping into $p\Sha[p^2]$ admits a height-two Selmer lift by the Kummer exact sequences: lift a preimage and then correct by a point. This passes to the specified multiplicity by lifting the free auxiliary basis and averaging only over the auxiliary group, as in §4 of [the uniform matrix calculation](R2119-uniform-alternating-lift-matrices-and-visible-nondivisible-sha-in-a-fixed-field.md). Thus the rank of the restricted pairing is a lower bound as asserted.

## 3. The trace in the Frobenius variation

Now work at the fixed $K_i$. Choose a basis $a_1,\ldots,a_D$ of $X_i^0$ and cochains $h_{jk}$ as in §1 for $j<k$. Here $D$ is the basis size. Form a finite Galois extension of $\mathbf Q$ containing $H_i$, the comparison field and all these data, using normal cores. Call $S_0$ its finite set of ramified rational primes. Enlarge the field by the roots of unity of order $\prod_{\ell\in S_0,\ell\ne p}\ell$. This adds no ramification outside $S_0$. For two prime elements agreeing on that cyclotomic data and the comparison field, $\theta$ vanishes at every place above $S_0$. Indeed the common Fermat quotient is fixed by the cyclotomic data modulo $p^2$ in the comparison field, and $t/u$ lies in the principal units at the other primes in $S_0$. Thus (3) needs only the two receiving primes.

Choose one element $\sigma$ of the enlarged finite group above the prescribed Frobenius class. It fixes $K_i$. At a rational prime $t$ realizing this element, the Frobenius choices at all places of $K_i$ over $t$ are represented by
$$
                              d_g\sigma d_g^{-1}\qquad(g\in\Delta_i),
$$
where $d_g$ lifts $g$ fixing $F$. The independence of $F$ and $K_i$ gives such choices. Each member occurs once since $t$ splits in $K_i$. The unramified scalar cocycle at such a place is evaluated on this element by $h_{jk}-v_{a_j}\cup a_k$, with $v_{a_j}$ determined by the value of $a_j$ and the invertible action of Frobenius minus one. Local reciprocity pairs this evaluation against the valuation of $\theta$, with the same nonzero scalar $\pm\epsilon\Lambda_p/q_p(t)$ at every place over $t$ and the opposite scalar at the other receiver. There is no transport factor on the scalar output since $C$ is rational and local Brauer invariants are preserved.

On the absolute Galois subgroup fixing $H_i$ and the comparison field the simultaneous values of the $a_j$ fill $W^D$. Indeed the auxiliary group still acts in full, independently of $K_i$ and the comparison field. The restriction kernel for additive cocycles over $K_i$ to this subgroup is zero: the quotient is the direct product of the auxiliary group and the remaining Galois group over $K_i$, and $W$ has no auxiliary invariants or positive auxiliary cohomology. Absolute simplicity of $W$ thus gives surjectivity by the same linear-relation argument as §1 of the uniform matrix calculation.

Take $\alpha,\beta$ in this subgroup with arbitrary prescribed values and put $\kappa=[\alpha,\beta]$. This commutator also fixes the extra cyclotomic data. The cocycles vanish on $\kappa$ and its conjugates by the $d_g$. Replacing $\sigma$ by $\kappa\sigma$ therefore keeps the local corrections $v_{a_j}\cup a_k$ fixed at the corresponding Frobenius choices. The change in the $h_{jk}$ value at $d_g\sigma d_g^{-1}$ is exactly $h_{jk}(d_g\kappa d_g^{-1})$. On the subgroup of the simultaneous values, the differential equation for $h_{jk}$ gives
$$
         h_{jk}([\alpha,\beta])
           =-(a_j(\alpha),a_k(\beta))+(a_j(\beta),a_k(\alpha))
$$
for the commutator convention $\alpha\beta\alpha^{-1}\beta^{-1}$. At the conjugate commutator the same formula uses $g^{-1}a_j,g^{-1}a_k$ instead, since $d_g$ fixes the auxiliary data and coboundaries vanish on this subgroup.

By prescribing the two values in single coordinates with pairing one, the formula at the identity produces any elementary alternating entry up to sign. Products of commutators add the entries since all $a_j$ vanish on these commutators. Thus after summing over $g$ and absorbing the common nonzero normalization, every trace in (2) is obtained. The $p$ powers of a product giving the desired increment produce the indicated prime family by Chebotarev. Use distinct primes outside the finite excluded set in each prescribed class. This proves the theorem.
