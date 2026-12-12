# An exact test for ordinary products in the marked graph

Use the [exact graph of the threefold](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md), with $n=2p$, $p>37$, minimum $r\ge5$ and, in the original basis,
$$
 M=\begin{pmatrix}a&nb\\nb&nc\end{pmatrix},\qquad
 ac-nb^2=1,\qquad c\equiv\delta\pmod p,\qquad G=\operatorname{diag}(M,n).
$$
Write $E$ here for the elliptic curve over an algebraically closed residue field of characteristic $q\nmid 2p$ after good or potential good reduction. Identify the twist using the chosen twisting isomorphism, and specialize the graph. The isogeny $\pi:E^3\to A$ has pullback polarization $G$ and kernel $(0,X,UX)$ on $E[n]$, where $U_2=1$ and $U_p=u$ is the given trace-zero nonsplit matrix, $u^2=\delta$. Assume $E$ ordinary, with $\mathcal O=\operatorname{End}(E)$ of discriminant $\Delta<0$ and fraction field $C$.

**Theorem (proved).** The polarized threefold is geometrically decomposable if and only if

1. $\mathcal O/p\mathcal O=\mathbf F_p[u]$ as marked subalgebras on $E[p]$,
2. for a primitive column $w\in\mathbf Z^2$, a positive **odd** integer $d$, and a positive integer $t$ of either parity, one has
$$
          L=w^t\operatorname{adj}(M)w,\qquad
          d(n-dL)=|\Delta|t^2.                                      \tag{1}
$$

The integers represented primitively by $\operatorname{adj}(M)$ are those represented primitively by $M$ by a signed interchange. In particular $|\Delta|\le p^2/r$, without a separate alternative for small discriminants. The criterion is geometric and requires no two-division Frobenius hypothesis.

## 1. A symmetry of the integral endomorphism ring

For necessity the [prior inert CM test](R2119-an-inert-cm-test-for-every-ordinary-product-reduction-of-the-actual-quartics.md) proves condition 1 and that a polarized elliptic projection composed with $\pi$, written $f=(f_1,f_2,h)$, has $0<m=\deg h<n$ and $p\nmid m$. These parts of its proof only use the geometric graph after good reduction. For clarity, in a reduced basis let $S$ be the binary Gram matrix of the $f_i$ for the degree pairing. Then
$$
       \operatorname{tr}(M^{-1}S)+m/n=1 .
$$
If $m=0$ the binary row factors integrally through $M$, since it kills its kernel. The resulting nonzero row has norm at least $r/2>1$ for the reduced matrix, a contradiction. If $m=n$ the binary row vanishes and $h$ kills $E[n]$, also impossible. A nonzero $f_i$ has $0<\deg(f_i^*h)\le n(n/5+5/4)<p^2$ by the reduced upper bound on the larger diagonal. Thus $f_i^*h$ is nonzero modulo $p$, and both this element and its right product by $u$ belong to the two-dimensional algebra $\mathcal O/p\mathcal O$ by the graph equation. In case of rank one these two matrices are independent since $u$ has no rational eigenline, yet both images lie in one line and their span omits the identity. So $f_i^*h$ is invertible modulo $p$, proving condition 1 and $p\nmid m$.

Transfer rational endomorphisms of $A$ to $M_3(C)$ by $\pi$ in the original coordinates. Let
$$
       D=\operatorname{diag}(1,1,-1),\qquad
       \mathcal J(B)=D\overline B D .
$$
This involutive algebra automorphism commutes with the Rosati involution $B\mapsto G^{-1}\overline B^{\,t}G$. It preserves $\operatorname{End}(A)$ integrally.

Indeed first divide out the two-part of the graph by the map
$$
             F(x,y,z)=(x,y+z,y-z).
$$
The remaining isogeny from the cube has degree $p^2$. In these intermediate coordinates the action on matrices is $B\mapsto S_0\overline B S_0$, with $S_0$ the last-two swap. The remaining isogeny identifies the integral endomorphism rings after inverting $p$, since an inverse in the isogeny category has only $p$ in the denominator. The indicated action preserves $M_3(\mathcal O[1/p])$.

At $p$, $\mathcal O_p=\mathcal O\otimes\mathbf Z_p$ is the unramified quadratic integer ring by condition 1. The Tate module $T_pE$ is free of rank one over it, by lifting a generator modulo $p$. In the original coordinates $T_p A$ transported back through $\pi$ is the lattice
$$
       \Lambda=\mathcal O_p^3+
               p^{-1}\mathcal O_p(0,1,\widetilde u)^t,
$$
where $\widetilde u$ is any lift of $u$. The semilinear map $x\mapsto D\overline x$ preserves this lattice because $\overline u=-u$ modulo $p$. Conjugation by it acts as $\mathcal J$. An element of $\operatorname{End}(A)[1/p]$ preserving $T_p A$ belongs to $\operatorname{End}(A)$, since clearing $p^k$ in the denominator yields a morphism killing $A[p^k]$, hence factoring through $[p^k]$. This proves the assertion.

The primitive nonzero self-adjoint integral idempotents are precisely the projections onto the indecomposable factors of the principal polarization. Here primitive means admitting no further orthogonal splitting. This follows by taking the image and complementary image of a self-adjoint idempotent, then applying uniqueness of the product decomposition of a principally polarized abelian variety. The rank of such an idempotent in $M_3(C)$ gives its factor dimension. Thus $\mathcal J$ permutes the elliptic factors and fixes at least one, as their number is one or three.

## 2. The fixed projection and its two-part

For a fixed elliptic factor with target $D_1$ the idempotent is $G^{-1}f^*f$. Thus $f_1^*f_2$ is rational, so the binary row is rationally dependent, including when one entry vanishes. Write
$$
         f=(w_1g,w_2g,h),\qquad d=\deg g,
$$
with $w$ primitive and $g:E\to D_1$ integral by Bézout. We have $m=n-dL$ and $0<d<n/r<p$. The element $\beta=g^*h\in\mathcal O$ has trace zero by $\mathcal J$-invariance of the off-diagonal entries joining the binary block to the last coordinate. Its norm is $dm$.

The [dependent projection theorem](R2119-a-dependent-elliptic-projection-at-any-good-fibre-and-the-odd-degree-condition.md) now gives $d$ odd, $(d,m)=1$, $\beta$ scalar on $E[2]$, and an order of discriminant $-dm$ in $\mathcal O$. Thus $dm=|\Delta|t^2$ with $t$ the index of that order in $\mathcal O$, proving necessity. This step does not require a description of the entire product at two.

## 3. Sufficiency

Assume both conditions. Let $m=n-dL>0$ and take $\beta=t\sqrt\Delta\in\mathcal O$. Indeed a generator $\omega$ of the quadratic order satisfies $\omega-\overline\omega=\pm\sqrt\Delta$, which is scalar modulo two because $\omega-\overline\omega=2\omega-\operatorname{Tr}\omega$. The element $\beta$ has trace zero, norm $dm$ and is scalar modulo two. Here $0<d<p$ and $p\nmid m$: if $p\mid m$ then $m=p$, $dL=p$, so $d=1$ and $L=p$. For this last possibility $L\equiv aw_2^2\bmod p$ forces $p\mid w_2$. The vector $\operatorname{adj}(M)w$ would then be divisible by $p$, and $M[\operatorname{adj}(M)w/p]=nL/p^2=2$, contrary to $r\ge5$.

By the marked equality in condition 1, $\beta$ acts modulo $p$ in the nonsplit algebra and has trace zero. Since its norm is nonzero modulo $p$, it acts by a nonzero multiple of $u$. This verifies all hypotheses of the converse of the dependent projection theorem, giving a principal elliptic factor. The bound on $|\Delta|$ follows from $dm\le p^2/L$.

In particular this test covers the independent-row alternative in the earlier ordinary result. Individual projections may still have independent first two entries, but they cannot be the only elliptic projections in such a product.
