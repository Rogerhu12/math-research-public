# The binary sign forces an exact level-four-times-$p^2$ zero at every original point

**Proved.** Let $p\ge53$ be prime. Take $x\in X_{\rm ns}^+(p)(\mathbf Q)$ noncuspidal with $J=j(x)\ne0,1728$. Let $\delta$ be the quadratic character of $\mathbf Q(\sqrt{J-1728})$, with the trivial character allowed. There is a weight-two newform $f$ of trivial character and exact level $4p^2$, of finite sign type at 2 and nonsplit normalizer-invariant type at $p$, for which
$$
 \operatorname{rank}_{\mathbf Z} A_f^{(\delta)}(\mathbf Q)>0,\qquad L(f\otimes\delta,1)=0.
$$
This assertion applies also to integral points, regardless of the ramification of the original Cartan field. If $\delta_p$ is unramified, the root number of *every* such $f\otimes\delta$ equals ${\rm sgn}(\delta)$ when $\delta_2$ is unramified and $-{\rm sgn}(\delta)$ when $\delta_2$ is ramified. Here ${\rm sgn}(\delta)=\delta_\infty(-1)$ is $+1$ for a real quadratic field or the trivial character. In the positive-sign case the forced vanishing has analytic order at least two.

## The original binary sign point

Keep the $p$-normalizer structure and quotient the full level at 2 by $A_3\subset {\rm GL}_2(\mathbf F_2)=S_3$. The resulting compact modular curve $Y$ is geometrically connected over $\mathbf Q$. Its map to $X_{\rm ns}^+(p)$ is quadratic with deck involution $u$. The sign of the permutation of the three roots of the two-division polynomial cuts out $F=\mathbf Q(\sqrt{\Delta})=\mathbf Q(\sqrt{J-1728})$, since $J-1728=c_6^2/\Delta$. Choose a lift $P$ over $F$. The points $uP,P$ are distinct by the nonelliptic assumption. There is a fixed geometric cusp $Q$ of $u$: the cusp width on the $p$-normalizer quotient is $p$, and the standard unipotent modulo 2 is an odd permutation, also after taking its $p$-th power. Hence
$$
 D=[uP-P]=(u-1)[P-Q]\in A(F),\qquad A=(u-1){\rm Jac}(Y).
$$
The abelian subvariety $A$ is connected. Galois acts on $D$ by the actual character $\delta$.

## Local torsion at 2 and gonality

In the Hecke decomposition of $A$, the group ${\rm GL}_2(\mathbf F_2)$ acts through its sign representation on the finite level factor. This one-dimensional representation is cuspidal in finite-group terminology: the nonidentity element of the order-two unipotent subgroup acts by $-1$. Thus the local Weil type is depth-zero supercuspidal, induced from the unramified quadratic extension of $\mathbf Q_2$, with tame inertia eigencharacters the two characters of order three. On a prime-to-2 Tate module the induced order-three inertia operator $g$ satisfies $1+g+g^2=0$.

Over the maximal unramified extension at 2 a tame cubic extension gives $A$ good reduction. Since $F/\mathbf Q$ has degree at most two, $I_F$ still surjects onto this tame group. On the good special fiber the same endomorphism identity holds by comparison on the prime-to-2 Tate module. Therefore every $A(F)$ point reduces to a point killed by 3. In the compositum of the good reduction field with $F$ the absolute ramification index is at most six. In integral formal coordinates with $v(2)=1$, doubling a point with minimum valuation $t>0$ raises the minimum to at least $\min(1+t,2t)$. Three doublings from $t\ge1/6$ reach at least $4/3>1$, where the formal logarithm is injective. It follows that the exponent of $A(F)_{\rm tors}$ divides 24.

The index of the geometric congruence subgroup is $p(p-1)$, the product of the local indices $2$ and $p(p-1)/2$. Abramovich's geometric gonality bound gives
$$
 {\rm gon}_{\mathbf C}(Y)\ge(7/800)p(p-1)>24
$$
already at $p=53$. The divisor $24(uP-P)$ cannot be principal. Thus $D$ has infinite order. The rational Hecke decomposition gives a nonzero $\delta$-component on at least one modular factor. Scalar matrices are included in all the local level groups, giving trivial finite central character. The sign type has conductor exponent two at 2. An unramified $p$ factor would give a weight-two level-four form, and that space is zero. Bare Steinberg and its unramified twists have no $p$-torus invariant, since the nonsplit torus is regular on $\mathbf P^1(\mathbf F_p)$. All remaining principal-congruence types have $p$-conductor exponent two. This gives the exact level and the positive rational rank of the indicated twist. The rational rank-zero theorem for modular abelian varieties gives the central vanishing.

## Local signs

Use unitary normalization with a standard additive character of conductor zero at rational primes. The $p$-sign of an untwisted $p^2$-new normalizer-invariant type is $+1$. Here are the elementary local identifications, writing $T$ for the projective nonsplit torus and $t_2$ for its involution.

* For a regular principal pair $\nu,\nu^{-1}$, the local root is $\nu(-1)$. Its finite representation restricts to the regular representation on $T$. On the nonidentity normalizer coset half the involutions are split, with trace $2\nu(-1)$, and half nonsplit, with trace zero. Averaging gives this same root for the reflection on the invariant line. If the compact finite type splits because the residue characters agree, the only additional line is a determinant character; a nontrivial quadratic determinant character has no $T$-invariant, so the same reflected-line calculation applies.
* For a depth-zero cuspidal parameter write $\beta=\mu\alpha$ over the unramified quadratic field, where $\mu$ is unramified quadratic and $\alpha$ is trivial on $\mathbf Q_p^\times$. The Fröhlich--Queyrut and unramified twist formulas give root $-\alpha(t_0)$, with $t_0$ a trace-zero unit. Its residue represents $t_2$. The cuspidal character table gives traces zero on split regular elements and $-2\alpha(t_0)$ on nonsplit involutions. Its torus invariant is a line, and averaging gives precisely this root as the reflection eigenvalue.
* For Steinberg twisted by a ramified quadratic $\lambda$, the local root is $\lambda(-1)$. Its finite type is the augmentation representation twisted by the quadratic determinant. The untwisted traces on split and nonsplit involutions are respectively 1 and $-1$. Their determinants have respectively squareclasses $-1$ and minus a nonsquare, giving the same trace $\lambda(-1)$ on both kinds after twisting. This too is the normalizer eigenvalue.

For $\delta_p$ unramified the even conductor preserves the $p$-sign. At 2 let $U/\mathbf Q_2$ be unramified quadratic and write the inducing character as $\mu\alpha$, with $\mu(2)=-1$ unramified and $\alpha$ of order three on the residue units and trivial on $\mathbf Q_2^\times$. The trace-zero unit $t_0=\sqrt5$ reduces to 1. The character $\alpha(\delta_2\circ N_{U/\mathbf Q_2})$ is trivial on $\mathbf Q_2^\times$. Its conductor exponent $a$ is 1 if $\delta_2$ is unramified and $a(\delta_2)$ otherwise. Fröhlich--Queyrut and the unramified twist formula now give
$$
 w_2(f\otimes\delta)=(-1)^a\delta_2(-5).
$$
The induction constant for the unramified extension and the conductor-zero additive character is one. For a ramified local quadratic character, the possibilities for $(a,\delta_2(5))$ are $(2,+1)$ and $(3,-1)$. Thus $\delta_2(-1)w_2$ is negative for an unramified $\delta_2$ and positive for a ramified one. At the other finite primes $q\nmid2p$ the local contribution is $\delta_q(-1)$, including 1 at unramified places. The archimedean weight-two sign is $-1$; the product formula for $\delta(-1)$ now gives the stated global signs.

More generally, when $\delta_p$ ramifies, multiply that same displayed-in-words global sign by $\delta_p(-1)w_p(f\otimes\delta)$. This correction is $+1$ for principal series, by the duality formula. It is $-1$ for a depth-zero supercuspidal, since the trace-zero norm is minus a nonsquare unit, so $(\delta_p\circ N)(t_0)=-\delta_p(-1)$. In the remaining case $f_p={\rm St}\otimes\lambda$ of ramified quadratic type the twist is unramified Steinberg, giving correction $-\delta_p(-1)(\lambda\delta_p)(p)$. This last case requires $p\equiv1\bmod4$ by the reflection calculation above.

## A regular principal constituent for $p>5500$

For this larger absolute range the same global sign is attained by a forced regular principal constituent even if $\delta_p$ ramifies. One direct construction uses the curve with full *projective* level at $p$ and the binary sign. Retain both determinant components. Lift the original point to $P_0$ with its actual full $p$-mark. Write $N$ for the nonsplit normalizer and $U$ for the upper unipotent in $G={\rm PGL}_2(\mathbf F_p)$. Take a diagonal scaling $s$ by a square distinct from $\pm1$. In the group ring apply
$$
 (1-s)\Big(\sum_{v\in U}v\Big)\Big(\sum_{n\in N}n\Big)
$$
to $[uP_0-P_0]$, which belongs to the connected binary-sign subvariety. The trace over $N$ makes the resulting point transform by $\delta$ alone under arithmetic Galois, since the original $p$-image lies in $N$ and the constant deck operators commute with Galois. The torsion exponent over $F$ on the full binary-sign part is still at most 24 by precisely the same local proof at 2.

In $G/N$, identify a coset with an unordered pair of conjugate nonrational elements of $\mathbf F_{p^2}$. The $U$-orbit changes the elements by a common additive translation. Scaling the pair by $s$ multiplies their nonzero difference by $s$; the original difference is determined up to sign. Thus the two $U$-orbits are disjoint. The two binary signs also give disjoint marked points. On each geometric component the resulting divisor has nonempty positive and negative parts of degree at most $2p(p+1)$; the factor $p+1$ counts half of $N$ because the determinant classes are balanced. The component's geometric modular index is $p(p^2-1)$. Consequently
$$
 (7/800)p(p^2-1)>48p(p+1)
$$
for $p>5500$, and the resulting class has infinite order.

The unipotent average kills cuspidal finite types. On $U$-invariants in Steinberg, its determinant quadratic twist, and the finite constituents of degenerate tame principal pairs, $s$ acts trivially because its scaling factor is a square. The difference $1-s$ kills these. Thus some regular principal type supplies the nonzero class. Its untwisted reflection sign is positive by the normalizer average, and the principal-series calculation above removes the hypothesis on $\delta_p$ for this constituent.

References: D. Abramovich, *A linear lower bound on the gonality of modular curves*, IMRN 1996, 1005–1011. A. Fröhlich and J. Queyrut, *On the functional equation of the Artin L-function for characters of real representations*, Invent. Math. 20 (1973), 125–138. J. Nekovář, *Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two*, Canadian J. Math. 64 (2012), Theorem B′.
