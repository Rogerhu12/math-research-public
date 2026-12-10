# A fixed motivic class for the exact opposite Selmer ideal, with two nonzero local regulators

Let $E/K$ be $y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$. Use the split nonanomalous primes, the marked factor $\mathfrak p$, $T=T_{\mathfrak p}E$ and $S=\{v:v\mid 30p\}$ of [the inverse-character Robert formula](2026-12-10-the-inverse-character-robert-unit-and-the-opposite-selmer-obstruction.md). For the numerical applications impose the finite smoothing exclusions of that formula. All cohomology has the unramified conditions outside $S$. The subscript $0,\emptyset$ means a zero local complex at $\mathfrak p$ and a full local complex at $\bar{\mathfrak p}$. The old inertia characters have nontrivial prime-to-$p$ order, so that the old local complexes are acyclic for the coefficients below.

There is a fixed class
$$
 \Xi=\mathcal E_{\mathcal M}^{1}\!\left(
    \operatorname{Tr}_{K(E[90])/K}[\Omega/90]\right)
       \in H^2_{\mathcal M}(E,\mathbf Q(2))=K_2(E)^{(2)}_{\mathbf Q}.
$$
Here $dx/(2y)$ and the same complex period and CM action as in the Robert formula are used. Project its étale regulator, via the Weil pairing $H^1_{\mathrm{et}}(\bar E,\mathbf Z_p)(2)\simeq T_pE(1)$, onto the **target** summand $T(1)$. This fixes which of the two conjugate CM idempotents is used on the source of the Weil isomorphism. Write $z_p$ for this projection. In any integral basis of the free rank-one module $H^1(K_{\mathfrak p},T(1))$,
$$
 \operatorname{Fitt}_{0,\mathbf Z_p}H^2_{0,\emptyset}(K,T(1))
            =\bigl(\operatorname{loc}_{\mathfrak p}z_p\bigr).        \tag{1}
$$
This includes vanishing ideals. It also gives the Fitting ideal with $T/p^a(1)$ coefficients by reduction modulo $p^a$. The proof identifies the class in (1) before specializing its two-variable cohomology complex. In particular it allows positive rank in the specialized global $H^2$.

## The elliptic-unit generator and the global cofactors

Let $\mathcal K=K(E[p^\infty])$, $G=\Delta\times\Gamma$ its Galois group, with $\Delta$ the prime-to-$p$ part and $\Gamma\simeq\mathbf Z_p^2$. The decomposition follows from ordinary CM: inertia at each of the two primes has full $\mathbf Z_p^\times$ image in its own factor and is trivial on the other. Let $\tilde\alpha$ be the Teichmüller lift of $T/p$, $e$ the idempotent of $\tilde\alpha^{-1}$ on $\Delta$, and $\Lambda=e\mathbf Z_p[[G]]\simeq\mathbf Z_p[[\Gamma]]$. Use the Iwasawa cochain complex for $\mathbf Z_p(1)$ in this component, with its inverse group-ring action on induced coefficients. Its specialization at $[g]\mapsto\psi_p(g)^{-1}$ is $C^\bullet=R\Gamma(\mathcal O_{K,S},T(1))$. The specialization is derived change of coefficients, equivalently the projection formula for the continuous induced complex. It carries an inverse family of Kummer classes to the Soulé twist and corestriction.

Write $E_\infty,C_\infty,A_\infty$ for the inverse limits of the global completed units, elliptic units and $p$-parts of the ideal class groups, with norm transitions. The cohomology of the Iwasawa complex in degrees one and two is respectively $eE_\infty$ and $eA_\infty$. Indeed Kummer theory at finite level gives the $S$-units in degree one and an extension of the $S$-class group by the degree-zero $p$-adic divisor module on the places in $S$ in degree two. The ordinary and $S$ modules coincide after applying $e$. For each place in $S$ its decomposition group has prime-to-$p$ part on which $\tilde\alpha$ is nontrivial. This follows from finite inertia at $2,3,5$, full tame inertia at $\mathfrak p$, and $\alpha(\operatorname{Fr}_{\bar{\mathfrak p}})=a_p\bmod p\ne1$ at $\bar{\mathfrak p}$. In an abelian product $\Delta\times\Gamma$ the prime-to-$p$ component of a decomposition group lies in that group. Thus the permutation lattices are killed at every level. Norm inverse limits of the compact cohomology modules are exact for these systems. The limits of global roots of unity give zero in $e$, since their tame character is the cyclotomic character, different from $\tilde\alpha^{-1}$ already on formal inertia.

The two-variable Rubin main theorem gives
$$
 \operatorname{char}_\Lambda(eE_\infty/eC_\infty)
                 =\operatorname{char}_\Lambda(eA_\infty),
 \qquad eC_\infty\simeq\Lambda .                                   \tag{2}
$$
For the equality and freeness see [Kings, Theorem 2.1.3(i), Proposition 5.2.1 and Lemma 5.2.3](https://arxiv.org/pdf/math/0003113). The finite cohomological dimension and the finite residual cohomology of the global complex give a perfect two-term free model
$$
                 D:\Lambda^{d+1}\longrightarrow\Lambda^d
$$
in degrees one and two. More explicitly use the continuous induced complex over the complete regular local ring, or finite free resolutions and derived Nakayama. Its residual $H^0$ is zero (on formal inertia the residual coefficient is $\alpha^2$), and there is no residual cohomology above degree two. The global Euler characteristic over the imaginary quadratic field gives the difference of ranks one. By (2) the cokernel of $D$ is torsion. Let $M$ be the column of its signed maximal minors, and let $g$ be their greatest common divisor. For $d=0$ the column and its gcd are both 1. Over the UFD $\Lambda$, $\ker D=\Lambda (M/g)$: this holds over the fraction field, and a scalar times the primitive column has integral entries only if the scalar is integral, by the valuations at every height-one prime. At those primes Smith reduction gives $\operatorname{char}(\operatorname{coker}D)=(g)$. Hence (2) shows that the actual generator of $eC_\infty$ in $\ker D$ is $M$ up to a unit. This step records its possible nontrivial index in the global unit module.

Kings, Theorem 1.2.2, Corollary 5.1.3 and Corollary 5.2.2, identify the specialized elliptic-unit line with the lattice generated by the étale regulator of his Deninger element in $H^1(K,T(1))\otimes\mathbf Q_p$. His $k=0$ element differs from $\Xi$ only by fixed factors supported at $2,3,5$ and the removed Euler factor $L_p(\bar\psi,0)^{-1}$. The two factors $1-\bar\psi(\mathfrak p)$ and $1-\bar\psi(\bar{\mathfrak p})$ are units in the marked completion: one Hecke value is a uniformizer and the other reduces to $a_p\ne1$. Thus the two lattices have exactly the same image there. There is no passage from a Deligne regulator alone to an étale nonvanishing in this assertion. The identification of the two images includes the case of a zero image. In the integral global $H^1$, as well, the specialized column $M$ and $z_p$ generate the same lattice, since this group is torsion-free by the vanishing of residual $H^0$. [Kings, §§1.2 and 5.1–5.2](https://arxiv.org/pdf/math/0003113).

## The strict local row

The local residual $H^0$ at $\mathfrak p$ vanishes on account of the $\alpha^2$ inertia action, and its residual $H^2$ vanishes by local duality since $\alpha^{-1}$ is nontrivial there. The local Euler characteristic gives a single free module $\mathbf Z_p$ in degree one for $R\Gamma(K_{\mathfrak p},T(1))$. Thus after specialization the restriction map is represented by an integral row $\ell$ on $\mathbf Z_p^{d+1}$. Changing its chain representative adds a combination of rows of $D$, without changing $\ell M$. Appending $\ell$ to the specialized $D$ gives a square matrix for the strict complex. Its determinant is, up to sign, $\ell M$ by cofactor expansion. This proves (1), including the case where all global maximal minors vanish after specialization. If the global $H^2$ is finite, any index from the global class is already present in this determinant; no primitivity of a chosen global generator is assumed. Reduction of the same matrix computes the cohomology with finite coefficients.

In particular a unit in (1) makes both $H^1_{0,\emptyset}(K,T/p^a(1))$ and $H^2_{0,\emptyset}(K,T/p^a(1))$ zero at every depth. In the exact sequence given by tensoring $T/p^a$ with the Kummer extension of $v=\pi/\bar\pi$, each reversed $T/p^a$ Selmer class therefore has a unique reversed lift. This statement concerns the specified opposite obstruction and provides no dimension bound for the group of classes being lifted.

## Two integral specializations

The script [verify_inverse_character_robert_unit.py](../scripts/verify_inverse_character_robert_unit.py) checks the first two primes above $7$ satisfying the ordinary splitting condition, split $E[2]$, nontrivial Frobenius in $K(\sqrt[3]{10})/K$, and the displayed $r=91$ smoothing exclusions of the inverse-character formula. Selection uses none of the moment values.

For $k=p-2$, $D^k\log\vartheta_r(A)=-(r^2-r^k)D^{p-4}x(A)$ since $D$ is additive differentiation and $D^2\log\sigma=-x$. The scalar after division by $k!$ is a unit. The script computes $(\sum_{A\in\mathcal A} D^{p-4}x(A))^6$. For the old orbit it reuses the independent Frobenius generation by the two primes over each of $7,13,19$. The generator group has order $648$; its six unit translates partition all primitive residues modulo $90$. Hence changing a primitive marking only multiplies this trace by a sixth root of unity. The Frobenius of the reduction is selected by norm, trace and its zero tangent. Over its exact old splitting field the cofactor $(\operatorname{Fr}^d-1)/90$ produces a $90$-torsion point. The checks at $(2),(\sqrt{-3}),(5)$ certify the full CM annihilator $(90)$. The computation uses $D^2P=4(x^3+225)P''+6x^2P'$ on polynomials in $x$; the last derivative is $2y\,d/dx$. In both cases the script checks $648$ distinct $x^3$ coordinates and Frobenius invariance of the sum.

| $p$ | $a_p$ | degree of the old splitting field | sixth power in $\mathbf F_p$ |
|---:|---:|---:|---:|
| $31$ | $-4$ | $6$ | $1$ |
| $67$ | $-16$ | $24$ | $9$ |

The inverse-character formula and (1) now give a nonzero, primitive marked local regulator of the **same fixed** $\Xi$ at $31$ and $67$. The opposite obstruction vanishes at all depths at both primes. This calculation proves no infinitude in the study prime and makes no assertion of nonvanishing for the original reversed generalized Kato class.

[Actions run 48483150377, job 148935445457](https://github.com/Rogerhu12/math-research-public/actions/runs/48483150377/job/148935445457). The script was committed at 29202146bb4c67e214832a2e874d10f7f5969d08 and the run used e428306329376e3caa7ffabd868d5e39d7048c9f. The raw JSON stdout SHA-256 is 6285f60c87b426547f1e2606362d2f6b85723297e749d6e13704c0318c57b79c.
