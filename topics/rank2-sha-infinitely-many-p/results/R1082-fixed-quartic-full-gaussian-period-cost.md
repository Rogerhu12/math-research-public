# A fixed quartic twist and the full Gaussian torus period

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

固定Gaussian quartic辅助π⋆使两个原primitive因子均根号+；同一物理素位、完整tame数据和真实局部成本给原Cnorm的整周期比较。未付原周期的上界。

Let $I=\mathbf Q(i)$, $E=E_{137}$, $\psi$, $p$, $m=p+1$ and $\eta=[\bar\psi_p/\psi_p]$ have the normalization of R1082, “The specified conductor-$p^2$ CM companion.” We take sufficiently large inert $p$ and may impose the fixed positive-density subray used for the Heegner comparison. Use the same archimedean and physical $p$-adic prime on all character values. Write $\chi_5$ for the quadratic Dirichlet character of conductor $5$. We give a fixed definite quaternionic period for which a bound at that prime would imply the required estimate. The bound itself remains open.

## The fixed finite character and both primitive factors

Fix a factor $\lambda_5\mid5$ in $I$ and either faithful character $\kappa:\mathbf F_5^\times\to\mu_4$. Define the finite Hecke character $\nu$ on ideals prime to $10$ by
$$
  \nu((z))=\kappa(z/\bar z\bmod\lambda_5),\qquad z\text{ primary}.
$$
Existence and multiplicativity use the unique primary generator. For a rational odd $n$ prime to $5$ the primary generator of $(n)$ is $\pm n$, so the finite character restricts trivially to rational ideles. Field conjugation inverts $\nu$. Its square is $\chi_5\circ\mathrm N$ since $(z/\bar z\mid5)=(z\bar z\mid5)$. At the two primes over $5$ its unit characters are faithful inverse characters. At $2$, changing the primary-unit correction by $i$ changes the finite value by $\kappa(-1)=-1$, so on $2$-adic units it is quadratic. Thus $\pi_\star=\operatorname{AI}_{I/\mathbf Q}(\psi\nu)$ is a fixed weight-two CM form with trivial central character in the unitary convention. Its finite coefficient field is rational since conjugate Gaussian coefficients at conjugate ideals sum to rational integers. At $2$ the primary fourth-order inertia character of $\psi$ is still fourth-order after multiplication by that quadratic character. Put $\Omega_p=\eta\nu^{-1}$. Restriction to $I$ of the parameter of $\pi_\star$ is the sum of the two conjugate inducing characters. With ideals reindexed by complex conjugation in the second summand, this gives the full primitive identity
$$
 L(1/2,(\pi_\star)_I\otimes\Omega_p)=L(g_p,1)L(h_p,1),\quad
 g_p=\theta(\psi\eta),\quad h_p=\theta(\psi\eta^{-1})\otimes\chi_5 .
 \tag{1}
$$
In particular the first factor keeps its unramified Euler factor at $5$, and the second is ramified there.

For $a\equiv-1\bmod4$, $\theta(\psi\eta^a)$ has sign $-1$. Compare it with the already computed sign $+1$ for $a\equiv1\bmod4$. At $p$ the same nonsplit Gauss sum is $-p$ because $\eta^a(i)=-1$. The two local twists at the primes above $137$ have inverse changes. At $2$ the ratio of the inducing characters in the two residue classes is unramified quadratic. Indeed $\eta_2(i)=-1$ since the local Gaussian inertia takes a primitive fourth root there. From $\overline{1+i}=-i(1+i)$ it follows that $\eta_2(1+i)^2=-1$ and $\eta_2^4=1$ on the whole local group. This is the unramified quadratic twist of the local $\mathbf Q_2$ representation too, because $I_2/\mathbf Q_2$ is ramified with residue degree one. Its conductor exponent is still $5$, so the sign is reversed. Twisting by the coprime quadratic character $\chi_5$ reverses it once more, as $\chi_5(-32\cdot137^2p^2)=-1$. For every such $a$ the weight-two level of the resulting form is $25Np^2$, $N=32\cdot137^2$.

The same density-one first-moment proof as for $g_p$ applies to this *specified* $h_p$. Here are all the changes to the primitive averaging. Use the residues $a=-1\bmod4$ and the extra fixed factor $\chi_5(\mathrm Nz)$ in every primitive radial sum. The two halves of the exponential approximate functional equation are equal by the sign, and its Gaussian cutoff is now $\exp(-2\pi\mathrm Nz/(5p\sqrt N))$. The short axis survives with limiting complete average
$$
   2(1-1/5)(1-1/137)L(1,\chi_{-4}) .
$$
On a primitive rational direction $v$ the extra factor is constant in $n$ prime to $5$, since $\chi_5(n^2)=1$ there. For the omitted $5\mid n$, one further fixed inclusion-exclusion suffices for the uniform signed radial partial summation. The bound for each projective line, the sieve over divisors of $p+1$, and its exceptional set of $o(X/\log X)$ primes therefore hold with changed fixed constants. Every retained nonaxis root condition is the identical constraint on $\bar z/z$, with conjugate unit weights of absolute value one. Möbius inversion now averages the faithful residues $a=-1\bmod 4$. Each is $-u$ with $(u,m)=1$, $u=1\bmod4$, so the finite Galois automorphism fixing $i$ transports the designated form $h_p$ into this class of forms. Galois equivariance of critical values up to nonzero periods returns nonvanishing to $h_p$. Intersect the two density-one sets. This proof gives no unit assertion for $h_p$.

## The physical local test and its $p$ cost

Use the normalized Waldspurger product in Cai–Shu–Tian, *Explicit Gross–Zagier and Waldspurger Formulae*, the opening of §2, equation (2.1) and its immediately following definition of $\beta_v$ (printed p. 12), https://arxiv.org/pdf/1408.1733 . The torus is $I^\times/\mathbf Q^\times$. At all split places the quaternion algebra is split. At all unramified nonsplit places away from $2,p$, both data are unramified and the spherical vector has nonzero toric period. At $p$, $\pi_{\star,p}$ is unramified with $a_p=0$. Take a spherical vector translated to a single neighbor of the standard vertex. The nonsplit unramified torus acts simply transitively on the $p+1$ neighbors. With spherical norm one, matrix coefficients between distinct neighbor vectors equal $-1/p$. Indeed the sum over all neighbors of the original spherical vector is zero by $T_p=0$. Pair this zero sum with any one neighbor and use spherical invariance. Summing the unit character $\Omega_{p,p}$ over this orbit gives zero, and its complete normalized toric matrix coefficient on a single neighbor is
$$
     (1+1/p)/(p+1)=1/p .
$$
The local Rankin factor is $1$; $L_p(1,\chi_I)=1/(1+1/p)$, $L_p(1,\pi_\star,\operatorname{Ad})=1/((1-1/p)(1+1/p)^2)$ and $\zeta_p(2)=(1-1/p^2)^{-1}$. Hence the actual normalized $\beta_p$ is $p/(p+1)^2$. At infinity the definite algebra supplies the trivial weight-two quaternionic line. By the local dichotomy and global parity (both central factors have sign $+$) the other division place is $2$. Thus the quaternion algebra for the whole family is the fixed Hamilton algebra, ramified exactly at $2,\infty$.

At $2$, $\Omega_{p,2}$ is fixed for one of finitely many choices. Its restriction to units and to the ramified uniformizer has bounded order dividing a fixed number, by the displayed calculation of $\eta_2^4$. Choose an actual nonzero vector for each of the finitely many allowed torus characters on the division group. Its compact toric projection has nonzero squared norm. At $5,137$ use the split Kirillov model, with functions of $y$ of the form $\mathbf1_{\mathbf Z_\ell^\times}(y)$ times the inverse of the unit character, with sign chosen for the toric functional in (1). These are fixed compactly supported vectors since the restriction of the varying character to local units is fixed. The integral of their matrix coefficient against the toric character has support on $v_\ell(t)=0$: other translates have disjoint support. It is independent of the unramified value of that character. At $137$ both central local factors are trivial by ramification. At $5$ only $L_5(g_p,1)$ can vary in the normalized factor. Its inverse reduces at the designated place to $(5+1-a_5(E))/5$, which is a unit for all sufficiently large $p$ since the integer $5+1-a_5(E)$ is fixed and positive. At infinity and all remaining places the normalized factors are fixed. Fixed test vectors may be taken over a fixed number field by choosing rational models of the finite-dimensional spaces at fixed level and finite character projections, or in the Kirillov model by matrix coefficients over such a field. Their norms may be absorbed into a common nonzero constant and finitely many choices.

Take the full compact adelic torus period $\mathcal P_p$ of these vectors with the indicated translate at $p$. Evaluate the finite angular character using the fixed embedding. Put $S_p=(p+1)\mathcal P_p$. The class number of $\mathbf Z[i]$ is one and the units give fixed finite stabilizers. Hence, up to fixed nonzero constants, $S_p$ is a sum over all $p+1$ projective lines of values of a fixed-level algebraic Brandt form, with their angular weights and the complete tame coset sums. It includes every tame coset of the actual local vectors. The global normalizing volume is independent of $p$ because we have used local probability measure on the unramified torus. In the global formula for $S_p\bar S_p$, multiplying by $(p+1)^2$ leaves exactly $p$ from $\beta_p$. On expressing the two classical $L$ values with the fixed elliptic periods, all common constants are algebraic, and give units outside finitely many rational primes. For this last assertion one may fix a single prime in each nonempty infinite subfamily with the same tame local data: both normalized Gaussian Hecke values there are algebraic by their complete Eisenstein–Kronecker expression and both are nonzero; the algebraic finite period sum is nonzero by Waldspurger. The ratio fixes the remaining archimedean constant as a nonzero algebraic number. At the physical prime the varying Euler factor at $5$ is a unit as just verified.

Concretely, write $v_p(p)=1$ and denote the real periods for the curves with $D=137$ and $D=685$ by $\Omega,\Omega_5$. Then
$$
 v_p(S_p\bar S_p)
 =1+v_p(L(g_p,1)/\Omega)+v_p(L(h_p,1)/\Omega_5).
 \tag{2}
$$
All valuations and the bar on the finite sum refer to actual algebraic numbers embedded at the same physical place.

## An integral lower bound for the reverse angular factor

Write $\psi_5=\psi(\chi_5\circ\mathrm N)$ and let the conductor generator of this character be $f_5$ (it is prime to $p$). The character $\eta$ is unchanged by the quadratic twist. The lattice-coset evaluation used in (C) for R1082 applies to the inverse angle too. Its displacement sum is the full sum with weight $[u]^{p-1}$ instead of $[u]^{1-p}$. The tame weight may be read directly: writing $\alpha\bmod f_5$ equal to $t$, $\psi_5((\alpha))=\alpha/\epsilon_5(t)$, one has $\eta((\alpha))=[\bar\alpha/\alpha]\epsilon_5(t)^2$. In $\overline{\psi_5\eta^{-1}}/\mathrm N(\alpha)$ the numerator after dividing by $\alpha$ is therefore $\epsilon_5(t)^3=\bar\epsilon_5(t)$ times $[\bar\alpha/\alpha]$. All remaining finite CRT factors, including the conductor and its phase, are $p$-units. Thus its displacement sum uses the same integral opposite-marked logarithmic derivative $F_-^{(685)}$ and the common Euler–Kronecker factor $1/p$. In a strict Honda coordinate $s([u]P_1)=[u]s_1$ with $v_p(s_1)=1/(p^2-1)$. The finite Fourier congruence now retains only powers $n\equiv p^2-p\bmod(p^2-1)$. The expansion of the marked logarithmic derivative at $O$ is integral, all its marked poles being fixed prime-to-$p$ torsion separated from $O$. Consequently
$$
 v_p(L(h_p,1)/\Omega_5)\ \ge\ -1/(p+1).
$$
The specified formula for $g_p$ gives $v_p(L(g_p,1)/\Omega)=v_p(C^{\rm norm})-p/(p+1)$. Combining with (2) yields
$$
             v_p(S_p\bar S_p)\ \ge\ v_p(C^{\rm norm})=2v_\lambda(t_p).
             \tag{3}
$$
An upper bound of $3$ for this same complete angular norm at infinitely many of the selected primes would suffice. This calculation proves the inequality and the explicit physical normalization; it does not prove that upper bound.


## Review and character convention

The period is the complete adelic integral in CST (2.1), with the Hecke character corresponding to the ideal character $\Omega_p=\eta\nu^{-1}$. At a $p$-adic unit $a$, the local finite character is $\eta_p(a)=[a/\bar a]$: the inverse relative to the ideal value follows from the global principal-idele relation. Thus in an eventual kernel-line expansion, a line $\mathbf F_p u$ has original weight $[\bar u/u]^{-1}$. One may instead use the complex-conjugate period, but must then conjugate all tame weights and the Brandt vector as well. The equality and inequality (2)--(3) concern the product of these two full periods, so retain this exact convention.

The root and arithmetic_ultra independently checked every factor against the [full original CW formula](R1082-full-companion-cw-integral-bound.md), and the root directly read CST (2.1). For the inverse-angle expansion the full original marked sum is, up to its displayed fixed conductor units, $(p^2-1)^{-1}\sum_u [u]^{p-1}F_-^{(685)}([u]P'_1)$, with the outer factor $1/p$. Here $f_5=5f$ and $\epsilon_5=\epsilon(\chi_5\circ\mathrm N)$ retain the true $2,5,137$ marks. The first possible exponent is $p^2-p$, giving exactly the lower bound in the text. The resulting comparison with the original point uses the [CW index-square identity](R1082-original-cw-heegner-index-square.md), and supplies no upper bound for the complete period.
