# R2640 — A nonzero Ribet logarithm and the de Rham determinant of two independent rational points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-nonzero-ribet-logarithm-and-the-de-rham-determinant-of-two-independent-rational-points.md)。以下保留全部证明正文。

# A nonzero Ribet logarithm and the de Rham determinant of two independent rational points

Let $E$ be an elliptic curve over a number field and let $P,Q$ be points independent modulo torsion over $\operatorname{End}_{\overline{\mathbf Q}}(E)$. Let $E^\natural$ be the universal vector extension, using the principal polarization to identify the dual elliptic curve with $E$. Choose **any fixed algebraic lifts** $\widetilde P,\widetilde Q\in E^\natural(\overline{\mathbf Q})$. They exist over the field of the points by additive Hilbert 90. At all finite places outside a finite set, the two vectors
$$
 X_p=\log_{E^\natural}(\widetilde P),\qquad
 Y_p=\log_{E^\natural}(\widetilde Q)
$$
are linearly independent over the completion. The resulting alternating de Rham determinant is a logarithm of one canonical algebraic point in a nonsplit extension of $E^2$ by $\mathbf G_m$. Its nonvanishing follows from the $p$-adic analytic subgroup theorem. The commutator of two torsion-trivial Frobenius translations in the one-motive of that same point is identically zero.

For the application $E:y^2=x^3+225$, all data may be taken over $\mathbf Q$. Independence of the two rational source points over the full CM endomorphism ring follows by taking the real and imaginary parts of any CM relation, as in R2628. Good ordinary and supersingular study primes are both included.

## The same Poincaré frame in the two directions

Write $\mathcal P^\times$ for the rigidified Poincaré torsor on $E\times E$, symmetric under interchange of the two factors using the polarization. For $P$ in the first slot, its restriction to the second slot is the extension $G_P$ of $E$ by $\mathbf G_m$. The moduli interpretation of $E^\natural$ identifies a lift of $P$ with a group-compatible connection on this torsor. In group language it gives an algebraic invariant differential $\eta_{\widetilde P}$ on $G_P$ restricting to $d\log$ on the torus. Adding a vertical point $a\omega$, with $\omega$ an invariant differential on $E$, adds the pullback of $a\omega$ to $\eta_{\widetilde P}$; we use this sign convention. The group law of $E^\natural$ is tensor product with tensor-product connection, or equivalently Baer sum of these extensions with their invariant forms.

Choose a nonzero algebraic vector $t$ in the fiber at $(P,Q)$. It gives $u\in G_P$ above $Q$ and, under the symmetry, $v\in G_Q$ above $P$. Let
$$
 W_p(\widetilde P,\widetilde Q)
   =\eta_{\widetilde P}(\log_{G_P}u)
    -\eta_{\widetilde Q}(\log_{G_Q}v).
\tag{1}
$$
For fixed algebraic data, outside finitely many places the extensions have smooth integral models and $u,v$ are integral points; their reductions are in finite groups, so some multiples lie in the analytic logarithm domains. Replacing $t$ by the same unit scalar in the two fibers adds the same multiplicative logarithm to both terms. In particular there is no choice of a relative torus frame in (1).

There is an algebraic description that removes $t$ altogether. On the base $E^2$ with coordinates ordered as $(Q,P)$ take the single extension $G$ by $\mathbf G_m$ classified by
$$
 y=(P,-Q)\in (E^2)^\vee .
$$
It is obtained by pushing out $G_P\times G_Q$ along $(s_1,s_2)\mapsto s_1/s_2$. The fiber above $x=(Q,P)$ is canonically trivialized by Poincaré symmetry. Let $R$ be its unit. It is the image of $(u,v)$, independent of $t$. The difference of the two invariant forms descends to an algebraic invariant form $\eta$ on $G$, restricting to $d\log$ on its surviving torus. Then $W_p=\eta(\log_G R)$. This is the normalized Ribet construction: $x=\Phi y$ with $\Phi=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ antisymmetric for the product polarization, and $\Phi$ is the difference of the strictly upper triangular matrix with entry $-1$ and its transpose.

## Identification with the alternating de Rham form

We give the local calculation, including its normalization. On sufficiently small formal neighborhoods of the identity in the two copies of $E^\natural$, form the difference (1) with any local frame tending to the rigidified unit. It is analytic in the two variables. One way to see this is to trivialize the Poincaré line near $(0,0)$ with the prescribed frames along the two axes. In this chart the invariant relative differentials in the preceding construction vary analytically with the connection parameter. Integrating the convergent power series from the identity in the fiber gives its group logarithm against the form; division by the positive Taylor index preserves convergence on a smaller polydisc. A change of local frame contributes the same $d\log$ primitive in both directions.

The formal pairing is additive in each variable. For instance, for first arguments $x_1,x_2$ choose frames $t_i$ above $(x_i,y)$ and use their biextension product as the frame above $(x_1+x_2,y)$. The first of the two logarithmic evaluations adds because the connection for $x_1+x_2$ is the tensor product of the two connections. The second adds because the same fiber product is the group law in the extension classified by $y$ with its invariant form. In the other argument this follows by interchange. The difference changes sign on interchange, so it is alternating. Passing to formal logarithm coordinates, a characteristic-zero analytic biadditive pairing on additive polydiscs is bilinear: comparison of power series in each additive variable leaves only bidegree $(1,1)$.

The Lie algebra of $E^\natural$ has dimension two. For a vertical first argument $a\omega$ the extension is the split one with form $d\log+a\omega$. The reversed evaluation over the zero base point uses just $d\log$. Therefore
$$
 W_p(a\omega,\widetilde Y)=a\,\omega(\log_E Y).
$$
This fixes the nonzero alternating form uniquely. In Lie coordinates $(z,h)$, where $z=\omega(\log_E(\cdot))$ and the vertical coordinate of $a\omega$ is $a$, write $X_p=(z_P,h_P)$ and $Y_p=(z_Q,h_Q)$. The formal identity is
$$
 W_p(\widetilde P,\widetilde Q)=h_P z_Q-z_P h_Q .
\tag{2}
$$
A change of splitting adds the same constant multiple of $z$ to $h$ and leaves (2) unchanged.

For the fixed algebraic points at an integral place, take a positive integer $m$ making both vector-extension lifts sufficiently small. Passage from the two original frames to a frame over $(mP,mQ)$ uses the biextension power $m$ in each slot. Under the first power, the pushout in the torus direction multiplies the logarithmic evaluation by $m$ (its pullback form is $m\eta_{\widetilde P}$). Under the second power, ordinary multiplication by $m$ in that extension contributes the second factor $m$. The reversed evaluation obeys the same rule. If necessary change the resulting common integral frame by a local unit to put it in the small chart; the two unit contributions cancel. Both (1) and the right hand side of (2) therefore scale by $m^2$. Dividing by $m^2$ proves (2) for the original points. This argument only uses Lie logarithms of integral analytic group points and the algebraic biextension laws.

## Transcendence of the determinant

The cyclic subgroup generated by $x=(Q,P)$ is Zariski dense in $E^2$. Indeed a proper connected abelian subvariety containing a multiple of $x$ would give a nonzero endomorphism relation between the two points, since every nonzero quotient of $E^2$ has a quotient isogenous to $E$. The connected Zariski closure of the group generated by $R$ thus surjects onto $E^2$. If it did not contain the torus, its map to $E^2$ would be an isogeny: a positive-dimensional affine part in its connected algebraic group would have to map trivially to $E^2$. Pullback along this isogeny would split the extension. Pullback on dual abelian varieties has finite kernel, whereas $y=(P,-Q)$ is nontorsion. Thus the closure contains the torus and is all of $G$.

If (1) vanished, the logarithm of this algebraic point would belong to the algebraic hyperplane $\ker\eta$. The $p$-adic analytic subgroup theorem gives a positive-dimensional algebraic subgroup tangent inside that hyperplane and containing a multiple of $R$. Equivalently, one can first take a sufficiently small multiple and then use the exponential on the subgroup supplied by the theorem. Density of the multiples of $R$ is incompatible with this hyperplane since $\eta$ restricts to $d\log$. This proves the claimed nonvanishing.

In fact $W_p$ cannot agree with an algebraic linear form in constants, ordinary abelian logarithms of algebraic points and multiplicative logarithms of algebraic units at the selected place. Here each comparison involves finitely many points and all Lie functionals are algebraic. To see this, take the product of $G$ with the auxiliary abelian variety and with split additive and multiplicative groups carrying the proposed terms (a constant is the logarithm of an additive point). Let $H$ be the connected Zariski closure of the combined point. Its image $B$ on the product of all abelian bases surjects onto $E^2$. Pulling back the extension class $y$ to $B$ gives a nontorsion class: pullback along a surjection of abelian varieties has finite kernel on the dual. The connected affine part of $H$ must contain the surviving torus of $G$ supported in that factor. Indeed, otherwise some integral character of the ambient split tori, with nonzero coefficient on that torus, would kill the torus part of $H$ (use character lattices over the algebraic closure). It also kills the unipotent part. Pushing out by this character and forgetting all additive coordinates would give a subgroup mapping isogenously onto $B$ inside a torus extension classified by a nonzero integer multiple of the pullback of $y$. This contradicts its being nontorsion. A linear equality of the proposed kind would place $\operatorname{Lie}H$ in an algebraic hyperplane by the same analytic subgroup argument, whereas the functional has nonzero restriction to this torus. In particular $W_p$ is transcendental over the algebraic numbers. All statements refer to a fixed embedding at the selected place and to fixed algebraic inputs for integral logarithms.

## Two consequences for the original problem

For the explicit fine point combination of [R2636](../notes/2026-12-12-one-toric-center-reconstructs-the-original-fine-point-class-and-the-sharp-cost-of-usual-norm-lifts.md), replace each point by its chosen algebraic lift to $E^\natural$. Its local logarithmic combination has zero elliptic coordinate and **nonzero vertical coordinate**
$$
 (z_Q/z_P)h_P-h_Q=W_p/z_P .
$$
This is true for every pair of algebraic lifts integral at the place. Multiplication by $p$ on the additive kernel is invertible in characteristic zero, so $E^\natural[p^n]\to E[p^n]$ is an isomorphism. Thus the extra vertical reading is present even though the corresponding ordinary étale local Kummer class is zero.

On the other hand, on elements $g,h$ trivial on the graded Tate pieces of the one-motive $[\mathbf Z\to G]$ defined by $R$, set $r=k_p(P)$ and $s=k_p(Q)$. The mixed Weil expression from its abelian target $(Q,P)$ and extension class $(P,-Q)$ is
$$
 e(s(g),r(h))-e(r(g),s(h)).
$$
It is symmetric in $g,h$ since the Weil pairing $e$ is alternating. Subtracting its transpose gives identically zero central commutator, at each finite Tate level as well. This is compatible with the nonzero de Rham value (2) on the same normalized Ribet point. A comparison with the actual original diagonal specialization or angular $L$-jet still requires an arithmetic input.

## Sources

* B. Mazur and W. Messing, *Universal Extensions and One Dimensional Crystalline Cohomology*, Lecture Notes in Mathematics 370 (1974), on rigidified extensions and their connections.
* R. Coleman, *Duality for the de Rham cohomology of an abelian scheme*, Ann. Inst. Fourier 48 (1998), 1379–1393, on the Poincaré connection and de Rham duality. [Paper](https://doi.org/10.5802/aif.1659).
* C. Fuchs and D. H. Pham, *Some applications of the $p$-adic analytic subgroup theorem*, Glasnik Mat. 51 (2016), for the characteristic-zero analytic subgroup theorem for commutative algebraic groups. [Paper](https://web.math.pmf.unizg.hr/glasnik/vol_51/no2_04.html).
* D. Bertrand and H. Schmidt, *Unlikely intersections in semiabelian surfaces*, Algebra Number Theory 13 (2019), §1.2, for the normalized Ribet construction in a Poincaré torsor. [Paper](https://msp.org/ant/2019/13-6/ant-v13-n6-p09-p.pdf).
