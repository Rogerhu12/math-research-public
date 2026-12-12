# Frobenius-fixed projections and the supersingular product test

Let $q>3$, $q\ne p$, be a prime of good supersingular reduction for the original $E$ or one common quadratic twist. Use the [exact $2p$ graph](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md), $p>37$ actual exceptional, and $r\ge5$. Twisting all three coordinates together leaves the geometric question and the marked operator unchanged. Use a good model, write $E_0$ for its special elliptic curve over $\mathbf F_q$, and put
$$
 \Pi=\operatorname{Frob}_q,\qquad
 B=\operatorname{End}^0_{\overline{\mathbf F}_q}(E_0),\qquad
 \mathcal O_\Pi=\operatorname{End}_{\overline{\mathbf F}_q}(E_0)\cap\mathbf Q(\Pi).
$$
Use the source coordinates, $u,U,M,G,n=2p$ and the graph notation of the [dependent projection theorem](R2119-a-dependent-elliptic-projection-at-any-good-fibre-and-the-odd-degree-condition.md). In particular the graph at two uses the identity. The actual Cartan field $K$ is unramified at $q$ since any inertia in the original representation is scalar there.

**Theorem (proved).** The following statements apply to geometric decomposability of the principal polarization.

* If $q$ splits in $K$, decomposition holds if and only if
$$
 \begin{gathered}
     \mathcal O_\Pi/p\mathcal O_\Pi=\mathbf F_p[u]\quad
                 \text{on the marked } E_0[p],\\
     d(2p-dL)=|\operatorname{disc}\mathcal O_\Pi|\,t^2,\qquad
     L=w^t\operatorname{adj}(M)w
 \end{gathered}                                                    \tag{1}
$$
for a primitive integral column $w$, a positive odd integer $d$ and $t\in\mathbf Z_{>0}$. In particular $q\le p^2/r$.
* If $q$ is inert in $K$ and decomposition holds, either there is a Frobenius-fixed elliptic projection with rationally independent binary row and $q<2p$, or there exist $w,d,L$ as above, $m=2p-dL>0$, and an endomorphism $\beta$ of $E_0$ with
$$
 \Pi\beta=-\beta\Pi,\qquad \beta^2=-dm,\qquad
 \beta|_{E_0[2]}\text{ scalar},\qquad
 \beta|_{E_0[p]}\in\mathbf F_p^\times u .                           \tag{2}
$$
Conversely (2) with these data implies decomposition. Thus at every inert $q>2p$ this is an equivalence. In (2) the quaternion algebra $(-q,-dm)_{\mathbf Q}$ is ramified exactly at $q$ and infinity. In particular for $q>2p$,
$$
     \left(\frac{-dm}{q}\right)=-1,\qquad
     \left(\frac{-q}{\ell}\right)=1
           \quad\text{for every odd }\ell\mid dm
                       \text{ with }v_\ell(dm)\text{ odd}.         \tag{3}
$$

## 1. A fixed factor

Use the standard supersingular endomorphism theorem of Deuring (see also Silverman, *The Arithmetic of Elliptic Curves*, second edition, 2009, Chapter V, §3). Here $\Pi^2=-q$ since the trace is divisible by $q$ and is bounded by $2\sqrt q<q$. The algebra $B$ is the rational quaternion algebra ramified at $q,\infty$. The centralizer of $\Pi$ is the quadratic field $\mathbf Q(\Pi)$, and $\mathcal O_\Pi$ contains $\mathbf Z[\Pi]$. Its discriminant is therefore $-q$ or $-4q$.

Identify the third elliptic factor geometrically with $E_0$. In the isogeny coordinates given by $\pi$ the Frobenius on the threefold is
$$
            \mathcal P=\operatorname{diag}(\Pi,\Pi,\varepsilon(q)\Pi)
$$
where $\varepsilon$ is the Cartan character. Frobenius acts by conjugation on rational endomorphisms, so on the set of elliptic factor projectors its permutation has square one, since $\mathcal P^2=-q I$. This set has size one or three for any decomposable principally polarized threefold, by uniqueness of the decomposition into indecomposable polarized factors. At least one elliptic factor is fixed. Being fixed means that its integral polarized idempotent commutes with $\mathcal P$.

Write $f=(f_1,f_2,h)$ for its projection composed with the graph quotient. The idempotent on the isogeny coordinates is $G^{-1}f^*f$. Since $G$ commutes with $\mathcal P$, each $f_i^*f_j$ for $i,j\le2$ belongs to $\mathcal O_\Pi$, and $f_i^*h$ commutes or anticommutes with $\Pi$ according as $q$ splits or is inert.

## 2. Split primes

All the entries of $f^*f$ are now in $\mathcal O_\Pi$. The marked equality in (1) follows from the two-dimensional algebra argument in [the ordinary product test, §2](R2119-an-inert-cm-test-for-every-ordinary-product-reduction-of-the-actual-quartics.md). To check the inputs, $\mathcal O_\Pi/p$ injects on $E_0[p]$ by factorization and intersection with the centralizer. In a reduced binary basis some $f_i^*h$ has degree strictly between zero and $p^2$ by the degree bounds of that test. Its image and its right product with $u$ lie in the indicated algebra by the graph relation. If that image has rank one, these two elements are independent since $u$ has no rational eigenline, yet their span cannot contain the identity. This contradicts dimension two. Thus it is invertible and gives the equality.

We may apply the involution of [the exact ordinary criterion, §1](R2119-an-exact-criterion-for-every-ordinary-product-in-the-marked-threefold.md) to the **centralizer of Frobenius** inside the integral endomorphism ring of the threefold. For precision this subring, transported to the source, is the intersection of the integral ring with $M_3(\mathbf Q(\Pi))$. Away from $p$, in the intermediate coordinates after the two-gluing it is $M_3(\mathcal O_\Pi[1/p])$ after inverting $p$. The action there is entrywise quadratic conjugation followed by conjugation by the swap. At $p$ the elliptic Tate module is free of rank one over $\mathcal O_{\Pi,p}$ by the marked equality. The lattice of the quotient in source coordinates is
$$
         \mathcal O_{\Pi,p}^3+
                 p^{-1}\mathcal O_{\Pi,p}(0,1,\widetilde u)^t .
$$
It is preserved by $x\mapsto\operatorname{diag}(1,1,-1)\bar x$ since $\bar u=-u$. Thus the induced involution preserves integrality also at $p$, by clearing the denominators and factoring through multiplication by a power of $p$. It preserves the Rosati involution and the ranks over $\mathbf Q(\Pi)$.

It therefore permutes the Frobenius-fixed elliptic projectors: these are precisely the integral self-adjoint rank-one idempotents in this centralizer. Indeed their rank is also one upon extending the coefficient field to the quaternion algebra, so their image has dimension one. There are one or three fixed projectors, an odd number. Choose one fixed also by this second involution. Then $f_1^*f_2$ is rational by invariance of the binary block of $f^*f$, making the binary row rationally dependent. The dependent projection theorem gives a trace-zero element scalar modulo two in $\mathcal O_\Pi$ of norm $d(2p-dL)$, so the order of discriminant $-d(2p-dL)$ lies in $\mathcal O_\Pi$. This proves necessity and the prime bound.

Conversely, given (1), put $\beta=t\sqrt{\operatorname{disc}\mathcal O_\Pi}$. This trace-zero element is scalar modulo two by writing the square root as the difference of an order generator and its conjugate. Its norm is prime to $p$: the marked equality gives $p\nmid\operatorname{disc}\mathcal O_\Pi$, and $m=2p-dL$ is positive and below $2p$, while $d<p$. Thus $p\mid m$ would give an odd valuation in (1). Its reduction is a nonzero multiple of $u$. The dependent projection theorem already gives sufficiency.

## 3. Inert primes

If the first Frobenius-fixed projection has rationally independent $f_1,f_2$, the order generated by $f_1^*f_2$ lies in $\mathcal O_\Pi$ and has absolute discriminant $4\det S$, for $S$ the two-by-two degree Gram matrix. By the arithmetic-geometric mean applied to $M^{-1/2}S M^{-1/2}$,
$$
     q\le |\operatorname{disc}\mathcal O_\Pi|
               \le4\det S\le 2p\,(1-\deg(h)/(2p))^2<2p
$$
as in [the determinant estimate](R2119-an-exact-ternary-representation-test-for-three-elliptic-factors-with-the-original-marking.md). Otherwise use $f_i=w_i g$ as in the dependent projection theorem. The element $\beta=g^*h$ there anticommutes with $\Pi$ since each $f_i^*h$ does and $w$ is primitive. This gives (2). Conversely anticommutation gives trace zero, and the square gives norm $dm$, so the same theorem proves sufficiency.

Finally $\Pi,\beta$ generate $B$ since they anticommute and are invertible. This proves the stated ramification. When $q>2p$ it divides neither $d$ nor $m$. The odd local Hilbert symbol at $q$ is then the quadratic symbol of $-dm$, and at an odd prime $\ell$ entering $dm$ to odd exponent it is that of $-q$. Equivalently use the norm criterion in a ramified quadratic extension at $q$ and the even valuation of norms in an unramified quadratic extension at $\ell$. This proves (3).
