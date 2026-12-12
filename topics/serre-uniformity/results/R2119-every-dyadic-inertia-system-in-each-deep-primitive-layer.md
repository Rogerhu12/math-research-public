# Exact dyadic inertia support from the full component algebra

Let $p>73$, $a=v_2(p-1)$, $b=v_2(p+1)$ and $g_0=g(X_0(p))$. Write $R_{p,2}=R_p\otimes\mathbf Z_2$ for the good Hecke image on the supersingular component quotient, with the notation of the [integral image theorem](R2119-the-integral-good-hecke-image-on-the-full-component-quotient.md). Consider any collection of characteristic-zero Hecke systems of $J=J_{\rm ns}^+(p)$ defined over $\mathbf Q$ as a collection, and suppose its integral good Hecke image has a compatible surjection to $R_p$ or just to $R_{p,2}$ after 2-adic completion. In particular one can take the actual primitive layer $V_k$ at a full auxiliary prime $r$ under the depth hypothesis of the [entire component algebra theorem](R2119-realizing-the-entire-component-hecke-algebra-in-every-deep-division-layer.md). Write $\mathcal T$ for the 2-adic completion of that image.

**Theorem (proved).** The collection contains **every** system on $J$ whose two inertia eigencharacters at $p$ have 2-power order. More explicitly, counting normalized newforms separately in all coefficient embeddings, these systems are as follows.

* If $p\equiv1\pmod4$, there are all $g_0$ twists $g\otimes(\frac{\cdot}{p})$ of prime-level forms. For each order $2^j$, $2\le j\le a-1$, there are $g_0-1$ principal-series forms for **each** inverse pair $\alpha,\alpha^{-1}$ of that order on $\mathbf F_p^\times$.
* If $p\equiv3\pmod4$, there are $g_0$ depth-zero supercuspidal forms for **each** inverse pair of characters of exact order $2^b$ of the nonsplit torus $\mathbf F_{p^2}^\times/\mathbf F_p^\times$.

If $A$ is the simultaneous trace of a tame inertia generator at $p$, there is an equality of quotient algebras
$$
                        \mathcal T/(A-2)\mathcal T\simeq R_{p,2}.       \tag{1}
$$
Thus the degree contribution to the Hecke support is exactly
$$
 d_2=\begin{cases}
          g_0+(2^{a-2}-1)(g_0-1),&p\equiv1\pmod4,\\
          2^{b-2}g_0,&p\equiv3\pmod4 .
       \end{cases}                                                   \tag{2}
$$
In the primitive layer the indicated systems alone contribute $(r^k-r^{k-2})d_2$ to the rational dimension. The assertion forces actual characteristic-zero packets, including the exact quadratic twists, with all coefficient embeddings included.

## 1. The determinant bound

The good systems of $J$ have exact conductor $p^2$, weight two and trivial central character. The integral good algebra is finite torsion-free and, over characteristic zero, a product of coefficient fields by multiplicity one. The simultaneous trace $A$ lies in $\mathcal T$ by Chebotarev approximation in the 2-adic Galois representations and closedness of the integral image. In the same approximation include all the prime-level forms whose Hecke algebra acts on the supersingular module. In their representations at $p$ inertia is unipotent, so the image of $A$ is $2$ in $R_{p,2}$. This uses only good primes away from $2p$ for the approximation and the compatibility of the given map on them.

As in [the odd prime-power argument](R2119-every-odd-prime-power-principal-system-in-each-deep-primitive-layer.md), wild inertia is trivial and a tame generator has eigenvalues $\zeta,\zeta^{-1}$ of common order $d>1$, with $d\mid p-1$ or $d\mid p+1$. Indeed a nonidentity wild element has determinant one, finite order and no fixed line pointwise, forcing conductor at least three. A unipotent tame generator would give conductor at most one. In particular multiplication by $A-2$ on $\mathcal T$ is injective. Its finite cokernel has $\mathbf Z_2$-length
$$
              \sum_f v_2(\zeta_f+\zeta_f^{-1}-2),                    \tag{3}
$$
by the determinant, with one term per coefficient embedding. No normality, saturation or Gorenstein hypothesis on this algebra is needed. In (3) an order which is not a power of two contributes zero. The order two contributes two, and order $2^j$ with $j\ge2$ contributes $2^{2-j}$ by $\zeta+\zeta^{-1}-2=(\zeta-1)^2/\zeta$. On the other hand the integral component image theorem gives
$$
                  \operatorname{length} R_{p,2}
                        =a(g_0-1)+\min(a,2).                         \tag{4}
$$
This is a lower bound for (3). We compute the upper bound by counting all possible forms on the ambient curve.

## 2. Which local types survive the normalizer

Use $G=\mathrm{PGL}_2(\mathbf F_p)$, its nonsplit torus $T$ and $N=N_G(T)$. We use the weight-two local compatibility and principal-congruence description as in [the rational torsion theorem away from $6p$](R2119-all-rational-torsion-on-the-original-normalizer-away-from-six-p-is-cuspidal.md). For regular inertia the principal-congruence fixed vectors are the corresponding finite principal series or finite cuspidal representation, with parameters specified by the tame eigencharacters up to inversion. In the unramified quadratic induction case the local Langlands rectifier is unramified, so the order on the residue-field torus is the actual inertia order.

For order two, twisting by the quadratic character $\eta=(\frac{\cdot}{p})$ removes the scalar inertia. The resulting primitive form has level one or $p$ and trivial character. Level one has no cusp forms of weight two. These are therefore exactly twists of prime-level Steinberg systems, and conversely all such twists have conductor $p^2$. The finite representation is $\mathrm{St}\otimes(\eta\circ\det)$, with the determinant understood modulo squares. In the twisted permutation representation on the rational lines the dimension of $N$-invariants is one just when $\eta(-1)=1$, and zero otherwise. In fact $N$ acts transitively with a stabilizer of order two generated by a split involution of determinant squareclass $-1$. The twisted constant summand contributes nothing since $T$ gives both determinant classes. This gives the asserted quadratic case.

For $d=2^j>2$ dividing $p-1$, the finite representation is $\operatorname{Ind}_B^G\alpha$ using the diagonal ratio, with $B$ a Borel and $\alpha$ of order $d$. Again transitivity gives one $N$-invariant precisely for $\alpha(-1)=1$, equivalently $j\le a-1$. For $d=2^j>2$ dividing $p+1$ one has the finite cuspidal representation $\pi_\theta$ of parameter $\theta$ on $T$. The torus fixes a line. On it the normalizing involution acts as $-\theta(\epsilon)$ for the unique involution $\epsilon\in T$. Indeed the normalizing coset consists of $x\mapsto ux^p$ with half split and half nonsplit by the norm squareclass of $u$. The character values on these are respectively zero and $-2\theta(\epsilon)$, giving the claim by averaging. Thus the normalizer fixes the line precisely for $j=b$. This gives exactly the two cases of the theorem.

## 3. Multiplicities on full projective markings

Here are details of the counts, including order four where restriction to the special linear subgroup can split. Work on the complex curve of all projective $p$-bases, including both pairing squareclasses. If $H=\mathrm{PSL}_2(\mathbf F_p)$, a single component is $X(p)$ with deck group $H$ over $X(1)$. The representation on both components is induced from $H$. In the usual newform decomposition, for a fixed irreducible finite $G$-representation $W$ as in §2, the dimension of
$$
              \operatorname{Hom}_H(W,H^0(X(p),\Omega^1))
$$
counts the normalized forms of that type. Indeed induction and Frobenius reciprocity identify this with the $G$-multiplicity on all components. Each global representation contributes its principal-congruence fixed vectors at $p$ and one spherical line elsewhere. These regular types have no contributions from lower conductor. Each has a one-dimensional $N$-fixed space in the cases retained, so the same count applies on $X$. This is the classical adelic newform decomposition used in [the principal-order proof](R2119-many-eisenstein-inertia-orders-in-the-actual-thirteen-new-negative-support.md).

For such $W$, the restriction to $H$ has no trivial constituent since $H$ is normal of index two and $\dim W>1$. The multiplicity above equals
$$
        \tfrac12\left(\dim W-
                   \dim W^{I_2}-\dim W^{I_3}-\dim W^{I_p}\right),     \tag{5}
$$
where $I_i$ are the stabilizers of orders $2,3,p$ in the Galois cover $X(p)\to X(1)$. To see this, triangulate the base sphere with the three branch values among its vertices and lift the triangulation. Each unramified cell gives the regular representation, while a branch vertex contributes $\mathbf C[H/I_i]$. Taking the alternating sum of the chain groups and removing the two trivial cohomologies gives the expression inside parentheses for the multiplicity in $H^1$. The holomorphic and antiholomorphic multiplicities agree since the character of $W$ is real, proving (5). This argument works also for reducible restrictions.

In the principal case $p\equiv1\bmod4$ the dimension is $p+1$. The involution is split with character $2$ since $\alpha(-1)=1$, hence $\dim W^{I_2}=(p+3)/2$. A nontrivial translation has character $1$, giving $\dim W^{I_p}=2$. At an element of order three the character is $2$ for $p\equiv1\bmod3$ and zero for $p\equiv-1\bmod3$. Thus $\dim W^{I_3}$ is $(p+5)/3$ or $(p+1)/3$ respectively. Formula (5) gives $g_0-1$ in either case.

In the cuspidal case $p\equiv3\bmod4$ the dimension is $p-1$. The involution is nonsplit with character $2$, hence $\dim W^{I_2}=(p+1)/2$. A nonidentity unipotent has character $-1$, giving $\dim W^{I_p}=0$. The character at order three is zero for $p\equiv1\bmod3$ and $-2$ for $p\equiv-1\bmod3$. Thus $\dim W^{I_3}$ is $(p-1)/3$ or $(p-5)/3$ respectively, and (5) gives $g_0$. These are the usual finite $\mathrm{GL}_2$ character values, using that every character under consideration has 2-power order. For reference $g_0=(p+1)/12-(1+(\frac{-1}{p}))/4-(1+(\frac{-3}{p}))/3$.

## 4. Equality

Each regular order $2^j$ supplies $2^{j-2}$ inverse pairs. In the first case, the largest possible value of (3) is therefore
$$
                 2g_0+(a-2)(g_0-1)=a(g_0-1)+2 .
$$
In the second case it is $g_0$, since there is only the single regular order $2^b$. These bounds coincide with (4). Every indicated embedding contributes strictly positive length and so none can be missing. The already surjective map in (1) is an isomorphism by equality of lengths. Counting the forms gives (2), and absolute irreducibility of the primitive Galois representation gives the layer dimension just as in the entire component algebra theorem.

In particular for $p\equiv1\bmod4$, after twisting the quadratic packets back one obtains the primitive Galois representation tensored with the real quadratic character of conductor $p$ on **each** prime-level factor over $M_k\mathbf Q(\sqrt p)$, where $M_k$ is the projective $r^k$-division field. This uses the standard newform twisting isogeny, or the isomorphism of the 2-adic representations after twisting and the isogeny theorem over $\mathbf Q$. The auxiliary projective field has at most the quadratic subfield of discriminant $(-1)^{(r-1)/2}r$, so the displayed two fields are disjoint. No rational rank of that prime-level factor itself is asserted.
