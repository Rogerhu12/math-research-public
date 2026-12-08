# Residual independence and centered primitives of the two physical theta measures

We use the [exact duality on the opposite ray](2026-12-08-the-exact-fourier-duality-of-the-two-old-theta-sections-on-the-opposite-cm-division-towers.md), with the common degree \(d=288\), \(K=\mathbf Q(\sqrt{-3})\), \(E:y^2=x^3+1\), and actual sections \(s_1,s_0\) of the rank-two and rank-zero curves. Choose their rational frames, normalized by the sixth jet and the constant respectively. Let \(p=\pi\bar\pi\) belong to the fixed completely split ray of that proof, and put \(V=[\bar\pi]\) on the special fiber at the \((\pi)\) place. It is étale of degree \(p\). Discard finitely many fixed primes of bad reduction of the two sections or their ratio. We use the natural multiplicative measure coordinate \(\gamma=1+p,\ T=[\gamma]-1\), with the principal unit part \(\langle x\rangle\), for all assertions about rational functions in \(T\).

We first prove that in each compatible angular component the two measures have nonzero reductions which are linearly independent over \(\overline{\mathbf F}_p(T)\). This applies to the complete, individually specified measures. For comparison, the [previous one-prime \(\mu\)-invariant calculation](2026-11-12-coleman-mu-lambda-attempt.md) used the CM main conjecture for a Gaussian elliptic unit. Here the argument uses the theta multiplication law on the étale tower and distinct polarizations. We then give fixed-quadratic-field formulas for the first primitive on the physical rank-two component. Dividing by the augmentation parameter and vanishing of its new constant are separate operations.

## A difference equation for each division value

Put \(k_0=\overline{\mathbf F}_p\) and \({\cal H}=E[\bar\pi^\infty](k_0)\), a group isomorphic to \(\mathbf Q_p/\mathbf Z_p\). The ordinary reduction identifies the étale characteristic-zero points with this group, compatibly with the CM action. Write \(b(P)\) for the reduction, at the physical place \((\pi)\), of the rigidified opposite \(S_{\bar{\mathfrak p}}(P)^d\) from the duality note. Its definition is independent of finite level by the normalized two-power formula there, or by using the unique \(p\)-power root of the normalized division ratio after reduction. It is nonzero at every \(P\in{\cal H}\): the zero half-period has order two and the intersection calculation has valuation zero at \(p>3\). There is an exact equation
\[
           b(VP)=r(P)\,b(P)^p,\qquad
        \operatorname{div}(r)= V^* Z-pZ,\qquad Z=d[Q_0].
                                                               \tag{1}
\]
Indeed take \(r\) to be the reduction of \(S(\bar\pi z)^d/S(z)^{dp}\). It is a rational function with value one at the origin. In good reduction both horizontal divisors miss the origin, so the normalization fixes its vertical correction at zero. The two-power construction, or ordinary connected evaluation at the opposite place in characteristic zero followed by algebraic reduction at the physical place, gives (1). The true reduced sections on this group are \(b(P)P_i(Q_0+P)\).

For a finite list of slopes \(w_i\in\mathbf Z_p^\times\), let \(A\) be the reduced Zariski closure of \(P\mapsto([w_i]P)_i\), \(P\in{\cal H}\), in \(E^h\). This notation for profinite scalar multiplication only uses multiplication on the abstract group \({\cal H}\). The closure is a subgroup because the sum and inversion are morphisms. The image in its finite component group is zero by divisibility of \({\cal H}\). Thus \(A\) is an abelian variety. Write \(l_i:A\to E\) for coordinate projection. Each is onto. The diagonal \(V\) preserves the dense subgroup and maps it onto itself. Its restriction to \(A\) is a finite étale isogeny: its kernel is a subgroup scheme of the étale kernel on \(E^h\).

Let \(L=k_0(A)^{\mathrm{perf}}\), viewed as functions on the dense subgroup outside proper algebraic closed subsets, taking unique \(p\)-power roots in \(k_0\). Rational functions enter this ring injectively and it is a vector space module over \(L\) (identify functions which agree on the subgroup outside a proper closed subset). If the numerical classes \(l_i^*Z\) are pairwise distinct, the functions \(P\mapsto b(l_i(P))\) are linearly independent over \(L\). In proof take a relation of minimal support; a one-term relation is impossible since \(b\) has no zero. Pull back the relation by \(V\), use (1), and take \(p\)-th roots in \(k_0\) point by point. This is another relation with the same support. The regular domains still meet the dense subgroup densely, as finite surjective pullback preserves properness. After scaling one coefficient to cancel, minimality shows the two coefficient lists are proportional. For two distinct indices \(i,j\), some \(h\in L^\times\) therefore satisfies
\[
           (V^*h)/h^p=(r\circ l_j)/(r\circ l_i).
\]
Taking divisors and using (1) gives
\[
      (V^*-p)\{\operatorname{div}h+l_i^*Z-l_j^*Z\}=0.           \tag{2}
\]
Here the divisor of a function in the perfection is the usual divisor with bounded \(p\)-power denominators. The kernel of \(V^*-p\) on this divisor group is zero. For any finite nonzero divisor the largest absolute component multiplicity is preserved by the pullback of a finite étale surjection, whereas multiplication by \(p\) strictly increases it. Clearing denominators in (2) would thus make \(l_i^*Z,l_j^*Z\) numerically equal. This proves independence.

## Ordinary angular measures and their full ratio modulo \(p\)

For a fixed tame angular character \(\theta\) of \(\mathbf Z_p^\times\), multiply the measures on units by \(\theta(x)\), then push onto \(\Gamma=1+p\mathbf Z_p\) using \(x\mapsto \langle x\rangle\). Denote the two integral measure series by \(H_{1,\theta}, H_{0,\theta}\). The complete old rows are \(\mu_6\)-invariant, in the actual degree-288 frame, by their unary construction (all coefficients outside \(6\mathbf Z\) vanish). The corresponding rigidified values on the étale points also have this invariance by the reduced translation formula and \(|u|=1\). Components with \(\theta|_{\mu_6}\ne1\) vanish. For each \(\theta|_{\mu_6}=1\), we claim
\[
  \overline H_{1,\theta},\ \overline H_{0,\theta}
                 \quad\hbox{are linearly independent over }k_0(T). \tag{3}
\]
Bars here indicate coefficientwise reduction at the physical place.

A polynomial relation after clearing denominators would be a finite linear combination of the multiplicative translates \([\gamma]^jH_{i,\theta}\), since \(T=[\gamma]-1\). Evaluating at every finite principal-unit cell gives the same relation on the whole of \({\cal H}\setminus\{O\}\): every point of exact order \(p^k\) occurs as a primitive label at its level. Concretely, the duality formula contributes a common nonzero \(\bar\pi^{-k}\) and the angular sum has terms
\[
        \overline{\theta(u)}\, b([u\gamma^{-j}]P)\,
                  \overline P_i(Q_0+[u\gamma^{-j}]P),
                      \qquad u\in\mu_{p-1}/\mu_6 .
\]
The six omitted repeats give the nonzero factor 6. For a general primitive label one may multiply all terms of the same relation by its common Teichmüller factor. This is valid because \(\theta\) is fixed and \(\gamma\) is principal. The orientations of \(Q_{k,1}\) may change with \(k\) without affecting this assertion at all points of order \(p^k\).

The slopes in this display have distinct numerical pullback classes. For the same \(u\) with distinct \(j\)'s, multiply the two maps by suitable powers of the rational integer \(1+p\) to make them equal; equality on the subgroup gives equality of morphisms. At least one of the nontrivial integer powers has isogeny degree greater than one, so the numerical classes differ. For distinct classes of \(u\), their kernels cannot have the same connected part. Otherwise both would factor up to isogeny through a common elliptic quotient of \(A\), and would be proportional by an element of \(\operatorname{End}^0(E)=K\) (the reduction is ordinary and has full CM by \(\mathcal O_K\)). Evaluating on the dense subgroup would put the quotient of the two \(u\)'s in the étale \(p\)-adic embedding of \(K\), after removing the rational powers of \(\gamma\). A root of unity in \(K\) belongs to \(\mu_6\), contradiction. Restricting to the connected kernel of one projection then gives numerical degree zero for that projection and a nonzero nef class for the other. The two pullbacks of \(Z\) differ.

Apply (2) to these slopes. For each \(j\) the coefficient of its rigidifier must be zero as a rational function on \(A\). The two remaining old functions at this projection are linearly independent over \(k_0\), since the reduced \(P_1/P_0\) is a nonconstant map and the projection is surjective. Thus both polynomial coefficients at each \(j\) vanish. This proves (3). In particular each of these original angular measures has a unit coefficient. For the trivial tame component the rank-zero constant is a unit, and its quotient with the rank-two row is an integral series with nonrational reduction in the specified natural \(\Gamma\)-coordinate. No uniform bound on the index of its first unit coefficient has been used.

The same argument specifies what a finite theta model of an Iwasawa primitive would require. For example no finite Laurent polynomial in integer \(\gamma\)-translates of these two theta rows represents a primitive of \(H_{1,1}\) with nonzero reference coefficient. Indeed multiplication by \([\gamma]-1\) would give a forbidden relation in (3); if only target translates were allowed, the resulting polynomial would have to invert \([\gamma]-1\). This already applies to the first primitive whose existence as a bounded measure follows simply from zero mass. Residual nonrationality alone does not exclude two augmentation factors.

## The fixed quadratic coefficient field and the centered primitive

We now take the trivial tame component. At level \(k\ge1\) let \(L=p^{k-1}\) and \(\Gamma_k=\langle\gamma\rangle/\langle\gamma^L\rangle\). Write \(U_{i,k}=\sum_j h_{i,k,j}[\gamma]^j\) for the unit-restricted pushforward. Finite Fourier evaluation at any character \(\chi\) of \(\Gamma_k\) gives the \(M_{\pi,i}(\chi)\) of the duality note, including characters of smaller conductor via distribution. All \(M_{\pi,0}(\chi)\) are units at the physical place since the constant is a unit and \(\chi\) has \(p\)-power order. There is therefore a quotient \(R_k=U_{1,k}/U_{0,k}\) already in the finite characteristic-zero group algebra, as well as \(R=H_{1,1}/H_{0,1}\) in the physical integral Iwasawa algebra. We have \(\operatorname{aug}R_k=0\). The first derivative of \(R\) is zero exactly when that of the original rank-two row is zero.

In fact \(R_k\) belongs to \(K[\Gamma_k]\). Every Galois element over \(K\) acts on the actual additive cells by simultaneous multiplication of the unit label, by the determinant reindexing in the two-measure note. The two pushed-forward group elements therefore both acquire the same group translation which cancels in their quotient. Write \(\iota\) for inversion on \(\Gamma_k\), \(\mathrm c\) for complex conjugation of coefficients. By the duality note (10) the evaluation \(R_k(\chi)\) is real as an algebraic number in the chosen complex embedding. This includes the zero augmentation. Finite Fourier inversion gives
\[
                            \mathrm c R_k=\iota R_k .              \tag{4}
\]
This is a statement about all coefficients in their fixed quadratic field; it does not identify the two \(p\)-adic embeddings of \(K\).

For \(v\) prime to \(p\) write \(\eta=\gamma^v\), any generator of \(\Gamma_k\). In characteristic zero, on the augmentation-zero subspace multiplication by \(\eta-1\) is invertible. If \(R_k=\sum_j r_j\eta^j\), its unique mean-zero primitive \(G_k^\circ=\sum_j g_j^\circ\eta^j\) is given by
\[
 g^\circ_{L-1}=-L^{-1}\sum_{j=0}^{L-1}j r_j,\qquad
 g^\circ_j=g^\circ_{L-1}-\sum_{a=0}^j r_a,\qquad
 \mathrm c G^\circ_k=-\eta^{-1}\iota G^\circ_k .                 \tag{5}
\]
The first two formulas solve \(r_j=g_{j-1}-g_j\) and impose zero sum. The last follows by applying (4) and \(\iota(\eta-1)=-\eta^{-1}(\eta-1)\). The fractions are in \(K\). The actual bounded primitive \(G^{(v)}=R/(\gamma^v-1)\) exists integrally even if \(R'(0)\ne0\): \((\gamma^v-1)/(\gamma-1)\) is an Iwasawa unit of augmentation \(v\). Hence the difference between its finite image and the centered one is the constant vector with all coefficients \(R'(0)/(vL)\). In particular a zero derivative is equivalent to integrality of every centered coefficient at the physical place for all \(k\); (5) then supplies the opposite place as well. If the derivative is nonzero, for every sufficiently large \(k\) and every \(j,v\),
\[
                v_\pi(g^\circ_j)=v_p(R'(0))-(k-1).               \tag{6}
\]
This holds even when the choice of \(v\) varies with \(k\). The argument only needs the true primitive to have integral coefficients, which is uniform in \(p\)-unit \(v\).

## A denominator-free reference comparison at all primes away from \(p\)

Use instead the product
\[
     W=H_{1,1}\,\iota H_{0,1},\qquad
     W_k=U_{1,k}\,\iota U_{0,k}\in K[\Gamma_k].                   \tag{7}
\]
Here the group translations under \(\mathrm{Gal}(\overline K/K)\) cancel with opposite exponents. Again \(W(0)=0,\ W'(0)=H_{0,1}(0)H_{1,1}'(0)\), with \(H_{0,1}(0)\) a unit. All of (5)'s partial-sum calculation and (6)'s derivative dichotomy apply with \(W\) in place of \(R\), using \(W'(0)\). The conjugation in (5) for the quotient is replaced by a separate scalar on each conductor for this product. This replacement removes the potentially varying tame denominators from inversion of the reference circulant.

For \(k\ge2\) let \(W_k^{\rm new}=W_k-p^{-1}\mathrm{Inf}(W_{k-1})\), where inflation repeats each coefficient at all \(p\) lifts. Its character evaluations agree with \(W_k\) at exact conductor \(p^k\) and vanish on the remaining characters. Multiplying (10) of the duality note at \(\chi\) and \(\chi^{-1}\) cancels \(\nu_k\); the product of their two Gauss sums is \(p^k\), because the pure wild characters are even. Complex conjugation of the two sets of ordinary finite vectors interchanges the places. The generator change for the opposite formal-group frame gives a common shift on each \(U_{i,k}\), which disappears in (7). It follows that
\[
    W_k^{\rm new}=(\pi/\bar\pi)^k\,\iota\,\mathrm c W_k^{\rm new}.
                                                                    \tag{8}
\]
For instance, on a primitive \(\chi\) the right side is \((\pi/\bar\pi)^k M_{\bar\pi,1}(\chi^{-1})M_{\bar\pi,0}(\chi)\), which is exactly the left side. At level one \(W_1=0\).

Let \(J_k^{(v)}\) be the mean-zero primitive of \(W_k\) with respect to \(\eta-1\), and \(J_k^{(v),\mathrm{new}}\) its new conductor part. Since the true bounded primitive \(W/(\gamma^v-1)\) has image differing from \(J_k^{(v)}\) by a constant multiple of the norm vector, it has precisely the same new part. The physical valuations of that new part are at least \(-1\), from subtraction of one \(p^{-1}\)-inflation of integral coefficients. Equation (8), applied on the invertible new subspace, gives
\[
         \mathrm c(\bar\pi^k J_k^{(v),\mathrm{new}})
                    =-\eta^{-1}\iota(\bar\pi^kJ_k^{(v),\mathrm{new}}).
                                                                    \tag{9}
\]
Consequently the opposite valuations of \(J_k^{(v),\mathrm{new}}\) are at least \(-k-1\), independently of \(v\) and of the central derivative. By successive inflation, the contribution to \(J_k^{(v)}\) of the \(m\)-th shell is repeated with factor \(p^{m-k}\); on lower levels \(\eta\) is the reduction of the chosen generator. Thus
\[
                   v_{\bar\pi}((J_k^{(v)})_j)\ \ge -k-1.          \tag{10}
\]
This is an upper bound on the loss over the opposite prime, not an assumed bound on a denominator of a central \(L\)-value.

Choose a fixed integer \(D_*\) clearing the denominators of the individual \(\bar\pi^k b_{i,k,a}\) at every finite place, from the duality note. For all study primes prime to this integer, \(D_*^2W_k\) is integral outside \(p\); centering, partial sums, and projection to a conductor can divide there only by \(p\)-powers. Equations (5), (6), and (10) now give the exact criterion
\[
   H_{1,1}'(0)=0
    \quad\Longleftrightarrow\quad
    D_*^2\bar\pi^{k+1}J_k^{(v)}\in\mathcal O_K[\Gamma_k]
                         \quad\hbox{at all levels } k\ge2.         \tag{11}
\]
Any sequence of choices \(v=v_k\in(\mathbf Z/L)^\times\) works, including positive least representatives. In the nonzero case all coefficients at the physical place lose exactly the number of digits in (6) in large levels. The complex-conjugate direction in (9) is essential in the opposite bound. This criterion involves neither an unspecified growing coefficient field nor division by the norm of the changing rank-zero toric values.

There is also a uniform archimedean bound after choosing generators. By the complete cell identity and the compact metric there is a fixed \(C\) such that
\[
 |h_{i,k,j}|\le C(p-1)/\sqrt{p^k},\qquad
             \sum_j|h_{i,k,j}|^2\le C^2(p-1)^2/p .
\]
Unnormalized finite Fourier transform and Cauchy--Schwarz therefore give \(L^{-1}\sum_\chi|\widehat W_k(\chi)|\le C^2(p-1)^2/p\), where the two factors in (7) pair opposite characters. For fixed nontrivial \(\chi\), of order \(p^m\), averaging over unit \(v\bmod L\) makes \(\chi(\eta)\) range uniformly over primitive \(p^m\)-th roots of unity. Their mean value of \(1/|1-\chi(\eta)|\) is \(O(1+\log L)\), by pairing opposite angles and using \(\sin(\pi j/p^m)\gg j/p^m\) for \(j\le p^m/2\). In Fourier inversion the centered primitive has no trivial character and its other coefficients divide by \(\chi(\eta)-1\). The triangle inequality thus bounds the average, over \(v\), of its largest coefficient:
\[
              \mathbb E_v\max_j |(J_k^{(v)})_j|
                      \ll C^2 p(1+\log L).                         \tag{12}
\]
At least half the generators satisfy twice this bound. This controls the actual algebraic primitives in (11) at the complex place as well. The extra factor \(|\bar\pi^{k+1}|=p^{(k+1)/2}\) in their integral scale still permits nonzero algebraic integers of this size. Neither (12) nor finite-translate independence by itself contradicts a zero first derivative on infinitely many study primes.