# Transfer of the two local descent tests in a deep CM residue disc

Use the actual exceptional pair, sibling spaces and notation of [the simultaneous elementary divisors](R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice.md). Write $H_m=\mathbf Q(\mathbf P E[p^m],\mathbf P E[r^N])$, $n=p+1$, $s=p^{m-1}$, and count per simple sibling copy. As in that paper let $B_m$ consist of the additive last derivatives at distance $m$ in the tower, and $\bar S_i$ denote the reduction of the saturated lattice through distance $i$. Use the finite local conditions for $q,h$ on the fundamental factor with $hq=[p]$, $\ker q=C=\mathbf F_pD_r$ and $\ker h=\mu_p$. Test every sibling input at all places over $p$. For the multiplicative test take descents over $H_m$ in $\mu\bar S$. For the additive test use the unique equivariant descents of $B_m$ with coefficients in $C$.

**Theorem.** Suppose $m\ge2$ and $E$ has bad reduction without a good quadratic twist at $p$. Use $v(p)=1$. Assume the corresponding condition
$$
 \begin{array}{c|c}
     \text{good-model index }3,6 & v(j(E))/3\ge m+1/3\\
     \text{good-model index }4   & v(j(E)-1728)/2\ge m+1/3 .
 \end{array}
$$
Then the finite multiplicative and additive subspaces are respectively
$$
       \mu\bar S_{m-1},\qquad B_m\cap\bar S_{m-1}
$$
of dimensions $2s-1$ and $(p-1)s-1$. The same conclusion holds for good reduction up to quadratic twist, with no closeness condition, using the good model directly. This gives a sufficient criterion in the bad case. The proof uses only a finite comparison, with no assumption about the local tower after level $m$.

## 1. Matching the two curves

Let $K=K_0(p^{1/n})$ with $K_0$ a sufficiently large finite unramified base as in [rooted independence](R2119-independent-rooted-derivatives-over-every-projective-level-without-a-good-twist-assumption.md), §1. Over $K$ there is a good short model of $E$. In the first case the coefficient $B$ of $y^2=x^3+Ax+B$ is a unit and $v(A)=v(j(E))/3$. In the second $A$ is a unit and $v(B)=v(j(E)-1728)/2$. A unit scaling makes the unit coefficient one, after unramified enlargement. Setting the other coefficient to zero now gives a good supersingular curve $E^0$ over $\mathbf Q_p$. Its model and the chosen model agree modulo valuation $m+\delta$, $\delta=1/3$.

Their formal multiplication series by $p^m$ agree coefficientwise to that precision. For each parameter $Z$ of a $p^m$-torsion point on the first curve evaluate the second multiplication series at $Z$. Its value has valuation at least $m+\delta$. In the second formal group divide this value by $p^m$ using the logarithm and exponential on valuation $\ge\delta>1/(p-1)$, and subtract the result from $Z$ by the second group law. This gives a matching torsion point modulo valuation $\delta$. A nonzero $p$-torsion parameter has valuation $1/(p^2-1)$, and higher primitive parameters have smaller valuation by the multiplication series. Thus the matching is unique, additive and $G_K$-equivariant. The Weil pairing on the initial frame agrees, since it agrees modulo $\delta$ by functoriality of the group schemes and distinct $p$-th roots of unity have distance of valuation $1/(p-1)$.

It follows that
$$
                  K_m=K(\mathbf P E[p^m])=K(\mathbf P E^0[p^m]).
$$
This field has absolute index $ns$. The wild generator $\tau$ acts on both finite trees in the same manner. Here and below use [the two-block calculation](R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md), §1, for the good comparison curve. Write $T=\tau-1$. The congruence holds also for all quotients and prime-to-$p$ paths used through distance $m$, modulo valuation $\delta$. Indeed over a finite splitting field the finite flat closure of a cyclic kernel is the relative Cartier divisor given by the sum of the sections of its points. This description follows by equality on the generic fiber and flatness, and commutes with reduction even for coincident special points. Taking elliptic quotients and lifting prime-to-$p$ torsion commute with the same base change.

Consequently the modular-unit ratios representing $\beta_v$ agree modulo valuation $\delta$ for the two curves when $|v|\le m$. The root ratios agree modulo $m+\delta$. For a last derivative at distance $m$, use [the pointed unit identity](R2119-one-and-the-same-pointed-modular-unit-for-every-cyclic-derivative.md), §§2–3, at the predecessor with the point $P'$ given by the image of a chosen generator of the cyclic kernel under quotient by its subgroup of order $p^{m-1}$. The pointed ratios also agree modulo valuation $\delta$. Their common pole at the zero section cancels and the remaining factors are units there since the two last lines have prime-to-$p$ order. The diamond projection preserves this comparison. All marked special endpoints and auxiliary path identifications can be chosen identically on the two curves.

The pointed formula really does compute the descent being tested. At level $m$ the full initial frame together with projective data suffices for the points $P'$ by the dual condition on each transverse line. Scalar action cancels between the diamond character and the pairing, as in [the adjoint obstruction](R2119-the-adjoint-weil-chatelet-obstruction-to-descending-the-first-derivatives.md), §1. The descent on sibling copies is unique since any restriction kernel with constant coefficients $C$ is inflated from the projective $p$-tower, on which the independent auxiliary group acts trivially. One may therefore evaluate the universal descended identity before passing to the next projective level. At a chosen local place all the relevant scalar frames for the additive formulas are rational over $K_m(t)$, $t^{p^2-1}=p$, of tame index $p-1$ over $K_m$.

## 2. Multiplicative transfer

Use [the good multiplicative calculation](R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level.md), including its notation
$$
              \epsilon=(-1)^{m-1},\qquad L=2(s-\epsilon)/n.
$$
The dimension lower bounds in §1 there use only the rational marking ranks, the elementary divisors and an element of the first principal group with elliptic leading matrix. These are available here too. Indeed a lift of the local $\tau$ in the actual tower has such a matrix by the matching through level two. Its powers have the required transitive action at every distance by §1 of [maximal fixed-distance rank](R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation.md). The additive and multiplicative lower bounds are finite over $H_m$ by evaluation of the saturated maps there and the two Kummer sequences. In the additive case the multiplicative image, if zero after restriction, was zero before restriction by the absence of $p$-th roots of unity in the upper field.

Consider the actual multiplicative subspace $F$ of descents passing the tests. It is $T$-stable and lies in the $\tau^s$-invariants in the abstract boundary space plus the root. For the comparison curve let $F^0$ be the subspace of that abstract space of cyclic invariants passing the local tests at the chosen place on every sibling input. It is stable by the comparison curve's tame and wild inertia, since the auxiliary data are unramified on that curve. Its dimension is at most $2s-1$ and $T^L F^0=0$ by §§2–4 of the good multiplicative calculation. That proof uses the special path tests on the common special curve. The comparison curve is used only to evaluate these local formulas on the abstract source, so no global independence of its auxiliary fields is required.

An identification of the boundary spaces beyond distance $m$ can be made by identifying the rooted cycles at successive levels under wild generators, starting with the matched tree. In fact only the part through distance $m$ is used in the comparison. On $\ker T^{L+1}$ inside the cyclic invariants, every element apart from the root is a $T^{s-2-L}$ multiple of an element at distance $m$ in the boundary space. Indeed the nontrivial blocks there have length $s$ and the trivial boundary block has length $s-1$, with the additional slope only at its top in the larger space. This uses $L+1\le s-1$. The difference of the two evaluations on a sphere generator has unit depth at least $\delta ns$ by §1. Each application of $T$ raises depth by at least $n$, so the difference on the indicated kernel has depth at least
$$
                        \delta ns+n(s-2-L)>ps
$$
for sufficiently large $p$. The root comparison has the required precision directly. Thus $F\cap\ker T^{L+1}\subset F^0$ by the finite unit criterion of the good calculation. If $F$ had a block longer than $L$, the intersection would contain an element of length exactly $L+1$, an impossibility. Hence $F\subset F^0$ and the lower bound is sharp. This argument avoids any identification of the two tame actions on the auxiliary markings.

## 3. Additive transfer and the good additive estimate

Over a good-model field of index $nd$ as in the good calculation, $d$ a power of $p$, the $q$-finite characters have break at most $pd-1$. Indeed nonzero kernel parameters have order $d$, and an input below order $pd$ can be reduced to prime-to-$p$ order by subtracting images under $q$. At and above order $pd$ the scaled equation has a unit linear coefficient and is solvable after unramified extension, as in §2 of the adjoint obstruction. Conversely the character space with this bound has dimension $1+(p-1)d f$, $f$ the residue degree, by local reciprocity and the unit grades of orders prime to $p$ up to $pd-1$. It equals the index logarithm for $q$, whose derivative has order $(p-1)d$ and whose rational kernel has size $p$. This proves equivalence. In §1 the differences of the pointed units have depth at least $\delta$ times the absolute index after adjoining the scalar frame. Thus the corresponding difference of additive characters has break bounded by
$$
                          \left(\frac p{p-1}-\delta\right)ns<ps
$$
after dividing out the tame index. This is enough to transfer the test on the entire additive space to the good model.

We give the good estimate explicitly. The abstract source $B_m$ has one $T$-block of length $s$ in each split tame weight, since the derivative lines give a regular cycle over each initial line and the tame group acts regularly on those lines. At the bottom one sees the initial derivatives by the pointed trace identity. This identity holds for the descended local formulas on the comparison curve by the universal corestriction in §§2–3 of the pointed unit identity. We index a pair of weights by $0\le j\le n/2$ and use a single index for a self-inverse weight. Some bottom element on some sibling input has break
$$
                b_0=n,\qquad b_1=n+p,\qquad b_j=n-j\quad(j\ge2)             \tag{1}
$$
over $K_m$. Here are details of the tests. The logarithmic differential calculation of §§2–3 of rooted independence at degree $2+(p-1)i-1$ has additive weight $i-1$. At $i=0$ and $i=1$ it detects the primitive pair and the invariant weight as in §2 of the adjoint obstruction, with initial breaks $n+1,n$. At $i=j+1$ for $j\ge2$, the moments from $i=0,1,2$ vanish by tame weight and the top $b^{i-2}$ coefficient of (5) in rooted independence detects the desired moment. There is no earlier possible coefficient for the pair. The initial break is $n-j$ by the ordinary Kummer formula on adjoining the scalar frame. The first break $n+1$ becomes $n+p$ at the first cyclic step and the smaller breaks stay fixed. At the equality case $n$, the variations at $i=1$ give a two-dimensional space on that grade by varying $b\in\mathbf F_{p^2}$. Only one dimension can lose the top break: on the absolute upper ramification subgroup at $n$ the quotient by its intersection with the subgroup fixing the higher cyclic tower has one-dimensional elementary abelian quotient. Choose an input retaining the break. This proves (1).

The maximal finite lengths in these blocks are bounded by
$$
             A_j=s-L-\epsilon\mathbf 1_{j=0}
                         -\mathbf 1_{\{m\ {\rm odd},\ j=1\}}.               \tag{2}
$$
If a bound failed, the tested bottom would be $T^{A_j}u$ for a character of break at most $p^m-d_j$ in that pair, where
$$
\begin{array}{c|ccc}
      &0&1&j\ge2\\ \hline
  m\ {\rm even}&1&2& j+1\\
  m\ {\rm odd}&2n-1& n-2&j-1 .
\end{array}
$$
Indeed the positive breaks are prime to $p$ and in the allowed residues $\pm j\bmod n$, by unit duality. Each operation $T^{p^a}$ decreases a positive break by at least $n(p^{a+1}-1)/(p-1)$ by the lower ramification estimate on the units and local reciprocity. If $a_*$ is the digit sum of $A_j$, the nominal decrease is $C=n(pA_j-a_*)/(p-1)$.

Write $m=2k$ or $2k+1$. For even $m$, the digits of $A_j$ starting with the units are $p-1$ for $j=0$ or $p-2$ otherwise, followed by $k-1$ pairs $(1,p-2)$. For odd $m$ they are $k$ pairs $(1,p-2)$ with the first $1$ increased to $2$ for $j\ge2$. Direct substitution gives
$$
                        p^m-d_j-b_j-C\le(k-1)n.
$$
But the extra decrease from skipped multiples of $p$ is strictly greater than $(k-1)n$. Indeed greedily round down to the largest allowed break after each operation. The first skip occurs within $p-1$ operations, or within $p-2$ for even $m$ and $j>0$ since $d_j\ge2$. For paired residues the gaps $g,n-g$ alternate, giving the next two skips after $p-g$ and $g-1$ further operations, just as in §4 of the good multiplicative calculation. For self-inverse weights one extra skip of size $n$ occurs every $p-1$ operations. The digit counts therefore give the stated strict inequality. Reaching break zero already precludes (1). This proves (2), which sums to $(p-1)s-1$ when inverse pairs are counted twice. The lower bound in §2 proves equality and completes the transfer.

## 4. Full local descent and the relative Weil–Châtelet group

Let $\Gamma_m$ be the kernel of reduction to projective level $p^m$ in the actual global projective image. Use the residual Kummer module $M_r$ on $J_r$ as in the adjoint obstruction. Under the hypotheses of the theorem,
$$
 \left((\bar S)^{\Gamma_m}/\bar S_{m-1}\right)\otimes W
 \ \longrightarrow\ \ker\left(H^1(H_m,J_r)[p]_{\mathfrak m}\longrightarrow
                    \varinjlim_{i\ge m}H^1(H_i,J_r)[p]_{\mathfrak m}\right)
$$
is injective even after localizing the target at all places over $p$. Here $W$ is the direct sum of the indicated residual sibling spaces. Already the additive derivatives give multiplicity $2s+1$ in the kernel for the single step to $H_{m+1}$.

In fact the restriction map in cohomology with coefficients $M_r$ identifies the sibling parts downstairs with the invariant sibling parts upstairs. At each finite stage the two possible error terms in inflation-restriction are cohomology of a projective congruence group with constant module $C$, since there are no $p$-th roots of unity in the fields. The independent auxiliary group acts trivially on these terms and its order is prime to $p$. This gives existence and uniqueness on the indicated components, also for invariants in the union by taking a sufficiently high stage. Passing to Weil–Châtelet cohomology kills $\bar S_{m-1}$ by actual evaluation over $H_m$. Every element upstairs comes from some finite stage of marking maps.

If a descended class is locally Kummer at all the indicated places, its multiplicative projection passes the $h$-test. By the theorem subtract an actual element of $\bar S_{m-1}$ with that same projection. The remainder belongs upstairs to $B$, and is fixed by $\tau^s$ since $\tau^s\in\Gamma_m$. Hence it is in $B_m$ by the derivative cycle calculation. Its descent is additive by the same restriction argument or the exact coefficient sequence and uniqueness for $\mu_p$. Local Kummer now implies the $q$-test by factoring multiplication by $p$, as in §2 of the adjoint obstruction. The additive assertion of the theorem puts it in $\bar S_{m-1}$ as well. This proves injectivity. Finally $B_m$ descends to $H_m$ and consists of actual derivatives of points over $H_{m+1}$, so the dimension count $ns-((p-1)s-1)=2s+1$ gives the single-step claim.
