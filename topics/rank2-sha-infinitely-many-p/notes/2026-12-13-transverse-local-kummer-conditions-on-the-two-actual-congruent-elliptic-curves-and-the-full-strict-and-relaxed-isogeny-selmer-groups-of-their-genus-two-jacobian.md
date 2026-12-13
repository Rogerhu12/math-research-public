# Transverse local Kummer conditions on the two actual congruent elliptic curves and the full strict and relaxed isogeny Selmer groups of their genus-two Jacobian

Use the [actual descended Jacobian](2026-12-13-a-genuine-genus-two-jacobian-for-the-original-corrected-graph-point-splits-in-degree-twelve-over-the-graph-field-and-requires-degree-at-least-the-squared-conductor-over-its-index-two-subfield.md) at $N=p^b$. Thus $A=E_{225}$, $L$ is its true graph field over $K$, $L_0=L^{\langle\sigma_{-1}\rangle}$, $B=A^\epsilon$ is its quadratic twist for $L/L_0$, and $j:A[N]\simeq B[N]$ interchanges the two CM lines after trivializing the twist. Write
$$
                   q:A\times B\longrightarrow J,\qquad
                   \widehat q:J\longrightarrow A\times B .
$$
Identify the two finite coefficient groups $\ker q$ and $\ker\widehat q$ with $A[N]$ using the graph and the difference of the two coordinates via $j$. Define $H_{\rm str}$ and $H_{\rm rel}$ in $H^1(L_0,A[N])$ by unramified conditions at all finite places away from $p$ and respectively zero and unrestricted conditions at every place over $p$. Then
$$
 \begin{split}
  \operatorname{Sel}_q(A\times B/L_0)&=H_{\rm str}
          =\operatorname{Sel}_N(A/L_0)\cap j^{-1}\operatorname{Sel}_N(B/L_0),\\
  \operatorname{Sel}_{\widehat q}(J/L_0)&=H_{\rm rel},\\
  |H_{\rm rel}|&= N^{[L_0:\mathbf Q]} |H_{\rm str}|
                   = N^{\varphi(N)} |H_{\rm str}|.                         \tag{1}
 \end{split}
$$
At every study place the two ordinary local Kummer groups are complementary in the **whole** local cohomology, integrally at modulus $p^b$. The isogeny $q$ induces an isomorphism of complete local point groups there. In stable Faltings normalization one also has
$$
           h_F(J)=2h_F(A)+\log N,\qquad
           h_F(A/C)=h_F(A)+\tfrac12\log N                                 \tag{2}
$$
for each original mixed descending cyclic subgroup $C$. The local assertions determine the integral behavior even when the quadratic twist has additive reduction over the smaller field.

## Finite flat kernels on the ordinary models

At either place above $p$, the full graph extension $L/K$ is totally ramified of degree $\varphi(N)$, since its ratio character on inertia surjects onto $(\mathbf Z/N)^\times$. Its residue field is $\mathbf F_p$. Over $L$ the curves in the product identify with the original good ordinary $A$. The CM idempotents split its $p$-divisible group into connected and étale lines. A mixed $C$ projects isomorphically on generic fibers to the étale line. The graph $\Gamma_j$ in $A[N]^2$ similarly projects isomorphically onto the product of the two étale lines: in split coordinates the two projected entries are $y,s^{-1}x$ in one orientation, and $x,sy$ in the other.

In both cases the inverse section of this projection extends from the generic étale line or product to its entire finite étale model. After strict henselization the domain is a disjoint union of sections, and each generic point extends uniquely by properness of the abelian scheme. Uniqueness gives compatibility with addition and descent. The result is a closed graph over the étale factor, hence is exactly the finite flat closure. Thus the quotient morphisms $\phi:A\to A/C$ and $q$ over $L$ have étale kernels even at the two study places. Their maps on formal groups are isomorphisms.

The original curve has rational three-torsion $(0,15)$. For large $p$ the Hasse interval has $p$ as its only positive multiple of $p$ and the three-torsion rules that order out. The two finite reduction groups of the maps above therefore have order prime to $p$; isogeny preserves their orders and the reduction maps induced by the isogenies are bijections. Along with the formal group calculation this proves that $\phi$ and $q$ are isomorphisms on entire groups of local points over $L$. Taking the invariants for the actual quadratic descent proves the assertion about $q$ also over the corresponding completion $k$ of $L_0$. In particular
$$
                     \widehat q J(k)=[N](A\times B)(k).                  \tag{3}
$$
After any common extension giving semistable reduction the finite kernels are étale still at $p$ and trivially étale away from $p$. The differential term in the stable Faltings isogeny formula is consequently zero. The degrees $N^2$ and $N$ give (2). The height formula in this split case agrees with the split conductor term in [Kudla, Rapoport and Yang, Theorem 10.7](https://doi.org/10.1112/S0010437X03000459).

## The three local structures and their cardinalities

Write $U,V$ for the local images of the $N$-Kummer maps of $A,B$ at a study completion $k$, transporting the second by $j^{-1}$. A common Kummer class is represented by a pair of points whose image in the quotient by the graph is zero; that pair lifts by $\widehat q$. By (3) both are actual $N$-multiples locally. Thus $U\cap V=0$.

Neither elliptic curve has nonzero $p$-torsion rational over $k$. It suffices to check over the quadratic graph completion: the two CM characters agree there modulo $N$ and the unramified one has nontrivial residual Frobenius, by the reduction count above. Each Kummer image consequently has order $N^{[k:\mathbf Q_p]}$ by the local Lie group structure. The local Euler characteristic and Tate duality give $|H^1(k,A[N])|=N^{2[k:\mathbf Q_p]}$, so $U\oplus V$ is all local cohomology. The local image for $q$ is zero by its isomorphism on points. For $\widehat q$ the local image is all cohomology, either from $U+V$ or from (3) and the same cardinalities.

At a finite place of residue characteristic different from $p$, the local images of all four isogenies ($[N]$ on either elliptic curve, $q$ and $\widehat q$) are unramified. Here is a common verification including the old bad places. After an extension of degree prime to large $p$ the whole diagram has good reduction; this uses potential good reduction of the fixed CM curve, the quadratic twist, and isogeny invariance of good reduction. The fixed curve has everywhere good reduction after a single fixed finite extension, so the excluded primes are uniform in $b$. Kummer classes over the good field are unramified since the isogeny degree is prime to the residue characteristic. Restricting to inertia over the original field detects unramifiedness, by injectivity of restriction across prime-to-$p$ index. Conversely every unramified class has an unramified lift condition for these isogenies. Over the maximal unramified extension every point on the target is divisible by the isogeny: solve first after the above prime-to-$p$ good extension, using surjectivity on the connected special fiber with algebraically closed residue field and on the formal group, and descend the vanishing obstruction by restriction and corestriction. For the equality with *all* of $H^1_{\rm ur}$, the Kummer sequence over the maximal unramified extension also shows that any remaining obstruction in $H^1_{\rm ur}(k,D)$ for the source abelian variety $D$ has order prime to $p$. Indeed this cohomology over the good extension vanishes by Lang on the special fiber and smooth unramified descent (equivalently the component group formula); the same prime-to-$p$ restriction argument suffices. At archimedean places $L_0$ is totally imaginary.

These calculations give the group identifications in (1). For its order assertion, apply the isogeny Selmer ratio (equivalently Poitou–Tate) to $q$. Neither global kernel has a nontrivial rational point, already using the simultaneous scalar $-1$ over $L$. At the study places the local ratio of cokernel to kernel is one. At other finite places it is one since the local quotient is $H^1_{\rm ur}(k,\ker q)$, whose order is $|(\ker q)^{G_k}|$ by the Frobenius kernel-cokernel formula on the finite inertia invariants. At each complex place the ratio is $N^{-2}$. This proves the last equality in (1).

## One rational strict class with no success hypothesis

The primitive strict rational combination $R_p^*=r_1P_1+r_2P_2$ of the [two original basis points](2026-12-13-all-original-stickelberger-division-fields-descend-from-one-sided-unramified-strict-kummer-extensions-of-the-two-fixed-rational-points.md) gives an element $c_b$ of $H_{\rm str}$ of exact order $N$. Namely take the ordinary $N$-Kummer class of $[\pi^b](r_1P_1+r_2P_2)$ with any integral residue lifts. Multiplication by $\pi^b$ kills the connected coefficient globally and is a unit on the primitive opposite class, already of order $N$ over the full abelian closure. Strictness at both study places holds before restriction.

Let $\Xi_b$ be the image of $j c_b$ in the **usual** $\Sha(B/L_0)[N]$. If its order is $p^e$, the least positive multiple of $c_b$ represented on both curves is $p^e c_b$, of order $p^{b-e}$. Moreover it comes from an element of that exact order in $J(L_0)/q(A\times B)(L_0)$. In fact the Kummer injection for $q$ maps this quotient to the common group in (1), and its image is exactly the common classes represented by points on both factors, by the graph condition and $\widehat q q=[N]$. Thus every digit of the primitive rational direction is accounted for, either in a genuine ordinary Tate–Shafarevich class on the twist or in the isogeny quotient of actual points. Identifying which part is reached by the specified original Heegner numerator remains necessary to conclude finiteness at infinitely many study primes.