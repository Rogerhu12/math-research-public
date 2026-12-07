# The two division coordinates on the semistable Hecke correspondence

Let $E/\mathbf Q$, $M$, $\varphi:X_0(M)\to E$, $p$, $T=E[p]$, $S=F_\ell|T$, $e_+$ and $w(t)$ have the normalization of the fixed-cover supplement. Here $p>3$ is split, $\ell\nmid Mp$ is an allowed inert prime, $p\parallel n=\ell+1$, and $S^2=1$. Write $k=\mathbf F_{\ell^2}$. For $s\in\Sigma_\ell$ set $P_s=\varphi(s)$, $t_s=-[n/p]P_s\in T$. Let $\pi_1,\pi_2:X_0(M\ell)\to X_0(M)$ send a cyclic $\ell$-isogeny with its old subgroup to its source and its quotient. Define the proper curve with its compact integral model
$$
 \mathcal Z_\ell=X_0(M\ell)\mathop{\times}_{(\varphi\pi_1,\varphi\pi_2),\,E^2,\,[p]\times[p]}E^2.
$$
The pullback uses the actual modular morphism at both ends. At $\ell$ the fixed $E$ has good reduction and the two multiplication maps are étale. The two coordinate translations realize the deck group $T^2$ after unramified base change. The involution $W$ applies $w_\ell$ on the modular correspondence and interchanges the two division coordinates $Q_1,Q_2$. Reversal of a pair of isogenies multiplies the old subgroup by $\ell$, which preserves the cyclic subgroup in the $\Gamma_0(M)$ model, so $W^2=1$ and its square fixes both coordinates. Let $F$ denote the $\ell$-power Frobenius morphism on the special fibre, including the division coordinates.

For any $t\in T$, write $N_t=\#\{s:t_s=t\}$, and $b_t=\tau_{(-t,0)}W$. Then
$$
 \begin{split}
 \operatorname{Tr}\big((b_t F)^*\mid R\Gamma(\mathcal Z_{\ell,\overline{\mathbf F}_\ell},
                               \mathbf Q_p)\big)&=p^2N_t,\\
 \operatorname{Tr}\big((b_t F)^*\mid R\Gamma(\mathcal Z_{\ell,\overline{\mathbf Q}_\ell},
                               \mathbf Q_p)\big)&=(1+\ell)p^2N_t .
 \end{split}                                                    \tag{1}
$$
Here both traces are alternating and the second uses a lift of the geometric Frobenius action on étale cohomology, matching pullback by the Frobenius morphism. In the second line $b_tF$ means the same action with the finite automorphism and this Weil action; pullbacks compose contravariantly. The formulas apply for every stated $\ell$, including $\ell\ge p^2/4$.

Indeed the two smooth components in the Deligne–Rapoport special fibre have degeneracy pairs $(1,F)$ and $(F,1)$. Their intersections are the supersingular nodes. The old cyclic subgroup of order divisible by 32 removes elliptic automorphisms other than the central sign, as in the fixed-cover proof; the nodes away from all old characteristics are ordinary double points. The cusps are smooth. On the set of components $F$ preserves both components and $W$ interchanges them. At a node the first projection identifies the reverse $\ell$-isogeny with the Frobenius-conjugate node, hence $w_\ell F(s)=F^2(s)=s$. All the geometric old supersingular points occur, since the scalar Frobenius-squared model gives every old cyclic subgroup over $k$. Consequently a fixed point of $b_t F$ on the special fibre lies at a node. Above the node labelled by $s$, the two images at $E$ are $P_s,FP_s$ and the equations are
$$
 [p]Q_1=P_s,\qquad Q_2=FQ_1,\qquad FQ_2-Q_1=t.
$$
On the fixed target $E$, $F^2=[-\ell]$. Thus the last equation is $t_s=t$, and every choice of $Q_1$ gives exactly one fixed lift. There is no normalization by a component degree or by the second division map. The translation and $W$ generate, with their Frobenius conjugates, a finite group of automorphisms. They define an unramified twist for the point-count formula. The proper trace formula for this twist counts precisely the fixed geometric points, including the singular points, without an intersection multiplicity. This proves the first line of (1).

For the second line use the distinguished triangle from the constant sheaf on the special fibre to the nearby cycles and then the vanishing cycles, followed by proper base change. Its only vanishing-cycle stalks are at the nodes. The sheaf there lies in degree one and is $\mathbf Q_p(-1)$ tensored with the reduced degree-zero permutation line on the two branches. Locally the model is $xy=\pi$; the two annular generators are $d\log x$ and $d\log y=-d\log x$. At a node fixed under $b_tF$, the interchange of the branches acts by $-1$ and geometric Frobenius on $\mathbf Q_p(-1)$ by $\ell$. Unfixed nodes give trace zero. The degree-one sign in the triangle therefore adds $\ell$ times the exact fixed-node count. The inertia action is unipotent and trivial on closure and vanishing-cycle graded pieces, so the alternating trace does not depend on the chosen Weil lift.

Summing (1) with the integer weights $w(t)$, divide the first trace by $p^2$ and reduce modulo $p$; for the second, divide by $(1+\ell)p^2$ first. Each result is the actual $\sum_s([n/p]P_s)_+^2$ modulo $p$, since $w(-t)\equiv w(t)\pmod p$. Thus traces modulo $p^3$ suffice in the special fibre and modulo $p^4$ in the generic fibre. The square-sum equivalence with the signed residual adjoint coordinate $b_\ell$ is the preceding result, with its original study and old-level hypotheses.

To locate the dependence on $\ell$, the two normalizations over $\overline{\mathbf F}_\ell$ each consist of $p^2$ indexed copies of the single fixed pullback $X_0(M)\times_{\varphi,E,[p]}E$ (all its components understood). The source-side index is $d=Q_2-FQ_1$, and the target-side index is $d'=Q_1-FQ_2$. On the nodes
$$
                            d'=-S d-t_s .
$$
This follows directly from $F^2Q_1-Q_1=t_s$; it retains the old signs and the individual values being summed. The normalizations can be kept fixed while the gluing between their sheets varies with the supersingular nodes. Formula (1) removes the ordinary points exactly. The characteristic-zero representation in its second line still varies with the Hecke correspondence. It does not supply nonvanishing of the square sum or identify it with the original common CM index.

## Primary-source and independent checks

The frozen author proof is Git blob `a509ba6ed0183a24ef1bd36eefc4bcf86b255f72`. The coordinator and independent global reviewer read the whole construction, including both actual division coordinates, the special-fibre fixed-node count, the branch interchange sign and the generic-fibre correction. Deligne–Rapoport, *Les schémas de modules de courbes elliptiques*, VI, Theorem 6.9 and its proof, were checked in the [authors' text](https://www.math.uni-bonn.de/people/rapoport/myalggeom/preprints/Lesschemas.pdf); the present old level makes its node thickness one. For the equivariant nearby-cycle triangle and the branch module, see Illusie, [*Grothendieck and vanishing cycles*](https://www.imo.universite-paris-saclay.fr/~luc.illusie/Illusie-Grothendieck-nearby-cycles12.pdf), (1.1.3), (1.2.3), (2.7.1) and §6.3, read directly. The local equation $xy=\ell$ gives the sign of the transposition without an orientation convention left implicit.

The generic curve is smooth and proper and has finite free integral $p$-adic cohomology, so its rational traces are integral and the stated residue precision can be read on that integral lattice. Passing from the special trace to the generic trace costs the actual factor $1+\ell$. This does remove the size restriction for the moving correspondence; it does not turn that varying representation into the fixed-prime representation of the seventh supplement or into an original-mother nonvanishing theorem.
