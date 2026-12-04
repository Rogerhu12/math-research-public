# R3 — Supersingular ground Fitting bounds for the original tame Mazur–Tate elements

**Status: proved intermediate result.** The actual infinite-prime nonvanishing remains open.

**Theorem.** Let $E=E_{137}$ or $E_{219}$ and let $p\ge5$ be a good supersingular prime. For these CM curves $p$ is inert in $\mathbf Q(i)$ and $a_p=0$. Let $m$ be squarefree and prime to $pN_E$. At each $\ell\mid m$ choose any cyclic $p$-quotient $P_\ell$ of $(\mathbf Z/\ell)^\times$, allowing the trivial group, and put $P_m=\prod_{\ell\mid m}P_\ell$, $R_m=\mathbf Z_p[P_m]$ and $I_m=\ker(\mathrm{aug})$. Let $X$ be the full Pontryagin dual of the **usual** ground Selmer group and write its structure as a $\mathbf Z_p$-module as
$$
 X=\operatorname{Sel}_{p^\infty}(E/\mathbf Q)^\vee
  \simeq\mathbf Z_p^s\oplus\bigoplus_i\mathbf Z_p/p^{a_i}.
$$
With trivial $P_m$-action on $X$, the original Néron-period Mazur–Tate element satisfies
$$
 \Theta_{E,m}\in\operatorname{Fitt}_{R_m}(X)
      =I_m^s\prod_i(I_m,p^{a_i}).                                      \tag{1}
$$
[The ordinary version](R2-original-squarefree-fitting.md) uses a separate CM finite-layer argument. The new information over weak vanishing is the finite list of elementary divisors in (1).

## Signed input at each tame divisor

For $b\mid m$ take first the maximal $p$-quotients at all primes dividing $b$. Write $P_b^{\max}$ for their product and let $K_b\subset\mathbf Q(\mu_b)$ be the corresponding subfield. Put $\Gamma=\operatorname{Gal}(\mathbf Q_\infty/\mathbf Q)$, where $\mathbf Q_\infty$ is the cyclotomic $\mathbf Z_p$-extension, $T=\gamma-1$, $\Lambda_b=\mathbf Z_p[P_b^{\max}][[\Gamma]]$, and $J_b=(I_b^{\max},T)$. We work on the trivial component for $\Delta=\operatorname{Gal}(\mathbf Q(\mu_p)/\mathbf Q)$; equivalently, project the full tame and $\Delta$ group rings to the indicated quotients. In this paragraph $S$ is the set of primes dividing $b$.

The arithmetic input is the **first containment** of private Mazur–Tate R38 (5.3), with its CM global input from R49 A §§1 and 5, at the same integral Néron normalization:
$$
 \mathcal L_{S}^{\pm}\in \operatorname{Fitt}_{\Lambda_b}(X_S^\pm).       \tag{2}
$$
Here $X_S^\pm$ are the dual signed $S$-imprimitive Selmer groups over the cyclotomic tower with the displayed tame and $\Delta$ projections. R38 §2 constructs the actual signed local conditions using the equivariant Coleman maps. On the trivial $\Delta$ component $N_\Delta=p-1$ is a unit. At the unramified local $p$-extension the residue augmentation of $\phi+\phi^{-1}$ is $2$, also a unit. R38 §5 takes determinants of the signed Selmer triangle and cancels the identical fractional local factors in the total quotient ring, yielding (2) in the original group ring. R49 A §5 proves that its CM global basicness supplies the needed Néron-normalized Kato element. Its comparison is $z_{\rm EU}=z_\Sigma/2$ over the same integral lattice, and A §1 supplies residual irreducibility. If one works after the unramified quadratic coefficient extension splitting the CM order, faithful flat descent recovers (2). The last, weaker containment in $J_b^s$ of R38 (5.3) is not sufficient for (1).

The exact private versions used are [R38, §§2, 5–6](https://github.com/Rogerhu12/math-research/blob/c4cf33644b69e66a92fafef7cbd894582117a4b4/topics/mazur-tate-weak-vanishing/results/R38-supersingular-arbitrary-tame-core-and-all-good-moduli.md) (blob 837685e597ce7428421c6c36c82711eb4ff06181) and [R49, A §§1 and 5](https://github.com/Rogerhu12/math-research/blob/c4cf33644b69e66a92fafef7cbd894582117a4b4/topics/mazur-tate-weak-vanishing/results/R49-cm-odd-good-primes-all-moduli.md) (blob 4bbf6174628b19e3bfe66625ebd8fedea0e17251), both at c4cf33644b69e66a92fafef7cbd894582117a4b4.

## The complete ground module is a quotient

Write $D=E[p^\infty]$. Over $\overline{\mathbf F}_p$ the two CM inertia characters on $E[p]$ at the good inert prime are the distinct niveau-two characters $\omega_2$ and $\omega_2^p$. Complex conjugation exchanges the two CM lines. This proves absolute irreducibility over $\mathbf Q$. If $F/\mathbf Q$ is abelian Galois, $E[p]^{G_F}$ is $G_\mathbf Q$-stable. If it were nonzero, all of $E[p]$ would factor through an abelian group, whose absolutely irreducible representations in characteristic $p$ have dimension one. Thus $D(F)=0$. Inflation–restriction proves injectivity of global $H^1(\mathbf Q,D)\to H^1(F,D)$, also for the abelian towers used in (2).

Kataoka's actual local condition at $p$ tests, with the specified parity, whether $\operatorname{Tr}_{n/n'+1}x$ belongs to $E(k_{n'})$ for $-1\le n'<n$. The diagonal image of every point of $E(\mathbf Q_p)$ has trace equal to an integral multiple of that same ground point at every place. Thus its Kummer image lies in both signed local conditions, including after passage to the direct limit and tensoring with $\mathbf Q_p/\mathbf Z_p$. At other unrelaxed places restriction preserves the Kummer condition. The conditions at $S$ are relaxed. The full usual ground group therefore injects into both signed imprimitive groups. Its image has trivial action, hence survives the required trivial prime-to-$p$ projections (the averaging denominators are units). Dualizing gives $\Lambda_b$-linear surjections $X_S^\pm\twoheadrightarrow X$, retaining the entire finite part. Since $\Lambda_b/J_b=\mathbf Z_p$, a direct presentation of each cyclic summand now gives
$$
 \mathcal L_{S}^\pm\in\operatorname{Fitt}_{\Lambda_b}X
       =J_b^s\prod_i(J_b,p^{a_i}).                                      \tag{3}
$$
In particular the $\Gamma=1$ specialization of (3), followed by $P_b^{\max}\to P_b$, belongs to $I_b^s\prod(I_b,p^{a_i})$ for every $b\mid m$. This uses functoriality of the displayed ideal and keeps the finite factors even when $s>2$.

## Exact specialization at the bottom cyclotomic level

The published finite-level identities are Takenori Kataoka, *Equivariant Iwasawa theory for elliptic curves*, Math. Z. **298** (2021), 1653–1725, Definition 2.2, §8 equation (8.2), Propositions 8.8 and 8.10(2), and Lemma 8.11. [Journal DOI](https://doi.org/10.1007/s00209-020-02666-7) · [Author's text, §§2, 8](https://arxiv.org/pdf/2008.02422).

Use $n=0$ in Kataoka's notation, so $\theta_{m,0}=\theta_{mp}$, $\theta_{m,-1}=\theta_m$. For the two roots $\alpha,-\alpha$ with $\alpha^2=-p$ write $U_0(F)=p(F^\alpha+F^{-\alpha})/2$. Here the superscript $-\alpha$ denotes the second root. Proposition 8.10(2) at even $n=0$ and Lemma 8.11 give, respectively,
$$
 U_0(\vartheta_{m,0})=+\nu_{m,-1}^{m,0}\theta_m,\qquad
 U_0(\mathcal L_{b,0})=\widetilde\omega_0^+\mathcal L^-_{b,0}
                                      =\mathcal L^-_{b,0}.               \tag{4}
$$
The alternating cyclotomic product at $n=0$ is empty. For $A\subseteq\{\ell:\ell\mid m\}$ put $b=m/\prod_{\ell\in A}\ell$ and $c_A=\prod_{\ell\in A}\ell^{-1}(a_\ell-\sigma_\ell)$ in the lower conductor ring. Here $\sigma_\ell$ is arithmetic Frobenius on its remaining coordinates. Since $m$ is squarefree, Proposition 8.8 is the exact sum of full tame transfers $\sum_A\nu_{m,(A)}(c_A\mathcal L^{\alpha}_{b,0})$ for $\vartheta^{\alpha}_{m,0}$. All $c_A$ are integral and independent of the root. We may apply $U_0$ term by term, giving from (4)
$$
 \nu_{m,-1}^{m,0}\theta_m
    =\sum_A\nu_{m,(A)}(c_A\mathcal L^-_{b,0}).                          \tag{5}
$$
This identity uses the original transfers before any projection.

After projecting to the trivial $\Delta$ component and the chosen $P_m$, the left side of (5) is $(p-1)\theta_m^{(P_m)}$. Indeed the kernel of the full map at $p$ is all of $\Delta$ and has order $p-1$. For every $b\mid m$ let $\iota_b^m$ include the group ring on its direct factors. Writing $e_\ell=|P_\ell|$ and $N_{P_\ell}=\sum_{g\in P_\ell}g$, the projected full transfer on the right is precisely
$$
 z\longmapsto
 \left(\prod_{\ell\in A}\frac{\ell-1}{e_\ell}N_{P_\ell}\right)\iota_b^m(z).
                                                                            \tag{6}
$$
Each group element in $P_\ell$ has $(\ell-1)/e_\ell$ lifts. The factors (6) need only be integral. The map $\iota_b^m$ sends $I_b^s\prod(I_b,p^{a_i})$ into $I_m^s\prod(I_m,p^{a_i})$, including for $b=1$. Thus (3), (5) and (6) give (1) on dividing by the unit $p-1$.

There is a separate check on the Euler factor at $p$. The antisymmetric operator $V_0(F)=p(F^\alpha-F^{-\alpha})/(2\alpha)$ gives $V_0(\vartheta_{m,0})=-\theta_{mp}$ and $V_0(\mathcal L_{b,0})=\mathcal L^+_{b,0}$. Equation (8.2) projects $\theta_{mp}$ to $(a_p-[p]-[p]^{-1})\theta_m$. At $a_p=0$ the residue augmentation of this factor is $-2$, a unit in the local group ring. This independently gives the same containment. Either calculation uses the projected ground ideal at each $b$ and the full transfer (6). There is no need for the upstairs ordinary Selmer comparison in Theorem 1.8 or its extra local condition $(*)$.

Kataoka uses inverse Artin symbols in the definition of $\theta$. Inversion preserves the ideal in (1). On the real $p$-quotient the imaginary symbols cancel on each pair $a,-a$. Both original elliptic curves have three real roots; the distinction between the positive generator of the real period lattice and the volume of the entire real locus is the factor two. Using full residues versus one term per sign orbit contributes the corresponding factor two on compatible period normalizations. All such conversions in the stated containment are units for $p\ge5$.

## Consequence for the original quadratic readings

By [R2](R2-original-squarefree-fitting.md) the mixed $T_qT_r$ summand at distinct auxiliaries has order $\gcd(e_q,e_r)$ and each diagonal $T_q^2$ has order $e_q$. If a coefficient of order $p^d$ in one such summand $\mathbf Z/p^j$ is nonzero, then $s=2$ since the rational rank is two. The full finite part of $X$ is the dual of $\Sha(E/\mathbf Q)[p^\infty]$ by the usual Kummer sequence, since the quotient $\mathbf Z_p^2$ is free. Reducing (1) in $I_m^2/I_m^3$ gives
$$
 v_p\bigl(\#\Sha(E/\mathbf Q)[p^\infty]\bigr)=\sum_i a_i
       \le j-d .
$$
This applies to the same original two-sign modular-symbol projections of R2 wherever the fixed old-conductor scalars are units. An infinite supply of nonzero original readings remains unproved.
