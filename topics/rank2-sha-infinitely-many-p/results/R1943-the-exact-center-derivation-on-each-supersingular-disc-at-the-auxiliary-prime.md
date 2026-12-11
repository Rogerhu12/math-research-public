# R1943 — The exact center derivation on each supersingular disc at the auxiliary prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-center-derivation-on-each-supersingular-disc-at-the-auxiliary-prime.md)。以下保留全部证明正文。

# The exact center derivation on each supersingular disc at the auxiliary prime

Use the fixed study prime $p>11$, the auxiliary prime $q\equiv-1\bmod120p$ with $p\parallel q+1$, and the old full level $M=24N$ of [the ordinary-only trace](../notes/2026-12-11-an-ordinary-only-trace-on-an-open-galois-subgroup-and-the-multiplicity-trace-class.md). In this note the residue characteristic is the auxiliary prime $q$, distinct from the coefficient prime $p$. Let
$$
       V=E[p]\otimes_{\mathbf F_p}k,\qquad
       A=(e_-k[\mathbf F_{q^2}^{\times}])^{F_T},\qquad
       P=e_*k[\mathrm{GL}_2(\mathbf F_q)]e_\psi\simeq A^{q-1}.
$$
We keep the derivation $\partial=\partial_{\xi_*}$ constructed in [the center trace](../notes/2026-12-11-the-center-valued-ramified-trace-and-simultaneous-nonvanishing-on-every-local-residue-field.md), with $\xi_*$ of trace zero. On the center its Brauer description is
$$
                       \partial a=2e_-[\xi_*]\nabla a,
                  \qquad \nabla[t]=\ell(t)[t].
$$
On the chosen matrix units it is zero.

Fix a geometric supersingular marked point $x$ in characteristic $q$ and let $x^{(q)}$ be its relative Frobenius quotient with transported old marking. Define
$$
                    c_x=[(q+1)/p]\,Y(x^{(q)})\in E[p].
                                                                    \tag{1}
$$
This is well defined. A supersingular model can be chosen over $\mathbf F_{q^2}$ with square Frobenius $-q$, and its cyclic old markings are defined there since the square Frobenius is scalar. Hence $Y(x^{(q)})\in E(\mathbf F_{q^2})$. For the target curve $E$ the square Frobenius is also $-q$, so this group is killed by $q+1$. A full old basis need not be rational over $\mathbf F_{q^2}$; it is not needed for this assertion.

Put $A_V=A\oplus(A\otimes_k V)$ with square-zero second summand. The restriction of the full-vector angular deformation to the generic formal neighborhood of $x$ is the base change of the undeformed representation under
$$
                 \boxed{\quad
                    \alpha_x:A\longrightarrow A_V,\qquad
                               a\longmapsto a-\partial a\otimes c_x .
                        \quad}                                    \tag{2}
$$
In particular the exact coefficient is the full vector (1), with no projection to a Frobenius eigenspace and no division by $q+1$.

If a linear coordinate $l:V\to k$ satisfies $l(c_x)\ne0$, this local deformation is nontrivial as an $A$ linear self-extension, and its reduction at every maximal ideal of $A$ is nontrivial as a self-extension of the corresponding simple local representation. Nevertheless the deformation becomes a split self-extension after forgetting $A$ and retaining its whole underlying $k$ space. We give the explicit splitting below. Thus nontriviality of this local center motion cannot be tested by its image under the ordinary $k$ linear Abel–Jacobi construction of R1937.

## 1. Formal deformation and common reduction of all quotients

Let $R_0$ be the universal deformation ring of the height-two formal group of $x$ over the completed maximal unramified extension of $\mathbf Z_q$. Its residue field is algebraically closed. The prime-to-$q$ full old marking extends uniquely through this deformation. Let $R_1$ be the ring with a full Drinfeld $q$ level structure. Both are complete local rings, $R_1$ is regular and finite flat over $R_0$, and their fraction fields have Galois group
$$
                        G=\mathrm{GL}_2(\mathbf F_q).
$$
These are the level-one deformation properties recorded in [Strauch, *Galois actions on torsion points of universal one-dimensional formal modules*, Section 3, especially (3.2)](https://arxiv.org/pdf/0709.3542). The elliptic deformation and the formal deformation agree here, with the prime-to-$q$ marking fixed.

For each reference line $U$ the finite flat subgroup defined by that part of the Drinfeld structure has a quotient elliptic curve over $R_1$. It specializes to the relative Frobenius quotient of $x$. Indeed a supersingular elliptic curve in characteristic $q$ has one subgroup scheme of order $q$, namely its Frobenius kernel. Every subgroup in the special fiber is this subgroup. Thus the points
$$
                         Y_U\in E(R_1)
$$
all have the same reduction $y=Y(x^{(q)})$. They satisfy the exact identity $\sum_UY_U=0$ by the Hecke relation with $a_q(E)=0$ and cuspidal normalization. The group $G$ permutes these points in the same way as the lines.

Since $p\ne q$ and the target has good reduction, multiplication by $p$ on its abelian scheme is finite étale. Choose one residue point $Q$ with $pQ=y$. The strict Henselian property gives, for every $U$, a unique division point
$$
                          Q_U^0\in E(R_1),\qquad
                       pQ_U^0=Y_U,\qquad \overline{Q_U^0}=Q.
$$
This also follows from multiplication by $p$ being an isomorphism on the formal group at the origin. Every element of $G$ acts trivially on the residue field. Uniqueness therefore gives $gQ_U^0=Q_{gU}^0$ exactly.

The sum of these division points is a constant $p$ torsion section. Its reduction is $(q+1)Q=[(q+1)/p]y$. Since reduction identifies the $p$ torsion sections with the residue $p$ torsion, we have
$$
                              \sum_UQ_U^0=c_x .                    \tag{3}
$$
In particular these natural, equally reduced division points usually do not satisfy the sum-zero normalization. This is the source of (2).

## 2. Exact cocycle and base change

Fix a reference line $U_0$ and set
$$
                         Q_U=Q_U^0-c_x\,\mathbf1_{U=U_0}.
$$
They now have sum zero. Use the indexing convention of R1930, so the Kummer difference for $U$ is put at position $gU$. Formula (3) gives, as a vector on the line set,
$$
                          \kappa(g)=c_x(e_{U_0}-ge_{U_0}).
                                                                    \tag{4}
$$
The cocycle factors through $G$ on this generic formal neighborhood, because all the chosen division points lie over $R_1$.

The angular map $\Phi$ is defined on sum-zero lists by
$$
                       \Phi(v)=\sum_Uv_U R_{\xi_*}(U,U_0).
$$
With vector coefficients it is applied in each coordinate. Therefore (4) yields
$$
                \Phi(\kappa(g))
                     =-R_{\xi_*}(gU_0,U_0)\otimes c_x.
$$
By the defining derivation identity,
$$
                     \partial([g])=
                             R_{\xi_*}(gU_0,U_0)[g].
$$
In the matrix presentation over $A$, the deformed action is consequently
$$
                     \rho_V(g)=\rho(g)-\partial(\rho(g))\otimes c_x.
                                                                    \tag{5}
$$
The matrix derivation here is entry by entry. This is exactly (2). The displayed map is a ring homomorphism because $\partial$ is a derivation and the added ideal is square-zero. It is a flat coefficient change: after extending it to $A_V$ while fixing the square-zero ideal, its inverse changes the minus sign to a plus sign.

The same formula commutes with any functorial derived cohomology of this restricted local system for which coefficient base change holds. It does not assert a decomposition of the global modular-curve cohomology into these formal neighborhoods.

## 3. Nontriviality over the center and splitting over the coefficient field

Take a coordinate $l$ and put $c=l(c_x)$. If $c=0$, (5) is the undeformed representation. If $c\ne0$, it cannot be conjugate to the undeformed representation by an $A[\epsilon]/\epsilon^2$ matrix congruent to one: on a central element $a$ in the retained group algebra the difference is $-c\,\partial(a)$, whereas a matrix commutator has zero action on a scalar matrix. The derivation of the center is nonzero on every local factor. Indeed each such factor is $k[S]$ for the cyclic Sylow group $S$ of order $p$, and after choosing one character of the prime-to-$p$ part it is a nonzero scalar multiple of the Euler derivation $\nabla$.

At any maximal ideal the class is the negative of $c$ times the local cocycle of Section 5 of [the full-degree trace](../notes/2026-12-11-the-full-degree-ramified-trace-its-local-cocycle-and-exclusion-of-every-distinct-principal-series.md). That section proves its nonvanishing on every retained simple representation. This includes the failure of the scalar-matrix commutator argument after passing to a residue field, where the center itself acts by scalars in $k$.

Now regard the original column module $P$ only as a $k$ space. The derivation $\partial$ preserves it because it kills $e_\psi$ and the central idempotent $e_*$. For its left action one has
$$
                   [\partial,\rho(g)]=\partial(\rho(g)).
$$
Hence
$$
       (1-\epsilon c\,\partial)\rho(g)(1+\epsilon c\,\partial)
                      =\rho(g)-\epsilon c\,\partial(\rho(g)).
                                                                    \tag{6}
$$
This is the promised $k[\epsilon]$ linear splitting. The change of basis in (6) is not $A$ linear. Also it does not descend through a maximal ideal of $A$, since that ideal is not preserved by $\partial$.

One may therefore have a genuine, everywhere nonzero local deformation over $A$ whose complete underlying $k$ self-extension is split. Formula (6) pinpoints why the full center and its action on the cohomology must be retained in seeking a nonzero original trace. It supplies no assertion that the final global arithmetic trace is nonzero.
