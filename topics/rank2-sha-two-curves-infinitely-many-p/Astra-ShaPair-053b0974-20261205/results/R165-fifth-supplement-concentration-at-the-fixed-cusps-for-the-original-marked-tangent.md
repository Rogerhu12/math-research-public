# Concentration at the fixed cusps on a split ray

Use the same tangent $D$, projector $P$, functional $L$ and meromorphic section $h$ as in the fixed supersingular residue formula. If desired replace the original Hecke polynomial $P_0$ by $P=2P_0-P_0^2$. The good-prime action on $D,G_\alpha$ then gives $PD=D$ exactly. Only the fixed characteristic-zero cusp space at tame level is used to construct the polynomial.

There is a fixed finite Galois number field $F$ with the following property. For every sufficiently large study prime $p$ splitting completely in $F$ one can replace the varying supersingular divisor in the residue formula by the fixed cusps of $X_1(4\ell)$. We may use one $F$ for both curves. Include $K$ and the fields of the physical level, the coefficients, all cusp data, the CM points in the principal parts, and the isogenies and differentials specified below. Include the two quadratic fields making both weight-one stabilizations irregular. This is a positive-density condition on rational primes.

The conductor and level of every CM point $x_i$ in the principal parts are fixed. Choose a complex multiplication isogeny $\phi_i:E_1\to E_i$ rational over a finite extension, and specify $\omega_i$ by $\phi_i^*\omega_i=\omega_1$ for the original invariant differential $\omega_1$ on $E_1$. Combine repeated points and absorb the fixed change from each correspondence's differential into its coefficient. Thus the $i$th contribution is $c_i f(x_i,\omega_i)$ with fixed algebraic $c_i$. Enlarge $F$ to contain these data and the values of the classical level-one discriminant $\Delta$ at all $(E_i,\omega_i)$. The latter values are nonzero. Our primes omit the degrees of all these isogenies. Transport the original Igusa parametrization of $E_1$ through each $\phi_i$. The resulting invariant differential at each mark is $\Omega_p^{-1}\omega_i$ with the same $\Omega_p$ for every $i$, since $\phi_i$ induces an isomorphism on formal groups. This choice only serves to compare integral weight evaluations at these ordinary points.

Fix a positive precision $a$ and set $e=p^{a-1}$, $m=(p-1)e$, $s=12m$, $T=(1+p)^s-1$. Use the primitive weight-$s+1$ section
$$
       J=(H_{-,s}-H_{+,s})/T.
$$
As before $v_p(T)=a$ and the ordinary stabilization errors divided by $T$ are zero modulo $p^a$. In the chosen Igusa frames, $J\equiv D\bmod p^a$. Thus at each of these marked curves, $\Omega_p^s J(E_i,\omega_i)\equiv D(E_i,\omega_i)\bmod p^a$. Moreover $\Delta(E_i,\omega_i)\in \mathbf Z_p^\times$ since $p$ splits completely in $F$ and avoids the fixed numerator and denominator of every value. It follows that $\Delta(E_i,\omega_i)^m\equiv1\bmod p^a$ separately at every marked curve. Consequently
$$
 b^{-1}M'_d(0)\equiv
  -\Omega_p^{s}\sum_{\text{cusps }c}\operatorname{Res}_c
               \mathrm{KS}\big(h J/\Delta^m\big)\pmod{p^a}.              \tag{1}
$$
This follows by the residue theorem as the only interior poles are the original prescribed CM poles. Division by $\Delta^m$ makes the weight of $J/\Delta^m$ exactly one. Formula (1) requires the value congruence at the finitely many marks. It does not assert that $\Delta^m$ is a Hasse lift on the whole ordinary curve.

At $a=1$ write $q_c=\exp(2\pi i\tau/w_c)$ after a scaling matrix in $\mathrm{SL}_2(\mathbf Z)$ for the cusp of width $w_c$. Take the Tate frame in which $\mathrm{KS}$ of its square is $dq/q=w_c\,dq_c/q_c$. Work with the effective cusp widths and a compatible tame root of unity. With $h_c,J_c$ the corresponding slash expansions, the explicit formula is
$$
 \frac{M'_d(0)}{b\,\Omega_p^{12(p-1)}}\equiv
   -\sum_c w_c\,[q_c^{pw_c}]
         h_c\,J_c\,\Delta(q_c^{w_c})\pmod p.                            \tag{2}
$$
Indeed $\Delta(q)^{-(p-1)}\equiv\Delta(q)/\Delta(q^p)\bmod p$. The series $h_c J_c\Delta(q_c^{w_c})$ has zero constant term and no negative terms, so only the leading $q_c^{-pw_c}$ of the reciprocal contributes. Equivalently the right side of (2) is minus the $p$th coefficient of the unnormalized cusp-coset trace of $\Delta\,hJ$ to level one. In this expression one may replace $J$ by the ordinary weight-one $D$ **in the Tate frame modulo $p$** by the Igusa $q$-expansion principle at each tame cusp. There are no irregular cusps here: if a conjugate of a unipotent translation belonged to $-\Gamma_1(M)$, its trace would give $2\equiv-2\bmod M$, impossible for $M=292,548$. The trace statement uses the cosets of $\{\pm1\}\Gamma_1(4\ell)$, since the product has even weight. Summing the $w_c$ translated cusp expansions picks multiples of $w_c$ with precisely the coefficient $w_c$ in (2). All formulas are for the original $p$-stabilized derivative. In particular $G_\alpha$ and $G$ have different reductions on the ordinary curve.

The apparent period in (1) can also be removed to its full stated precision. In the Néron parameter on $E_1$, the leading coefficient of the original Igusa map $\iota:\widehat{\mathbf G}_m\to\widehat E_1$ is $\Omega_p$. With the actual primary Gaussian roots, $\pi$ is the connected one and its reduction is $p$-power Frobenius. Indeed Frobenius belongs to the ordinary CM endomorphism algebra, has roots $\pi,\bar\pi$ for its characteristic equation and is the unique root with zero tangent map. Compare the degree-$p$ terms of $[p]_{E_1}\iota=\iota[p]_{\mathbf G_m}$ in characteristic $p$. They are $\bar\pi\Omega_p^p$ and $\Omega_p$, respectively. Thus $\bar\pi\Omega_p^{p-1}\equiv1\bmod p$. The Igusa coefficients lie in the completed unramified integers, and raising this congruence to $12p^{a-1}$ gives
$$
                      \Omega_p^{s}\equiv\bar\pi^{-12p^{a-1}}\bmod p^a.   \tag{3}
$$
This uses the ordinary generator convention of the absolute finite-field calibration. It makes (1) an algebraic congruence at the original Gaussian prime.

Equations (1) and (2) use a fixed curve, fixed section, fixed cusp set and fixed principal parts. The tangent and the Fourier index or the pole order still vary with $p$. The formulas alone do not imply that the cusp sum is nonzero.
