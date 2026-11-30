# Compact-normalized auxiliary endpoint and the genus-one tame trace

This uses only [the corrected original shifted product and its actual two cusps](R1082-fixed-dyadic-and137-translation-in-the-original-theta-product.md). Source checkpoint: e4e1f69da0043e8b32266937339d22f4e1e4b3f0. The root audit verifies the original newvector normalizations, every finite flag, the full coset index, and the exact oldvector Gram. The genus-one coefficient identity below is restricted to cusp forms, as required.

Keep the corrected product $H^M=G_L(Mz)G_K(z)$ with $M=8\cdot137^2$; $T^M$, $W^M$ and $P^M_j$ are as in AC. Use $q$ for a Fourier variable only when specifying a Fourier coefficient; in the local calculation write $s=\ell$.

**AE1. All noncentral local endpoint costs.** Use the normalized unramified induction for $f_s$, with Satake parameters $\alpha,\beta$, $\alpha\beta=1$, $a=\sqrt{s}(\alpha+\beta)$. Take its spherical vector equal to one on $K_s=\mathrm{GL}_2(\mathbf Z_s)$. In the original endpoint coordinates let $\gamma=\mathrm{diag}(s^{-1},1)$, so the three old vectors are translated by $1,\gamma,\gamma^2$. Translate all three entries of the trilinear form by $\gamma^{-1}$ to put the compact subgroup of the middle vertex at $K_s$. Use the physical additive character $\psi_0$ of conductor $\mathbf Z_s$, and for the finite Kirillov model use $\psi(x)=\psi_0(x/s)$ in the first slot and its opposite in the other. Take Haar volumes $1$ on $K_s$ and $\mathbf Z_s^\times$.

Unfolding the induced spherical member gives the local trilinear functional
$$
 \int_{K_s}v(k)\int_{\mathbf Q_s^\times}
 W_1(a(t)k)W_2^-(a(t)k)\,\alpha(t)|t|^{-1/2}\,d^\times t\,dk,
 \qquad a(t)=\operatorname{diag}(t,1)
$$
where $\alpha(s)=\alpha$ in the unramified character notation. This follows from the Iwasawa measure on $ZN\backslash G$, the normalized principal-series transformation and the cancelling Whittaker characters. With a supercuspidal entry its matrix coefficients in the displayed Kirillov range have compact support. Replacing the original $\psi_0$ and its opposite by $\psi$ and its opposite multiplies this normalization by $\alpha\sqrt{s}$, by $t\mapsto st$. This is a $p$-unit.

For a nontrivial auxiliary character, the full middle finite cuspidal type has its Kirillov support at $t\in\mathbf Z_s^\times$. Invariance under upper unipotents congruent to $1$ modulo $s$ excludes negative valuations; the finite cuspidal type has no trivial upper-unipotent character and therefore excludes positive valuations. The canonical $D$-fixed line, where $D$ is the finite split diagonal torus, has value one on these units. Indeed in the middle frame its Whittaker value is $W^{\psi_0}_{\mathrm{phys}}(a(u))=1$, since the shifts $a(s)$ of the physical newvector and $a(1/s)$ for the change of additive character cancel. The same argument works with the opposite additive character. For any pair with at least one active supercuspidal entry denote its inner integral by $X(k)$. It is left-invariant by the upper finite Borel, since the torus permutes the units and the two unipotent phases cancel. It factors through the finite group, using the middle finite types.

For two active matching types the finite Borel-invariant form is already invariant by the full group. This follows from irreducibility of each finite cuspidal Kirillov model on the affine subgroup and the existence of the full-group dual pairing at a match. With $X(1)=1$ one gets $X(k)=1$. For two nonmatching types the finite-group average of $X$ vanishes. At the exceptional flag represented by the finite Weyl matrix $w$ both split-diagonal-fixed lines have Weyl scalar $-1$ as in AC3. Thus $X(w)=1$ also at a nonmatch. With only one active entry the finite-group average likewise vanishes since the other type belongs to $1+\mathrm{St}$. Its physical old vector is exactly $w_0-s^{-1}w_2$; in the middle $w_0=\pi(a(s))w_{\rm sph}$, $w_2=\pi(a(s^{-1}))w_{\rm sph}$. Their values on units for $\psi$ are $1$ and $0$. The Weyl element interchanges them with the common central scalar $\lambda(s)=-1$. The active line contributes its own $-1$, giving $X(w)=-s^{-1}$ on this pair. This includes the endpoint and the true depletion orientation.

For the original endpoint in this frame the spherical member is $\pi(a(s))v_{\rm sph}$. On $B(\mathbf F_s)\backslash\mathrm{GL}_2(\mathbf F_s)$ it takes the value $U=\sqrt{s}\,\beta$ at the sole exceptional flag $w$ and $V=\alpha/\sqrt{s}$ elsewhere. This is the two-case Iwasawa decomposition of $k\,a(s)$ according as the lower-right entry of $k$ is zero or nonzero modulo $s$. Each flag has measure $1/(s+1)$. The local endpoint in the specified $\psi$ normalization is consequently
$$
 \begin{cases}
 a/(s+1), &\text{two active, matching},\\
 (U-V)/(s+1), &\text{two active, nonmatching},\\
 -(U-V)/(s(s+1)), &\text{one active}.
 \end{cases}
$$
These are all nonzero with $p$-adic valuation $-b$: $U-V=(s\beta-\alpha)/\sqrt{s}$ is a unit since $s=-1\bmod p$ and $a$ is a unit. The true level index for the unnormalized Petersson sum at $s$ is $s(s+1)$ and exactly restores this loss. This local calculation fixes a concrete Rankin functional in its one-dimensional line. The universal ratio between a global period and a product of chosen local functionals remains a separate quantity, and the conclusion makes no assertion that this global ratio is a unit.

**AE2. A fixed genus-one projection with no Sturm sum.** Let $r=137$, $\chi=\chi_r$, $f_*=f_{32}$ and $a_r^*=a_r(f_*)$. Write $\mathrm{Tw}_\chi B$ for the classical coefficient twist, including zero on indices divisible by $r$. Its formula on the full congruence tower is $\tau(\chi)^{-1}\sum_{u\bmod r}\chi(u)B(z+u/r)$, with $\tau(\chi)^2=r$. It is self-adjoint for the index-normalized Petersson measure: translations on the congruence tower are unitary and $u\mapsto-u$ preserves the real even weights. Equivalently refine the two levels to a common subgroup before changing variables and divide both integrals by their indices. Since $r^2$ divides $N_0$, it preserves the trivial-character space there. To see this explicitly, in moving a rational translation past a group element the residue label changes by multiplication by an invertible square, and the new lower-left entry stays divisible by $N_0$. One has $\mathrm{Tw}_\chi f_*=f$ and
$$
 \mathrm{Tw}_\chi^2 f_*=f_* - a_r^* f_*(rz)+r f_*(r^2z)
$$
by the ordinary Euler recurrence at $r$ with trivial character.

The $r^2$ normalized degeneracy Gram has first row $r(r+1),\,r a_r^*,\,(a_r^*)^2-(r+1)$ relative to $\langle f_*,f_*\rangle_{32}$. The preceding depletion and self-adjointness give the following exact nonzero rational factor in the unnormalized coset-sum convention:
$$
 C=\frac{\langle f,f\rangle_{N_0}}{\langle f_*,f_*\rangle_{32}}
 =[\Gamma_0(32r^2):\Gamma_0(N_0)]\,\frac{r-1}{r}\big((r+1)^2-(a_r^*)^2\big).
$$
The dimension of $S_2(\Gamma_0(32))$ is one. For example its index is $48$, there are $8$ cusps and no elliptic stabilizers, giving genus $1$. It follows for every weight-two cusp form $B$ at the fixed level $N_0$ that
$$
 C\,\frac{\langle f,B\rangle_{N_0}}{\langle f,f\rangle_{N_0}}
   =[q]\,\operatorname{Tr}_{N_0/32}(\mathrm{Tw}_\chi B).
$$
In particular outside a fixed finite set this comparison costs a $p$-unit. The entire Gauss sum and all tame trace cosets are part of the formula.

To use this on the moving product write $\widetilde H,\widetilde W$ for its two cusps $H^M,W^M$ after $\mathrm{Tw}_\chi$ and the full tame trace from $N_0p\ell^2$ to $32p\ell^2$. Similarly apply that operation to $T^M$ with $p$ omitted, or view it at the extra old $p$-level. Tame coset sums commute with degeneracy and $U$ at other primes; the twist itself contributes $U_t\mathrm{Tw}_\chi=\chi(t)\mathrm{Tw}_\chi U_t$ for $t\nmid r$. This follows directly from the $q$ coefficients. The sum over copies of a fixed tame compact quotient is the same at the two moving levels since those prime factors are coprime to the quotient. Apply these facts to $D^M=B(z)+\ell B'(\ell z)$ of AC4. Its second term after tame twisting/tracing remains supported at multiples of $\ell$, so contributes zero at index one. The result is the single fixed-level coefficient
$$
 C\,a_\ell P_0^M\equiv
 \chi(\ell)\left(\widetilde W_{\ell^3}-\widetilde W_\ell+
  \chi(p)\big(\widetilde H_{p\ell^3}-\widetilde H_{p\ell}\big)\right)
 \pmod{(p,I^{h-1})}.
$$
On this D4 progression $\chi(p)=-1$. The two partial Fricke factors in $W^M$ are exactly those of AC2. The two input slots continue to be the fixed translated and untranslated theta factors through every tame coset. Replacing $\widetilde H$ by an untranslated binary theta product or suppressing its Gauss projector would give a different coefficient. The displayed combination is a scalar in the full augmentation quotient and its nonzero pure quadratic terms have not been proved.

## Cuspidality in the application

The genus-one argument uses the dimension of the cusp space. Each original weight-one theta factor is cuspidal, including its depleted trivial-auxiliary specialization, since the underlying dihedral inducing character remains distinct from its conjugate. Their shifted product is cuspidal. The traces, twists, U operators and oldspace decompositions above preserve the cusp space, so the actual B and B′ meet the stated hypothesis. An arbitrary holomorphic weight-two form with an Eisenstein component would not meet that hypothesis.
