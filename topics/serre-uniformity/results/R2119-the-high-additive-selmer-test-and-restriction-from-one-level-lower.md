# The high additive Selmer test and restriction from one level lower

Use a sufficiently large actual exceptional pair and assume the second local projective extension at $p$ is noncyclic, in the setting of [the first noncyclic field](R2119-the-multiplicative-first-differences-in-the-noncyclic-bad-second-field.md). Use the jumps $j$ and $n=p+1$ in [the full ramification filtration](R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level.md). Fix any admissible auxiliary prime and sibling type. Take $m\ge3$ and write
$$
                   s=p^{m-1},\qquad a=s/p,\qquad t=s^2 .
$$
Let $\tau$ be an element of the first principal group with leading matrix generating the nonsplit axis. For the local calculation choose its leading matrix $J$ with trace zero, so that on initial residues $J$ acts by $\alpha\in\mathbf F_{p^2}\setminus\mathbf F_p$. Set $T=\tau-1$, $\Delta=\tau^a-1=T^a$ in characteristic $p$. Use the additive derivatives $B_m$ with the common rooted normalization. Write $H_i=\mathbf Q(\mathbf P E[p^i],\mathbf P E[r^N])$.

**Theorem.** Let $F_m\subset B_m$ be the additive descents over $H_m$ satisfying the $q$-finite test everywhere over $p$. Then
$$
         F_m\subset\Delta B_m .
$$
Choose one child above each vertex $u$ of distance $m-1$, writing its derivative as $\lambda_{u,0}$. For
$$
             c=\sum_u c_u\Delta\lambda_{u,0}
                         \pmod{\Delta^2 B_m},\qquad c\in F_m,
$$
the following values are constant across the initial lines $x$.
$$
              z_x=\ell_x(J)\sum_{u\ {\rm above}\ x}c_u,\qquad
              \ell_x(J)=\det(P_x,JP_x).
                                                                            \tag{1}
$$
All these classes satisfy the global full Selmer condition by [the away-from-$p$ theorem](R2119-all-auxiliary-primes-and-depths-for-additive-differences-over-an-initial-line.md). Moreover their Weil–Châtelet images over $H_m$ are restrictions of classes over $H_{m-1}$ obtained from the full residual marking module. The lower classes need not satisfy the lower local conditions.

## 1. Coordinates along a chain

As in the ramification calculation write $K=K_0(p^{1/n})$, $L=K(\mathbf P E[p^m])$, and $F$ for the field of one leaf $v$ above an initial $x$. Thus $v_F(p)=ns$, $v_L=t v_F$. Extend these valuations without rescaling after adjoining $\xi$ with $\xi^{p^2-1}=p$. The cyclic last step of the single chain and the terminal axis of the full field have lower breaks respectively
$$
           b=\frac{n(s-1)}{p-1},\qquad
           B=(j+(n-j)p^2)\sum_{i=0}^{m-2}p^{3i}.
$$
Here $\tau^a$ acts in the local group at level $m$ since this final congruence group is full locally, and induces the required terminal axis. In particular
$$
                 B/t\ge(n-j)a,\quad pB-bt>pt,\quad
                 B/t-2(s-p)/(p-1)>2p                                      \tag{2}
$$
for all sufficiently large $p$, using $n-j\ge n/3-1$ and $a\ge p$. No assertion that $\tau$ itself belongs to the decomposition group at every place is needed.

Use a reference auxiliary path first. For the successive $p$-quotients $E_i$ write $w_i$ for the formal parameter of the designated outgoing generator $P_i$ on $E_i$, so the next dual sends $P_{i+1}$ to $P_i$ and $P_0=P_x$. Let $w_v=w_{m-1}$, of $F$-order $1/(p-1)$. Use coordinates with scalar Teichmüller action and the special dual given by $Z=w^p$ at each step, as in §1 of [the second-field additive theorem](R2119-exact-additive-descent-in-the-noncyclic-bad-second-field.md). The special laws are additive through degrees $<p^2$, since the initial law has this property. The marked deformation at $E_i$ for $i\ge1$ is constant modulo $F$-order $p^{m-i}$ by the Hasse calculation of [the two-block theorem](R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md), §2. Choose the coordinate constant to this precision. The dual from $E_i$ has derivative of order $ns-p^{m-i}\ge p^{m-i+1}$, so modulo order $p^{m-i+1}$ it factors through relative Frobenius, with the isomorphism between the constant models given by the special one by rigidity. Therefore
$$
                       w_i^p=w_{i-1}+O_F(p^{m-i+1}).
$$
Here $O_F(h)$ means order at least $h$. Iteration in characteristic $p$ gives $w_v^s=Z_x+O_F(ps)$, where $Z_x=w_0$. All precision cutoffs used are below $v_F(p)=ns$.

Let $a_x$ be the leading residues of $Z_x$ in the parameter $\xi$, and $(a'_x)^s=a_x$. The same basis argument as for (5) of the second-field additive theorem gives
$$
          w_v=a'_x U+(a'_x)^p V+O_F(p),\qquad
          v_F(U)=1/(p-1),\quad v_F(V)\ge p/(p-1).                           \tag{3}
$$
Indeed the initial parameters are linear in $a_x,a_x^p$ modulo $p$ by the truncated additive Honda law. Solve (3) on two initial basis lines with any chosen leaves, and take $s$-th powers to verify it for every other leaf. In particular (3) is independent of the intervening path over $x$. For the special path variations of §§2–3 of [rooted independence](R2119-independent-rooted-derivatives-over-every-projective-level-without-a-good-twist-assumption.md), the first quotient comparison iterated along the chain shows that the new $w_v$ is $w_v+c w_v^p$ modulo order $p$, with $c$ ranging over $\mathbf F_{p^2}$. This replaces $V$ by $V+cU^p$ in (3).

## 2. Normalizing the terminal differences

Put $Y_v=w_v^{-b(p-1)}$ and write $q_v$ for the parameter of the reverse point added to $P_{m-1}$ by $\tau^a$. It is the image of $JP_x$ under the composite isogeny to that vertex, with the same pairing normalization. Indeed changing $JP_x$ by a multiple of $P_x$ has no effect and the terminal translation is $\ell_x(J)$. Its $F$-order is $b+1/(p-1)$. As in the second-field calculation,
$$
             \Delta w_v=q_v(1+O_F(p)),\qquad \Delta Y_v=A+O_F(p),           \tag{4}
$$
where $A$ is a nonzero unramified constant common to the leaves, for each fixed auxiliary path.

For the first assertion use the additive special law and the constant model modulo order $p$. For the second, $1+b(p-1)=ns-p=p(na-1)$. The quotient $q_v/w_v^{ns-p}$ agrees to relative order $p$ with $q_v/w_{m-2}^{na-1}$, by the first dual comparison of §1. The latter is a unit in the field of the preceding leaf. The reverse point is defined there after adjoining the initial frame, and the scalar effects cancel since $na-1\equiv1\bmod(p-1)$. Thus the unit is constant modulo $F$-order $p$. Expanding the inverse power gives (4) since $-b(p-1)\equiv1\bmod p$.

Here is the verification that the leading ratio is common. In the original first quotient $\phi_1$, the leading coefficient of $\phi_1(JP_x)$ is a common nonzero scalar times $a_x^p$. Indeed if the leading residue of $JP_x$ is $\alpha a_x$, cancellation at the root $P_x$ leaves a factor $\alpha^p-\alpha$ at $JP_x$. At each later step from $E_i$ the reverse point has strictly higher valuation than the transverse generator $P_i$, so its image is dominated by the linear coefficient of the quotient isogeny. That coefficient has leading residue a common scalar times $(a_x^{p^i})^{p-1}$, by cancellation against the degree-$p$ term at $P_i$. We use here that coefficients below degree $p$ are divisible by the derivative by invariant differentials, and the degree-$p$ coefficient at the special fiber is common to all the paths. The leading residue of $P_i$ itself is proportional to $a_x^{p^i}$ by the dual comparisons, since on a scalar multiple of $\mathbf F_{p^2}$ the inverse Frobenius is proportional to Frobenius. All leading residues may be measured using common elements of their respective orders in the algebraic closure. The successive factors give for $q_v$ a common scalar times $a_x$ to the exponent
$$
                          p+(p-1)\sum_{i=1}^{m-2}p^i=p^{m-1}.
$$
This is proportional to $a'_x$, while $ns-p\equiv1\bmod(p^2-1)$, proving the common leading ratio.

We use logarithmic weight, the valuation of the coefficient relative to a uniformizer logarithmic differential in truncated residue-characteristic expansions. In the field $L$, (4) implies
$$
                    {\rm wt}_L dY_v=-B,\qquad
                    {\rm wt}_L(dY_v-dY_{v'})\ge pt-B .                      \tag{5}
$$
For clarity $Y_v$ lies in the projective field since the exponent is a multiple of $p-1$. In a Laurent expansion starting at $-bt$, exponents divisible by $p$ contribute to the operator $\Delta$ only at orders at least $-bt+\min(pB,B+v_L(p))>pt$ by (2). A prime-to-$p$ exponent $i$ contributes at exactly $i+B$. This proves (5) by the two assertions on $\Delta Y_v$ and its differences. All Laurent operations are legitimate after clearing the pole, since $v_L(p)-bt>pt$. The second bound concerns relative precision $pt$, even when $pt-B$ is negative. With a tame frame extension the same argument gives the same normalized weights. In particular
$$
                dw_v/w_v=dY_v/Y_v
$$
in the characteristic-$p$ truncation, so the change of logarithmic basis from $w_v$ to the common field contributes exactly $bt-B$ in weight.

## 3. The initial moments

The absolute index here is $nst$. As in the local isogeny calculation of [the finite comparison](R2119-full-local-descent-and-transfer-in-deep-cm-residue-discs.md), §3, the additive break bound is $pst-1$, and the ordinary Kummer threshold after the tame frame step in our normalization is $pnst/(p-1)$. Their difference with the unit shift gives $pnst/(p-1)-pst=2pst/(p-1)$. The weight at this threshold has exponent divisible by $p$ on the tame extension. The local $q$ bound is equivalent to vanishing of the logarithmic differential of the pointed unit below normalized weight
$$
                                 D=2pst/(p-1),
$$
as in §1 of the second-field additive theorem. Write $\rho=2/(p-1)$. For $w_v$ the pointed differential below $F$-weight $p$ has expansion
$$
                      \sum_{k\ge0} f_k w_v^{2+(p-1)k}\,dw_v/w_v .
$$
The endpoint is constant modulo order $p$. The path tests allow fixed last lines with $f_0\ne0$ and $f_2=f_0^p$ as in the second-field theorem. On conversion to $dY_v$ the terms become
$$
                    f_k w_v^{ns-p+1+(p-1)k}dY_v.
$$
Acting first by $\Delta$ on the pointed differential and then converting gives
$$
                     A(1-k) f_k w_v^{2(ns-p)+(p-1)k}dY_v
$$
to the same relative precision. Indeed $\tau^a w_v=w_v(1+A w_v^{b(p-1)}+\cdots)$ with error after the displayed increment of extra weight at least $p$. Logarithmic differentiation gives factor $2+(p-1)k+b(p-1)\equiv1-k\bmod p$. On any higher terms $\Delta$ increases the weight by at least $b$.

The initial weights over $L$ are $(b+\rho)t-B$ and $(2b+\rho)t-B$. Both are below $D$ by more than $pt$, by (2). Thus all relative terms through $k=n/2+1$ can be tested. By (5) one may replace $dY_v$ by a common differential to relative precision $pt$. Also $w_v^{ns-p}$ may be replaced by a common factor times $a'_x$ to this precision, since $p\mid ns-p$, $ns-p\equiv1\bmod(p^2-1)$, and (3) gives relative precision one in $F$ for the first term.

For a combination $\sum_v d_v\lambda_v$, let $r_x=\sum_{v\ {\rm above}\ x}d_v$. For a combination in $\Delta B_m$ written as $\sum_v d_v\Delta\lambda_v$ use the same notation, so $r_x=\sum_{u\ {\rm above}\ x}c_u$ in the theorem. After stripping common nonzero factors the two initial expressions are respectively
$$
 \sum_{x,k}r_x f_k a'_x (a'_x U+(a'_x)^p V)^{1+(p-1)k},\qquad
 \sum_{x,k}r_x (1-k)f_k (a'_x)^2
                                    (a'_x U+(a'_x)^p V)^{(p-1)k}.
$$
The replacement errors in (3) have relative precision at least $p-1/(p-1)>n/2+1$. These are exactly (8) and (9) of the second-field additive calculation. The moment argument there applies unchanged. A first nonzero moment $M_h=\sum_x r_x(a'_x)^{2+(p-1)h}$ with $2\le h\le n/2+1$ is detected by the highest power $c^{h-2}$ in $V+cU^p$ with binomial $\binom{2p-1}{h-2}$ or $\binom{2p-2}{h-2}$ respectively. The first expression tests $M_0,M_1$ by $f_0$, the second tests $M_0$ and omits $M_1$. Frobenius supplies the complementary indices $2-h$. Hence a finite combination in the first test has $r_x=0$ for every $x$. In the second, all moments except possibly $M_1$ vanish, so $r_x(a'_x)^{p+1}$ is constant by Fourier inversion. This is precisely (1), since $\ell_x(J)$ is a common scalar times $a_x^{p+1}$, which is proportional to $(a'_x)^{p+1}$.

## 4. Eliminating earlier powers

The second test also forces the stronger inclusion $F_m\subset\Delta B_m$. In each initial subtree the $s$ terminal columns give a regular $\tau$-block by [maximal fixed-distance rank](R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation.md), §§1–3. The full principal $p$-group acts by permutations on these columns by the rooted normalization. For its augmentation ideal $I$ the filtration on this block $V_x$ satisfies $I^i V_x=T^i V_x$. Indeed the inclusion from right to left is clear and a nilpotent filtration must drop in dimension at every nonzero step. Since $T$ already has length $s$ there is equality at each step. The group commutator of a first principal element $g$ and $\tau$ belongs to the second principal group, generated by $p$-th powers of first principal elements by the congruence rule and fullness. Thus that commutator minus one belongs to $I^p$ in characteristic $p$.

Choose one terminal column $\lambda_x^*$ in each subtree. If $g$ has leading matrix $A$, it acts on this column as a power of $\tau$ with exponent $\ell_x(A)/\ell_x(J)\bmod p$ by its action on second leaves. Commuting past $T^k$ by the preceding paragraph gives
$$
           (g-1)T^k\lambda_x^*\equiv
             \frac{\ell_x(A)}{\ell_x(J)}T^{k+1}\lambda_x^*
                                                \pmod{T^{k+2} B_m}.
$$
The subspace passing the tests at all places above $p$ is stable by these operators. If some finite vector had first $T$ exponent $k<a$ with coefficients $d_x$ at that exponent, apply $T^{a-k}$. In the second test the row sum is then $d_x$, since $T$-multiples have zero sum on a subtree. Thus $\ell_x(J)d_x$ is constant. Applying instead $T^{a-k-1}(g-1)$ shows that $\ell_x(A)d_x$ is constant for every $A$. Choosing $A$ with exactly one eigenline contradicts a nonzero vector of leading coefficients. This proves the inclusion.

## 5. Descent of the Weil–Châtelet image

At the terminal vertices $u$ of distance $m-1$ take the corrected markings $X'_u$ of [the neighbor calculation](R2119-correcting-the-sum-of-the-neighbors-on-the-full-kummer-module.md). Modulo $\bar S_{m-1}$ each is a common nonzero multiple of $\ell_x(J)^{-1}\Delta\lambda_{u,0}$. Indeed the correction polynomial has degree $p-2$ with nonzero leading coefficient, since its first difference has degree $p-3$ and applying another $p-3$ differences gives a nonzero last derivative. Its lower terms belong to $\Delta^2 B_m=\Delta\overline{\mathcal L}_{m-1}\subset\bar S_{m-1}$. The right side consists of marking differences by the cyclic blocks at the individual vertices, belongs to $B_m$ by [edge reversal](R2119-every-marking-difference-moves-to-the-next-sphere-modulo-p.md), and is killed by $\Delta^{p-2}$. The blocks on $B_m$ have length $p$ for $\Delta$, and both sides have dimension $(p-2)na$ per sibling copy.

Thus modulo $\bar S_{m-1}$ a vector satisfying (1) has a representative $\sum_u h_u X'_u$ with row sums $\sum_{u\ {\rm above}\ x} h_u$ constant. For a matrix $A$ of the terminal principal group, the change of this representative is a common nonzero scalar times $\sum_u h_u\ell_x(A)e_u$, with $e_u$ the reverse derivative at $u$. On any initial subtree $y$, the terms above $x\ne y$ have coefficient $\det(P_y,P_x)^{p-3}$ times the first derivative at $y$, by successive edge reversals. The coefficient of the further reverse term is one at each intermediate step by the normalized determinant, and intermediate outward siblings stay in their own initial subtree. The total cross contribution is zero by constancy of the row sums and the projective homogeneous sum of degree $p-1$. Thus the entire change on subtree $y$ equals $\ell_y(A)$ times a fixed element of $B_{m-1}$ supported there. It can be canceled by a linear combination of the child sums $\sum_i i\lambda_{u,i}$ on that subtree, with the child label $i$ given by unit translation in the normalized frame. These sums lie in $\Delta^{p-2}B_m\subset\bar S_{m-1}$, and their differences give precisely the required multiples of the individual parent derivatives. The resulting representative is fixed by the principal subgroup over $H_{m-1}$.

As usual restriction in full residual cohomology on the indicated sibling copies has no kernel or obstruction, since the outer terms of inflation-restriction come from the projective $p$-tower acting on the constant invariant line $C$. The invariant representative descends to $H_{m-1}$. Its difference over $H_m$ from the original vector is Kummer by the integral maps through distance $m-1$, proving the assertion on Weil–Châtelet images.
