# The proper finite-curve triple cup from the original characteristic-zero Hecke functions

**已证明。** 同一辅助素数和同一完整属包的两重有限读取等于光滑特殊纤维上的三重上同调杯积。两个非常数一次类都来自原特征零主 Hecke 除子的有理函数。特化时，全部 $q+1$ 条边和整 Hecke 修正给出这两个类及其符号。该构造保留原数坐标，并将未知量归结到原指定点类的 Weil 配对。

Let $Y=X_0(32p^3)$, $J=\operatorname{Jac}Y$, and use the actual $q$, character embeddings, complete norm quotients $R_x$, $d_0$ and $u_p$ of [the two split-prime units](R1082-two-split-prime-units-and-one-residue-map-for-the-original-tame-symbols.md). Write $k=\mathbf F_{q^2}$, $F=\operatorname{Fr}_{q^2}$ for arithmetic Frobenius, and take $\zeta=\kappa_k(w_p)(F)\in\mu_p(k)$. Our chosen discrete logarithm satisfies $\kappa_k(u)(F)=\zeta^{\ell_q(u)}$ on all $k^\times$. The choice of $q$ makes $\zeta$ primitive. The sign convention for geometric cup product and Weil pairing is their identification by the principal polarization.

### The two cohomology classes lift actual Hecke functions

Recall from [the principal Hecke kernel](R1082-two-real-quadratic-primary-hecke-kernel-values.md) that $v_p(q+1)=j\ge1$, that $J(k)[p^\infty]=J[p^j]$, and that the actual good Hecke operator $T_q$ is $p^{2j}R_q$ on $J$ for an **integral** expression $R_q$ in the good divisor correspondences. Set $E_q=T_q-p^{2j}R_q$ on divisors. The higher congruences on the whole Tate module give $F\equiv z^2$ and $q\equiv-z^2$ modulo $p^{2j}$ with $z=1+p^j$.

For a degree-zero divisor $C$ supported at our actual marked CM points and possibly the cusp $\infty$, let $C^\dagger$ be the inverse arithmetic $q$-Frobenius transport of its characteristic-zero labels. We use the chosen place above $q$; the finite fields defining the markings are unramified there. All the points in the two-character boundary are individually rational over $k$ after reduction: the inert ideal $(q)$ is principal in each prime-to-$q$ ring class order. All the outer and good Hecke moves occurring in the finite tester also reduce to $k$-rational flags, since the supersingular parents over $k$ admit scalar Frobenius $[-q]$, and all the flag degrees are prime to $q$. Choose $q$ away from the finite list of fixed indices used for the tester. Thus the reduction of $C^\dagger$ is sent to $\bar C$ by arithmetic $q$-Frobenius on the labels.

As $E_q$ acts as zero on $J$, there is a characteristic-zero function $H_{q,C}$ with divisor $E_qC^\dagger$ over the field of this divisor. A degree-zero principal divisor over the field has such a function by Hilbert 90. Multiply locally by a constant so its generic vertical order on the smooth $q$ fiber is zero. The supersingular $q$ correspondence has all $q+1$ subgroups specializing to the Frobenius kernel; the cusp $\infty$ likewise has $T_q[\infty]=(q+1)[\infty]$. We obtain
$$
     \operatorname{div}(\overline H_{q,C})
               =(q+1)\bar C-p^{2j} \operatorname{sp}_q(R_qC^\dagger).
                                                        \tag{1}
$$
Thus the function represents a class $\eta(C)\in H^1(Y_k,\mu_p)$. Indeed its valuation at every point is a multiple of $p$, and the associated Kummer torsor extends over the smooth curve. A constant ambiguity in $\eta(C)$ comes only from $H^1(k,\mu_p)$. Formula (1) can also be applied additively to characteristic-zero divisors with coefficients localized at $p$ by multiplying by the denominator and dividing by its invertible residue.

The geometric restriction of $\eta(C)$, identified with $J[p]$, is the class of $\operatorname{div}(\bar H_{q,C})/p$ with the usual divisor convention for Kummer. Its prime-to-$p$ component vanishes because this is a $p$-torsion class. On the $p$-primary part of $J(k)$ the entire second term of (1) divided by $p$ vanishes, since $2j-1\ge j$. With $m\equiv1\bmod p^j$ annihilating $J(k)[p']$, this gives
$$
   \eta(C)_{\rm geom}=\frac{q+1}{p}\,m[\bar C]
                     =-\kappa_p([\bar C])(F).                  \tag{2}
$$
For the second equality lift the $p$-primary point to $J[p^{j+1}]$ as a preimage under $p$. On that lattice $F-1\equiv-(q+1)\bmod p^{j+1}$. The formula is valid for $j=1$ also. If the Kummer identification from a function with a torsor is made with the opposite Abel-map convention, both geometric factors below acquire the same additional sign.

### The original weighted triple cup

Put $\mathcal D=(1-c)e_+S_{\mathbf Z}$. Apply the geometric label involution $c$ to each actual divisor before specializing. Thus for a geometric end point $x$ we use $C_x=\mathcal D([x]-[\infty])$ and expand it linearly; this construction makes no assumption that geometric label conjugation is a $k$-morphism of the curve. The constant cusp cancels from the projected identities, or equivalently one uses the original complete degree-zero sum. For the tester take $C_5=e e_+\beta_*D_5$: integrally use a finite good Hecke representative of $e$ acting as $e$ on $J[p]$, and multiply by $1+W$ before dividing by two. Such an integral good representative exists since the localized idempotent lies in the completed finite good Hecke order and reduction modulo $p$ commutes with its completion. The indicated substitutions leave its residual Kummer equal to the original $T_5$, since the correspondences act on Kummer values. No other Hecke block is used as tester.

Let $\pi:Y_k\longrightarrow\operatorname{Spec} k$ be the structure morphism. For the symbol values use linear extension in exactly the original class coefficients, reduced at the chosen embedding. Define
$$
    \mathcal T=\sum_x
      \pi^*\kappa_k(R_x)\ \cup\ \eta(C_5)\ \cup\ \eta(C_x)
                  \in H^3(Y_k,\mu_p^{\otimes3}).               \tag{3}
$$
A constant change of either of the last two classes has zero contribution in (3): its cup with the first class factors through $H^2(k,\mu_p^{\otimes2})=0$. Proper smooth trace and the projection formula give
$$
 \pi_*\mathcal T(F)=
   \zeta\ \otimes\
     \prod_x e_p^J\big(T_5,\kappa_p([\bar C_x])(F)\big)^{\ell_q(R_x)}
    =\zeta\ \otimes\ \Lambda^{\,2d_0u_p}
                     \quad\text{in }\mu_p(k)^{\otimes2}.       \tag{4}
$$
Here the two minus signs of (2) cancel. In fact the trace of the cup of the last two classes is a section of $\mu_p$ on $k$, and restriction to an algebraic closure computes it by geometric Poincaré duality. The last equality is the whole-divisor identity from the two-unit result with its unaltered tester. For the relation between geometric cup product, the Jacobian's principal polarization and the Weil pairing see [Bleher–Chinburg, (1.1)–(1.4) and Lemma 3.3](https://par.nsf.gov/servlets/purl/10382884).

The degree-two class $\sum_x\pi^*\kappa_k(R_x)\cup\eta(C_x)$ lies in $(\operatorname{Pic}(Y_k)/p)\otimes \mu_p(k)$, by the Kummer sequence and the vanishing of the Brauer group of a smooth proper curve over a finite field. The last cup and trace in (3) retain information on the complete curve. Restriction to its function field kills that degree-two class; the function field also has $p$-cohomological dimension two. At the level of numbers the original $R_x$ were normed *before* pairing with the individual point labels. These facts explain exactly which cohomology class is supplied by (1)–(4). The primitive scalar $\zeta$ gives an injective tensor factor, while deciding nonvanishing still requires the original $\Lambda=\Lambda_0^{4H'(0)}$.
