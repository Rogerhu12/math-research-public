# A four-mark factor of the complete Brandt product on the original ray

On the original ray $q=13\bmod24,\ (73/q)=-1$, the full product $\mathcal B_q$ of R3 is the twelfth power of a specified product $D_q$ of four original marks. This factor has a further description on a single set of true Vélu lines:
$$
 \mathcal B_q=D_q^{12},\qquad
 D_q=\left(\prod_{t\in\mathcal T_q}
      \frac{t+1}{3(3-t)}\,\frac{(t-22)^2+219}{t^2+219}\right)^{\!8},
 \qquad |\mathcal T_q|=\frac{\#E_1(\mathbf F_q)}8.                 \tag{1}
$$
The set is defined below by one of the original four colours. The rational function and all constants are independent of $q$. This identifies a specific twelfth root without extracting roots in a finite field. We exclude $2,3,73$ and retain the good-prime hypotheses of the preceding supplements.

## Twelve sets of four

Use the original supersingular curve and its identification $h(C)=\Sigma(C)$ with $0,1,\omega,\omega^2$ (old labels $0,i,j,k$) from R57.124. For any pure quaternion $m$ and choice of generator $P_C$ on $C\subset S[q]$, put $W_m(C)=\log_{\zeta_q}e_q(P_C,mP_C)$. This is a linear function of $m$; a change of $P_C$ scales all such readings on $C$ by the same square.

Take the following pure vectors in the oriented $i,j,k$ basis:
$$
 u=(1,-1,-1),\quad v=(1,1,0),\quad w=u\times v=(1,-1,2).
$$
They are pairwise orthogonal and have norms $3,2,6$; quaternion multiplication gives $uv=w$. Four original norm-219 marks, with the indicated orientations, are
$$
        m_0=u-6w,\quad m_k=u+6w,\quad
        m_i=7u+6v,\quad m_j=7u-6v.                                  \tag{2}
$$
Indeed $m_0=(-5,5,-13),m_k=(7,-7,11),m_i=(13,-1,-7),m_j=(1,-13,-7)$, giving the asserted labels by the fixed-mark test of R3 or R57.124. Reversing an individual $m$ in the complete product over $C$ contributes $-1$ on every one of the $q+1$ lines, because its exponent is odd.

Let $\Gamma$ be the proper signed permutation group of the three axes from R3. Conjugation realizes it by the projective Hurwitz units and $1+i$. The stabilizer of (2) as a set of unoriented vectors has order two. It must preserve $m_0$ and $m_k$ projectively by their shapes; their dot product is nonzero, so the two orientation signs agree. The orthogonal action is the identity or the half turn about $v$, which indeed exchanges $m_i,m_j$ and fixes the other two projectively. There are twelve distinct sets. Each of the shapes $(5,5,13),(7,7,11)$ is a transitive orbit of twelve unoriented marks and occurs once per set. The shape $(1,7,13)$ is a transitive orbit of 24 and occurs twice per set. Counting shows that these sets partition the actual 48 marks. Within each set the four edges between the two pairs in (2) have dot product of absolute value 21.

The equality of the twelve products holds already in $\mathbf F_q^\times$. For a conjugating similitude $g$,
$W_{gmg^{-1}}(gP_C)=\operatorname{Nrd}(g)W_m(P_C)$. The four weights $4{\bf1}_{h(C)=c(m)}-1$ add to zero in **each** set on each line. The norm and the choice of generator cancel there. The old labels transform by the permutation of the three axes (with $0$ fixed). The actual moving labels transform in the same way: on $S$, conjugation by $i,j,k$ on the quaternion axes is induced by automorphisms with abscissa $x+r$, and $(q-1)/2$ is even. A cyclic permutation multiplies the abscissa by $\omega$ or $\omega^2$, up to a translation. The remaining generator $1+i$ has abscissa $x^2+\omega$, by adding $(x,y)$ and $(x+1,y+x+\omega)$. Thus its effect is $\Sigma\mapsto\Sigma^2$, which interchanges the $j,k$ labels. Combining these transformations, including (if needed) reversal of individual $m$'s over the whole sphere, proves $\mathcal B_q=D_q^{12}$, where
$$
 D_q=\prod_C
 \frac{W_{m_{h(C)}}(C)^4}
      {W_{m_0}(C)W_{m_i}(C)W_{m_j}(C)W_{m_k}(C)}.                   \tag{3}
$$
The minus sign in converting an original row determinant to $W_m$ also cancels on each line. All norm-219 factors are nonzero since $(-219/q)=-1$.

## The four functions on the split conic

Put $U=W_u,V=W_v,W=W_w$, omitting their common line argument. The map from $\mathbf P(S[q])$ to $[U:V:W]$ is the quadratic parametrization of
$$
                           2U^2+3V^2+W^2=0.                          \tag{4}
$$
Indeed the three original determinant coordinates $W_i,W_j,W_k$ are, up to a common sign, $-2iXY,-(X^2+Y^2),-i(X^2-Y^2)$ in the R3 splitting. They parametrize their isotropic conic. Orthogonality of $u,v,w$ changes its equation to $U^2/3+V^2/2+W^2/6=0$. In particular (4) is an isomorphism of the original projective line onto this conic, including its rational points. At $U=0$ put $V=1,W=\pm j_3$, where $j_3^2=-3$ in $\mathbf F_q$. These two lines are the eigendirections of $u$ on $S[q]$.

Let $\eta=(1+u)/2$. It is an actual norm-one automorphism of $S$. Its conjugation sends $i\mapsto-j,\ j\mapsto k,\ k\mapsto-i$. Its action on the moving labels is $h\mapsto\omega h$. This follows also from its affine action on the abscissa, whose multiplier must be $\omega$ from the conjugation of $i$ to $-j$. Hence both lines above $U=0$, fixed by $\eta$, have the original colour $0$.

For the other $q-1$ lines put $s=W/U,\ t'=V/U$ and $z=s+j_3t'$. Since $(s+j_3t')(s-j_3t')=-2$, these lines correspond bijectively to $z\in\mathbf F_q^\times$, and
$$
 s=(z-2/z)/2,\qquad t'=(z+2/z)/(2j_3).
$$
Dividing the four readings in (2) by $U$ gives
$$
 f_0=1-3z+6/z,\qquad f_k=1+3z-6/z,\qquad
 f_i=7-j_3(z+2/z),\qquad f_j=7+j_3(z+2/z).                         \tag{5}
$$
For every $f=Az+B+C/z$ in (5) the discriminant of $zf$ is 73. Its roots $r,r^q$ are distinct and not in $\mathbf F_q$. Multiplication over the entire split torus gives
$$
   \prod_{z\ne0}(Az+B+C/z)
       =-(r^{q-1}-1)((r^q)^{q-1}-1)
       =\frac{(r-r^q)^2}{rr^q}=\frac{73}{AC}.
$$
In this computation $\prod_{z\ne0}z=-1$ and $A^{q-1}=1$. The four values of $AC$ are $-18,-18,-6,-6$. The product of the four denominators in (3) across these lines in their chosen frames is $73^4/(18^2 6^2)$. At each boundary point in the $V=1$ frame their product is $-3888$, and the two *selected* $m_0$ values multiply to 108. Thus the full four-column product is $438^4$, and
$$
       D_q=J_q^4,\qquad J_q=\frac{18}{73}
                                  \prod_{z\in\mathbf F_q^\times} f_{h(z)}(z).             \tag{6}
$$
Here $h(z)$ is the original Vélu label of the particular line given by (4). No quadratic character substitute for $h$ is used.

## Only one moving label remains

Write $\zeta=(-1+j_3)/2$. Conjugation by $\eta^{-1}$ sends $v\mapsto(-v-w)/2,\ w\mapsto(3v-w)/2$, with $u$ fixed. Hence on the actual line it sends $z$ by the following matched rule (where the line action itself is $\eta C$):
$$
                 (z,h(C))\longmapsto(\zeta^2z,\omega h(C)).
$$
On each three-element orbit with nonzero label, there is a unique line of colour $k$. Take its parameter $z$ and temporarily write $s'=z-2/z$. Compare with choosing the $f_0$ term everywhere on this orbit. The ratio of the true product to that reference is
$$
 \frac{f_k(z)f_i(\zeta^2 z)f_j(\zeta z)}
      {f_0(z)f_0(\zeta^2 z)f_0(\zeta z)}
 = R(s')=\frac{(1+3s')(3s'^2-21s'+55)}
                  {(1-3s')(9s'^2+3s'+55)} .                          \tag{7}
$$
For the numerator use
$(\zeta z+2\zeta^2/z)(\zeta^2z+2\zeta/z)=s'^2+2$, and the difference of the two linear expressions is $j_3s'$ in the indicated order. For the denominator, the three values of $z-2/z$ on this orbit are the roots of $X^3+6X-(z^3-8/z^3)$, with multiplicities; their product of $1-3X$ is $55-27(s'^3+6s')$. These formulas apply also when the displayed invariant has a repeated root. On an orbit with label zero the true and reference products are equal. Since the full reference is $\prod_z f_0=-73/18$, it contributes the exact sign $-1$ in (6).

The half turn about $v$ interchanges the old $i,j$ axes and fixes $k$. It sends $z$ to $-2/z$ and preserves $s'=z-2/z$. It has no fixed line on this affine torus since $(-2/q)=-1$. Every value of $s'$ with a $k$-coloured preimage has exactly two such preimages. Set
$$
              \mathcal T_q=\{\,6(z-2/z)+1: z\in\mathbf F_q^\times,\ h(z)=k\,\}.
$$
Substituting $t=6s'+1$ in (7) gives precisely the rational function in (1). The identity before eighth powers is
$$
                    J_q=-\left(\prod_{t\in\mathcal T_q} R((t-1)/6)\right)^2 .
$$
The number of $k$-coloured lines from R3 (7) is $(q+1-a_q(E_1))/4$. There are none at the boundary; dividing by two gives (1). In quaternion coordinates the set uses precisely the normalized kernels with real coordinate $1\bmod4$, the $i,j$ coordinates both $0\bmod4$, and the $k$-coordinate $2\bmod4$. The two choices of $j_3$ give the same $t$, since they interchange the two factors in $s^2+3t'^2=-2$.

The two quadratic factors in (1) are values of the same norm polynomial of $\mathbf Q(\sqrt{-219})$ at arguments separated by 22. Formula (1) retains the full product over its specified moving set. Its comparison to the Miller function at the fixed $P,Q$ still requires controlling that set or its entire product.

For a check, the tuples $(q,J_q,D_q,\mathcal B_q)$ for $157,1069,2293,2437,3037$ are
$$
 (157,106,71,75),\ (1069,16,327,720),\ (2293,244,2138,2231),\
 (2437,1338,274,682),\ (3037,428,3011,65).
$$
On the 46 primes $13<q<6000$ with the indicated congruence and $(73/q)=-1$, direct binary Miller evaluation of the two original divisor coefficients returned $D_q=C_q$ at all 43 primes where no intermediate line met the evaluation divisor; that routine skipped $277,829,2293$. The independent reading at $2293$ also gives 2138. These evaluations do not establish $D_q=C_q$ on an infinite set. For an odd study prime larger than 3 the comparison needed for the original primary question concerns the ordinary multiplicative index of this specified $D_q$.

The independent exact finite certificate [r126-four-mark-partition-check.mjs](../scripts/r126-four-mark-partition-check.mjs) reconstructs all 48 marks and 24 proper signed permutations, checks the twelve disjoint four-colour blocks, and verifies that the absolute-dot-21 graph consists of precisely twelve four-cycles. The group-action proof above establishes its use for every original auxiliary prime.
