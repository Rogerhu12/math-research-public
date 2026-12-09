# R57.264 — The critical residue in the original target Kato line

**Status: proved.** This is a statement about the actual characteristic-zero global cyclotomic lattice, not a proof of either original completion target.

Keep all notation, the sufficiently large study primes $p\equiv5\pmod{12}$, and the selected regular Artin refinement of [R57.261](R57-two-hundred-sixty-first-supplement-critical-beilinson-flach-classes-and-the-full-cyclotomic-special-fibre.md), [R57.262](R57-two-hundred-sixty-second-supplement-the-critical-cyclotomic-pole-bound-and-its-bounded-residue.md), and [R57.263](R57-two-hundred-sixty-third-supplement-the-ordinary-companion-and-the-exact-critical-pole.md). Thus $A=E_d$ is the original curve for $d=137$ or $219$, and the corresponding rank-zero donor is $B=E_b$ with $b=411$ or $73$. The phrase “companion note” below always means R57.263, and “critical-pair note” means R57.261. All old tame supports, smoothing choices and exact local conditions are those proved there.

The conclusion is $X_{0,B}=0$ and $\operatorname{ord}_{H_A}X_{0,A}=2+\operatorname{length}_{E[[T]]}X_s(A)$. In particular this order is at least $3+\operatorname{corank}_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty]$. The order on the free global lattice must not be replaced by the order of its singular regulator. The proof follows.

Use the bounded residue and the ordinary comparison (1)–(10) of the companion note. This calculation is local at the cyclotomic augmentation with coefficients in a sufficiently large characteristic-zero $p$-adic field $E$ (extend faithfully to a completed unramified field for the chosen Katz periods if necessary). Let $S=E[[T]]$, where $T$ is the pro-$p$ cyclotomic coordinate on the *original* trivial tame component. Put $s=1+j'$ in the companion interpolation, so that removing its Tate twist as in (4) takes $s=0$ to the original unshifted augmentation. The cyclotomic variables may be simultaneously inverted under the other reciprocity convention. A change of coordinate by $T\mapsto(1+T)^{a}-1$, $a\in\mathbf Z_p^\times$, preserves every order considered below.

Let $H_D$ be the compact cyclotomic $p$-relaxed Selmer module of $V_pD$ at this augmentation, with its usual finite local conditions away from $p$, for $D=A,B$. The determinant/ordinary Selmer triangle in the critical-pair note gives:
$$
 H_D\simeq S,\quad L_D=H^1_{\mathrm{loc}}(V_pD^-)\simeq S,\quad
 0\to H_D\xrightarrow{\mathrm{loc}^-}L_D\to X_o(D)\to X_s(D)\to0.
 \tag{1}
$$
Here $X_o$ is the dual of the ordinary *discrete* Selmer group and $X_s$ the dual of the corresponding strict discrete group (the degree-two compact relaxed complex). The singular local Iwasawa cohomology in (1) is for the unramified ordinary quotient. Purity and local duality for these potentially good CM curves kill local $H^1$ at $\ell\ne p$ over the central rational field, and thus after completion; the old supports match. The usual cyclotomic CM main conjecture (Rubin 1991, Thm 12.3; see the precise elliptic statement of Kim–Kurihara, Thm 2.3(1)) gives $\mathrm{len}\,X_o(D)=\mathrm{ord}_T\mathcal L_D$, for the primitive unit-root cyclotomic $L$-function. The unramified Frobenius is not one, so the normalized Perrin–Riou map on $L_D$ becomes an isomorphism onto its rank-one target at $T=0$, as is also seen from the nonzero dual exponential and the two regular Euler factors. Choose a nonzero plus Betti frame for Kato's class $z_D$, with the usual $\mathrm{Tw}_{\rm cyc}$ convention at this augmentation; its ordinary regulator is $\mathcal L_D$ up to a unit. The factor can be taken to be an element of $E^\times$ together with units from the indicated fixed old deletions. In particular $z_D\ne0$. If $k_D$ is the $T$-adic index of the map in (1), this proves
$$
       \mathrm{ord}_{H_D}z_D
         =\mathrm{ord}_T\mathcal L_D-k_D=\mathrm{len}_S X_s(D).
 \tag{2}
$$
Here the order on the left refers to divisibility in the free **global** lattice $H_D$.

We determine the two local lines removed or detected by KLZ at the selected refinement. Orient the first (Artin) inducing character by $\varphi^c=t=m_b/\vartheta$. At the fixed place $\mathfrak p$ its minus quotient is $t$, since $\varphi^c(\mathfrak p)=\varphi(\bar{\mathfrak p})=\alpha_f$. Its other line is $t^c$. The companion before undoing its Tate twist has ordinary unit root $1/\alpha$, and its inducing characters are $(\psi\vartheta)/N$ and $(\psi^c\vartheta^{-1})/N$. The first is étale at $\mathfrak p$, of unramified Frobenius $1/\alpha$; the second is its plus line. After undoing the Tate twist the minus line is therefore $\psi\vartheta$ and the plus line is $\psi^c\vartheta^{-1}$. Thus the two actual local pieces used by KLZ are
$$
   (--)=\psi m_b=V_B^+,\qquad
   (-+)=\psi^c m_b\kappa=V_A^- .
 \tag{3}
$$
The first is the formal summand of the ordinary donor and the second the étale summand of the usual target. These are **different** from the facts one gets by keeping the ordinary refinement of $E'$ in the first slot.

Write $Y_A,Y_B$ for the two complete global summands of the bounded residue, in the untwisted variable $s$. KLZ Prop. 8.1.7 gives $\mathrm{loc}_p^+(Y_B)=0$ on its formal summand. That formal map is injective on the global line $H_B$. Indeed for the nonzero global $z_B$ its critical-slope Perrin–Riou regulator is, by Lei–Loeffler–Zerbes, *Critical slope p-adic L-functions of CM modular forms*, Prop. 2.29 and Thm 3.2, a nonzero frame constant times $\ell_0$ times the cyclotomic specialization of the reverse Katz series. This is the regulator of the other local CM summand, since the ordinary regulator already uses the étale summand (LLZ (3.1) and Thm 3.2). Here $\ell_0$ is a fixed nonzero multiple of $\log(1+T)$. The donor reverse Katz series has a simple zero, by Agboola and the Agboola–Howard anticyclotomic factor as proved in the companion note. Hence this regulator, and thus the donor formal localization of $z_B$, is nonzero over $\mathrm{Frac}(S)$. A morphism with this property on a torsion-free rank-one global module has zero kernel: a vector mapping to zero is zero over the fraction field and hence over $S$. Consequently
$$
                  Y_B=0 \quad\text{in }H_B .
 \tag{4}
$$

For the other row, pair the singular localization with KLZ Thm 8.2.8 and Thm 10.2.2. As a map on the $S$-line $L_A$, after removing the companion Tate twist this is the usual unramified Perrin–Riou regulator of $V_A^-$: in KLZ Def. 8.2.7 the intermediate twist is $-1-k'=1$ and the net cyclotomic variable is $s=1+j'$. The crystalline line therefore has unramified Frobenius eigenvalue equal to the unit root of $A$, and this is different from one and $p$ by its complex absolute value $\sqrt p$. The two Euler ratios are finite and nonzero at $s=0$. The integral-variable map on $L_A$ is the usual ordinary regulator up to a unit. More explicitly, the eigenbasis pairing $\eta_\tau\otimes\omega_\sharp$ has no pole since $\tau$ is ordinary regular and its primitive Hecke branch is étale; the second Ohta map is an isomorphism by KLZ Prop. 10.1.1(1) and the first is the standard primitive idempotent functional at the Artin point. Its value as a functional on the crystalline line is nonzero: its specialization is independent of $s$, and its zero would make the entire nonzero specialized function (9) zero. The comparison scalar on this one line is thus invertible already in $S$. These assertions need no classical weight-zero logarithm interpolation: they use the functorial regulator on the rank-one unramified character of Def. 8.2.7, with the given twist.

By (9) and (10) of the preceding note the regulator of $Y_A$ is the primitive ordinary cyclotomic $\mathcal L_A$ times $K_S(\psi_B^c\langle N\rangle^s)$ and an analytic unit. The $c$-smoothing factor is a unit at this augmentation, as are the old corrections and the specialized adjoint Katz constant. The positive CM Katz factor and the conventional unit-root $\mathcal L_A$ agree up to a unit here, by ordinary CM interpolation (or LLZ Thm 3.2 and the $p$-unit-root regulator). The same $\mathcal L_A$, with the same orientation, occurs for $z_A$. Injectivity in (1), or comparison in the fraction field followed by integrality, now gives
$$
        Y_A=U_A(T)\,K_S(\psi_B^c\langle N\rangle^s)\, z_A
            =T\,U_A'(T)\,z_A,\qquad U_A,U_A'\in S^\times .
 \tag{5}
$$
No common normalization of the two donors' real periods is required, and neither unit in (5) is claimed to be integral uniformly in the study prime. Notice that the possible vanishing at the origin of $\mathcal L_A$ has been cancelled in the *fraction field of the germ*: no division by a vanishing numerical value was made.

Let $X_0=(u^{e-1}\mathscr B_{\beta,\gamma})(0)$ for this $\gamma$. For its joint Taylor expansion at the original $s=0$, use the map of analytic distribution germs into the completed coefficient algebra $E[[T]]$. It carries $\log(1+T)$ to $T$ times a power series with invertible constant. Comparison of cohomology after this base change follows either from the finite global complex for the bounded class in (5), or by the explicit normalized-cochain identity $X_0=\log(1+T)Y$ of the preceding note. Equations (2), (4), (5) give
$$
    X_{0,B}=0,\qquad
    \mathrm{ord}_{H_A} X_{0,A} =2+\mathrm{len}_S X_s(A).
 \tag{6}
$$
This order is finite. The left side is taken in the globally defined rank-one lattice after Taylor expansion; the order measured only by the singular regulator is instead $2+\mathrm{ord}_T\mathcal L_A$. Each pair's cohomological Taylor leading coefficient, after dividing out its actual order in (6), lies nontrivially in the central usual Selmer group of $A$: $H_A/TH_A\to H^1(\mathbf Q,V_pA)$ is injective by the specialization sequence, and at the center global reciprocity and the nonzero finite localization of a rational Mordell–Weil point force every relaxed global class to be finite. This argument does not identify that normalized class with a rational point.

Finally $X_s(A)/TX_s(A)$ is dual to the rational ground strict Selmer space. This uses derived base change for the compact relaxed complex, whose degree-three cohomology is zero by duality and absence of invariants. At the ground point the usual finite local condition is one-dimensional and the rational Mordell–Weil subgroup has rank two and surjects onto it. The elliptic Kummer exact sequence gives precisely
$$
  \dim_E\,X_s(A)/TX_s(A)
      =1+\mathrm{corank}_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty].
$$
Thus (6) is at least $3+\mathrm{corank}_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty]$. The nonzero third Taylor coefficient of this *global* leading-weight-pole germ, if established at this prime, would prove finiteness of the full usual $p$-primary group. The exact pole in the weight variable and the simple donor reverse zero already proved do not give the order-three assertion. The possible extra lengths of the strict elementary factors, and the entire usual excess, occur explicitly in (6).


## References and exact use

- R57.261–263, linked above: the actual global Selmer triangle, geometric companion comparison, and the donor reverse Katz simple zero, including their complete proofs and primary references.
- A. Lei, D. Loeffler and S. L. Zerbes, *Critical slope p-adic L-functions of CM modular forms*, arXiv:1112.5579 (2011), Proposition 2.29 and Theorem 3.2, with Definition 3.1 and Definition 3.3: the two actual local projections of the same Kato class and its critical-slope regulator. [Primary text](https://arxiv.org/pdf/1112.5579).
- G. Kings, D. Loeffler and S. L. Zerbes, *Rankin–Eisenstein classes and explicit reciprocity laws*, Cambridge Journal of Mathematics 5 (2017), Propositions 8.1.7 and 10.1.1, Definition 8.2.7, and Theorems 8.2.8 and 10.2.2, in the corrected version already used in R57.261–263. [Primary text](https://arxiv.org/pdf/1503.02888).

The root read this entire proof and the LLZ projection and regulator statements. Global review checked the distinction between global and local orders, the actual formal/étale orientation, and the strict ground fibre. No converse from finite Sha to exact order three is asserted: the length may exceed the dimension of its ground fibre. No numerical certificate is used or rerun here.
