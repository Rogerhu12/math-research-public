# The full ordinary group in a fixed weight-three Selmer group over the linear division field

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and a good split nonanomalous study prime $p>7$, with the old local conditions of [the cyclic-field comparison](2026-12-10-the-entire-ordinary-strict-dual-in-the-wild-second-k-group-of-one-cyclic-division-field.md). Write $T=T_{\mathfrak p}E=\mathbf Z_p(\psi)$, $\alpha=\psi\bmod p$, $\varepsilon=\operatorname{Teich}(\alpha)$ and $A_a=\mathbf Z/p^a$. The fixed coefficient of weight two is
$$
 Z=\mathbf Z_p(\psi^2),\qquad B=Z\otimes\mathbf Q_p/\mathbf Z_p .
$$
Its induction is the representation of a modular form of weight three, in the covariant convention. For every $a\ge1$ put $V_a=K(E[\mathfrak p^a])$ and $G_a=\operatorname{Gal}(V_a/K)$. Denote its faithful character modulo $p^a$ by $\psi_a$ and set
$$
 \mathcal B_a=\operatorname{Sel}_{\mathrm{BK}}(V_a,B).
$$
The local conditions for a divisible representation are the images of the rational Bloch--Kato finite subspaces. The following group is finite at every level, with no finiteness hypothesis on the Tate--Shafarevich group of $E$:
$$
 \mathcal B_a\text{ is finite},\qquad
 \operatorname{Sel}_{\rm usual}(K,T/p^a)
 \ \simeq\
 \{b\in\mathcal B_a[p^a]:\sigma b=\psi_a(\sigma)b
                          \text{ for every }\sigma\in G_a\}.       \tag{1}
$$
The coefficient $Z$ on the left of the definition of $\mathcal B_a$ is fixed as both $a$ and $p$ vary in its compatible system. Its twists in the characterwise proof of finiteness vary with the division field. In particular
$$
 p^{2a}\#\mathrm{Sha}(E/\mathbf Q)[p^a]
     \ \le\ \#e_\varepsilon\mathcal B_a,                           \tag{2}
$$
where $e_\varepsilon$ is the idempotent of the subgroup of order $p-1$ in $G_a$. At $a=1$ there is the more precise identity
$$
 p^2\#\mathrm{Sha}(E/\mathbf Q)[p]
    =\#\operatorname{Sel}_{\rm BK}
           (K,(\mathbf Q_p/\mathbf Z_p)(\psi^2\varepsilon^{-1}))[p].
                                                                    \tag{3}
$$
The finite right hand group in (3) is a character of fixed infinity type with a varying tame twist. The $[p]$ on the right is essential.

## Finite at each level

The rational representation induced up from $V_a$ decomposes over a coefficient extension as the sum of the characters $\eta=\psi^2\xi$, for all finite characters $\xi$ of $G_a$. The direction of $\xi$ in this list is immaterial since the list includes both inverses. Induction and this rational decomposition commute with the finite local conditions. Away from $p$ this follows from the unramified description, or from the rational inertia complexes and restriction and trace. At $p$ use Shapiro both before and after tensoring with $B_{\mathrm{cris}}$; the compatibility of a finite induced representation with its $B_{\mathrm{cris}}$ tensor is the projection formula for the continuous linear action. Thus rational Bloch--Kato degree one over $V_a$ vanishes if it vanishes for each $\eta$ over $K$.

For clarity on the twist, use the Hecke character $\eta'=\psi^2(\xi^c)^{-1}$ of infinity type $(2,0)$ and the primitive weight-three theta series attached to it. It is cuspidal since its two infinity exponents differ. In Kato's contravariant modular convention the restriction of $V(f)(2)$ to $K$ has as a constituent the inverse of $(\eta')^c$, multiplied by $\chi_{\rm cyc}^2$. This constituent is $\psi^2\xi$ since $\psi\bar\psi=\chi_{\rm cyc}$. Equivalently, one may exchange the two complex embeddings throughout. Apply Kato's Theorem 14.2(1) over the imaginary quadratic field $K$, which is abelian over $\mathbf Q$. Here $k=3$, $r=2$ and $r\ne k/2$. The conductor of the finite twist is allowed to contain $p$. The theorem is a finiteness statement for every coefficient prime, and hence gives the required rational vanishing at the study prime even when the twist has wild conductor. The finite cohomological Selmer group is cofinitely generated over its coefficient ring, and its corank is the dimension of its rational Selmer space. This proves finiteness of $\mathcal B_a$. [Kato, §14.1 and Theorem 14.2](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=120).

## Integral comparison with the usual conditions

Fix compatible bases. Over $V_a$ the finite coefficients $T/p^a$ and $Z/p^a$ are both constant. For a class of the former descended from $K$, the action on its restriction when read in the latter coefficient acquires the ratio $\psi^2/\psi=\psi_a$. Inflation and restriction for $T/p^a$ is an integral isomorphism onto invariants: positive cohomology of $G_a$ in this coefficient vanishes because $G_a$ is abelian and has a central element on which $\alpha-1$ is a unit. This argument keeps all wild degrees.

The coefficient exact sequence for $B$ introduces the kernel $B(V_a)/p^aB(V_a)$ in passing from $H^1(V_a,Z/p^a)$ to $H^1(V_a,B)[p^a]$. It vanishes on the $e_\varepsilon$ component. Indeed $G_K$ acts on the residual invariants through $\alpha^2$, whereas the prescribed component reduces to $\alpha$. These residual characters on the prime-to-$p$ subgroup of $G_a$ differ. The same assertion for the whole finite kernel follows by its filtration by powers of $p$; equivalently the two distinct idempotents are already orthogonal over $\mathbf Z_p$. This proves the integral coefficient comparison, before imposing local conditions. It is valid for global cohomology unramified outside the old places and $p$. Using unrestricted global cohomology gives the same comparison, after which the following unramified tests can be imposed.

At the marked place $\mathfrak p$, $V_a/K$ is totally ramified locally by the CM ray description. The conjugate character is unramified here and its residual Frobenius $\beta(\operatorname{Fr}_{\mathfrak p})$ is different from one. For $a\ge1$ the Tate dual of $Z$ on $G_{V_{a,w}}$ has residual character $\beta$, since $\psi_a$ is trivial and the only remaining cyclotomic action is the conjugate factor. Thus $H^2(V_{a,w},Z)=0$. The positive Hodge exponent of $\psi^2$ makes the finite rational $H^1$ the entire rational $H^1$: the local Euler characteristic formula and the Bloch--Kato dimension formula both give $[V_{a,w}:\mathbf Q_p]$. The local coefficient sequence now makes the finite condition on $B$ the entire local group. On the original $T/p^a$ it is also full by ordinary Kummer theory and nonanomalous reduction.

At the other place $\bar{\mathfrak p}$ the character $\psi^2$ is unramified and its Frobenius on $V_{a,w}$ is not one over $\mathbf Q_p$: the algebraic Frobenius value has complex absolute value $N(w)$. Its finite condition on $B$ is therefore zero. If a finite lift of an element on the right of (1) restricts to zero in $H^1(V_{a,w},B)$, it lies locally in the coefficient kernel from $H^0(V_{a,w},B)$. On the local tame quotient this kernel has residual character $\alpha^2$ and the lift has character $\alpha$. The two differ there because the original unramified $\alpha$ is nontrivial on Frobenius. The finite lift is therefore zero locally. Restriction back to $K_{\bar{\mathfrak p}}$ is injective for the original coefficient by the same central-element argument on the local cyclic group. This gives precisely its usual zero local condition. The converse follows by restricting a locally zero finite class.

At an old prime the original local cohomology is zero under the retained local hypotheses. At every other finite place away from $p$, $V_a/K$ and both coefficient representations are unramified. An unramified finite restriction maps to zero local divisible cohomology: Frobenius minus one on the unramified divisible coefficient is surjective since its algebraic eigenvalue has complex absolute value $N(w)>1$. Conversely the kernel contributed by the local coefficient sequence consists of unramified classes, as the full divisible coefficient is unramified. Since the local field extension is unramified, this suffices for descent to the original unramified condition. This proves (1).

The rank-two CM Mordell--Weil lattice contributes a free $A_a^2$ to the group on the left of (1). Projection from conjugation invariants onto either CM summand identifies the primary Tate--Shafarevich group over $\mathbf Q$ with the marked summand over $K$. The Kummer sequence now gives (2). For $a=1$ the full extension has degree $p-1$. Prime-to-$p$ descent commutes with the integral idempotent and all Bloch--Kato local conditions: one may restrict and corestrict both the rational and divisible classes and divide by this degree. Twisting by $\varepsilon^{-1}$ identifies the $\varepsilon$ component with the base Selmer group in (3).

If the orders of the groups on the right of (2), divided by $p^{2a}$, stay bounded as $a$ increases, then the whole usual primary group is finite at this $p$. At the first level a bound of three on the $\mathbf F_p$ dimension in (3) also suffices, by the even parity of the excess corank for the original analytic-rank-two curve. Kato's theorem supplies the finite groups at every level. Its exceptional coefficient primes for a **fixed** modular form cannot be made uniform simply by allowing all the finite characters $\xi$ above. The growth of the indicated component is an additional arithmetic question.
