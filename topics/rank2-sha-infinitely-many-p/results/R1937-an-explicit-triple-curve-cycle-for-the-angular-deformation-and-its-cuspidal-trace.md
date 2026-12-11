# R1937 — An explicit triple-curve cycle for the angular deformation and its cuspidal trace

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-an-explicit-triple-curve-cycle-for-the-angular-deformation-and-its-cuspidal-trace.md)。以下保留全部证明正文。

# An explicit triple-curve cycle for the angular deformation and its cuspidal trace

Keep the notation of [the ordinary-only trace](../notes/2026-12-11-an-ordinary-only-trace-on-an-open-galois-subgroup-and-the-multiplicity-trace-class.md). We give an algebraic cycle expression for the first-order deformation of its interior cohomology. The coefficients are in a finite field $k$ of characteristic $p$. In particular this expression does not require an algebraic projector with a denominator divisible by $p$.

Work over a finite extension $F$ containing $\mathbf Q(E[p],\mu_{Mq})$ and fields of definition of the individual connected components used below. We allow a further finite extension to choose one cusp on each such component. All conclusions about classes are made over $G_F$. The actual arithmetic trace of R1935 is over the larger open group there; passage to this extension is stated explicitly.

Let $\mathcal X$ be the full $M$ level open curve with all old Weil pairings, and let $\mathcal Z\to\mathcal X$ be its full $q$ basis cover. Write $\overline{\mathcal Z}$ for its smooth compactification, retaining all components. It has a right $G=\mathrm{GL}_2(\mathbf F_q)$ action, defined over $F$, and all maps
$$
                Y_U:\overline{\mathcal Z}\longrightarrow E,
                      \qquad U\in\mathbf P^1(\mathbf F_q),
$$
given by the quotient by the indicated line. They satisfy $\sum_UY_U=0$ and vanish at every cusp. Let $A$, $e_*$ and $\partial_*=\partial_{\xi_*}$ be the center ring, the odd cuspidal projector and the angular derivation of [the center trace](../notes/2026-12-11-the-center-valued-ramified-trace-and-simultaneous-nonvanishing-on-every-local-residue-field.md).

We construct a finite explicit $k$ linear combination $\mathcal Z_{\rm ang}$ of curves in
$$
                \overline{\mathcal Z}\times
                    \overline{\mathcal Z}\times E
$$
followed by correspondences. Its $h^1\otimes h^1\otimes h^1$ projection is homologically trivial and its mod $p$ étale Abel–Jacobi class represents the self-extension of interior cohomology obtained by forgetting the $A$ module structure in the angular deformation. Thus the trace condition of R1935 is a condition on a specified linear contraction of this class. No nonvanishing of that class is proved here.

## 1. An equivariant extension of the angular map

Let $e_\psi$ be a nontrivial unipotent character idempotent at $q$ and put
$$
                         P=e_* k[G]e_\psi .
$$
This is the column module of $M_{q-1}(A)$, free of rank $q-1$ over $A$. Viewed only as a $k$ module it is a direct summand of the regular representation, cut out by right multiplication by the idempotent $e_*e_\psi$. Its denominator from $e_\psi$ is $q$, a unit modulo $p$. The central idempotent $e_*$ also lies in the modular group algebra itself.

The derivation $\partial_*$ kills the Borel algebra for the line $U_0$ chosen in its construction. Since $e_\psi$ lies in that algebra and a derivation kills central idempotents, $\partial_*$ preserves $P$. On $P$ define the $k$ linear operator $B_{U_0}=-\partial_*$. Then
$$
              B_{hU_0}=\rho(h)B_{U_0}\rho(h)^{-1}
$$
is well defined for every line since $B_{U_0}$ commutes with the Borel. The derivation identity gives
$$
                        B_U-B_V=R_{\xi_*}(U,V) .                    \tag{1}
$$
Here on the right one uses left multiplication on $P$. In particular $B_U$ need not be $A$ linear, but for a sum-zero list $v$ one has
$$
                        \sum_Uv_U B_U=\Phi(v)                       \tag{2}
$$
as an $A$ linear operator. This is an equivariant extension of the angular map from the augmentation module to the full line permutation module, after forgetting $A$.

Choose the inclusion $i:P\to k[G]$ and projection $r:k[G]\to P$ by the same idempotent. Extend $B_U$ to the regular representation by $\widetilde B_U=iB_Ur$. Write its matrix coefficients in the basis $[g]$ as
$$
                         \widetilde B_U[h]=
                                  \sum_g b_{g,h,U}[g].
$$
Equivariance gives the exact relation
$$
                   b_{sg,sh,sU}=b_{g,h,U}.
                                                                    \tag{3}
$$
We use these explicitly defined coefficients for the algebraic cycle. They are determined by finite group algebra operations and the logarithm, and involve no average over the full group $G$.

## 2. The correspondence with a point on the third factor

For each $t\in G$ and line $U$ let $C_{t,U}$ be the image of the proper map
$$
       z\longmapsto\big(z,zt,Y_U(z)\big)
            \quad\text{from }\overline{\mathcal Z}
            \text{ to }\overline{\mathcal Z}^{\,2}\times E .
$$
Retain components separately if needed. Define
$$
                         C_{\rm ang}=
                                 \sum_{t,U} b_{1,t,U}\,C_{t,U}.      \tag{4}
$$
The convention uses the first factor as the output sheet and the second as the input sheet. Indeed over a local trivialization choose a frame $z_0$ and label its sheets by $z_0g$. The graph with input index $h$ and output index $g$ uses $t=g^{-1}h$, and the physical line of index $U$ is $g^{-1}U$ at the output sheet. By (3) its coefficient is $b_{g,h,U}$. Thus (4) acts as the full matrix of (2) with the actual maps to $E$ on its entries. Switching both conventions transposes the first two factors and has no effect on the resulting self-extension convention once the dual is adjusted.

Choose cusps as above and form the usual integral $h^1$ projectors on each compact curve, and on $E$ using its origin. Use the column projector on the output factor and its transpose on the input factor. These projectors act on the relevant cohomology as $i,r$ and their duals. Compose them with the indicated $h^1$ projectors in this order; no commutation of the cusp-based Chow projectors with the deck action is needed. Put
$$
             \mathcal Z_{\rm ang}
               =(\pi_1\otimes\pi_1\otimes\pi_1)\,C_{\rm ang}
$$
with these column projectors included. This is a cycle class in the Chow group with $k$ coefficients. Each $\pi_1$ is the diagonal minus the two point correspondences. The constant maps required by the subtraction are defined over $F$. Its geometric cohomology class is zero: its degree as a codimension-two class is four, while the retained Künneth factor has degree three. Thus it has a mod $p$ étale Abel–Jacobi class with values in
$$
 H^1\!\left(G_F,\,
      \big(H^1(\overline{\mathcal Z},k)\otimes
           H^1(\overline{\mathcal Z},k)\otimes H^1(E,k)\big)(2)
                                      \text{ with the indicated projectors}\right).
                                                                    \tag{5}
$$
The Abel–Jacobi class means the filtration-one term of the continuous étale cycle class, using the geometric vanishing just proved. With finite coefficients one can equivalently use the extension associated to the cycle and its chosen $h^1$ projectors. This definition also keeps track of the specific integral curve combination before reduction if lifts of its finite coefficients are chosen.

## 3. Identification with the cohomological deformation

We describe the identification to fix the division-point and Tate-twist conventions. On a curve, the class of the divisor $\{Y_U(z)\}-\{0\}$ on the $E$ factor, projected to $h^1(E)$, is the Kummer class of the map $Y_U$ with values in
$$
                              H^1(E,k)(1)=E[p]\otimes k .
$$
This is the Kummer connecting map for multiplication by $p$, applied over the function field and extended since the maps are regular. We use the principal-polarization identification taking a point to the degree-zero divisor of that point minus the origin; this fixes the sign. On the full frame cover its cocycle is $\sigma Q_U-Q_{\sigma U}$ with the chosen sheet transport. The point correspondence and diagonal correspondence on the first two factors multiply that class by the matrix entry of (4). Therefore their sum gives precisely the extension cocycle
$$
                  \sigma\longmapsto
                            \sum_U \kappa(\sigma)_U B_U .
$$
By (2) and $\sum_U\kappa(\sigma)_U=0$, this is the original angular self-extension on the open curve, with all $E[p]$ coordinates kept. Equivalently, the point-decorated graph defines the derived correspondence from the curve cohomology to that cohomology tensored with $V[1]$. Its description on the open curve is cup product with the displayed Kummer extension, followed by the matrix of correspondences. Applying the derived cohomology functor and retaining degree one is precisely the extension of that cohomology. On the compact curves the first $H^1$ factor is identified with the dual of the second by the usual cup-product pairing and its twist. Together with $H^1(E,k)(1)=V$, the two twists in (5) therefore give
$$
                         \operatorname{End}_k(W_{\rm int})\otimes V
$$
for the interior column cohomology $W_{\rm int}$. With the output-input convention of Section 2, the class in (5) is exactly this self-extension class.

This comparison can also be checked on an étale cover trivializing the frames and the division points. There (4) is a matrix of graphs decorated by points whose chosen $p$ divisions are the $Q_U$. On an overlap the difference of these choices is $\kappa_U$. Applying the matrix and the Künneth projections gives (2). The resulting Čech extension, and then its arithmetic cocycle on cohomology, is the same on both sides. Thus no trace or induction formula with a factor $|G|^{-1}$ enters the comparison. Standard étale Abel–Jacobi conventions for homologically trivial diagonal cycles are also described in [Darmon–Rotger, *Diagonal cycles and Euler systems I*](https://web.mat.upc.edu/victor.rotger/docs/DR1.pdf).

## 4. The boundary contributes no first-order trace

The Kummer torsor of each $Y_U$ extends across every cusp, and its fiber there has the canonical division point zero, since $Y$ killed all cuspidal images. Thus its cocycle restricts to zero on each full cusp decomposition group, for choices based at that cusp. This proves the angular extension is trivial on every local boundary complex, including the arithmetic action. Consequently the first-order trace of compactly supported cohomology equals that of interior cohomology: the quotient boundary terms are undeformed.

More formally, apply the exact triangle relating extension by zero, middle extension and the cusp terms, and the additivity of the trace on perfect complexes. The last complexes are isomorphic to their constant square-zero lifts by the canonical zero sections just described. The middle extension is a direct summand of the compact full-frame cover, since the column module is projective over $k[G]$. Its first cohomology is the interior $W_{\rm int}$, and all trace contributions outside this degree have zero first-order part. This justifies applying the contraction from Section 3 of R1935 directly to the class (5), even when $H_c^1$ has extra boundary subquotients.

The equation in (2) of R1935 thus yields a necessary vanishing of a specified contraction of the class of (4). The geometric Kummer surjectivity in R1930 concerns the local system before taking cohomology. It does not by itself make its Abel–Jacobi contraction nonzero. This last nonvanishing is still the arithmetic issue.
