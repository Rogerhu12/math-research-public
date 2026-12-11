# Exact inertia over the entire torsion tower at a nonanomalous ordinary target

Use the notation of [the single-layer lattice](R2119-the-exact-local-span-of-one-high-layer-including-ramified-directions-and-anomalous-residue.md) and [simultaneous inputs](R2119-a-small-subset-of-one-original-layer-gives-a-base-of-controlled-degree-and-full-depth-on-every-remaining-direction.md). Let $p$ be sufficiently large. Assume $A=X_0(r)$ has ordinary reduction with $a_p(A)\ne\pm1$. Put $F=K_0(p^{1/e})$, $K_0=\mathbf Q_{p^2}$, $O=\mathcal O_{K_0}$, $m_0=0$ and $m_i=\lfloor i\delta\rfloor$ for $1\le i<e$. Let $T^+$ be the connected line of $T_p A$.

**Theorem.** Over $F(A[p^n])$ the extension by the $p^n$-divisions of the undivided sibling markings of any one sufficiently high layer is totally ramified with group
$$
          \bigoplus_{i=0}^{e-1}
                      \left(p^{m_i}(T^+/p^n T^+)\right)^2.          \tag{1}
$$
All its translations are already realized on the subgroup of absolute inertia fixing the infinite $p$-power torsion. The field contains the corresponding divisions on every level. Within the ambient completed point group the kernel of Kummer translation on that subgroup at depth $n$ is exactly $p^n A(F)^{\wedge p}$.

Thus its degree $p^{2\sum_i\max(0,n-m_i)}$ agrees with that for a [supersingular target](R2119-exact-local-inertia-and-fewer-global-division-inputs-at-a-supersingular-fixed-target.md). The number of individual inputs necessary at a place differs. At any fixed place the least number of integral combinations of the given markings whose divisions over $F(A[p^n])$ give this field equals
$$
                    h_n=2\#\{0\le i<e:m_i<n\}.                     \tag{2}
$$
In the simultaneous input theorem for all depths through $n$, one may replace $h$ by $h_n$ in its formula for $d$. In particular even the first layer needs two inputs locally under the present hypotheses.

## 1. Restriction of the formal Kummer map

Let $\psi$ be the unramified character on the étale quotient of $T_p A$ and $\chi$ the cyclotomic character. The connected-étale sequence and the Weil pairing give the triangular characters $\chi\psi^{-1},\psi$ in this order. By ordinarity the second character on arithmetic Frobenius of $K_0$ is the square of the unit root of $X^2-a_p(A)X+p$. It is nontrivial mod $p$ by Hasse and the hypotheses. Also the residue group over $\mathbf F_{p^2}$ has order $(p+1)^2-a_p(A)^2$ prime to $p$. Thus $A(F)^{\wedge p}$ identifies with the formal subgroup $H$, and its logarithm identifies $H$ with $\mathfrak m_F$ since $e<p-1$.

For $P\in H$ use a compatible system of formal divisions. These exist by Weierstrass preparation applied at each step to the height-one series $[p](X)-z$ for the given formal parameter $z$ in the maximal ideal. The resulting cocycle lies in $T^+$. Its reduction gives an injection
$$
               H/pH\longrightarrow H^1(F,V),\qquad V=T^+/pT^+,
$$
since a coboundary would give a formal division over $F$ after subtracting a formal torsion point.

Put $I_\infty=I_F\cap G_{F(A[p^\infty])}$ and $G=G_F/I_\infty$. We show $H^1(G,V)=0$. In $G$ keep the two diagonal characters and the entire unramified projection. Their simultaneous kernel $U$ is a closed subgroup of the additive upper right entry $\mathbf Z_p$, since the combined action on torsion and the unramified tower is faithful. The quotient $C=G/U$ is abelian, acting on $V$ by $\bar\chi\bar\psi^{-1}$. Inertia contains an element on which this character is nontrivial, since $e\le3$. The central element argument kills $H^1(C,V)$. If $U\ne0$, it is a copy of $\mathbf Z_p$ acted on by conjugation through $\chi\psi^{-2}$. Hence $H^1(U,V)=\operatorname{Hom}_{\rm cont}(U,V)$ is one dimensional with character $\bar\psi$, which has no invariants. Inflation-restriction proves the vanishing also covering $U=0$.

Consequently the residual map stays injective on restriction to $I_\infty$. Translations on a $\mathbf Z_p$-basis of $H$ there have full image $(T^+)^{2e}$, since modulo $p$ any proper image in this product of lines would give a nontrivial linear relation, and the integral image is a closed $\mathbf Z_p$-submodule. This also proves the kernel assertion at every depth.

## 2. The actual lattice and the number of inputs

In logarithm coordinates the ambient and marked lattices are
$$
  \mathfrak m_F=pO\oplus\bigoplus_{i=1}^{e-1}p^{i/e}O,\qquad
  N=pO\oplus\bigoplus_{i=1}^{e-1}p^{i\delta}O.
$$
The nonzero fractional parts on the right permute those on the left. Hence each $m_i$ occurs twice in an adapted $\mathbf Z_p$-basis. On $I_\infty$ the full ambient translation calculation gives (1) for that marked basis. On $G_{F(A[p^n])}$, translations still take values in the formal line and the same elementary divisors give (1) as upper bound. Computing with the lattice or with the markings themselves gives the same field because translations factor through reduction of the inputs modulo $p^n$. This proves total ramification and the assertion for further levels by the upper inclusion in the single-layer theorem.

A single input contributes a character into one cyclic group. Thus at least $h_n$ inputs are necessary by the generator rank of (1). They suffice by taking lifts from the markings of a basis of
$$
                       (N+p^n\mathfrak m_F)/(pN+p^n\mathfrak m_F)
$$
and applying Nakayama to the finite image of $N$. This space has dimension $h_n$ and is a quotient of the global mod-$p$ input space at each place. The same hyperplane union bound as in the simultaneous input theorem gives the claimed replacement of $h$. The chosen inputs then generate to every lesser depth and the original global degree and class quotient proof applies.
