# R2139 — An infinite Hilbert class field tower over either single ordinary division field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-an-infinite-hilbert-class-field-tower-over-either-single-ordinary-division-field.md)。以下保留全部证明正文。

# An infinite Hilbert class field tower over either single ordinary division field

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $r_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. At every sufficiently large split good $p$, write $p=\pi\bar\pi$ and choose either factor. Put $F=K(E[\pi])$. This field has degree $p-1$ over $K$.

**Theorem.** If $r_p>0$, the usual Hilbert $p$-class field tower of $F$ is infinite. The same conclusion holds for the conjugate field. No condition on the residual unit root at the unramified $p$-adic place is required. More generally, if $\psi:\Delta=\operatorname{Gal}(F/K)\simeq\mathbf F_p^\times$ is the chosen residual CM character, then
$$
 \dim_{\mathbf F_p}(\mathrm{Cl}(F)/p)_\psi\ge3
 \quad\Longrightarrow\quad F\text{ has infinite Hilbert }p\text{-class field tower}.       \tag{1}
$$
Consequently a finite usual tower over a single one of these fields, at each of infinitely many split $p$, would prove finiteness of the entire original usual primary at those primes. The argument below does not establish such tower finiteness.

### The original strict directions survive at the first level

Write $T$ for the chosen rank-one $\mathbf Z_p$-lattice of the Tate module over $K$, $V=T[1/p]$, and $A=V/T$. Fix $S$ consisting of the places above $p$ and the old bad primes. The original strict subspace
$$
 D=\ker\big(H^1(G_{K,S},V)\longrightarrow\bigoplus_{v\in S}H^1(K_v,V)\big)
$$
has dimension $1+r_p$ by the [strict CM rank computation](../notes/2026-12-11-a-single-fixed-ramification-tower-in-every-nilpotence-class-forced-by-excess-usual-selmer-rank.md). Global $H^0(K,A)=0$ since connected inertia acts through all residual units. Thus $H^1(G_{K,S},T)$ is torsion free. Its intersection $L$ with $D$ is a saturated lattice of that rank, and $L/p$ embeds in $H^1(G_{K,S},T/p)$. This uses saturation globally and does not require the integral local strict kernels to be saturated.

At the connected $p$-adic place, ordinary CM inertia acts on $T$ through the cyclotomic inertia character, hence $H^0(K_v,A)=0$ and each of these integral classes restricts to zero there. At the opposite place inertia acts trivially on $T$. There the integral restriction maps to zero in $V$-cohomology and so is the boundary of an element of $A^{G_{K_v}}$. A lift $b\in V$ gives a cocycle $g\mapsto(g-1)b$, zero on inertia even if the unit eigenvalue is one modulo $p$. At any old place the same local boundary description holds. Its inertia image on $T$ is finite of order prime to all sufficiently large $p$, by potential good reduction. Restricting to $F$ kills that inertia image since its residual character is faithful on the finite image. Outside $S$ the classes are already unramified. Restriction to $G_F$ therefore yields everywhere unramified classes. The index $p-1$ is prime to $p$, so restriction identifies their source in $H^1(K,T/p)$ with a subspace of $\operatorname{Hom}_{\Delta}(\mathrm{Cl}(F)/p,\mathbf F_p(\psi))$. In particular $d_\psi\ge1+r_p$; the parity already established for the original curve gives $d_\psi\ge3$ whenever $r_p>0$.

### The characterwise relation bound for the usual tower

Let $G=\operatorname{Gal}(F^{\mathrm{ur},p}/F)$, and abbreviate $k=\mathbf F_p$. The extension over $K$ admits a complement $\Delta$ by profinite Schur–Zassenhaus. Let $d_\chi$ be the multiplicity of $\chi$ in $G/\Phi(G)=\mathrm{Cl}(F)/p$, and $r_\chi$ its multiplicity in $H^2(G,k)^\vee$. Consider the virtual units
$$
 \mathcal V_F=\{a\in F^\times:\ v(a)\equiv0\bmod p\ \text{for every finite }v\}/F^{\times p}.
$$
There is a natural injection $H^2(G,k)\hookrightarrow \mathcal V_F^\vee$. Precisely, take $S=\varnothing$ over $F$ in the Shafarevich–Koch injection (1) of [Hajir–Maire–Ramakrishna, *On the Shafarevich group of restricted ramification extensions of number fields in the tame case*, introduction, pp. 1–2](https://arxiv.org/pdf/1909.03689). The local direct sum in their second Shafarevich group is empty, so the whole $H^2$ occurs. The same passage supplies the preceding injection from the maximal pro-$p$ quotient to the full unramified group. These maps are natural under field isomorphisms, hence $\Delta$-equivariant. This form includes the places above $p$ in the valuation condition and imposes no local $p$th-power condition there. Its linear dual has the virtual units mapping *onto* the relation module and uses their ordinary arithmetic action.

There is a natural exact sequence
$$
 0\longrightarrow\mathcal O_F^\times/\mathcal O_F^{\times p}
 \longrightarrow\mathcal V_F\longrightarrow\mathrm{Cl}(F)[p]\longrightarrow0,
$$
where the last map takes $(a)=\mathfrak a^p$ to the class of $\mathfrak a$. The group $\mu_p$ is absent from $F$, since the unchosen prime above $p$ is unramified in $F/K$, whereas it ramifies in $K(\mu_p)/K$. The complex places of $F$ form a free transitive $\Delta$-set, as $K$ is imaginary quadratic. Dirichlet's unit theorem therefore gives the regular character minus the trivial character on the rational free units. Since $p\nmid|\Delta|$ and every character of $\Delta$ lifts to $\mathbf Z_p^\times$, the lifted idempotents show that the reduction of the free units has precisely these multiplicities. Applying the same idempotents to the finite $p$-primary class group shows that $\mathrm{Cl}(F)[p]$ and $\mathrm{Cl}(F)/p$ have the same multiplicities. Finally $d_1=0$: extension after norm on ideal classes is the sum of the conjugates, and $\mathrm{Cl}(K)=1$. Hence
$$
                  r_\chi\le d_\chi+1-\mathbf1_{\chi=1},
                 \qquad d_1=r_1=0.                                  \tag{2}
$$

### The boundary value of the weighted Golod–Shafarevich inequality

Give the generators in the $\psi^i$ part the weight $i$ for $1\le i\le p-2$. Use $k[[G]]$ with its augmentation ideal $\mathfrak m$. Choose a $\Delta$-equivariant linear section of $\mathfrak m\to\mathfrak m/\mathfrak m^2$ by averaging. The chosen eigenvectors give a minimal surjection from the complete free associative algebra $B=k\langle\!\langle X_1,\ldots,X_D\rangle\!\rangle$ to $k[[G]]$ with kernel $I\subset B_+^2$. The minimal relation space $I/\overline{B_+I+IB_+}$ is $\operatorname{Tor}^{k[[G]]}_2(k,k)=H^2(G,k)^\vee$. For instance the first two steps of the augmentation resolution give this description, since the variables form a minimal set. Average lifts of a character basis in $I$ to obtain actual character eigenseries generating the closed ideal. Every word in a $\psi^i$-relation has total weight congruent to $i\bmod p-1$. There are no linear terms. Thus every weight-one-character relation has weight at least $p$, while a $\psi^i$-relation with $2\le i\le p-2$ has weight at least $i$.

Write $d=d_\psi$. For $0<t<1$, the weighted Golod–Shafarevich polynomial of this presentation satisfies by (2)
$$
 P(t)\ \le\ 1-dt+(d+1)t^p+\sum_{i=2}^{p-2}t^i .
$$
Taking $t=1/2$ and using the *finite* sum gives
$$
             P(1/2)\le(3-d)(1/2-2^{-p})\le0.                         \tag{3}
$$
If $G$ were finite, the weighted Hilbert series of its group algebra would be finite and positive at $t=1/2$. The Golod–Shafarevich inequality would give $P(1/2)\operatorname{Hilb}_{k[[G]]}(1/2)\ge1$, contradicting (3), including the equality case. This proves (1) and the theorem. The use of the finite character cycle and the absence of trivial-character units account for the exact boundary when $d=3$.
