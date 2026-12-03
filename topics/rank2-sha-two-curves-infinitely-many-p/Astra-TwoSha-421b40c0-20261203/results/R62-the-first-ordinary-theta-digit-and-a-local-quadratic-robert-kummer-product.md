# R62. The original first ordinary theta digit and a local quadratic Robert Kummer product

Let $(d,b,\ell)$ be either $(137,1,137)$ or $(219,3,73)$ and take any sufficiently large split ordinary prime as in R60. Set $K=\mathbf Q(i)$, $p=\pi\bar\pi$, $\mathfrak p=(\pi)$ connected in the chosen differential embedding, and $\mathfrak p^*=\bar{\mathfrak p}$. Use the original $\mathfrak p$-Tate line $T=T_{\mathfrak p}E_d$, the anticyclotomic tower $D_\infty/K$, and its degree-$p$ layer $D_1$. Use arithmetic Frobenius for the Galois and ideal-valued $\psi$'s. Coordinate $1+T_{\rm wt}$ on $\Gamma^-=\operatorname{Gal}(D_\infty/K)$ uses the generator $\gamma$ with $\langle\psi_1/\bar\psi_1\rangle(\gamma)=1+p$, as in #17 R9. This weight variable is distinguished from the lattice $T$.

Take the actual primitive CRT point $Q_2=P_\pi+P_{\bar\pi}$ on $E_1[p^2]$ of [#16 R28, immediately before (6)](../../Astra-2Sha-a091f83b-20261203/results/R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md), in the original tame marking $R_d$. Set $L_2=K(\mathfrak f_dp^2)$ with $\mathfrak f_d=(1+i)^3d$ up to associate. For $v\in(\mathbf Z/p^2)^\times$, write $v=[\bar v](1+pq(v))\bmod p^2$ with $q(v)\in\mathbf F_p$. Form the actual product
$$
 \mathscr U_{d,p}=
 \prod_{u,v\in(\mathbf Z/p^2)^\times}
 R_d([u]P_\pi+[v]P_{\bar\pi})^{
                 \bar v^{-1}\binom{q(u)-q(v)+2}{2}}
                  \in L_2^\times/(L_2^\times)^p.                 \tag{1}
$$
An exponent denotes its residue modulo $p$; integer lifts give the same class. The support of the tame divisor is disjoint from these exact $p$-division arguments.

For $E_{p,1}$ of R56 with the full ordinary marking of R60 one has
$$
 \boxed{\quad v_p(E_{p,1})=1\quad\Longleftrightarrow\quad
   \mathscr U_{d,p}\notin (L_{2,w}^\times)^p
        \text{ at some }w\mid\mathfrak p^*.\quad}                \tag{2}
$$
If these conditions hold then $\Sha(E_d/\mathbf Q)[p^\infty]=0$. More generally for $s_d=\dim_{\mathbf F_p}\Sha(E_d/\mathbf Q)[p]$,
$$
       \operatorname{ord}_{T_{\rm wt}}\overline K_\theta
                    \ \ge\ \left\lceil (1+s_d)/2\right\rceil       \tag{3}
$$
in the residue-field power series ring, taking the order of the zero series to be infinity. The product (1) uses **both** prime coordinates and the actual anticyclotomic quotient. The pure one-prime quadratic product of #16 R34 has another specialization. The signed criterion for the original finiteness goal uses any nonzero $K_\theta'(0)$, so its valuation can be positive in cases that (2) does not decide.

## The two measure normalizations on the same anticyclotomic restriction

Let $W$ be the completed maximal unramified coefficient ring, enlarged if needed for the fixed data. Write $F_d(T_{\rm wt})$ for the exact depleting Katz twist-projection of [#17 R9, §§1–2](../../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md), not the R23 modular section. The change of generator that occurs below is $\iota:1+T_{\rm wt}\mapsto(1+T_{\rm wt})^{-1}$.

[Agboola–Howard, §§2.1–2.3](https://aif.centre-mersenne.org/articles/10.5802/aif.2206/) Remark 2.1.2 specifies their $\mu_{\mathfrak p}$ as de Shalit's ray measure for $\mathfrak f_d(\mathfrak p^*)^\infty$; Remark 2.1.3 says conjugation interchanges $\mu_{\mathfrak p}$ and $\mu_{\mathfrak p^*}$. Their integral map on the twisted norm-compatible ray units is Theorem 2.2.1 and Proposition 2.3.1. The precise **unramified critical** normalization of this named measure is given in [Bertolini–Darmon–Prasanna, *p-adic Rankin L-series and rational points on CM elliptic curves*, §3A, Theorem 3.1 and Proposition 3.5](https://www.math.mcgill.ca/darmon/pub/Articles/Research/52.BDP2/bdp-pjm.pdf). Immediately before Theorem 3.1 the authors specify that their formula is the corrected restatement of **de Shalit II, Theorem 4.14** for characters unramified at $p$; the Gauss factor there is one. This uses the exact period formula (3-1), and in the self-dual case (3-3). It does not replace AH's unspecified $\alpha_{\mathfrak p}(\epsilon)$ by an arbitrary unit. Normalize both period pairs using the same oriented Gaussian lattice, algebraic differential on $E_1$, and compatible ordinary Igusa basis, as permitted in #17 R9. In BDP §2D, (2-17), the period is determined by $\omega=\Omega_p l_p^*(du/u)$; de Shalit II §4.13 fixes compatible Weil-pairing roots for the two periods. We may use those choices throughout. Simultaneous change of common periods cancels between $d$ and $b$ in R49.

At each $h\ge0$ divisible by $p-1$ take the ideal-valued character
$$
      \epsilon_{d,h}=\psi_d^{h+1}\bar\psi_d^{-h},
      \qquad \epsilon_{d,h}\epsilon_{d,h}^c=N,\qquad
      (\ell_1,\ell_2)=(h+1,-h).
$$
It has the exact prime-to-$p$ conductor $\mathfrak f_d$: quadratic ramification at the odd bad primes and the original dyadic finite character are preserved because $4\mid h$, as in #17 R9 §2. It is unramified at $p$. BDP use the ideal convention $\epsilon((a))=a^{\ell_1}\bar a^{\,\ell_2}$ for ray-principal $(a)$ (Definition 2.1). In (3-3) take the integral ideal $\mathfrak c=\mathfrak f_d$ (the general Katz theorem takes an integral ideal), and $j=h$. Since $\epsilon$ is primitive there, $L_\mathfrak c(\epsilon^{-1},0)=L(\bar\psi_d^{\,2h+1},h+1)$. Both ordinary Euler factors become $1-\chi_d(p)\pi^h/\bar\pi^{h+1}$. The remaining factors are $\Omega_p^{1+2h}$, $h!$, $(2\pi_{\mathbf R}/\sqrt{|D_K|})^h$, and $\Omega_\infty^{-1-2h}$, exactly as in #17 R9(1). No finite-order twist at $p$ has been inserted in this comparison.

Conjugating $\operatorname{Tw}_{\psi_{d,\mathfrak p^*}}\mu_{\mathfrak p^*}$ exchanges the measure with $\mu_{\mathfrak p}$ and the twist with $\psi_{d,\mathfrak p}$. It simultaneously **inverts** $\Gamma^-$. At $T_h=(1+p)^h-1$ the resulting arithmetic character is $\psi_{d,\mathfrak p}\langle\psi_1/\bar\psi_1\rangle^h$, the $p$-avatar of $\epsilon_{d,h}$ above. This is also the character giving #17 R9(1), accounting for its inverse ideal convention before passage from geometric to arithmetic Frobenius. Equality at all those weights and analyticity give equality of the *measures* on the anticyclotomic quotient after that inversion. This calculation is integral because both are the named integral Katz measures and the values agree, with their periods; no rational characteristic ideal or inference about a $\mu$-invariant is used.

Let $Z_d^R$ be the full original global relaxed class of #16 R28(6). Write $z_\mathfrak a$ for its smoothed AH class with the fixed $\mathfrak a=(2+i)$. In the actual local Coleman normalization of AH, Proposition 2.3.4 sends $z_\mathfrak a$ to the twisted Katz measure times the original smoothing multiplier $\lambda_\mathfrak a$. In #16 R28(6), $z_\mathfrak a=3\lambda_\mathfrak a Z_d^R$. The multiplier is an integral unit for $p>5$ by the norm-$20$/$40$ computation there. Choose coherent generators of the twist as in AH and #16 R28. Consequently,
$$
           3\,\iota\operatorname{Col}_{\mathfrak p^*}
                         (\operatorname{loc}_{\mathfrak p^*} Z_d^R)
                             =F_d(T_{\rm wt}).                   \tag{4}
$$
In particular this statement also compares the reductions. The required map in Proposition 2.3.4 is an isomorphism already over the integral coefficient ring $\mathbf R_0=W$ by the **last sentence** of that proposition: $\mathfrak q=\mathfrak p^*$, and $p$ does not divide the fixed ray class number $[K(\mathfrak f_d):K]$ outside a fixed finite set. AH Lemma 2.3.3 at $\mathfrak p^*$ gives the integral local specialization isomorphism to each finite anticyclotomic layer. Thus one has not applied a characteristic-zero isomorphism to a residual Kummer class.

## Reduction and the marked global product

By R49(6) and #17 R9 §3 there is the explicit unit
$$
 U(T)=\frac{c^2}{\iota_p(\sqrt\ell)}
       (1+T)^{2\lambda_u-c_\ell}\frac{F_b(T)}{K_b(T)^2},
         \qquad F_d(T)=U(T)K_\theta(T)^2.                          \tag{5}
$$
Here $c,\lambda_u$ are the signed calibrating constant and exponent of R49, and $c_\ell=\log_p\langle\ell\rangle/\log_p(1+p)$. The reference quantities are units by #17 R9 and R49; $c$ and $c^{-1}$ are integral outside the fixed excluded primes. Retain $U(0)$ when reading coefficients.

Let $Y=\gamma-1$ in the first-layer residual group ring $V=\mathbf F_p[Y]/Y^p$. Use the semilocal groups at the primes above $\mathfrak p^*$. After applying the last paragraph's integral local specialization to $D_1$, reducing mod $p$ gives the full isomorphism to $(W/p)\otimes V$ on local $H^1(D_{1,\mathfrak p^*},T/p)$ after scalar extension. Indeed $H^2(D_{1,w},T)=H^0(D_{1,w},(T^\vee(1))\otimes\mathbf Q_p/\mathbf Z_p)^\vee$ vanishes since the dual formal line has nontrivial prime-to-$p$ residual inertia at $\mathfrak p^*$, persisting over this pro-$p$ extension. Therefore $H^1(T)/p\cong H^1(T/p)$. The same holds at every finite anticyclotomic layer. The lower two Taylor coefficients in (5) vanish because $K_\theta(0)=0$. Quadratic coefficients are unchanged by $Y\mapsto(1+Y)^{-1}-1$. For the original reduction $\xi$ of $Z_d^R$ at $D_1$ we obtain precisely
$$
 \operatorname{Col}_{\mathfrak p^*}(Y^{p-3}\operatorname{loc}\xi)
    =\frac{\overline{U(0)}}3\,
        \overline{K_\theta'(0)}^{\,2}Y^{p-1}
                           \quad\text{in }(W/p)\otimes V.          \tag{6}
$$
In particular nonzero means the actual semilocal class is nonzero. By R60(2) and R56(13) this is exactly the condition $v_p(E_{p,1})=1$ for the original additive theta digit. All conclusions about zero or nonzero are invariant under a change of coherent basis, or replacing the anticyclotomic generator by another topological generator.

We give the direct Kummer representative of that semilocal class. Use the equality of ray groups in #16 R28, $\operatorname{Gal}(L_2/K)=G_d\times(\mathbf Z/p^2)^\times\times(\mathbf Z/p^2)^\times$, using the primary marking there. The component on the degree-$p$ anticyclotomic quotient is exactly $j=q(u)-q(v)$, because the chosen principal character is $\langle u/v\rangle$. With $\partial$ denoting the Kummer boundary and $t^*$ the coherent mod-$p$ twist basis, #16 R28 defines
$$
        \xi=|G_d|^{-1}\operatorname{cor}_{L_2/D_1}
                              (\partial R_d(Q_2)\otimes t^*).
$$
The divisor and the normalized value at $O$ give that $g\in G_d$ acts on the rational-function coefficient by $\chi_d(g)$ in multiplicative exponent notation, and the action on $t^*$ supplies the same quadratic factor and the additional $\bar v^{-1}$. Thus the quadratic factors cancel. The sum over all $g$ cancels $|G_d|^{-1}$; the two remaining torsion coordinates are $[u]P_\pi,[v]P_{\bar\pi}$. The residual identity
$$
           (\gamma-1)^{p-3}=\sum_{j\bmod p}\binom{j+2}{2}\gamma^j
$$
follows by expanding the left side (valid also at the two trailing zeros). Applying restriction after this group-ring operator and the above corestriction proves that $Y^{p-3}\xi$ restricts to the Kummer class of (1), after untwisting by $t^*$. This is a restriction-after-corestriction identity; it does not require tracing from $L_2$ back through an extension of $p$-divisible degree by division.

For the equivalence in (2) also check local injectivity. The finite abelian extension $L_{2,w}/D_{1,w_0}$ trivializes $T/p$ and $\mu_p$. At $\mathfrak p^*$ the line $T/p$ is unramified, and its Frobenius eigenvalue is different from 1 by the full rational two-torsion and Hasse argument of #17 R9. Over $D_{1,w_0}$ the residue degree is a power of $p$, so the prime-to-$p$ residual eigencharacter remains nontrivial. Its image factors through $\operatorname{Gal}(L_{2,w}/D_{1,w_0})$, which therefore has a central element acting on $T/p$ by a scalar different from 1. Its action on the group's own $H^1$ is the identity as an inner automorphism, and on the cohomology with these scalar coefficients also multiplication by that scalar, giving $H^1(\operatorname{Gal}(L_{2,w}/D_{1,w_0}),T/p)=0$. Inflation–restriction proves the asserted injectivity on each constituent. Local Kummer theory now identifies the vanishing with being a $p$-th power in that completion, proving (2).

Finally [#16 R34](../../Astra-2Sha-a091f83b-20261203/results/R34-the-original-two-variable-cofactor-and-one-prime-quadratic-product.md) proves that the residual representative of $Z_d^R$ in its integral two-variable global perfect complex has every coordinate in $I^{1+s_d}$, where $I$ is the augmentation ideal. At the layer $D_n$ of degree $N=p^n>1+s_d$ the substituted coordinates belong to $Y^{1+s_d}\mathbf F_p[Y]/Y^N$, so $Y^{N-1-s_d}$ kills the actual class in cohomology. This argument uses the genuine cochain assertion and needs no surjectivity of specialization of compact global $H^1$. Localize and apply the integral finite-layer isomorphism above. Equations (4),(5) give $Y^{N-1-s_d}\overline F_d=0\bmod Y^N$, so $\overline F_d$ is divisible by $Y^{1+s_d}$. The unit in (5) gives (3). As #16 R34 proves by parity and the finite Cassels–Tate pairing, $s_d>0$ implies $s_d\ge2$ for these two rows. Hence $s_d>0$ would force $\overline K_\theta'(0)=0$, inconsistent with the two equivalent conditions (2). When $s_d=0$ the whole $p$-primary torsion group is zero. No nonvanishing of this particular local quadratic product for infinitely many primes has yet been obtained.
