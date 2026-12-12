# Common valuation mass for free marks in distinct rows and columns

Use the free labels and the $2p$ graph of the [ordinary free-orbit theorem](R2119-unequal-swapped-theta-valuations-on-ordinary-products.md). A free label is either $(a,a,b)$ or $(a,b,a)$ with distinct nonzero $a,b\in E[2]$. Call $a$ the row and $b$ the column, independent of the swap. Use the [individual functions](R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field.md) $W_m$ and a retained profile with binary minimum $r\ge40$. As usual $v_q(q)=1$.

**Theorem (proved).** Let $m,m'$ have different rows **and** different columns. At an actual exceptional pair, for every $q\ne2,p$ and every embedding, put
$$
                  A_q=\min(v_q(W_m)^+,v_q(W_{m'})^+).
$$
If $A_q>0$ then $q<2p$ and the geometric reduction is a product with supersingular elliptic source. Moreover
$$
                        A_q\log q\le32\log(64p^4).                 \tag{1}
$$
Consequently the sum of these common masses weighted by local degree and $\log q$ over all such primes is $O(p)$, independently of $H=h(j(E))$. No sign or exclusion of completely split primes is used. This is a bound on the common valuation itself, without passing to a difference of valuations.

## 1. What a common vanishing lifts

True poles have no positive contribution by (4) of the [pairwise height theorem](R2119-pairwise-gcd-heights-and-completely-split-finite-mass-for-all-free-marks.md). Pass to a finite extension with good models and the required markings. In a primitive Hodge basis the valuations of $W$ are sixteen times those of the original theta evaluations, as $q\nmid2p$. Two distinct vanishing marks force a product. Put $t=A_q/16>0$.

There is an elliptic factor on which **both** marks restrict to odd refinements and whose polarized projection lifts over the good valuation ring modulo the ideal of elements of valuation at least $t/2$. We spell out this geometric assertion, which concerns the primitive theta evaluations and works in every odd residue characteristic.

* In a product of an elliptic curve and an indecomposable surface both marks are odd on the elliptic curve. The two distinct odd surface gradients are nonproportional by the genus-two canonical map, as in §3 of the ordinary free-orbit theorem. Hence the mixed normal derivatives generate the conormal space of the product chart, and the evaluations generate its ideal by Nakayama's lemma.
* At a triple each vanishing mark singles out the pair of elliptic factors on which it is odd. If the pairs are different, they meet at a factor $i$. Both evaluations vanish along the chart keeping $i$ separate. Their linear terms span its two conormal directions by the same mixed derivative formula. Again the evaluations generate this ideal.
* If the pairs agree, say both are odd on factors 1 and 2, use the [two-theta-null ideal theorem](R2119-two-theta-nulls-generate-the-mixed-product-ideal-at-a-triple.md). It gives $v(s_{12})\ge t$ and $v(s_{13})+v(s_{23})\ge t$. Either the chart keeping 1 separate or that keeping 2 separate then has both defining parameters of valuation at least $t/2$.

Here the charts are the marked product deformations, so vanishing of their equations on the indicated quotient lifts the projection itself, allowing its target to deform.

## 2. A commuting projection is impossible

Write the pullback row of the special projection as $f=(f_1,f_2,h)$ on the elliptic source cube, and put $B=f^*f$. Its entries are integral endomorphisms of the geometric elliptic source $E_0$. The corresponding projector in isogeny coordinates is $e=G^{-1}B$ with $G=\operatorname{diag}(M,2p)$ the source polarization.

We claim that the entries of $B$ cannot all commute. The ordinary case is already excluded by the ordinary free-orbit theorem: the four vanishing free labels are always in a single row or a single column. In the supersingular quaternion algebra, commuting entries are contained in an imaginary quadratic field $C$ if any is nonscalar, by the centralizer of such an element. Set $\mathcal O=C\cap\operatorname{End}(E_0)$.

In detail, the graph and the degree inequalities in §1 of the [ordinary product test](R2119-an-exact-criterion-for-every-ordinary-product-in-the-marked-threefold.md) give $0<\deg h<2p$ and some $0<\deg(f_i^*h)<p^2$, working in a reduced binary basis. The latter endomorphism has nonzero action $x$ on $E_0[p]$, and $xu$ is also the action of an integer combination of entries of $B$ by the graph equation. Changing binary basis just replaces the binary kernel coordinate by an integral column. Since $u$ is irreducible, $x,xu$ are independent. This excludes all-scalar entries. The image of $\mathcal O/p\mathcal O$ on $E_0[p]$ has dimension two by saturation, and contains $x,xu$. A singular $x$ would make their span consist of maps with image in one line. Thus $x$ is invertible and this image equals $\mathbf F_p[u]$.

The integral argument of the ordinary product test now applies to the subring of $\operatorname{End}(A)$ with matrices over $C$. Indeed in intermediate cube coordinates away from $p$ the entries are in $\mathcal O[1/p]$, and at $p$ the lattice is precisely the rank-three lattice there over the unramified quadratic ring $\mathcal O_p$. Thus $\mathcal J(X)=D\overline X D$, $D=\operatorname{diag}(1,1,-1)$ in the original basis, preserves this subring and Rosati. It takes $e$ to an elliptic projector, since it preserves rank. If $e$ is fixed, §1 of the ordinary free-orbit theorem bounds the free labels odd on its plane by a single row or column. That calculation uses only the quadratic order, its faithful action on two-torsion, and the fixed projector. If $e$ moves, the two different elliptic projectors are orthogonal by uniqueness of the polarized product decomposition. Their complement is a third elliptic projector over $C$, fixed by $\mathcal J$. The exchanged-factor calculation of §2 there applies to these three projectors, giving the same row or column restriction on all vanishing free marks. It uses only their integral matrices over the quadratic algebra, the graph and the degree identities, as also detailed in §2 of the [supersingular bound](R2119-a-half-level-bound-at-every-supersingular-product-with-unequal-swapped-valuations.md). This proves the claim in all cases.

## 3. Range of the residue characteristic

For clarity, the range argument needs no inequality of swapped valuations. Suppose $q\ge2p$. Fix a Frobenius lift as in §0 of the supersingular bound. For positive Cartan sign any product already forces $q<2p$. For negative sign any fixed elliptic projector has dependent binary row, by the determinant bound $|\operatorname{disc}\mathcal O_\Pi|/4\ge q/4$ and the strict upper bound $p/2$ on the binary determinant of an independent fixed row in the [Frobenius test](R2119-frobenius-fixed-projections-and-the-supersingular-product-test.md). There is a fixed row since Frobenius acts by an involution on projectors. A dependent row has commuting entries in its pullback matrix by $f=(w_1g,w_2g,h)$.

In a triple with two exchanged factors, use formula (1) of §2 of the supersingular bound. Its integral $\alpha=\theta\beta/m_0$ in the centralizer of $\Pi$ has norm $d<2p/r$, where $m_0=\deg h$ on the fixed row. Neither the derivation nor integrality of that formula uses the two-torsion action of Frobenius. If $\alpha$ were nonscalar it would give $q\le|\operatorname{disc}\mathcal O_\Pi|\le4d$, impossible. Thus $\alpha$ is scalar and all three pullback matrices belong to $\mathbf Q(\beta)$. This argument allows $\operatorname{disc}\mathcal O_\Pi=-q$ as well as $-4q$. In every case the projection in §1 would have commuting entries, a contradiction.

## 4. The differential obstruction

In a reduced binary basis the two diagonal degrees of the row are bounded by the corresponding diagonal entries of $M$, since subtracting $B$ from $G$ is positive semidefinite. Both are at most $2p$, by binary reduction and $r\ge40$. Also $\deg h\le2p$. Consequently every entry of $B$ has norm at most $4p^2$. Choose two noncommuting entries $x,y$. The commutator $b=xy-yx$ has trace zero and
$$
                    0<\operatorname{Nrd}(b)\le64p^4
$$
by the triangle inequality for the definite quaternion norm's square root.

The row and its adjoint lift on the quotient in §1, since the graph isogeny extends over the good models. Thus $x,y$ lift. Their commutator on invariant tangent lines is zero. Its square is multiplication by $-\operatorname{Nrd}(b)$ on the quotient by rigidity of homomorphisms of abelian schemes over a nilpotent thickening. Taking the differential gives $v_q(\operatorname{Nrd}(b))\ge t/2=A_q/32$. This proves (1). Finally $\pi(2p)\ll p/\log p$ and the local degree weights above each prime sum to one.
