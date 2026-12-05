# A fixed Mordell–Weil tag reduces the Miller degree to $M$

Use the split study prime and exact-depth original $q$-family of R69. Each of the following statements uses $M=p^n$, not $M^2$. Fix a nontorsion $Q\in E_d(\mathbf Q)$ once and exclude the finitely many primes where its free class is $p$-divisible in $E_d(K)$. With a choice of primitive opposite-axis generator $T\in E[\bar{\mathfrak p}^{\,n}]$, the coefficient field is now $B=K(T)$. In particular this field is independent of $q$. The true fixed-field class remains
$$
     \xi_q=e_M(T,\tilde b_q^{\mathfrak p}|_B)\in B^\times/B^{\times M}
$$
in the notation and the unrotated normalization of R69. Its order equals that of the full original rational $b_{q,n}$ by the same two-axis conjugation and restriction argument.

**The tag extension from $Q$.** Choose a Gaussian generator $\bar\pi$ of $\bar{\mathfrak p}$, set $\pi=\overline{\bar\pi}$, and take $R$ with $[\bar\pi^n]R=Q$. Then $[M]R=[\pi^n]Q=:Q'$ is rational over $K$, and $\widehat h(R)=\widehat h(Q)/M$. Put $B'=B(R)$. It is the splitting field of the fibre over $B$, and its Galois group embeds in the cyclic translation group $E[\bar{\mathfrak p}^{\,n}]$. This embedding is onto. Indeed $Q$ is not $\bar\pi$-divisible in $E(K)$ for all sufficiently large $p$: conjugation would also make it $\pi$-divisible, and coprimality of the two Gaussian primes would give $p$-divisibility. The residual $\bar\pi$-Kummer class is nonzero after restriction to $B$. To see this, $B/K$ is abelian, and a central element acts on $E[\bar{\mathfrak p}]$ by a scalar whose difference from 1 is invertible; the fixed-conductor principal-ideal CRT in R69 gives such scalars for all sufficiently large $p$. The central-element cocycle identity gives $H^1(\operatorname{Gal}(B/K),E[\bar{\mathfrak p}])=0$. The reduction of the translation group via $[\bar\pi^{\,n-1}]$ is the Kummer image of the residual fibre of $Q$. Hence it is nonzero, so the group is all of the rank-one cyclic module. Select $\sigma$ with $\sigma R=R+T$; its powers satisfy $\sigma^jR=R+jT$.

The $[\bar\pi^n]$-isogeny is étale at $\mathfrak p$ on the good integral model. Both the kernel and the fibre above the integral point $Q$ are unramified there. The same statement holds at good residue characteristics different from $p$; at the fixed old bad primes first take a fixed extension of good reduction with degree prime to large $p$, so $B'/B$ has no ramification there either. Thus the cyclic extension $B'/B$ only possibly ramifies at $\bar{\mathfrak p}$. As in R69 take $F=B'L_{q,M}$, with $s$ acting on the ring-class field and trivially on $B'$, and $\sigma$ acting trivially on the ring-class field. Disjointness over $K$ follows from total ramification of that ring-class field at $q$ and unramifiedness of $B'$ there. Put $D=F^{\langle(s,\sigma)\rangle}$. Then $F/D$ is unramified everywhere by the same separate inertia-axis argument, and $F^{\langle s\rangle}=B'$. Also $\mu_p(F)=1$ by unramifiedness at $\mathfrak p$, so restriction $B^\times/B^{\times M}\to F^\times/F^{\times M}$ is injective.

**Two distinct unweighted norms.** The divisor
$$
                M(R)-(Q')-(M-1)(O)
$$
is a principal divisor of degree zero on $E$: its point in $\operatorname{Pic}^0(E)$ is $[M]R-Q'=O$. Choose a function $f_R\in B'(E)^\times$ with this divisor. Its degree as a map to $\mathbf P^1$ is $M$ (for the noncolliding nontorsion points, as here). Fix $A\in E(\mathbf Q)$ away from the displayed support and set $g_R(P)=f_R(P+A)/f_R(A)$ at the allowed evaluations. A fixed $A$ may be chosen outside the finite exceptional choices for these fixed $p,n$; for individual children outside finitely many $q$ all evaluations are defined as in R69. A different common translated divisor works at an exceptional finite set of evaluations.

For the original zero-coordinate partial point $y\in E(L_{q,M})$, take in $F^\times/F^{\times M}$ the image of the literal ratio
$$
           \mathcal W_q=
             \frac{\operatorname{Norm}_{F/D}g_R(y)}
                  {\operatorname{Norm}_{F/B'}g_R(y)}.                     \tag{1}
$$
The numerator lies in $D^\times$ and the denominator in $B'^\times$. Their ratio is formed **in $F^\times$**. No descent as a literal element of $D^\times$ or $B^\times$ is needed. For each $j$ the function $\sigma^j f_R/f_R$ has divisor $M((R+jT)-(R))$; in particular both the pole at $Q'$ and the multiple pole at $O$ cancel. The degree-zero divisor $(R+jT)-(R)$ represents $jT\in\operatorname{Pic}^0(E)$. It differs from $(jT)-(O)$ by a principal divisor, since the classes agree. Therefore after evaluation on $(P+A)-(A)$ its $M$-Miller value is exactly the class $e_M(jT,\delta_M P)$; multiplying a rational function by a scalar and multiplying the evaluated representative by an $M$-th power have no effect. It follows term by term that
$$
 \mathcal W_q =
 \prod_{j=0}^{M-1}
       \frac{g_{\sigma^jR}(s^jy)}{g_R(s^jy)}
 = e_M\!\left(T,\delta_M\!\left(\sum_j j s^j y\right)\right)
 = \xi_q\big|_F
                   \qquad\text{in } F^\times/F^{\times M}.              \tag{2}
$$
Here $g_{\sigma^jR}$ means the actual Galois conjugate of the anchored $g_R$. Formula (2) proves
$$
                    \operatorname{ord}\mathcal W_q
                         =\operatorname{ord} b_{q,n}.                    \tag{3}
$$
The baseline norm in (1) is necessary: $R$ is nontorsion and $P\mapsto g_R(P)\bmod F^{\times M}$ need not be an elliptic group homomorphism. It is the *ratio* $g_{\sigma^jR}/g_R$ which induces the elliptic Kummer character.

A version uses only single-neighbour evaluations of one fixed function $g_R\circ\Phi_d$ on the original fine curve. The needed disjointness can be checked without treating the Kummer tag extension as abelian. The extension $B'/K$ is Galois, since it contains the whole fibre of the $K$-isogeny $[\bar\pi^n]$ above $Q$. Put $A_0=\operatorname{Gal}(B'/B)=E[\bar{\mathfrak p}^{\,n}]$ and $G=\operatorname{Gal}(B'/K)$. The quotient $G/A_0=\operatorname{Gal}(B/K)$ is abelian. A lift $\tilde\lambda\in G$ of a scalar $\lambda\not\equiv1\bmod p$ satisfies $[\tilde\lambda,t]=(\lambda-1)t$ for translations $t\in A_0$. Hence $[G,G]=A_0$, and $B$ is the maximal abelian subfield of $B'/K$. At $\bar{\mathfrak p}$ the opposite CM axis is unramified, while the determinant is cyclotomic. Thus inertia on $E[\bar{\mathfrak p}^{\,n}]$ is all of $(\mathbf Z/M)^\times$, and $B/K$ is totally ramified there of degree $\varphi(M)$. Any actual Gaussian old/full ray field $H/K$ used for the CM children is abelian and unramified at $\bar{\mathfrak p}$. Its intersection with $B'$ is contained in $B$ and is unramified there, so $B'\cap H=K$. This assertion concerns these abelian CM fields, not an arbitrary nonabelian auxiliary cover.

In the full star field over $F$, form $A_R=\prod_{v\mapsto0}g_R(Y_q(v))$, retaining the original old sum, full cofactor and Gaussian-unit repetitions. The morphism $\Phi_d$ has already combined the old characters and $h_+$-transport. The full fibre is stable under the cofactor action. The disjointness just proved lets $\sigma$ act trivially on the complete CM field, and the full projective ray action commutes with the chosen $q$-translation. Thus the termwise ratio in (2) is a product of the corresponding elliptic Kummer characters and equals their character on $s^j y$, even though $g_R$ itself is not a homomorphism. If necessary take the cofactor field norm down to $F$ and raise to an inverse of that degree modulo $M$. Exact depth makes the new cofactor prime to $p$, and the old indices are fixed and prime to all sufficiently large $p$. This multiplies the ratio class by the known invertible degree and then cancels it. Applying the two norms in (1) gives (2) for this single-child product as well. Using $y$ directly in (1) avoids the optional cofactor bookkeeping.

**Divisor and weight budget.** Before any estimate, the effective relative function for an individual slot is, up to a constant, the translate $P\mapsto f_{jT}^{(M)}(P-R)$ of the usual $M$-Miller function for $jT$ with divisor $M(jT)-M(O)$. Its only poles/zeros before the translation by $A$ are $R,R+jT$, both with canonical height $\widehat h(Q)/M$. Thus the large-height point $Q'=[\pi^n]Q$ has genuinely disappeared from the relative divisor. The relative function still has $M$ zeros and $M$ poles counted with multiplicity if $jT\ne O$. This is an actual reduction from the degree-$M^2$ torsion tag in R69. It supplies no uniform height saving for the entire product simply by changing the degree of a single slot: the complete original $q+1$ children and the baseline field norm remain. In particular a proof that (1) is a non-$M$-th power for the required primes is still outstanding.
