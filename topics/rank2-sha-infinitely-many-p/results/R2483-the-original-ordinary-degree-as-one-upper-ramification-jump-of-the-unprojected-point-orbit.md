# R2483 — The original ordinary degree as one upper ramification jump of the unprojected point orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-original-ordinary-degree-as-one-upper-ramification-jump-of-the-unprojected-point-orbit.md)。以下保留全部证明正文。

# The original ordinary degree as one upper ramification jump of the unprojected point orbit

Let $r$ be a sufficiently large strong split prime, $r=\alpha\rho$, $F$ the fixed old field split at $r$, $F_1/F$ the conductor-$r$ angular orbit with tame group $\Delta$, and $B_r=F(E_1[r^2])$ for $E_1:y^2=x^3+1$. Fix the original coefficient embedding of the $225$ differential. Take the unprojected point
$$
        Y=\sum_i d_i(v_*)f_i(P_{\zeta_r})
$$
in the $\alpha$-primary completion over $F_1$. Define $D_r/B_r$ by adjoining second $\alpha$-divisions of **every** $\sigma Y$, $\sigma\in\Delta$. This field needs no character projector. The corresponding torsors depend only on the point classes modulo $\alpha^2$, for which ordinary global point representatives exist.

At a marked place above $\alpha$ write $G$ for the local group of $D_r/B_r$, with upper-numbered ramification subgroups $G^u$, and $G^{u+}$ for their union just above $u$. Then
$$
                  \boxed{\ \lambda_r=2
                          \quad\Longleftrightarrow\quad
                     |G^{r-1}/G^{(r-1)+}|=r\ }.                    \tag{1}
$$
In the other case this quotient is trivial. The group in (1) concerns the original old coefficients at the original marked place. Other jumps, both above and below this index, are permitted.

In fact write $e=r-1$, $L=(F_1)_\alpha$, and use $1\le b\le e$ for the exponents of $\Delta$, with $b=e$ denoting its trivial character. For the proof only let $U_b=e_bY$ and denote its local division depth over $L$ by $k_b$. The exact jumps and the order of the local cyclic extension from $U_b$ over the second torsion base are
$$
 \begin{array}{c|c|c}
 k_b&\text{order}&\text{upper breaks}\\ \hline
 0&r^2&r-b,\quad e+r(r-b)\\
 1&r&r-b\\
 \ge2&1&\varnothing .
 \end{array}                                                       \tag{2}
$$
Every displayed break contributes a factor of order $r$ to the corresponding upper graded quotient of $G$. There are no additional breaks and no two displayed breaks from different exponents coincide. These assertions also hold when no primitivity is imposed on the angular character $b$.

## A division polynomial with arbitrary tame exponent

Use $L'$ for the maximal unramified subextension of the completion $C$ of $B_r$ over $L$. As in [the discriminant calculation at exponent one](../notes/2026-12-12-the-exact-root-discriminant-of-the-second-division-field-of-the-undivided-original-ordinary-angular-point.md), $L$ has absolute ramification index $e$, the $\alpha$-torsion is rational over $L'$, and $C/L'$ is totally ramified cyclic of order $r$ with upper break $e$. The complete connected point group over $L$ is identified isometrically with $\mathfrak m_L$ by the logarithm. The primitive $b$-eigenlattice has minimum valuation $b$, and division by $\alpha$ decreases valuation by $e$. Hence a locally primitive $b$-component $W$ has $v_{L'}(t(W))=b$ for an integral formal coordinate $t$.

A root $X$ of $[\alpha^j]X=W$, $j=1,2$, has valuation $v_{L'}(t(X))=b/r^j$. This follows successively from the height-one Newton polygon: the preimage of a parameter of valuation strictly less than $r$ has valuation that parameter divided by $r$. Indeed for $v(t)<1$ the degree-$r$ term of $[\alpha]t$ is strictly smallest, whereas an input of valuation at least one has output valuation at least $r$. Here $b\le r-1$. The denominator $r^j$ is exact since $r\nmid b$. The root degree over $L'$ is at most $r^j$ by Weierstrass preparation and at least $r^j$ by its valuation. Thus $L'(X)/L'$ is totally ramified of degree $r^j$.

For $j=1$ the field is cyclic. A nontrivial conjugate of $X$ differs formally by a first torsion point of $L'$-valuation one. In $L'(X)$ the parameter of $X$ has valuation $b$. Take a uniformizer $t(X)^a\pi^h$ with $ab+rh=1$, where $\pi$ is a uniformizer of $L'$. Under any nontrivial translation the relative change of $t(X)$ has valuation $r-b$. This uses $t(X+T)-t(X)=t(T)$ times a unit at formal points, and raising a unit congruent to one to the exponent $a$ preserves its first nonzero term since $r\nmid a$. The break of this cyclic first-division field is therefore
$$
                            t_1=r-b .                              \tag{3}
$$
Its conjugation character under $G_L$ on the order-$r$ translation group is $\bar\Psi_\alpha\ne1$, while that of the torsion extension $C/L'$ is trivial. The two extensions are distinct even when $t_1=e$. Their degree-$r^2$ compositum has both quotient lines fully active up to $t_1$, only the torsion line thereafter up to $e$ if $t_1<e$, and zero afterwards. This follows by the quotient theorem and the distinct conjugation characters. In particular after passing to $C$ the first Kummer break is still $t_1$ by the change of upper numbering, since $t_1\le e$. This proves (2) in depth one by dividing $U_b$ once over $L$, and depth at least two is immediate.

## The second break for a primitive component

Now take $j=2$ and let $P=L'(X)$. Normalize the valuation on a common closure to give $P$ absolute values in integer valuation units. In that normalization $v(t(X))=b$ and a nonzero first or exact second torsion point has valuation $r^2$ or $r$, respectively. To calculate the different of $P/L'$ use the uniformizer $z=t(X)^a\pi^h$ with $ab+r^2h=1$. Every conjugate of $X$ is obtained by translating by one of the $r^2$ torsion points. Under a first torsion translation one has $v(z'-z)=1+r^2-b$; under an exact second torsion translation it is $1+r-b$. The same unit calculation as for (3) applies. The uniformizer generates the ring of integers of this totally ramified extension. Multiplying its differences from all the other conjugates gives
$$
 d(P/L')=(r-1)(1+r^2-b)+(r^2-r)(1+r-b)
         =2er^2-(b-1)(r^2-1).                                    \tag{4}
$$

As in the exponent-one case, the Galois closure obtained by adjoining $C$ has the full order-$r^2$ translation group over $C$, all in inertia. Indeed the local absolute commutator fixes $C$ and detects a primitive point by the nontrivial unramified residual connected character over $L$. The group over $L'$ is the semidirect product of these translations and an order-$r$ stabilizer acting on their cyclic indices by a generator of $1+r\mathbf Z/r^2$. Write $Z$ for the subgroup of translations by multiples of $r$, its center and Frattini subgroup. In the quotient by $Z$ the two order-$r$ fields have the breaks $t_1,e$ already calculated. Thus up to $t_1$ the whole group is active. For $t_1<u\le e$, when this range is nonempty, the image modulo $Z$ is the torsion line. Normality forces the upper group to contain $Z$ there, since commuting a lift of a generator of the torsion line with a translation produces a generator of $Z$. Its orbits on the $r^2$ roots are precisely the $r$ residue classes of their translation indices modulo $r$. For $u>e$ only $Z$ can remain, again with $r$ orbits until it disappears. If $t_1=e$ simply omit the intermediate range.

Let $t_2$ be the last upper break, initially allowing $t_2=e$. Apply the conductor-discriminant formula to the permutation representation on the roots of $X$. The invariant dimensions just found and (4) give
$$
            (1+t_1)(r^2-1)+(t_2-t_1)(r^2-r)
                   =2er^2-(b-1)(r^2-1).
$$
Substitution of $t_1=r-b$ gives $t_2=t_1+e>e$. Under passage to the order-$r$ torsion base the last upper break becomes $\psi_{C/L'}(t_2)=e+r t_1$. The first upper break remains $t_1$. This proves (2).

## Recovering the jump on the single point orbit

The field obtained from the orbit of $Y$ over $B_r$ is the compositum of the fields of all its tame components: the finite group ring idempotents have integral $r$-adic coefficients and are ordinary integral combinations of translates at each finite division level. Conversely $Y=\sum_b e_bY$. The joint Galois image locally is the product of the cyclic component images. To see the last assertion, conjugate by elements of inertia normalizing $C$ with Tate readings $(\Psi_\alpha,\Psi_\rho)=(\omega(a),1)$. Their action on the $b$-th translation output is exactly $\omega(a)^{1-b}$. The idempotents for these distinct characters split the image integrally, and also split each ramification subgroup since these subgroups are normal under the same automorphisms. Upper-numbering compatibility with quotient maps therefore identifies every upper group with the product of the corresponding groups in (2).

The breaks $r-b$ run without repetitions between one and $e$. The breaks $e+r(r-b)$ are all larger than $e$ and are likewise distinct. Thus the graded quotient at $e$ has order $r$ exactly if $k_1\le1$. For the marked genuine $b=1$ component the [exact Abel leading digit](../notes/2026-12-11-the-shifted-ordinary-quotient-as-abel-logarithms-of-one-actual-family-of-cm-divisors-on-a-fixed-jacobian.md) and [native ordinary test](../notes/2026-12-12-the-native-wild-period-paired-with-its-inverse-and-a-fixed-weight-test-for-ordinary-degree-two.md) give $k_1\ge1$ and $k_1=1$ exactly for $\lambda_r=2$. This proves (1) on the unprojected orbit field. The existence of this jump for infinitely many distinct study primes remains open.
