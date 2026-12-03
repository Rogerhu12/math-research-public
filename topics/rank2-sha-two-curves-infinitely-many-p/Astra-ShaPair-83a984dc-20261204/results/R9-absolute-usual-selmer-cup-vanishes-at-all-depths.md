# R9 — The absolute cup of the two usual Selmer groups vanishes at every good depth

Put \(a=137,\ b=219,\ D=ab=30003,\ K=\mathbf Q(i),\ L=K(\sqrt D)\). The field \(L\) has degree four over \(\mathbf Q\), independently of the research prime or precision. There is a finite set \(\Sigma\) of rational primes such that for every \(p\notin\Sigma\) and every \(j\ge1\), the ordinary Galois cup product induces the zero map
\[
 \operatorname{Sel}_{p^j}(E_a/\mathbf Q)\otimes
 \operatorname{Sel}_{p^j}(E_b/\mathbf Q)
 \longrightarrow H^2(\mathbf Q,E_a[p^j]\otimes E_b[p^j]).
 \tag{1}
\]
The Selmer structures in (1) use the actual point-Kummer subgroup at every place. The target is absolute Galois cohomology.

## One finite-coefficient Hasse principle over the fixed field

Fix the quadratic-twist isomorphism of the two curves over \(\mathbf Q(\sqrt D)\) and denote the common elliptic curve over \(L\) by \(E\). All its endomorphisms in \(\mathcal O_K=\mathbf Z[i]\) are defined over \(L\). Take \(p\ge5\) unramified in \(L\) of good reduction for \(E\), write \(n=p^j,\ R=\mathbf Z/n,\ A=\mathcal O_K/p^j\mathcal O_K\), and put \(T=E[n]\). The \(A\)-module \(T\) is free of rank one. For example its complex uniformization identifies its torsion with the reduction of an invertible \(\mathcal O_K\)-ideal, free over each factor of the semilocal ring \(A\). Choose a basis only to describe the modules. The finite Galois image \(G=\operatorname{Gal}(L(E[n])/L)\) acts through \(A^\times\), and is abelian.

Let \(s\) be the conjugation involution of \(A/R\). There is a direct sum of \(G\)-modules
\[
 \operatorname{End}_{R}(A)=A\oplus As .
\]
The first factor acts by multiplication. An endomorphism \(f\) has the unique expression \(x\mapsto ux+v\bar x\), since evaluating at \(1,i\) determines \(u+v\) and \(u-v\), and \(2i\) is invertible. An element \(w\in G\) acts trivially on \(A\) and multiplies the coefficient of \(s\) by \(w/\bar w\).

At **each** \(v\mid p\) some \(w_v\) in the local image has \(w_v/\bar w_v-1\in A^\times\). This uses just the residual CM inertia calculation used in the common-genus result R3, since \(L_v/\mathbf Q_p\) is unramified. If \(p\) splits in \(K\), the residual inertia at this place acts by \((t,1)\) or \((1,t)\) with \(t\) ranging over \(\mathbf F_p^\times\). Take \(t\ne1\). The two entries of the residual ratio minus one are both nonzero. If \(p\) is inert, the residual inertia acts by \(\mathbf F_{p^2}^\times\) on the one-dimensional CM module. Choose \(t\notin\mathbf F_p^\times\), so \(t/t^p\ne1\). Lifting the chosen inertia element to precision \(j\) preserves the unit condition. In particular
\[
  \operatorname{End}_{G_{L_v}}(T)=A,\qquad v\mid p.             \tag{2}
\]

For a finite Galois module \(M\) write \(\Sha^i(L,M)\) for the kernel of absolute \(H^i(L,M)\) to all local \(H^i(L_v,M)\). We claim
\[
 \Sha^1(L,\operatorname{End}_{R}T)=0 .                          \tag{3}
\]
Indeed restrict a locally trivial class to \(L_j=L(E[n])\). Since \(G_{L_j}\) acts trivially there, its restriction is a continuous homomorphism to the finite additive group \(\operatorname{End}_{R}T\). It vanishes on every local decomposition group over \(L_j\) by restriction of the prescribed local coboundaries. The fixed field of its kernel is finite Galois over \(L_j\). Every conjugacy class of this finite quotient is represented by an unramified Frobenius by Chebotarev, so the homomorphism is zero. Inflation–restriction therefore gives a class in \(H^1(G,A\oplus As)\). The \(A\)-component inflated back to \(G_L\) is again a locally zero homomorphism, so it is zero by the same finite-quotient argument. On \(As\), choose the element \(w=w_v\) above. For every cocycle \(h:G\to As\), commutativity gives
\[
 (w-1)h(g)=(g-1)h(w).
\]
Since \(w-1\) acts invertibly on \(As\), the cocycle equals the coboundary of \((w-1)^{-1}h(w)\). This proves (3) at all \(j\).

The Weil pairing identifies the Cartier dual \(\operatorname{Hom}(T\otimes_R T,\mu_n)\) with \(\operatorname{End}_{R}T\). The finite-module Poitou–Tate pairing, in degrees two and one, identifies \(\Sha^2(L,T\otimes_R T)\) with the Pontryagin dual of the group in (3). Consequently
\[
 H^2(L,T\otimes_R T)\ \longrightarrow\ \prod_v H^2(L_v,T\otimes_R T)
 \quad\hbox{is injective}.                                      \tag{4}
\]
These are the kernels of localization in absolute cohomology, with the usual Tate modifications at archimedean places (irrelevant for odd \(p\)). For this precise finite-module duality see, for example, [J. S. Milne, *Arithmetic Duality Theorems*, I.4.10(a)](https://math.stanford.edu/~conrad/BSDseminar/refs/MilneADT.pdf#page=65), also used in [Ramakrishnan, *Global Galois symbols on \(E\times E\)*, §1.1](https://arxiv.org/html/2407.20468v2). Here S in Milne is the set of all places, a case expressly included in his theorem; no restricted-ramification identification is assumed.

## Local tests on the usual elliptic groups

Restrict the two Selmer classes to \(L\), retaining the fixed twist isomorphism. At each \(v\mid p\), local Tate duality tests their tensor cup against all the invariant maps \(T\otimes_R T\to\mu_n\). By (2) every such map is a Weil contraction with an element of \(A\). Every element of \(A\) lifts to an actual \(\mathcal O_K\)-endomorphism of \(E/L_v\), which preserves the point-Kummer subgroup of \(H^1(L_v,T)\) by functoriality. This subgroup is self-annihilating for the Weil cup by elliptic local Tate duality. Thus all the tests vanish, and the tensor cup vanishes locally.

At every finite \(v\nmid p\) of good reduction the two local point-Kummer classes are unramified. Their cup inflates from degree two of the procyclic residue-field Galois group, which is zero for finite \(p\)-primary coefficients. At each of the fixed finitely many remaining places enlarge \(\Sigma\) by the residue characteristic and the prime divisors of the order of the finite quotient of \(E(L_v)\) by a fixed open pro-residue-characteristic formal subgroup. Multiplication by \(p\) is then bijective on \(E(L_v)\); its Kummer quotient is zero at every precision. The archimedean groups in positive degree vanish at odd \(p\). The exclusions are independent of \(j\) and of the two classes.

Now (4) gives vanishing over \(L\). Restriction followed by corestriction multiplies the original absolute cup by \([L:\mathbf Q]=4\), a unit modulo \(p^j\). This proves (1).

## Relation to the actual obstruction

The compact-support product of a strict class and a usual class in R4 carries the chosen local trivializations of its strict input. The map forgetting these trivializations can kill a nonzero compact-support class. The vanishing in (1) gives no value of this class at the boundary, no rank of R4's connecting homomorphism, and no assertion about \(H^2(G_{\mathbf Q,S},T')\) with restricted ramification. It applies to the entire ordinary finite-level Selmer spaces regardless of the ranks of either usual Tate–Shafarevich group.

