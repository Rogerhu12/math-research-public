# R1988 — The inert-two marked packet and a nonzero operator on each primitive old character line

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-inert-two-marked-packet-and-a-nonzero-operator-on-each-primitive-old-character-line.md)。以下保留全部证明正文。

# The inert-two marked packet and a nonzero operator on each primitive old character line

Let \(E:y^2=x^3+225\), \(N=24300=2^2 3^5 5^2\), and let \(Y:X_0(N)\to E\) be the original cusp-killed parametrization. Retain \(p>11\) and the auxiliary hypotheses of R1947 or R1950. In the one-auxiliary case let \(B_q=C\). In the genuine two-auxiliary case let \(B_{qr}=\mathcal M_r\), with the inertia insertion at \(q\). Write \(A\) for the same coefficient center and \(V=E[p]\otimes k\), extending the coefficient field to split the old character groups if necessary.

We use a reflection on \(V\) and a nonzero invariant linear form \(l^+\). On a specified Galois coset we prove, under the original bad-Selmer hypothesis, all the old cyclic-stabilizer traces of \(l^+(B_n)\). This includes an ordinary marked orbit with two inert in its CM field. The point proof for that orbit occupies Sections 1–3.

The resulting arithmetic trace is available on every primitive diagonal character of the old cyclic stabilizer. Such a character picks one line in a unique simple old representation. At one auxiliary a genuine nonzero inertia value survives on every line compatible with the central sign. Section 8 supplies such values for infinitely many choices of the auxiliary at each sufficiently large \(p\). The unresolved trace question is then on the remaining global Galois multiplicity space. Nonzero action on that space is different from nonzero diagonal action on one of its Galois constituents.

## 1. A conductor exactly divisible by two

Fix an imaginary quadratic field \(F\) in which two is inert and three and five split. Write \(c_0\) for an integer prime to \(30\), and put
\[
                   c=2c_0,\qquad
          \mathcal O_c=\mathbf Z+c\mathcal O_F .
\]
We only use this exact two-part. Let \(H_m\) denote the ring class field of \(\mathcal O_m\). The base here is \(H_c\), even if \(c_0=1\). No division by a class number is used.

At two the maximal lattice has three index-two neighbors. Its unit group acts on them through
\[
              (\mathcal O_F/2)^\times=\mathbf F_4^\times .
\]
Each neighbor has conductor depth one. The action is simply transitive on the three neighbors. An oriented nonbacktracking path of length two through this middle vertex is an ordered pair of distinct neighbors. The ratio of the two elements of \(\mathbf F_4^\times\) is one of the two nonidentity elements. Each fixed ratio gives a simply transitive orbit of three ordered pairs. At three and five choose either horizontal marking of the requisite length at each prime.

For each given CM source of order \(\mathcal O_c\), the ascending two-edge is unique. After it the prescribed ratio selects exactly one of the two allowed final edges. Thus for the chosen ratio and the two horizontal orientations one obtains one marked source per class of \(\operatorname{Pic}(\mathcal O_c)\). Equivalently the stabilizer of the lattice chain in the local torus is \(\mathcal O_{c,2}^\times\) at two. At the other primes the original order units preserve the chosen markings. The same description holds with \(c\) replaced by \(cn\) for a squarefree product of auxiliary primes inert in \(F\) and prime to \(cN\).

This description can be made using ideals prime to the level. Transport induces an \(\mathcal O_F/2\)-linear identification of the neighbors of the middle vertices. It multiplies their two labels by the same nonzero element, preserving the ratio. Ordinary CM reciprocity therefore gives the whole marked orbit over \(H_c\), and at auxiliary conductor \(n\) over \(H_{cn}\). There are no exceptional units, since three and five split. The local degree three at two is part of the full class packet and is never separated by a choice of one of its three conjugate sources.

Write \(\iota\) for complex conjugation. On \(\mathbf F_4\) it is the squaring map, so it inverts the ratio of the two neighbor labels. The Fricke involution \(w_N\) interchanges the endpoints and also inverts that ratio. At the split old primes both operations reverse the horizontal orientation. It follows that \(w_N\iota\) preserves the specified full marked orbit. The cusp-killed point satisfies \(Yw_N=-Y\), since \(w(E)=+1\). Consequently for an auxiliary point in this orbit,
\[
                 \iota Y_n=-\sigma_{\mathfrak a_n}Y_n           \tag{1}
\]
for some Artin element in the same ring-class group. This proves the original initial sign on this particular packet. It does not introduce an opposite-sign Euler family.

## 2. The original descent and the auxiliary comparison

For a fresh inert auxiliary \(\ell\) use the original degree-\((\ell+1)\) group generator and derivative
\[
          D_\ell=\sum_{i=1}^{\ell}i\sigma_\ell^i,\qquad
          D_n=\prod_{\ell\mid n}D_\ell .
\]
The auxiliary hypotheses give \(p\mid\ell+1\) and \(a_\ell(E)=0\). The ring-class kernel over \(H_c\) at a squarefree product \(n\) is the product of these local groups, since the only global units are the two signs. The complete neighbor relation is
\[
           \operatorname{Tr}_{H_{cn\ell}/H_{cn}}Y_{n\ell}
                           =a_\ell(E)Y_n=0.                     \tag{2}
\]
Indeed the auxiliary isogenies transport the entire old chain prime to their degree. No change of the old ratio occurs.

At every place over \(\ell\), the inert CM reduction is supersingular and quotient by an auxiliary line reduces to the relative Frobenius quotient. The transported old marking is prime to \(\ell\). Thus the reduction congruence is the same one as for the horizontal packet,
\[
                           \overline{Y}_{n\ell}
                                =\mathrm{Fr}_\ell\overline{Y}_n
                                                                    \tag{3}
\]
with compatible CM representatives. It is valid after transport by any old ideal and at all chosen auxiliary places. This is the only point comparison at a fresh auxiliary used below.

As in R1885 and R1960, \(E(H_{cn})[p]=0\). For clarity, these fields are generalized dihedral over \(\mathbf Q\). If a nonzero \(p\)-torsion point were rational there, normality and irreducibility of \(E[p]\) over \(\mathbf Q\) would put all of \(E[p]\), hence \(\mu_p\), in that field. Its abelianization has exponent two, which is impossible here.

The identity
\[
                  (\sigma_\ell-1)D_\ell=(\ell+1)-N_\ell
\]
and (2) give invariance of the derivative point modulo \(p\) under the auxiliary kernel. Descend its Kummer class to \(H_c\) and corestrict to \(F\). Equivalently, with \(\mathcal R_n\) a set of lifts of the old classes, its restriction to \(H_{cn}\) is represented by
\[
               P_n=\sum_{\rho\in\mathcal R_n}\rho D_nY_n
                             \quad\bmod pE(H_{cn}).
\]
Inflation and restriction have no ambiguity by the absence of \(p\)-torsion just proved. In particular there is no primeness assumption on \([H_c:F]\). A change of lifts has no effect on this point quotient. The resulting class is denoted \(\kappa_n\). By (1), inversion of the local generators by complex conjugation and the full old trace,
\[
                  \iota\kappa_n=(-1)^{\nu(n)+1}\kappa_n.        \tag{4}
\]
Here \(\nu(n)\) is the number of auxiliary factors. Indeed \(\iota D_\ell\iota\equiv-D_\ell\bmod p\) and any Artin translation acts trivially on the descended full sum.

The original finite–singular comparison is also explicit for this packet. At a fresh \(\ell\), the prime \((\ell)\) is principal in \(\mathcal O_{cn}\), so the completion of \(H_{cn}\) at the chosen place is \(F_\ell\). The added extension has total ramification degree \(\ell+1\). Choose the lifts of the old classes compatibly. For
\[
                      U=\sum_{\rho\in\mathcal R_{n\ell}}
                                      \rho D_nY_{n\ell}
\]
one has
\[
       (\sigma_\ell-1)P_{n\ell}=(\ell+1)U,\qquad
               \overline U=\mathrm{Fr}_\ell\overline P_n.
\]
The second equality uses (3) at all transported branches. If a division point of \(P_{n\ell}\) is used to compute the descended cocycle on an inertia lift of \(\sigma_\ell\), one subtracts \([(\ell+1)/p]U\). The difference of the division point and its inertia conjugate reduces to zero. Thus the singular value, in the reduction identification of \(E[p]\), is
\[
                        -[(\ell+1)/p]\,\overline U.
\]
The finite value of \(\kappa_n\) at \(\mathrm{Fr}_{\ell^2}\) is
\(-[(\ell+1)/p]\overline P_n\), because
\(\mathrm{Fr}_{\ell^2}=[-\ell]\) on the reduced target. The singular value is therefore \(\mathrm{Fr}_\ell\) of the finite value. The generator convention can multiply both parametrizations of the local comparison by the corresponding unit. No division by \((\ell+1)/p\) has taken place.

The local conditions away from \(n\) are the original ones. First descend over \(H_c\), where \(H_{cn}/H_c\) is unramified away from \(n\), and then corestrict. At \(p\) this uses the same good-reduction unramified norm argument as Section 2 of [the full squarefree descent](../notes/2026-12-11-all-squarefree-products-of-inert-logarithms-and-one-common-strict-selmer-space.md). Passing from \(H_{c_0}\) to \(H_{2c_0}\) does not create ramification at \(p\). This also permits \(p\mid c_0\). The split places at three and five are unchanged. At two the local field \(F_2\) is the unramified quadratic extension of \(\mathbf Q_2\). The additive reduction of \(E\) stays additive there. The formal and nonsingular connected point groups give no \(p\)-torsion, and the geometric additive component group has order at most four. Thus \(H^0(F_2,V)=0\). Local duality, self-duality under the Weil pairing and the Euler characteristic formula away from \(p\) give \(H^1(F_2,V)=0\). This disposes of the changed bad place.

## 3. The complete moment on this orbit

The simultaneous Chebotarev argument of Section 2 of the cited squarefree descent applies here. It uses \(F\ne\mathbf Q(\sqrt{-3})\), the Cartan-square subgroup on restriction to \(F\), and the same field \(F(E[p],\mu_{p^2})\). The inequality of the two CM fields follows already from splitting at three. The local field at two plays no role in choosing the fresh auxiliary Frobenius elements. In particular the same prime can test independent classes with prescribed zero or nonzero finite values as in that proof.

Here is the strict argument in the required signs. Under the original bad hypothesis \(\Sha(E/\mathbf Q)[p]\ne0\), the rational Selmer space has dimension at least three. Identify it with the positive Selmer space over \(F\). One strict auxiliary row costs at most one dimension.

A negative two-factor class has a nonzero positive Selmer vector strict at both its old auxiliary rows. If the class were nonzero, it and that vector would be independent by sign. Choose a fresh inert prime where both finite values are nonzero. The continued positive three-factor class then has nonzero singular value there by Section 2. Its local pairing with the positive strict vector is nonzero, since the two positive finite and singular lines are perfectly paired. The other terms are zero by strictness or the finite conditions. This contradicts global reciprocity.

For a nonzero positive one-factor class, the strict positive space has dimension at least two. Choose a strict vector independent of the class and a fresh inert prime where the class has nonzero finite value and that vector has zero value. The continuation is a nonzero negative two-factor class still possessing the strict vector. This contradicts the preceding argument. These are precisely the signs in (4). Thus the one- and two-factor classes vanish, and restriction to the ring-class field gives
\[
                     P_n\in pE(H_{cn}),\qquad \nu(n)=1,2.        \tag{5}
\]

The derivative weights are the actual auxiliary logarithms up to a common unit at each auxiliary and a choice of origin in its torsor. Changing origins adds constants modulo \(p\). The exact zero line sums in (2), or the zero row and column sums in the two-auxiliary case, remove these changes in the point quotient. In particular (5) applies to the complete original logarithm moments on this orbit, with no genus character attached.

## 4. A reflection coset and every old cyclic-stabilizer matrix

Use the old full level and its complete set of components
\[
                M=2N=2^3 3^5 5^2,\qquad
 H_N=\{h\in G=\mathrm{GL}_2(\mathbf Z/M):h_{21}=0\bmod N\}.
\]
Write \(R(h)=u_h^*\) as in R1982. Choose an actual complex conjugation \(\iota\) and a nonzero \(\mathbf F_p\)-linear form \(l^+\) with \(l^+\iota=l^+\) on \(E[p]\). Take the coset
\[
 \mathcal C=
 \{\gamma\in G_\mathbf Q:
       \gamma|_{E[p]}=\iota|_{E[p]},\
       \chi_M(\gamma)=v\},\qquad
          v=(3,-1,2)\quad\bmod(8,3^5,25).                      \tag{6}
\]
This coset is nonempty. Starting from complex conjugation one can independently adjust the coordinates at two and five while fixing \(E[p]\) and the third roots of unity up to level \(3^5\). Indeed the good model over the cubic extension at five and the tame representation at two prove the disjointness statements in Section 1 of R1982. In applying the disjointness at two the odd roots of unity have already been added. Thus the prescribed simultaneous action is possible. At three the chosen coordinate is exactly that of complex conjugation.

Let \(P=\sigma(\gamma^{-1})\) be the original undeformed geometric factor as in R1935, for \(\gamma\in\mathcal C\). Consider first the matching old matrices \(T=h^{-1}\) with \(\det T=v\), so the fixed-point condition for a good reduction prime \(w\) is
\[
                              \pi e=eT .                         \tag{7}
\]
At three and five the determinant is a nonsquare in the residue field. Because \(T\) is upper triangular modulo both primes, its diagonal units are distinct there. Its trace is nonzero modulo five. In fact a pair of opposite diagonal units at five would have square product, since \(-1\) is a square. It follows that the Frobenius trace is nonzero and all points are ordinary for sufficiently large \(w\). At each of three and five the split unit eigenvalue gap and the precision in (7) give the specified horizontal cyclic marking. The source order is maximal at these two primes.

Write the two-coordinate of \(T\) modulo eight as
\[
                  \begin{pmatrix}a&b\\ f&d\end{pmatrix},
                    \qquad f=0\text{ or }4 .
\]
The two diagonal entries are odd, \(ad-bf\equiv3\bmod8\), and \(a-d\) has valuation one. Let \(\Delta=(\operatorname{tr}\pi)^2-4w\). For integral lifts of the actual matrix of \(\pi\),
\[
             \Delta/4=((a-d)/2)^2+bf
                      \equiv 1+bf\pmod8.                       \tag{8}
\]
Thus \(\mathbf Z_2[\pi]\) has conductor two in the maximal quadratic algebra in both cases.

If \(bf=0\bmod8\), the quadratic algebra at two is split. The two endpoints of the marked order-four chain have depths at most one because \(\pi\) preserves the subgroup. The chain is horizontal or has exactly one nonhorizontal endpoint. Indeed the split apartment has only one off-apartment neighbor per vertex at two, so a nonbacktracking path \(1,0,1\) is impossible. Any excursion through a deeper vertex would make an endpoint too deep. In the case of one nonhorizontal endpoint, the other choice over the fixed length-one subchain is horizontal. The corresponding \(Y\)-values are exact negatives by old newness, using the appropriate initial or terminal degeneracy map. The ring-class extension from the one old factor two has degree one here. This reduces the complete packet to the original horizontal one, including the transported auxiliary quotients.

If \(bf=4\bmod8\), the field at two is unramified quadratic and two is inert in the CM field. The matrix is nonscalar modulo two because \(b\) is odd. A source with maximal order would make \(\pi\) scalar modulo two, since \(\mathbf Z_2[\pi]\) has conductor two. The source therefore has depth exactly one. The terminal order also contains \(\pi\), so its depth is at most one. In the inert tree a length-two nonbacktracking path with those endpoints has depth sequence \(1,0,1\). There is no horizontal edge. This is exactly the orbit of Section 1, and the conductor has no higher power of two.

For either case the marked order contains \(\pi\), since (7) preserves the cyclic marking. Its prime above \(w\) is principal, generated by \(\pi\). This assertion concerns the marked old order, before adding an auxiliary conductor. In the nonsplit regular class at each auxiliary the CM field is inert there and the old order is maximal there. These statements follow from the nonsquare unit discriminant of the auxiliary matrix. Thus all the auxiliary rules in Sections 1–3 apply.

## 5. The actual unweighted orbit trace

Fix the ordinary Frobenius trace and the marked CM data, including the two-adic ratio if two is inert. The old bases satisfying (7) form a union of full marked class packets with a constant number of bases on each packet. One way to see this is to transport one such basis by an ideal isogeny prime to \(Mnw\), where \(n\) is the auxiliary product. This transports \(\pi\), the marking and the two-adic ratio. Every class is so obtained. Over a fixed marked source the other possible bases form a torsor for the centralizer of \(T\) in \(H_N\), modulo the two simultaneous signs. The count is constant and its prime factors are old group prime factors. There is no component restriction in this passage.

All logarithms on the transported auxiliary line torsors use the same torus coordinate up to their allowed origin changes. In the split-two case the horizontal comparison just proved supplies the complete divisibility in the original field. In the inert-two case this is (5). The ordinary Kummer calculation of R1930 then works for these very packets. Explicitly, choose integer lift weights \(L\), which in the two-factor case are the product of one lift in each coordinate. The total weighted sum of the CM points is \(pR_0\) in their ring-class field. The base old classes are fixed by the chosen arithmetic Frobenius \(\sigma_w\) since \((\pi)\) is principal there. At every auxiliary the Frobenius permutation is a translation. Thus the change in weights is, modulo \(p\), a constant in the one-auxiliary case and a sum of functions on the individual coordinates in the two-auxiliary case.

These terms disappear against the exact zero lines or rows and columns. The remaining integral weight differences are \(p\) times integers. Applying \(\sigma_w-1\) to the equality with \(pR_0\) and using \(E(H_{cn})[p]=0\) gives the corresponding exact equality after division by \(p\). Choose divisions \(Q\) of the points with zero sums, as in R1930 and R1950. The quantity
\[
                              \sum LQ-R_0
\]
is in \(E[p]\). Its \((\sigma_w-1)\)-difference equals the weighted sum of the original Kummer differences, by the preceding integral identity and the zero sums of the \(Q\)'s. Applying \(l^+\) makes this zero because the action on the target torsion is the reflection in (6). This argument does not assume that the added auxiliary residue degree is prime to \(p\).

The principal terms cancel by the original dual-edge permutation. A rational stable auxiliary line sends the source to its quotient with the transported old basis. Its dual and the scalar correction by the inverse auxiliary degree give the inverse, preserving (7). After the change of variables the two eigenline differences are opposite and the point term is independent of the new stable line. With the other auxiliary present, transport its lines and frame as well. For a fixed first stable line the second-line functional is independent of the chosen normalized row of division points. A row change by an augmentation-valued torsion list gives a coboundary killed by the transported second angular trace and \(l^+\). This follows from conjugation equivariance of \(\Phi_r\) and cyclicity of trace. The same opposite-eigenvalue cancellation therefore holds row by row, as in Section 5 of R1966.

Using the original center trace extraction of R1930, the finite-ring trace formula and Chebotarev now give the first-order vanishing for each matching \(h\) and every \(\gamma\in\mathcal C\). The scalar linear form is fixed on this coset, so the square-zero scalar representation is defined on its stabilizer. Inertia at \(q\) fixes both the component field and \(E[p]\). Inserting \(z_a\) of R1947 and subtracting \(a\) times the original vanishing gives the trace of the local operator, since \(\partial(a)\) can be chosen a unit. For genuine two auxiliaries use the corresponding operator of R1950 with the same single point coefficient.

For a nonmatching \(h\) the resulting trace is zero by permutation of the old components. Altogether, under the original bad-Selmer hypothesis,
\[
 \boxed{\quad
       \operatorname{tr}_{A,\mathcal H}
                     \bigl(R(h)\,l^+(B_n)\,P\bigr)=0
        \qquad(h\in H_N,\ \gamma\in\mathcal C).
       \quad}                                                    \tag{9}
\]
Here \(\mathcal H\) is the complete undeformed old module, and (9) is an unweighted all-component identity. It is proved separately for every contributing \(h\), before taking any Fourier projection. No identity for a nontrivial genus weight is used.

## 6. A single simple old type and a single line

Choose two characters \(\mu_1,\mu_2\) of \((\mathbf Z/N)^\times\) over \(k\) such that their ratio has exact conductor \(\ell^{e_\ell}\) at each \(\ell\mid N\), where
\[
                           (e_2,e_3,e_5)=(2,5,2).
\]
Define the character of the actual old cyclic stabilizer by
\[
                \mu(h)=\mu_1(h_{11})\mu_2(h_{22})\quad(h\in H_N),
 \qquad
          e_\mu=\frac1{|H_N|}
                  \sum_{h\in H_N}\mu(h)^{-1} R(h).
\]
The diagonal entries are read modulo \(N\). The factor at two is inflated from modulo four, which is allowed on the original level eight. All orders in this projection are prime to \(p\).

We claim
\[
                         \operatorname{Ind}_{H_N}^G\mu
                            \text{ is irreducible}.               \tag{10}
\]
It suffices to work modulo \(\ell^{e_\ell}\) for one prime. For an upper triangular subgroup over this local ring the nontrivial double cosets are represented by the Weyl exchange and the lower unipotents with lower entry \(\ell^t\), \(1\le t<e_\ell\). Indeed these describe the lines with unit second coordinate and the lines with first coordinate one and second coordinate of exact valuation \(t\), respectively. For the Weyl exchange the two diagonal characters are interchanged and their ratio is nontrivial.

For \(s=\left(\begin{smallmatrix}1&0\\\ell^t&1\end{smallmatrix}\right)\), take \(y=\ell^{e_\ell-t-1}\). Then
\[
        s^{-1}u(y)s=
        \begin{pmatrix}
         1+y\ell^t&y\\ -y\ell^{2t}&1-y\ell^t
        \end{pmatrix}
\]
is upper triangular modulo \(\ell^{e_\ell}\). Its character value is
\((\mu_1/\mu_2)(1+\ell^{e_\ell-1})\ne1\), whereas \(u(y)\) has value one. The inequality follows from exact local conductor, since the last unit subgroup is cyclic of order \(\ell\). Thus every nonidentity double coset contributes zero to the intertwining algebra. The induced module has one-dimensional endomorphism algebra and is semisimple in the given characteristic. This proves (10) locally, and the product and inflation prove it on \(G\).

By Frobenius reciprocity, in every simple representation of \(G\) the projector \(e_\mu\) has rank zero except on the unique simple representation in (10), where it has rank one. Both the undeformed Galois action and \(l^+(B_n)\) commute with \(H_N\). Equation (9) gives
\[
 \boxed{\quad
       \operatorname{tr}_{A,e_\mu\mathcal H}
                \bigl(l^+(B_n)P\bigr)=0
                                   \qquad(\gamma\in\mathcal C).
       \quad}                                                    \tag{11}
\]
This trace keeps the entire global multiplicity of that old simple representation. Its single old line has been extracted by the actual permitted family of old tests.

## 7. A nonzero one-auxiliary value survives on every allowed line

Take \(n=q\). The action of the simultaneous old sign \(-I\) on the retained module is \(-1\). On the full framed cover the old sign is identified via the elliptic automorphism \([-1]\) with the auxiliary sign. The retained auxiliary center is odd. We therefore use precisely the primitive characters with
\[
                              \mu(-I)=-1 .                       \tag{12}
\]
Such choices exist. A primitive ratio modulo four is odd, and the two odd old primes allow either parity of their primitive ratios by the tame characters. The sign of \(\mu_1\mu_2\) at \(-1\) is the sign of their ratio.

Consider a supersingular marked point \(y\) of \(X_0(N)\) and its lifts \(x\) with the full old basis. The \(H_N\)-orbit of the lifts has stabilizer exactly the simultaneous signs. Indeed the only possible extra automorphisms for \(q>3\) come from \(j=0\) or \(1728\). An order-three automorphism has no invariant line modulo two because \(X^2+X+1\) is irreducible there. An order-four automorphism has no invariant line modulo three because \(X^2+1\) is irreducible there. The old marking contains both required lines.

On these lifts R1947 gives the direct sum of the rank-two \(A\)-modules \(H_x\) of the discs. The stabilizer acts by the sign just calculated. Thus this entire orbit contributes a free rank-two \(A\)-summand to every \(e_\mu\mathcal H\) with (12). This follows by inducing the sign action from the stabilizer or directly by assigning one vector at a reference lift and transporting it with the \(\mu\) character. The inertia operator on the summand is multiplication by
\[
                       c_y=[(q+1)/p]Y(y^{(q)})\in V.
\]
In particular a nonzero \(l^+(c_y)\) makes the compressed operator invertible on that free summand.

It suffices that there be one nonzero \(c_y\). By R1966 the cubic deck operation on the source gives the other points with inertia coefficients \([\zeta_3^{\,qj}]c_y\), \(j=0,1,2\). The kernel of \(l^+\) is the negative line of the reflection \(\iota\). That line cannot be stable under \([\zeta_3]\). Otherwise its one-dimensional representation would identify \([\zeta_3]\) and \([\zeta_3]^{-1}\), because \(\iota\) conjugates these two operators and acts by a scalar on the line. Neither \(1\) nor \(-1\) is a root of \(X^2+X+1\) in the present characteristic. Thus some member of the cubic orbit has nonzero \(l^+\) value, for split and inert \(p\) alike.

Consequently any nonzero original one-auxiliary inertia value gives
\[
 \boxed{\qquad
              e_\mu l^+(C)e_\mu\ne0
               \quad\text{for every primitive }\mu
                         \text{ satisfying (12)} .
       \qquad}                                                   \tag{13}
\]
This is simultaneous nonvanishing on actual old simple-type lines. The arithmetic vanishing (11) under the bad hypothesis remains a statement about their global traces.

## 8. Arbitrarily many independent old marked summands

For every fixed positive integer \(L\), for all sufficiently large \(p\) there are infinitely many auxiliary primes \(q\) in the original progression, with \(p\parallel q+1\), for which the operator in (13) is invertible on a direct sum of \(L\) distinct marked-orbit summands. We give a construction to keep the auxiliary choice independent of any conjectural global trace nonvanishing.

Use for this purpose a different, fixed CM field
\[
                            F'=\mathbf Q(\sqrt{-119}).
\]
Its discriminant is one modulo eight, three and five. Thus all three old primes split. Take horizontal marked CM points of conductors \(11^j\) in this field. There are infinitely many distinct such points. In the union of their ring-class fields the torsion subgroup of \(E\) is finite. Indeed all these fields are unramified at three and five. Over a maximal unramified local field at either of those primes, the prime-to-residue-characteristic torsion on this additive-reduction curve injects into the finite geometric component group. The connected nonsingular part is additive and the formal part has no prime-to-residue-characteristic torsion. Using three for the prime-to-three torsion and five for the three-primary torsion gives a common bound. As \(Y\) is a nonconstant map of proper curves, only finitely many of the CM points can map to this finite group.

Choose \(L\) such points \(y_i\), with \(P_i=Y(y_i)\) nontorsion and with disjoint orbits under \(\iota\) and the cubic translation \(S_3\). These orbits are finite since \(\iota S_3\iota=S_3^{-1}\). All \(P_i\) are defined in a fixed ring-class field \(H'\) of sufficiently high \(11\)-power conductor. This field is Galois over \(\mathbf Q\), and is unramified at three. In particular it does not contain the CM field \(K=\mathbf Q(\sqrt{-3})\) of the target. For each \(i\) choose a sign \(\epsilon_i\) such that
\[
                       A_i=P_i+\epsilon_i\iota P_i
\]
is nontorsion. At least one sign works since the sum of the two alternatives is \(2P_i\). We have \(\iota A_i=\epsilon_i A_i\).

For sufficiently large \(p\), none of these fixed \(A_i\) is divisible by \(p\) in \(E(H')\), by finite generation. We recall why the residual representation on \(V_0=E[p]\) is irreducible over \(H'\) for these primes. At an unramified good \(p\), inertia is contained in the CM Cartan and belongs to \(G_{H'}\) since \(H'\) is fixed and unramified there. At a split ordinary prime its two characters are the cyclotomic character and one in the two CM directions. An element of \(G_{H'}\) nontrivial on \(K\) exchanges those directions. At an inert supersingular prime the Cartan inertia is transitive on the nonzero vectors. For the latter assertion, all nonzero \(p\)-torsion parameters on the height-two formal group have valuation \(1/(p^2-1)\) by the Newton polygon for \([p]\). Their ramification degrees over the maximal unramified field are therefore at least \(p^2-1\), and there are only \(p^2-1\) such points. This proves the required irreducibility. The whole CM normalizer has order prime to \(p\).

Put
\[
           H_1'=H'(E[p],\mu_{120}),\qquad
           H_2'=H_1'(\mu_{p^2}).
\]
The first extension over \(H'\) has degree prime to \(p\). The Kummer homomorphism of each \(A_i\) on \(G_{H_1'}\) is nonzero by restriction and corestriction. Its image is \(V_0\), by the preceding irreducibility and normality. The restriction to \(G_{H_2'}\) remains onto. Indeed the extra extension has degree at most \(p\), so the image cannot drop from order \(p^2\) to one. It is still \(G_{H'}\)-stable. In fact \(H_2'/H_1'\) has degree \(p\), since \(H'\) is unramified at \(p\), \(H_1'/H'\) has prime-to-\(p\) degree, and \(\mu_p\) is already in \(H_1'\).

Choose \(\nu\in G_{H_1'}\) having cyclotomic action \(1+p\bmod p^2\). We may vary it through its entire coset modulo \(G_{H_2'}\). Write \(k_i\) for the above Kummer homomorphisms. Each condition
\[
                        (1+\epsilon_i\iota)k_i(\nu)\ne0
\]
excludes exactly a proportion \(1/p\) in the finite joint image of this coset, since each individual restriction is onto and the indicated linear map has rank one. For \(p>L\) all conditions can be met at once. Independence of the different Kummer homomorphisms is unnecessary.

Take \(\sigma=\nu\iota\) and use Chebotarev in a finite normal extension containing all the fields and division points just used. Infinitely many \(q\) have a place with arithmetic Frobenius equal to this element in the finite quotient. They satisfy
\[
       q\equiv-1\bmod120,\quad
       q\equiv-1-p\bmod p^2,\quad
       q\text{ inert in both }F'\text{ and }K .
\]
Here \(K\subset\mathbf Q(E[p])\) and \(F'\subset H'\). The square \(\sigma^2\) fixes \(H'\) and \(V_0\). Its Kummer value on \(A_i\) is
\[
                     k_i(\sigma^2)
                          =(1+\epsilon_i\iota)k_i(\nu)\ne0 .
\]
This follows by writing \(\sigma^2=\nu(\iota\nu\iota)\) and using \(\iota A_i=\epsilon_i A_i\). At the chosen place the value reduces to
\[
                     -[(q+1)/p]\,\overline{A_i},
\]
since the square of the \(q\)-Frobenius of the target is \([-q]\). Consequently for each \(i\) either \(\overline{P_i}\) or \(\overline{\iota P_i}\) has nonzero \([(q+1)/p]\)-multiple. The reductions of the CM sources are supersingular because \(q\) is inert in \(F'\). Their squares under Frobenius are themselves, since \(\sigma^2\) fixes \(H'\). Taking the Frobenius-conjugate source if needed gives the required form of \(c_y\). The cubic argument of Section 7 then gives a nonzero \(l^+\) coefficient for that orbit.

The chosen finitely many distinct geometric sources remain disjoint across the selected orbits after excluding finitely many reduction primes. Hence, simultaneously for every \(\mu\) in (12), the operator \(e_\mu l^+(C)e_\mu\) is invertible on a free direct summand of rank \(2L\) over \(A\). The lower bound is for the actual old projection before any projection to a global Galois block.

## 9. Removing the old cyclotomic restrictions except the quadratic one at five

There is a useful enlargement of (11). Put
\[
        L_*=\mathbf Q(E[p],\sqrt5),\qquad \Gamma_*=G_{L_*}
\]
and take any \(\gamma_0\) in (6). Then (9) and (11) hold throughout the larger coset
\[
                           \gamma_0\Gamma_* .                   \tag{14}
\]
Indeed the action on \(V\) is unchanged. It fixes the action on \(\mu_3\), since an element fixing \(E[p]\) cannot exchange the distinct target endomorphisms \([\zeta_3]\) and \([\zeta_3]^2\). The determinant remains a nonsquare at both three and five. The split horizontal proof at these places and the nonzero trace modulo five therefore still hold, with no need to fix their higher cyclotomic coordinates.

We give the full old-two verification, which now allows arbitrary two-part of the determinant and of the old conductor. This step extends the preceding inert calculation, which by itself concerned conductor exactly divisible by two.

For the ordinary field \(F\), take \(B=F\otimes\mathbf Q_2\) and its maximal order \(\mathcal O\). A lattice vertex of depth \(d\) is a translate of the class of
\(\mathcal O_d=\mathbf Z_2+2^d\mathcal O\) under \(B^\times/\mathbf Q_2^\times\). To verify this description, rescale the lattice so that its maximal-order saturation is \(\mathcal O\). It contains a unit, also in the split case by reducing its two projections modulo two. Rescale by that unit to include \(1\). The quotient by \(\mathbf Z_2\) is then a sublattice of the free rank-one module \(\mathcal O/\mathbf Z_2\), which gives the displayed order. The stabilizer is \(K_d=\mathcal O_d^\times/\mathbf Z_2^\times\). These stabilizers are nested.

At positive depth there is one edge to depth \(d-1\) and two to depth \(d+1\). For instance use the basis \(1,2^d\omega\) of the indicated order. The neighbor with basis \(2,2^d\omega\) is homothetic to \(\mathcal O_{d-1}\), and each of the two others has a unit generator \(1+u2^d\omega\), with \(u\bmod2\), giving depth \(d+1\). At depth zero there are two, zero or one horizontal edges according as \(B\) is split, inert or ramified. These correspond to the ideal lines in \(\mathcal O/2\mathcal O\). All other neighbors have depth one and form one orbit of \(K_0\). In particular there are two such neighbors in the ramified case. For \(d\ge1\), the group \(K_d/K_{d+1}\) has order two and is transitive on the two children.

Let the marked length-two path have endpoint depths \(d,d'\). Its torus stabilizer is \(K_{\max(d,d')}\), since it suffices to preserve both ends. It therefore uses exactly the marked-order conductor with this local exponent. The old marked point orbits are the corresponding ideal class orbits. More explicitly, start with a fixed path at every old prime, transport by finite CM ideles and divide by the global scalars in \(F^\times\) and the local units preserving the chain. The resulting quotient is the class group of the marked order because the local stabilizers are precisely the indicated order units. Any separate local path orbit is treated on its own. The element \(\pi\) belongs to the marked order by (7), independently of these depths.

If \(d=d'\), write the two endpoint vertices as \(\alpha[\mathcal O_d]\) and \(\beta[\mathcal O_d]\). Conjugation on \(B^\times/\mathbf Q_2^\times\) is inversion. Conjugation followed by exchange of the endpoints gives the same ordered pair after multiplication by \((\alpha\beta)^{-1}\) on the original pair. It therefore preserves its local torus orbit. This proves the Fricke–Artin relation (1) on each such complete packet, exactly as at depth one. The argument at the other places is unchanged. In particular the split horizontal old markings at three and five are preserved by Fricke combined with conjugation.

For unequal endpoint depths suppose first that \(d>d'\). If \(d\ge2\), the depth sequence must be \(d,d-1,d-2\), since the other continuation from the middle vertex goes back to depth \(d\). The old class kernel reducing the conductor by two is \(K_{d-1}/K_d\). It fixes the rest of the path and supplies the complete two-element fiber of possible initial edges. Newness makes that norm zero. If \(d=1\), the sequence is \(1,0,0\). In the split case the unique nonhorizontal initial choice is the negative of the other, horizontal, choice under \(Y\), and the class degree at two is one. In the ramified case the core consists of a single edge. The two nonhorizontal choices are the entire initial fiber, and their norm is zero. The inert case has no horizontal edge. For \(d'<d\) these exhaust the possibilities. For \(d'>d\) apply the same argument at the terminal fiber. Exact newness commutes with the transported prime-to-two auxiliary quotients, and the old and auxiliary norm kernels come from disjoint local factors. Thus the zero norms kill the complete logarithm moments as well, using compatible origins, just as in R1960.

For the equal-depth packets the rest of Sections 2 and 3 applies over the actual marked ring-class field with this possibly larger two-part. Only the auxiliary kernel is used for descent. At two the base local field is now split or quadratic, and the finite list of these local fields gives \(H^1(F_v,V)=0\) for all sufficiently large \(p\) uniformly. This follows from local duality and the fact that the torsion of a fixed elliptic curve over a fixed local field is finite. The fresh-prime argument still has three split, so \(F\ne K\), and the two exceptional unit fields are excluded by splitting at three and five. Thus no new global sign or class-number restriction is introduced. The previous basis transport and Kummer cancellation apply to every marked orbit. This proves (14), with at most the fixed finite local exception just specified.

In particular, with \(P_0=\sigma(\gamma_0^{-1})\), the bad-Selmer hypothesis gives
\[
        \operatorname{tr}_{A,e_\mu\mathcal H}
             \bigl(l^+(B_n)P_0\sigma(\eta)\bigr)=0
                    \qquad(\eta\in\Gamma_*) .                  \tag{15}
\]
The enlargement of the testing group will matter for distinguishing global representations that become twists after adjoining all old roots of unity.

## 10. The remaining distinction

For each such \(q\), (11) under the bad hypothesis and (13) concern the same old multiplicity space and the same reflection coordinate. The old projection is a single line in a single old simple representation, and the coefficient center has not been forgotten. Several distinct global residual Hecke systems can nevertheless occur in this space. The operator can in principle carry one of their summands to a different one. Neither the size of the invertible marked subspace nor the old representation calculation proves a nonzero diagonal on a global Galois component. That further assertion, or another source of arithmetic nonvanishing, is still required for the infinite-prime conclusion.
