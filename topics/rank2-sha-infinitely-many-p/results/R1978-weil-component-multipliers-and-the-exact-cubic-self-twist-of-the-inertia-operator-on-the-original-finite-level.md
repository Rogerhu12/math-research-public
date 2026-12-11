# R1978 — Weil component multipliers and the exact cubic self-twist of the inertia operator on the original finite level

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-weil-component-multipliers-and-the-exact-cubic-self-twist-of-the-inertia-operator-on-the-original-finite-level.md)。以下保留全部证明正文。

# Weil component multipliers and the exact cubic self-twist of the inertia operator on the original finite level

Use all Weil pairing components at the old level
\[
 M_0=96N=2^7 3^6 5^2,\qquad N=24300,\qquad p>11 .
\]
Write \(\mathcal H=\bigoplus_d\mathcal H_d\) for the undeformed first cohomology in R1947, or its genuine two-auxiliary version in R1950. The index \(d\) runs over \(\mathcal D=(\mathbf Z/M_0)^\times\). The coefficient center \(A\) is retained. Extend the residue field if needed to split the finite old groups of characters. Their orders are prime to \(p\).

Put
\[
 B_n=C\quad (n=q),\qquad
 B_n=\mathcal M_r\quad(n=qr),
\]
using the inertia operator at \(q\) in both cases. Thus \(B_q\) has vector value \([(q+1)/p]Y(x^{(q)})\) on the supersingular disc at \(x\). For \(B_{qr}\) the value at \(x\) uses the single list of points \([(q+1)/p]Y_W(x^{(q)})\) and the one linear map \(\Phi_r\) of R1950. In particular \(B_n\) has just one \(V=E[p]\otimes k\) coefficient. All trace formulas below are \(A\otimes V\)-valued. They concern the actual inertia insertion, without any higher-order Kummer lift.

For \(\xi\in\widehat{\mathcal D}\), let \(F_\xi\) multiply the summand \(\mathcal H_d\) by \(\xi(d)\). Write
\[
        \chi=\chi_{-3},\qquad
        J=2[\zeta_3]+1=[\sqrt{-3}],\qquad J^2=-3
\]
on \(V\). Fix the reference for the ordered Weil pairing so the complex basis \((1,z)\) has component one. This fixes the sign of the cubic generator. Reversing that reference at three reverses the sign of \(J F_\chi\) in the formulas.

The following calculations answer two different questions.

* A component multiplier really can connect distinct systems for the natural Hecke operators on the whole old curve.
* In the original single-component tests of R1966 and R1968, only the trivial multiplier and \(\chi\) can contribute. The \(\chi\) trace is an explicit linear combination of unweighted traces on the same finite level. Its potentially visible cross-twist block is equivalent to a diagonal block after a specified old projection.

The result does not prove that any such global diagonal block is nonzero.

## 1. Natural Hecke operators and the compensated ones

Let \(L\) be any homogeneous operator taking component \(d\) to component \(ad\). Directly from the definition,
\[
                    F_\xi L=\xi(a)L F_\xi.                    \tag{1}
\]
For instance, transport of an old ordered basis by a degree-\(\ell\) isogeny multiplies its Weil pairing exponent by \(\ell\). In the convention in which the natural Hecke operator sends \(d\) to \(\ell d\), one has
\[
                T_\ell F_\xi=\xi(\ell)^{-1}F_\xi T_\ell .
\]
Using the transpose correspondence reverses the exponent. The same convention rule applies to the natural Galois action. Thus \(F_\xi\) permutes global Hecke systems by Dirichlet twist, with inverse according to the convention. In particular the quadratic twist \(\chi\) is independent of that choice.

A Hecke correspondence followed by a basis change restoring the determinant acts on a fixed component. Such a compensated correspondence commutes with every \(F_\xi\). It cannot by itself separate the natural systems differing by the twists in (1). A single component projector commutes with these compensated operators, and generally fails to commute with the original natural ones.

The \(F_\xi\) span all component projectors by finite Fourier inversion. The operator \(B_n\) preserves each component and commutes with all \(F_\xi\). The natural Hecke operators used here are away from \(M_0pqr\), with \(r\) omitted in the one-auxiliary case. They commute with old basis changes and with the undeformed Galois action. We do not assume that they commute with \(B_n\).

## 2. The old group and the actual weighted tests

For an old matrix \(g\), let \(R(g)=u_g^*\), where \(u_g\) acts on an ordered basis on the right by \(e\mapsto eg\). Thus \(R(g)R(h)=R(gh)\). Put
\[
 H_N=\{h\in\mathrm{GL}_2(\mathbf Z/M_0): h_{21}=0\bmod N\},
 \qquad D=\operatorname{diag}(a,b),\qquad T_t=u(t)D ,
\]
where \(u(t)\) is upper unipotent. The old matrices in \(H_N\) preserve both the original cyclic subgroup and its transports through the auxiliary isogenies. Hence \(B_n\) commutes with \(R(H_N)\), by the point formulas and the equivariance of the remaining line operator in the two-auxiliary case.

Use either of the following original ranges.

* In R1966, the difference valuations of \(a-b\) at \(2,3,5\) are \((3,1,0)\), and \(4\mid t\).
* In Section 6 of R1968 they are \((1,1,0)\), and \(t\) is unrestricted.

The diagonal and Galois factors must be matched so that the total operator in the original trace preserves the components, just as in those references. We write \(\tau\) for the actual undeformed Galois operator in that convention. With geometric Frobenius on cohomology one uses the corresponding inverse of arithmetic Frobenius. Nothing below changes the matched product \(R(T_t^{-1})\tau\).

For an operator \(P\) commuting with old basis changes put
\[
 {\cal T}_\xi(t;P)=
        \operatorname{tr}_{\mathcal H}
           \bigl(F_\xi B_n R(T_t^{-1})P\bigr).                 \tag{2}
\]
The original arithmetic consequence uses \(P=\tau\). Under its bad-Selmer hypothesis the true trace vanishes individually on every component, after the common-inertia insertion of R1947. Thus (2) vanishes for every \(\xi\) in that application. The two-auxiliary application retains the genuine negative two-factor comparison of R1950 and R1966. Algebraic formulas with a more general \(P\) below do not grant any new arithmetic vanishing for that \(P\).

For \(h\in Z_{H_N}(T_t)\), conjugate (2) by \(R(h)\). Every factor other than \(F_\xi\) commutes with \(R(h)\). Equation (1) therefore gives the necessary condition
\[
         {\cal T}_\xi(t;P)\ne0
              \quad\Longrightarrow\quad
         \xi|_{\det Z_{H_N}(T_t)}=1.                            \tag{3}
\]
The centralizer calculation in R1966 applies in both ranges. Explicitly, for \(h=\left(\begin{smallmatrix}x&y\\z&w\end{smallmatrix}\right)\) the equations are
\[
        tbz=0,\qquad(a-b)z=0,\qquad(a-b)y=tb(x-w).
\]
The determinant must be a square modulo
\(\ell^{\max(0,v_\ell(a-b)-v_\ell(t))}\) at each old prime. Conversely every such unit occurs by taking \(z=0\), choosing \(xw\) with \(x\equiv w\) to the indicated precision, and solving for \(y\). The depth at two is at most one in both ranges. At five it is zero. At three it is one precisely when \(3\nmid t\). Thus
\[
 \det Z_{H_N}(T_t)=
 \begin{cases}
   \mathcal D,&3\mid t,\\
   \ker\chi,&3\nmid t .
 \end{cases}                                                    \tag{4}
\]
Only \(1\) and \(\chi\) remain possible, and the latter gives zero when \(3\mid t\). The conclusion applies to Fourier combinations of the allowed \(t\)'s as well. In particular placing a \(U\)-character projection on either side of \(F_\xi\) makes no difference, since \(U\) preserves every component.

## 3. An exact projection inside the original finite level

We work at the old prime three. All matrices in the remainder of this section are the identity away from three unless specified otherwise. Write \(m=6\), \(K_m=1+3^m\operatorname{Mat}_2(\mathbf Z_3)\), and
\[
 \Delta=\{\operatorname{diag}(v,v^{-1}):v\equiv1\bmod3^{m-1}\},
 \qquad
 L=\langle K_m,\ u(3^{m-2}\mathbf Z_3),\ \Delta\rangle .
\]
Let \(\mathcal H^L\) mean the invariants under the finite quotient \(L/K_m\) inside the given module. Denote their projector by \(e_L\). This is a direct summand because the quotient is a three-group. Its determinant is one modulo \(3^m\), so \(e_L\) preserves every component.

Every \(T_t\) normalizes \(L\). So do the diagonal units used in the centralizer calculation. The restricted trace on \(\mathcal H^L\) is denoted by \({\cal T}_\xi^L(t;P)\).

We claim the exact equality on the original finite level
\[
                  {\cal T}_\chi(t;P)={\cal T}_\chi^L(t;P).
                                                                    \tag{5}
\]
First suppose \(3\nmid t\). Conjugation by upper unipotents changes \(t\) by the ideal \((1-a/b)\mathbf Z_3=3\mathbf Z_3\). It does not change the trace in (2), since these conjugating matrices have determinant one and preserve the original marking. In particular the trace is unchanged upon inserting any \(R(u(3^{m-2}s))\) next to the old factor.

Next let \(h=\left(\begin{smallmatrix}1&0\\z&1\end{smallmatrix}\right)\) with \(z\in3^{m-1}\mathbf Z_3\). This lies in the old group \(H_N\), since \(v_3(N)=5=m-1\). Modulo \(3^m\),
\[
 h^{-1}T_t h =
 \begin{pmatrix}
 a+tbz & tb\\
 0 & b-tbz
 \end{pmatrix}
       =u(t')D\delta,\qquad
 \delta=\operatorname{diag}(v,v^{-1}),\qquad
 v=1+(tb/a)z.
\]
Here the omitted lower-left entry is \((b-a)z-tbz^2\), divisible by \(3^m\), and \(t'\equiv t\bmod3^{m-1}\). Since \(t\) is a unit, \(\delta\) runs over \(\Delta\bmod K_m\). The new diagonal difference still has valuation one, so upper-unipotent conjugation restores \(t\) exactly modulo \(3^m\) for each \(\delta\). This also permits the upper-unipotent insertions already discussed at the modified diagonal.

The two subgroups generating \(L/K_m\) commute modulo \(K_m\). Averaging the unchanged trace over them inserts \(e_L\). The same conclusion for the inverse matrix in (2) follows by taking the inverse of each conjugate and using normalization of \(L\) by \(T_t\). This proves (5) when \(3\nmid t\).

If \(3\mid t\), both sides of (5) vanish. On the full space this is (4). On \(\mathcal H^L\), the same upper-unipotent conjugation takes \(T_t\) to a matrix diagonal at three. A diagonal matrix of determinant \(-1\) at three centralizes that new matrix and normalizes \(L\). Equation (1) changes the sign of the trace. This proves (5) in all cases.

In particular no passage from a trace on a deeper covering space back to an unprojected original trace has been assumed.

## 4. The old rational isogeny on that projection

Put \(s=u(1/3)\) at three and the identity at all other primes. It normalizes \(L\). To check this, the matrices of \(L\) have the form
\[
 h_{21}\equiv0\bmod3^m,\quad
 h_{12}\equiv0\bmod3^{m-2},\quad
 h_{11}\equiv h_{22}\equiv1\bmod3^{m-1},\quad
 \det h\equiv1\bmod3^m .
\]
These conditions characterize \(L\) by reduction modulo \(K_m\). Conjugating by either \(u(1/3)\) or \(u(-1/3)\) preserves them. The new diagonal errors from the lower-left entry are divisible by \(3^{m-1}\). The new upper-right errors from the diagonal difference and the lower-left entry are divisible by \(3^{m-2}\).

Here is the actual isogeny giving this operation. Use a lift of the old basis to a Tate basis \(\alpha_3=(e_1,e_2)\). Quotient the source elliptic curve by the order-nine subgroup generated by
\[
                             e_2/3+e_1/9 .
\]
The fractions denote classes in the rational Tate module modulo the integral lattice. Let \(\phi\) be the quotient isogeny. The new Tate basis at three is
\[
                  (\phi/3)\alpha_3 u(1/3).
\]
It is integral and is a basis, since the new lattice before applying \(\phi\) is generated by \(e_1/3\) and \(e_2/3+e_1/9\). It contains the previous lattice with cyclic quotient of order nine. At every other level prime take \((\phi/3)\alpha_\ell\). These transformations have Weil multiplier one, using \(\deg\phi=9\). In particular they preserve the original component. At the auxiliary primes they are actual invertible changes of the transported frames and lines.

The rule depends only on the class of the basis modulo \(L\), by the normalization just proved. The analogous construction with \(-1/3\) is inverse. Indeed the rational Tate-lattice operation is multiplication by the inverse matrix at three and by the identity elsewhere. The composite degree-nine isogenies, with the indicated divisions by three, identify the returned curve and basis by the canonical scalar identification for the dual isogeny. This proves the assertion on the level quotient, without asserting that \(s\) normalizes \(K_m\).

Write \(S\) for the resulting pullback on \(\mathcal H^L\). The construction is rational over \(\mathbf Q\), commutes with the undeformed Galois action, and commutes with the natural external Hecke operators. For the latter assertion use coprime isogeny squares with the displayed cyclic subgroup and the transported auxiliary frames. At \(q\) it is a prime-to-\(q\) isogeny, so it identifies the supersingular deformation data and their ordered auxiliary frames. Equivalently the same construction defines a morphism of the full auxiliary-level covers by transporting the \(q\) and \(r\) frames. It is equivariant for their right basis changes and descends through the retained column projectors. The equalities on compactly supported cohomology therefore keep the actual center \(A\).

In these conventions
\[
                 S^3=R(u(1)),\qquad
                 S R(u(y))=R(u(y)) S                             \tag{6}
\]
at three. The equivalence between cohomology on the level quotient and the invariant summand uses only the finite group \(L/K_m\), of order a power of three.

## 5. The cubic point formula on the full ordered components

For the standard complex basis \((1,z)\) the quotient lattice in Section 4 becomes, after multiplication by three, the lattice generated by \(1,z+1/3\). The transported old cyclic subgroup is the one in R1966. The operation on its \(X_0(N)\) marking is therefore the cubic deck map \(S_3\) of that note.

More generally a change \(h=\left(\begin{smallmatrix}a'&b'\\c'&d'\end{smallmatrix}\right)\) of adapted basis at three belongs to \(H_N\). For \(j=\pm1\),
\[
           u(-j/3)h\,u(1/3)\in H_N
             \quad\Longleftrightarrow\quad
                       a'\equiv j d'\pmod3.
\]
Indeed its lower-left entry remains \(c'\), and its upper-right integrality is the indicated congruence since \(3^5\mid c'\). The congruence says \(j\equiv\det h\bmod3\). Thus on a source of component \(d\) the operation on the marked point is \(S_3^{\chi(d)}\). Here an adapted reference basis can be chosen with the same original cyclic marking and standard Weil pairing. The full old change from it to the given basis lies in \(H_N\). At the other old primes the prime-to-three part of the isogeny transports the same old subgroup. This verifies the formula for every marked source.

R1966 proves the exact point identity \(Y S_3=[\zeta_3]Y\), including the constant at the cusp. In the inertia formula at \(q\), the relative Frobenius changes the old Weil pairing exponent by \(q\). A further quotient by an \(r\)-line changes it by the additional factor \(r\). For the first operation this uses the transport of the basis by the relative Frobenius, even on a supersingular disc. The transported \(r\) lines are permuted compatibly with \(\Phi_r\). Therefore the point multiplier in either inertia operator at a source of component \(d\) is
\[
                       [\zeta_3^{\,\chi(n)\chi(d)}].
\]
This is a pointwise formula on the actual quotient markings. It follows equally from the auxiliary-degree transformation of R1966. The cubic relation is defined over the component field and specializes at these good primes. The rational ordered construction of Section 4 accounts for the change of the cubic generator between the two determinant classes.

For pullback on cohomology the resulting identity is
\[
 \boxed{\qquad
             S B_n S^{-1}
                     =\tfrac12(-1+\chi(n)J F_\chi) B_n
             \quad\text{on }\mathcal H^L .\qquad}                \tag{7}
\]
In particular replacing \(S\) by \(S^{-1}\) changes the sign of the \(J F_\chi\) term. The relation \(J^2=-3\) holds on the original \(V\). It requires no split assumption on \(p\).

## 6. The full weighted trace in terms of the original unweighted traces

Now suppose \(P\) also commutes with \(S\) on \(\mathcal H^L\). This includes the undeformed Galois factor and products of it with natural external Hecke operators. Define \(t_0\) to be zero at the other old primes and
\[
                           t_0=(1-a/b)/3
\]
at three. Choose lifts of the diagonal units to \(\mathbf Z_3^\times\). Changing lifts changes \(t_0\) by a multiple of \(3^{m-1}\), which is immaterial on \(\mathcal H^L\). In particular \(t_0\) is a unit at three. The conjugation rule is
\[
        S^{-1} R(T_t^{-1}) S=R(T_{t-t_0}^{-1})
                                       \quad\text{on }\mathcal H^L.
\]
Using cyclicity of the trace in (7) and then (5) gives
\[
 \boxed{\quad
       \chi(n)J\,{\cal T}_\chi(t;P)
          =2{\cal T}_1^L(t-t_0;P)+{\cal T}_1^L(t;P).
       \quad}                                                    \tag{8}
\]
Every term on the right is a finite average of unweighted traces on the original level. Indeed the projector \(e_L\) averages only over \(u(3^4\mathbf Z_3)\) and \(\Delta\). Multiplying an admissible old factor by these elements leaves the prescribed old ranges unchanged. The diagonal valuation at three remains one, the determinant is unchanged, and none of the old data at two or five changes. The same is true of the shift by \(t_0\).

The trace identities of R1966 and R1968 with \(P=\tau\) therefore already supply the entire right side from the original unweighted family. Inserting the \(\chi\) component multiplier brings no additional arithmetic condition in these ranges.

For clarity, there is a character version. Let \(\alpha\) be a character of the old upper-unipotent subgroup at three that is fixed by the diagonal in the trace. The difference valuation one makes these exactly the three characters factoring through \(\mathbf F_3\). Use the convention \(R(u(y))v=\alpha(y)v\), and keep any permitted old factor at two and five in the trace. Fourier projection in the three-coordinate of \(t\) yields
\[
 \chi(n)J\,\operatorname{tr}_{\mathcal H_\alpha}
         (F_\chi B_n R(D^{-1})P)
   =(2\alpha(t_0)+1)
        \operatorname{tr}_{(\mathcal H^L)_\alpha}
         (B_n R(D^{-1})P).                                     \tag{9}
\]
Commuting old factors away from three can be included on both sides. For the trivial \(\alpha\), the left side is zero by a diagonal old change with determinant \(-1\) at three. Hence the projected unweighted trace on the right is itself zero. For the two primitive characters the factor \(2\alpha(t_0)+1\) has square \(-3\), so it is a unit. No division by a \(p\)-divisible old projection degree is involved.

## 7. What this proves about cross-twist blocks

On \(\mathcal H^L\), let \(e_\lambda\) be a primary projector of the natural undeformed external Hecke algebra. One may pass to a splitting field to state this on residue systems. The algebra is finite dimensional on the given module, and the argument works with any of its actual primary idempotents. Write \(\lambda^\chi\) for the twisted system, so
\[
             F_\chi e_\lambda F_\chi^{-1}=e_{\lambda^\chi}.
\]
All these projectors commute with \(S\). Project (7) on both sides by \(e_\lambda\). With \(D_\lambda=e_\lambda B_n e_\lambda\) one obtains
\[
 \boxed{\quad
    \chi(n)J F_\chi e_{\lambda^\chi}B_n e_\lambda
                       =2S D_\lambda S^{-1}+D_\lambda.
       \quad}                                                    \tag{10}
\]
This is an operator identity, even for distinct residual systems. By (6) and the fact that \(B_n\) commutes with upper-unipotent old changes, \((\operatorname{Ad}S)^3D_\lambda=D_\lambda\). On that subspace the map \(1+2\operatorname{Ad}S\) has inverse
\[
                 (1-2\operatorname{Ad}S+4(\operatorname{Ad}S)^2)/9 .
\]
Both \(F_\chi\) and \(J\) are invertible. Consequently
\[
 e_{\lambda^\chi}B_n e_\lambda\ne0
                 \quad\Longleftrightarrow\quad
                   e_\lambda B_n e_\lambda\ne0
                           \quad\text{on }\mathcal H^L .          \tag{11}
\]
The same proof applies to projectors commuting with \(S\) and exchanged by \(F_\chi\) in any other actual decomposition with these properties.

Equation (11) is specific to the indicated projection. It is not a claim about every unprojected block on \(\mathcal H\). Equation (5) accounts exactly for the portion visible to the original \(\chi\)-weighted traces. Nor does the extension of (8) to \(P=\tau e_\lambda\) assert that the arithmetic vanishing theorem already applies with \(e_\lambda\) inserted. Obtaining such an insertion from Galois density requires its own isolation and multiplicity hypotheses as in R1953.

The natural and compensated Hecke actions therefore have distinct functions. The natural action permits a genuine cross-twist projection. The old cubic operation identifies that possible projection with a diagonal one in precisely the old part seen by the extra weighted trace. No assertion here forces a nonzero global diagonal, excludes different non-twist-related cross blocks, or proves the required infinite-prime conclusion.
