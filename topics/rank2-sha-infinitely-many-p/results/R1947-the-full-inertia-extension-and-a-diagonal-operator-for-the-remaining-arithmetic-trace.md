# R1947 — The full inertia extension and a diagonal operator for the remaining arithmetic trace

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-full-inertia-extension-and-a-diagonal-operator-for-the-remaining-arithmetic-trace.md)。以下保留全部证明正文。

# The full inertia extension and a diagonal operator for the remaining arithmetic trace

Keep $p,q,M,A,V$ and the full-vector deformation $\mathcal H_V$ of [the ordinary-only arithmetic trace](../notes/2026-12-11-an-ordinary-only-trace-on-an-open-galois-subgroup-and-the-multiplicity-trace-class.md). Work on one old Weil pairing component. Write $\mathcal H$ for its undeformed compactly supported first cohomology and $I_q$ for inertia at the auxiliary prime. Since $q\nmid Mp$, this inertia fixes the old component and $V=E[p]\otimes k$. Let $\mathcal S$ be the geometric supersingular points on that old full-level component and put
$$
                     c_x=[(q+1)/p]Y(x^{(q)})\in V .
$$
As in [the exact formal-disc calculation](../notes/2026-12-11-the-exact-center-derivation-on-each-supersingular-disc-at-the-auxiliary-prime.md), write
$$
        \alpha_x(a)=a-\partial a\otimes c_x,\qquad
                 A_V=A\oplus(A\otimes_k V).
$$

**Theorem.** There is an inertia-equivariant decomposition
$$
 \boxed{\quad
        \mathcal H_V|_{I_q}\simeq
             \bigoplus_{x\in\mathcal S}
                        \big(H_x\otimes_{A,\alpha_x}A_V\big),
               \qquad \mathcal H\simeq\bigoplus_{x\in\mathcal S}H_x ,
        \quad}                                                       \tag{1}
$$
where each $H_x$ is free of rank two over $A$. They have one common inertia representation, up to $A$ linear isomorphism. Its inertia action algebra is commutative, the local module has rank one over that algebra, and the scalar action of $A$ is contained in the inertia action algebra.

Consequently, if any $c_x\ne0$, the **actual arithmetic self-extension on $\mathcal H$**, with its $A$ action kept, is nontrivial already on $I_q$. This conclusion concerns cohomology, beyond the nontrivial local-system statement. It still does not prove that the arithmetic trace has nonzero first-order part.

There is a precise additional necessary condition for all those traces to vanish. In the decomposition (1) define the vector-valued $A$ linear operator
$$
                  C|_{H_x}=c_x\,\mathrm{id}_{H_x}.
$$
Let $\sigma$ be the action on $\mathcal H$ of
$\Gamma=G_{\mathbf Q(E[p],\mu_M)}$. If the ordinary-only trace vanishes under the original Selmer hypothesis, then for every determinant-one old operator $D'=u_{D^{-1}}^*$ allowed there,
$$
                 \boxed{\quad
                  \operatorname{tr}_A(D'C\,\sigma(\gamma))=0
                            \quad\text{for all }\gamma\in\Gamma .
                       \quad}                                      \tag{2}
$$
This equality keeps the full center, including its nilpotents.

## 1. Removing all the Igusa and graph terms

We use the full-level semistable model in [Edixhoven–Parent, *Semistable Reduction of Modular Curves Associated with Maximal Subgroups in Prime Level*, Sections 2.1–2.2](https://websites.math.leidenuniv.nl/edixhoven/publications/2021/xpnonsplit_model_documenta.pdf). After the ramified extension of degree $q^2-1$ its components are Igusa components and, over each supersingular old point, a set of Drinfeld components. A Drinfeld component has affine equation
$$
                          X^q Z-XZ^q=1 .
$$
The $q-1$ choices of the auxiliary Weil pairing are permuted by $\mathrm{GL}_2(\mathbf F_q)$ via determinant. The full inertia acts through
$T_I\simeq\mathbf F_{q^2}^{\times}$. Its norm-one subgroup scales $X,Z$ simultaneously, with the inverse convention for arithmetic inertia.

Here the old full level is rigid, so no quotient by exceptional elliptic automorphisms is required. The unipotent radical $D$ of the Borel fixing an Igusa component acts trivially on that component. Indeed the specialized level structure factors through the étale quotient and the radical changes only its kernel. The stabilizer of each relevant incidence point contains such a radical, acting trivially on its cell coefficient. A Drinfeld vertex in the dual graph has stabilizer $\mathrm{SL}_2(\mathbf F_q)$ and its vertex module has trivial action of that stabilizer. Thus every vertex and edge module of the dual graph, and every Igusa cohomology module, is induced from a module with trivial action of a unipotent radical, or from a trivial $\mathrm{SL}_2$ module.

The retained odd cuspidal projector $e_*$ kills all these modules, by Section 5 of R1924. Invariants under the radical are exact since its order is $q$, a unit in characteristic $p$, and induction preserves this exclusion. Applying the coefficient column projector is also exact, since it is a direct summand of the group algebra. Apply this to both graph terms, $H^1$ of the graph and its Tate-twisted dual $H_1(-1)$. The semistable cohomology sequences consequently leave only the compact first cohomology of the Drinfeld components above each $x$. No averaging over the inertia group, whose order is divisible by $p$, is involved.

The same assertion holds for the square-zero deformation. On the omitted strata the reduced cohomology complexes are zero. The finite coefficient complexes and their derived coefficient reductions commute, so nilpotent Nakayama gives zero before reduction as well. On the retained formal neighborhoods the exact coefficient change is $\alpha_x$ by R1943. The formal gluing sequences now give (1). At the cusps the unipotent radical again has no invariants, so no extra compact-support boundary remains. This proves the decomposition for the actual cohomology.

## 2. The inertia algebra of a Drinfeld component

We give a coefficient-ring verification that the full inertia algebra survives, including its $p$ part. Choose a nontrivial additive character $\psi$ of $D$ and take its Whittaker projection. On the displayed affine Drinfeld curve use $z=Z/X$, which is defined since $X\ne0$. The equation becomes
$$
                             z^q-z=-X^{-(q+1)}.
$$
The radical translates $z$ by $\mathbf F_q$. Its $\psi$ component is therefore the rank-one Artin–Schreier sheaf on $\mathbf G_m$ with phase $-X^{-(q+1)}$. The norm-one inertia group $K_I$ of order $q+1$ scales $X$.

Over $v=X^{q+1}$ this is the tensor product of the Artin–Schreier sheaf of phase $-v^{-1}$ with the regular Kummer local system for $K_I$. Work first over the group ring $k[K_I]$. The compactly supported complex is perfect. In each residue character its cohomology is concentrated in degree one with dimension one. The wild character at zero has Swan conductor one and has no invariants, and the base is $\mathbf G_m$. The Euler characteristic formula gives the dimension. Thus this first cohomology is free of rank one over each local factor of $k[K_I]$ and hence over the group ring. In the compactification the additional $\psi$ boundary module has trivial $K_I$ action. Its odd part for $-1\in K_I$ vanishes.

Including all $q-1$ auxiliary Weil pairings induces this module from $K_I$ to $T_I$. Hence the odd Whittaker first cohomology is a rank-one module over
$$
                           B=e_-k[T_I] .
$$
This is the inertia action algebra, acting faithfully. The Drinfeld cohomology itself has no invariants under $D$, since the quotient by $D$ is a projective line and $q$ is invertible in the coefficients. Therefore its odd part is already the retained cuspidal part, and the Whittaker extraction is the same column extraction used in $H_x$, with the dual convention if necessary. In either convention the inertia action algebra is $B$ and $H_x$ is a free rank-one module over it.

The central $A$ action commutes with inertia, so it lies in
$\operatorname{End}_B(H_x)=B$. It is faithful and $H_x$ has rank two over $A$, as can also be checked without an integral semisimplicity argument. Namely $\mathcal H$ is projective over $A$ by R1930, and (1) before deformation makes each $H_x$ projective. All formal neighborhoods have the same height-two deformation and hence the same $A$ module. On each local factor the Euler characteristic of the original rank $q-1$ local system on the old open curve is
$$
                     (q-1)(2g-2+r),
$$
where $g$ is the genus and $r$ the number of cusps on that component. There are
$$
                       |\mathcal S|=(q-1)(2g-2+r)/2
$$
supersingular full-level points. This follows from the simple zeros of the Hasse invariant, a section of $\omega^{q-1}$, and the Kodaira–Spencer degree formula $2\deg\omega=2g-2+r$. Comparing ranks gives rank two for each $H_x$. In particular $A$ acts faithfully, which proves the asserted containment in the common inertia algebra.

For the common identification use one completed maximal unramified base, with one fixed generator of tame inertia. Frame every supersingular formal group by the same height-two formal $\mathbf Z_q$ module over the algebraic closure of the residue field. The induced isomorphism of deformation functors, and its full Drinfeld-level version, are defined over that unramified base. They preserve the labels of the ordered $q$ basis, so they commute with the same global $G$ action. They also intertwine the same inertia action, since inertia fixes the unramified coefficients. The prime-to-$q$ old basis adds constant deformation data. This gives common identifications of the pairs consisting of the local $A$ and inertia actions. Abstract freeness over $B$ alone would not give this conclusion.

Equivalently, in the explicit Deligne–Lusztig description the scalar map sends the center to the Frobenius invariants of the same inertia torus algebra. Interchanging the two residue-field embeddings changes $t$ to $t^q$, which fixes that subalgebra. The inverse in the arithmetic-inertia convention is a single global convention, kept at every $x$. No independent inversions at different points are used. A change between the above framed identifications commutes with $A$ and inertia, and the operator $C$ is unaffected by it.

## 3. Nonzero arithmetic extension and the exact trace consequence

Since $A$ lies in the common inertia action algebra, for every $a\in A$ there is an element $z_a\in k[I_q]$, a finite linear combination of inertia elements, whose action on **every** $H_x$ is $a\,\mathrm{id}$. Formula (1) gives its deformed action
$$
                   \sigma_V(z_a)=a\,\mathrm{id}_{\mathcal H}
                                               -\partial a\,C .     \tag{3}
$$
The second term lies in the square-zero coefficient ideal. This identity is independent of the choice of the representative $z_a$ for its undeformed action, because on each local summand the entire representation is coefficient base change.

A coboundary represented by any $A$ linear change of basis has zero value on $z_a$ after subtracting its undeformed action, since that action is scalar. On each local factor of $A$ one can choose $a$ with $\partial a$ a unit. To see this, the factor is $k[S]$ with $S$ cyclic of order $p$, and the derivation is a nonzero scalar times $\nabla$. A generator $s$ has $\nabla s=\ell(s)s$, a unit. Use the product of local factors to choose one $a$ simultaneously. Therefore (3) proves that any nonzero $c_x$ makes the actual arithmetic extension nontrivial.

For the trace consequence choose a trivialization of the global square-zero lift in which $D'$ is constant, and write its first-order action as $\delta$. Such a trivialization exists because the order of $D'$ is prime to $p$, by its character projectors. Formula (3) is unchanged by this choice, since its undeformed part is scalar. Thus
$$
              \delta(uv)=\delta(u)\sigma(v)+\sigma(u)\delta(v).
$$
The vanishing in R1935 gives $\operatorname{tr}_A(D'\delta(v))=0$ for all
$v\in k[\Gamma]$. Here $I_q\subset\Gamma$ because both $E[p]$ and $\mu_M$ are unramified at $q$, so $z_a$ lies in this same group algebra. Apply the trace condition to $z_a\gamma$. Its first-order action, by (3), is
$$
                    -\partial a\,C\sigma(\gamma)+a\,\delta(\gamma).
$$
The trace of the second term vanishes. Choosing $\partial a$ a unit gives (2). The old operator preserves the original cyclic marking and therefore commutes with $C$, although that commutation is not needed for the displayed argument.

The simultaneous full-order CM projection of [R1898](../notes/2026-12-11-a-fixed-cm-list-with-simultaneous-full-order-in-every-rational-projection-of-the-cluster.md) supplies examples with $c_x\ne0$ for unbounded study primes $p$. Indeed in its rough squarefree cluster $q+1=d_q n$, the primes $p\mid n$ eventually avoid the fixed multipliers, so $p\parallel q+1$. The $p$ projection of its nonzero positive value is $(1+\pi_q)c_x$, which forces $c_x\ne0$. Thus the nontrivial arithmetic extension conclusion applies for infinitely many unbounded $p$ within that construction.

The remaining condition (2) is stronger than nontriviality of the extension. A nonzero diagonal operator can be orthogonal to the algebra generated by a reducible Galois representation. No claim that this orthogonality has been excluded is made.
