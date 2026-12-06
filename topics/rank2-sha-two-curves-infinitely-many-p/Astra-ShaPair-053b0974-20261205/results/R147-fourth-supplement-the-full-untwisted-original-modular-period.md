# The full untwisted modular period at the auxiliary prime

Retain the notation of the [dyadic tensor](R147-second-supplement-the-dyadic-translates-and-four-cm-factors.md) and the [single-sided trace](R147-third-supplement-the-single-sided-trace-to-the-fixed-old-level.md). Let $M_*=32\cdot137=4384$, the conductor of the positive function-side representation $\Pi=\operatorname{AI}(\rho\chi_\delta)$. For each pair of finite-order Hecke characters with its designated deletions let
$$
L(\alpha,\gamma)=\gamma(2)A(\alpha)D(\gamma)+\alpha(2)D(\alpha)A(\gamma),\quad
A(\alpha)=(1-\alpha(1+i)V_2)\theta_\alpha,\quad
D(\gamma)=(2\gamma(1+i)V_8-V_4)\theta_\gamma.
$$
Write $A^*,B^*,C^*,K_0^*$ for the four products with $K$ replaced by $L$. Let $\Delta_{137}$ delete Fourier terms of index divisible by $137$. Then
$$
\Delta_{137}\mathscr T_{M_*Q/M_*}\operatorname{tr}(\beta\kappa A^*)
=H'_Q\,\Delta_{137} f_\Pi+
4\sum_{g\in G_Q}(1+\xi_2(g))[g]\,\Delta_{137}\operatorname{tr}(\beta\kappa K_0^*).
\tag{1}
$$
Every factor of the left side before the product uses the original unmodified weight-one representation. There is no determinant-progression projection in (1).

To see the signed table at $2$, write $h=a+bj$ for a Gaussian pair of odd norm $m$. All coefficients of $L$ have $m\equiv1\bmod4$. For such a pair one of $Na,Nb$ is odd and the other is a multiple of four. The dyadic part of $L$ multiplies the two finite-character weights by $(-1)^{N_{\mathrm{even}}/4}$. The finite R108 table gives exactly this sign on every line in both components. For the additional case $m\equiv5\bmod8$ the four pairs of norm residues, the dyadic state and the signs are $(0,5;0,+),(1,4;2,-),(4,1;5,-),(5,0;1,+)$. The certificate computes the doubled-quaternion class modulo 4, then compares all 138 signed lines in each of the two original coordinates, for every residue quadruple in $(\mathbf Z/4)^4$ giving $m\equiv1\bmod4$. The old rule at $137$ after translating by $h^{-1}$ is unchanged: the $m$ factor from the determinant cancels the $m^{-1}$ implicit in writing $\bar h$ for $h^{-1}$. The symmetrization into the two placements and the norm-$Q$ oriented columns thus give the true R108 signed ideals at every retained index. There are no terms at even indices and no terms at indices congruent to 3 mod4. The CM form $f_\Pi$ also has zero there: its inducing character is ramified above 2, and an integer 3 mod4 has an inert prime to odd order.

Consequently the completed identity before the single-sided trace holds with $\Delta_{137}$ in place of $\mathcal P$. The unramified primitive star and every repeated-$Q$ Hecke recurrence in the proof are the same. Equivalently one can check the change of formal series explicitly: at every odd index, $L$ is $K$ times $\chi_8(m)$; both vanish at even indices. Indeed for $m=Na+4Nb$ with $Na$ odd, $\chi_8(m)\chi_8(Na)=(-1)^{Nb}$. This also implies $\operatorname{tr}(\beta K_0^*)=0$. Neither term of $L$ has first Fourier coefficient.

The weights in the local involution calculation at $Q$ are preserved. Write $\epsilon_\alpha$ for the local $Q$ nebentypus. On switching $F$ and $S$ the character at $\lambda_2=1+i$ is multiplied by $\epsilon_\alpha(2)^{-1}$ and that at $2$ by $\epsilon_\alpha(4)^{-1}$. Hence $W_Q A(\alpha)=\lambda_\alpha A(\alpha^-)$ and $W_Q D(\gamma)=\lambda_\gamma\epsilon_\gamma(4)^{-1}D(\gamma^-)$ on each specialized primitive pair, using $W_QV_l=\epsilon_Q(l)^{-1}V_lW_Q$ for $l=2,4,8$. The latter phase transforms precisely the displayed outside coefficient $\gamma(2)$. The nonprimitive calculation in the single-sided trace proof also commutes with these dilations. The maximal unmodified weight-one level is $4\cdot137$ before dilation; $V_8$ yields the stated common old level. This proves (1).

In the adelic realization the operator $\Delta_{137}$ is subtraction of the average over the upper unipotent translations by $b/137$, $b\bmod137$. These translations act simultaneously on both legs of each product. Conjugation by $\operatorname{diag}(u,1)$, $u\in\mathbf Z_{137}^\times$, permutes the summands. The equality of the classical and adelic integrals therefore uses the original determinant components: all the old levels have full unit determinant and the resulting vectors transform by matched nebentypus. The dyadic $V_l$ are diagonal translates in the assigned representations. For $\xi^2\ne1$ pairing (1) with $\Delta_{137}f_\Pi$ gives $H'_Q(\xi)\|\Delta_{137}f_\Pi\|^2$ as an actual finite sum of trilinear periods of the two specified weight-one representations and the Petersson dual of $\Pi$. The standard unnormalized modular trace is adjoint to pullback for the unnormalized invariant measure.

This period is nonzero for at least one character of order eleven at $Q=89$. The R108 source gives $B_{\operatorname{Re},89}=4$ of order eleven in $\mathbf F_{89}^\times$. Its image in the order-eleven quotient is nontrivial. Thus the pushforward of $H'_{89}$ to that quotient is nonzero. Its augmentation vanishes, so one of its nontrivial characters has nonzero evaluation. This verifies a genuine untwisted period at a finite ray; the fixed order-17 critical factors admit a separate finite-field evaluation. The auxiliary-ray nonvanishing at 89 does not determine the first angular derivative for varying study primes.


## Exact verification

The [finite dyadic certificate](../scripts/brandt137-untwisted-period.mjs) imports the original R108 signed state construction. It checks all64 relevant residue quadruples, all138 old lines and both coordinates, giving17664 exact signed comparisons. It separately recovers the original $Q=89$ products $(4,1)$ and angular order11. The root ran this complete certificate in V8. The designated global reviewer also checked the signed correspondence on full quaternion norm shells including norms85 and1013, and reviewed the determinant and local2 phases in the proof. The fixed companion-factor nonvanishing is proved independently in [R149](R149-all-thirty-two-fixed-order17-critical-values-are-nonzero.md); neither input supplies the remaining varying first angular derivative.
