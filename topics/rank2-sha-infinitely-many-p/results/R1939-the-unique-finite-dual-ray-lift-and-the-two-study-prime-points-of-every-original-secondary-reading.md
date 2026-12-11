# R1939 — The unique finite dual ray lift and the two study-prime points of every original secondary reading

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-unique-finite-dual-ray-lift-and-the-two-study-prime-points-of-every-original-secondary-reading.md)。以下保留全部证明正文。

# The unique finite dual ray lift and the two study-prime points of every original secondary reading

Let $E:y^2=x^3+225$ and use [the two fixed analytic-rank-zero twists](../notes/2026-12-11-two-imaginary-quadratic-rank-zero-columns-and-genuine-one-place-reflection-rays-for-the-entire-horizontal-modulus.md), $E_i=E\otimes\chi_i$, and their integral Kato classes $z_{i,p}$. Fix an eligible nonanomalous study prime $p$ outside one fixed finite set, put $b=p^a$, and mark a reflection $q$ with $b\mid q+1$. Let $y$ be an original strict $b$-Selmer row which is also trivial at $q$. Let $\eta_i\in H^1(\mathbf Q,R(\chi_i))$, $R=\mathbf Z/b$, be the two normalized one-place primitive ray characters. Use the exact coefficient extension from [the marked torsor](../notes/2026-12-11-a-degree-b-marked-torsor-isogeny-and-the-finite-norm-one-evaluation-of-every-strict-selmer-row.md) or, equivalently, its cocycle description:
$$
     0\longrightarrow\mu_b(\chi_i)\longrightarrow V_i
               \longrightarrow E_i[b]\longrightarrow0 .
$$
Write $\widetilde z_i$ for the normalized lift of $z_{i,p}\bmod b$. Put $V_i^*=V_i^\vee(1)$. The dual sequence is
$$
     0\longrightarrow E_i[b]\longrightarrow V_i^*
               \longrightarrow R(\chi_i)\longrightarrow0 .                 \tag{1}
$$
Fix dual local splittings coming from local trivializations of $y$ at the old places, at the study prime, and at $q$. At $q$ this amounts to fixing a local flex of the $b$-cover, with the same choice in both twist markings.

For each $i$ there is a unique global lift of $\eta_i$ in (1), unramified outside the indicated set, whose elliptic coordinates in these frames satisfy the usual finite condition **at every place in the set, including $p$ and $q$**. Let $P_{i,p}(y,q)\in E_i(\mathbf Q_p)/b$ be its elliptic Kummer point at $p$. The rational Frobenius central reading $r_i(q)$ of $\widetilde z_i$, in the same flex frame, is
$$
          r_i(q)=\pm u_i\#E_i(\mathbf F_p)
                          \frac{\log_{E_i}P_{i,p}(y,q)}{p}\pmod b .         \tag{2}
$$
Here $u_i\in\mathbf Q^\times$ is the **same** fixed smoothed Kato scalar, with the same Néron differential, as in the one-place construction. The common choice of signs includes the local reciprocity normalization of the two ray generators and the polarity of the Weil pairing. The coefficient is a $p$-unit. In compatible markings the original compact secondary value is the determinant $s_2r_1-s_1r_2$ up to its common sign. Thus the two study-prime points in (2) determine the native reading on all strict rows, including those with nonzero image in the usual Tate–Shafarevich group.

## The opposite cup and the unique finite local conditions

Let $S$ comprise infinity, $p,q$ and the fixed bad, old and smoothing places. The obstruction to lifting $\eta_i$ in (1) is the cup of $y$ and $\eta_i$ in $H^2(G_{\mathbf Q,S},E_i[b])$ up to the duality sign. At every place in $S$ this vanishes by the stipulated local triviality of $y$, and at any remaining place both classes are unramified. The locally zero kernel in this $H^2$ is dual by Poitou–Tate to the locally zero subgroup of $H^1(G_{\mathbf Q,S},E_i[b])$. The latter lies in the usual Selmer group. Indeed away from $S$ at good primes of residual characteristic different from $p$, unramified classes are finite.

Both $E_i$ are modular fixed curves with nonzero central value. The rank-zero theorem of Kolyvagin (or Kato at sufficiently large primes) gives $E_i(\mathbf Q)$ of rank zero and zero usual $\operatorname{Sel}_b(E_i/\mathbf Q)$ at every depth outside finitely many fixed primes. In particular the locally zero $H^2$ kernel above is zero. This proves existence of a global lift of the actual $\eta_i$, for any such $q$. The original class $y$ may have an arbitrary Tate–Shafarevich component on $E$. The vanishing used here concerns only the two fixed rank-zero curves.

Differences of lifts are global $E_i[b]$ classes, with no quotient ambiguity from a global invariant of $R(\chi_i)$ since $\chi_i$ is nontrivial and $b$ odd. For the usual finite local conditions on $E_i[b]$ one has the isomorphism
$$
 H^1(G_{\mathbf Q,S},E_i[b])\xrightarrow{\;\sim\;}
       \bigoplus_{v\in S}H^1(\mathbf Q_v,E_i[b])/H_f^1(\mathbf Q_v,E_i[b]).
                                                                            \tag{3}
$$
The kernel is the zero usual Selmer group. Surjectivity follows by the comparison sequence between the usual structure and the structure relaxed at $S$: the dual usual Selmer group is also zero, since the Kummer conditions are exact annihilators of themselves under the principal polarization. In particular it would not suffice to know only the vanishing of the locally zero subgroup. Apply (3) to cancel all the singular components of any global lift in the local frames. This yields the unique lift $\Lambda_{i,y,q}$ satisfying the asserted finite conditions. If the local $\eta_i$ at $p$ is zero, its local elliptic coordinate is intrinsically a Kummer point, up to a possible boundary from invariant quotient coordinates in cohomology. In the chosen trivialization this boundary is zero because $y_p=0$. For instance $\eta_i|_p=0$ whenever $p$ is inert in $F_i$, by its being unramified and $\chi_i(p)=-1$.

## Reciprocity with the actual singular Kato class

Use the evaluation pairing $V_i\otimes V_i^*\to\mu_b$ and the two **global** classes $\widetilde z_i,\Lambda_{i,y,q}$. The sum of their local Tate invariants is zero by the global Brauer reciprocity law. In dual splitting frames the two summands at any framed place are the elliptic pairing and the central pairing against the ray character. At the places outside $S$ everything is unramified. At the fixed finite old places the elliptic local cohomology is zero outside finitely many study primes, by local Euler characteristic and duality as in the marked construction. The normalized closed central Kummer coordinate has zero valuation there. The ray is unramified, so that central invariant vanishes. For an unsplit place one can restrict to the quadratic field to apply this unit computation; the restriction factor $2$ is invertible. The same unit calculation at the study place makes its central contribution vanish even if the ray has nonzero unramified reading at a split study place. At the real place there is no odd-primary local invariant.

At $q$ the elliptic coordinate of the dual lift is finite by (3); the native Kato class is unramified and finite there. These coordinates pair to zero. The remaining term is the central unramified reading $r_i(q)$ paired against the primitive local tame generator. We identify this pairing with $r_i(q)$ by the same local basis as in the original secondary formula. The only remaining nonzero summand can be the elliptic pairing at $p$. Consequently
$$
     r_i(q)=\pm\operatorname{inv}_p\big((z_{i,p}\bmod b)\cup_e
                                 \operatorname{Kum}_b P_{i,p}(y,q)\big).
                                                                            \tag{4}
$$
Bloch–Kato local exponential duality evaluates this as the product of the elliptic logarithm with the dual exponential of $z_{i,p}$ in the dual Néron coordinates. More explicitly lift $P_{i,p}$ to the local elliptic point group. At a good nonanomalous prime its $p$-adic completion maps by $\log_{E_i}$ isomorphically onto $p\mathbf Z_p$, so the reduced product is independent of the lift mod $b$. With $\mu_b$ residues embedded in the $b$-torsion of $\mathbf Q/\mathbf Z$ by the fixed local invariant, the reduction of the integral Tate pairing agrees with the finite pairing. The explicit reciprocity formula $p\exp^*(\operatorname{loc}_p z_{i,p})=u_i\#E_i(\mathbf F_p)$ gives (2). This uses the known rank-zero reciprocity for the original two Kato columns; no height formula is assumed for $E$.

The individual $r_i$ and the individual finite dual lifts can depend on the chosen local flex at $q$. Changing it adds the same marked Weil functional applied to $s_i$ in the two columns. The original determinant $s_2r_1-s_1r_2$ is independent of it. Keeping (3) at $q$ is essential: a lift left relaxed there would leave an uncontrolled elliptic term in (4).

## Its ordinary Selmer interpretation over the actual ray field

Let $L_i$ be the splitting field of the affine character defined by the sign $\chi_i$ and the additive ray cocycle $\eta_i$. Thus $L_i/F_i$ is cyclic of degree $b$ with generator $\sigma$ satisfying $\eta_i(\sigma)=1$, and $L_i/\mathbf Q$ is dihedral. On $G_{L_i}$ the quotient of $\Lambda_{i,y,q}$ in (1) is zero. Its elliptic cocycle there defines a class $W_i$ modulo the image of the connecting map from the now invariant copy of $R$. This image is the span of the restriction of $y$, with sign fixed by (1). One can select a representative by using an initially chosen splitting of the finite coefficient sequence and a representative of the ray cocycle. All such $W_i$ satisfy the ordinary Selmer conditions over $L_i$. At the places of $S$ this follows by restricting the chosen finite elliptic components in frames of $y$; a change of the global lift representative can add a multiple of $y$, which itself is finite everywhere. Away from $S$ the classes are unramified at good places. With the identification of $E_i$ and $E$ over $F_i$ one has
$$
                  (\sigma-1) W_i=\pm\operatorname{res}_{L_i}y
                           \quad\text{in }\operatorname{Sel}_b(E/L_i).
                                                                            \tag{5}
$$
For instance, writing the dual action as $(x,s)\mapsto(gx+s\,y(g),s)$ over $F_i$, the cocycle law and invariance of the restricted global class show that the change under $\sigma$ of its elliptic component is the coboundary of its lifted value at $\sigma$. Its quotient coordinate there is $1$, so modulo elliptic coboundaries the change is precisely $\pm y$. The ambiguity in $W_i$ is invariant under $\sigma$, leaving (5) unchanged.

When $p$ is inert in $F_i$, a Frobenius at $p$ acts in $L_i/\mathbf Q$ by a reflection, because the ray is unramified at $p$ and the sign is negative. Every corresponding completion of $L_i$ is therefore the unramified quadratic completion of $F_i$. Restriction on local odd-primary cohomology is injective. In the fixed twist marking the study-prime Kummer coordinate of $W_i$ is exactly the restriction of $P_{i,p}(y,q)$: here $\eta_i|_p=0$ and $y_p=0$, so neither change of local splitting nor its multiple of $y$ can change the local class. In particular no factor $b$ appears in passing between (2) and this genuine ray-field Selmer coordinate.

## Descent to one degree-$b$ field with no ambiguity

Fix an origin for the affine ray character and put $M_i=L_i^{\langle c\rangle}$ for the reflection stabilizing that origin. Its degree over $\mathbf Q$ is $b$. On the corresponding $G_{M_i}$ the actual additive ray cocycle is zero, since this is precisely the stabilizer condition. The sign $\chi_i$ remains nontrivial there. Consequently $H^0(M_i,R(\chi_i))=0$, and $\Lambda_{i,y,q}|_{M_i}$ is the image under (1) of a **unique** class
$
                        W_{i,M}(y)\in\operatorname{Sel}_b(E_i/M_i).
$
Existence and uniqueness in $H^1$ follow from exactness. The usual local conditions follow as above by restriction of the finite elliptic coordinates: in a locally trivial $y$-frame the quotient coordinate of the restriction is zero, and a cohomological change of lift can contribute only a multiple of the finite class $y$. At the other good places all data are unramified. Over $L_i$ this gives the representative in (5). Although the description over $L_i$ alone allowed multiples of $y$, there is no such ambiguity over $M_i$.

Restriction $H^1(\mathbf Q,E[b])\to H^1(L_i,E[b])$ is injective at these large primes. Over $K F_i$, $K=\mathbf Q(\sqrt{-3})$, the CM residual image lies in a Cartan group of order prime to $p$ and contains a nonidentity scalar with scalar minus one invertible modulo $p$. For example choose an integer $d$ congruent to $1$ at all the fixed old moduli and to $2$ modulo $p$. The CM ideal character at $(d)$ is $d$, and this ideal acts trivially on the quadratic extension induced by $F_i/\mathbf Q$, by its rational norm $d^2$. Restricting further to the $p$-extension $K L_i/K F_i$ preserves the prime-to-$p$ residual image. Thus $E[p](L_i)=0$, hence $E[b](L_i)=0$, and inflation–restriction gives injectivity. In particular equation (5) preserves the entire order of $y$.

For fixed $q$ the map on the strict group with zero evaluation at $q$ can be taken $R$-linear, and is then injective. To make the choices linear, choose representatives of $y$ vanishing at one element on which scalar minus one is invertible; changing any cocycle by a coboundary achieves this uniquely. At fixed old and study places the local trivializations of these representatives are unique since the torsion invariants vanish. At $q$ use the minus Frobenius summand to solve the coboundary equation on the unramified representative (division by $2$ is allowed). The defining equation for the elliptic cochain of the dual lift with the fixed ray cocycle is linear in $y$, as are these local conditions on its singular part. Adding two elliptic cochains and keeping the common quotient ray cocycle once therefore gives the lift for the sum, by (3). Restriction gives the claimed linear map to $\operatorname{Sel}_b(E_i/M_i)$, and (5) with restriction injectivity gives its zero kernel.

When $p$ is inert in $F_i$ its Frobenius acts on the $b$ affine labels by a reflection. On an odd cyclic set it fixes exactly one label, the other orbits having length two. Thus $M_i$ has **one degree-one place over $p$**. At that place the completion is $\mathbf Q_p$ itself. The Kummer coordinate of $W_{i,M}(y)$ there is precisely $P_{i,p}(y,q)$ under the given embedding: the affine origin for that embedding is fixed by the local decomposition group, and the local boundary ambiguity from $y$ is zero. Alternatively restrict to the unramified quadratic fiber and use injectivity of restriction of odd-primary classes as above. This proves an actual degree-$b$ return with no ramification or index factor at the study prime. The rational base representation in $\operatorname{Ind}_{M_i}^{\mathbf Q}E_i[b]$ comes from $E_i$, not $E$: at characteristic zero the permutation representation on the $b$ labels is $1$ plus the two-dimensional nontrivial dihedral constituents, and twisting by the sign replaces $1$ by $\chi_i$. The statement concerning these constituents uses characteristic zero; the integral argument for the map uses the cocycles and the finite Selmer conditions.

Equation (2) identifies the local datum that would have to be bounded independently. The finite dual lift is an extension class rather than a rational point of the rank-zero curve over $\mathbf Q$. Vanishing of its usual Selmer group was used for the unique global normalization in (3); it does not force $P_{i,p}(y,q)$ to vanish, or establish finiteness of the usual primary group of $E$ at infinitely many study primes.
