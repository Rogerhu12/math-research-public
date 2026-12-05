# True finite-jet costs for the one-difference negative-mother differential

Use the differentiated fixed negative mother (R91) and the all-annuli ordinary calculation, retaining one fixed auxiliary $i$. Write $h_i(z)=A_i/dz$ for the physical coefficient of $A_i=(g_i^*-1)dY_2$, and $m=p-\chi_K(p)$. At a good place where the four reductions generate the full tame group and the quintic field has nonidentity Frobenius, set $t=t_p=\min_i v_p(\log\gamma_i^m)-1$. On the ordinary side impose complete splitting in the old field as in R90. The improved second-shell **norm for $h_i$ is unconditional on both sides**, whereas the full ordinary integrality statement for $dY_2/dz$ in the companion requires the true squared principal zero.

Fix $c>3$, let $\rho=p^{-c/(pm)}$, and take sufficiently large $p$. In both reduction types,
$$
             \rho\|h_i\|_\rho\le p^t,\qquad
 \max_{n\le H}\bigl(-v_p([z^n]h_i)\bigr)_+
                  \le \left\lfloor t+\frac{c(H+1)}{pm}\right\rfloor.    \tag{1}
$$
At $t=0$ a centered graph size defect is $O_c(\log(p)/p^2)$: indeed for $n\ge2$, (1) gives $|[z^n]h_i|\rho^{3(n-1)}\le\rho^{2n-4}\le1$. Its fixed constant and linear terms are integral outside a finite set, and an integral linear shear gives graph size at least $\rho^3$ by the preceding Bost–Chambert-Loir computation; on the stated ordinary subset the all-annuli argument even gives exact integral size one at $t=0$. The $\rho$-norm refers to the fixed physical parameter, with mutually integral smooth changes at good places.

**The inert gain.** Use the integral parameter $y$ linearizing the tame order-$m=p+1$ group. Since a wild rotation commutes with this full group and has unit tangent congruent to one modulo $p$, it acts by
$g(y)=g'(0)y+\sum_{k\ge1}d_k y^{km+1}$, $d_k\in W$. Thus for $A=\sigma_g-1$ on scalars, or for $A=\sigma_g^*-1$ on one-forms, its Gauss operator norm is at most $\max(p^{-1},\rho^m)$ on this disk: for one-forms also $g'(y)-1$ has this bound. Here $g=\kappa^{p^t}$ on the wild rank-one group. The bound is $<p^{-1/(p-1)}$, so $B(A)=\log(1+A)/A$ has norm at most one, from $v_p(k+1)\le k/(p-1)$.

As in R91 write $D=A Q(A)$ on the principal sector and $\sigma_{\gamma_i}-1=A H_i(A)$, where $H_i(X)=((1+X)^{a_i}-1)/X$ for the actual $a_i\in\mathbf Z_p$; $Q(0)$ is a unit. Let $\Pi$ be the tame projection and $Z_1=\int (\Pi J)\,d\log u$, centered. R91's true first-orbit Hecke trace removes its logarithmic poles before the second shell. The actual principal differential obtained from the fixed physical inverse is consequently
$$
      \Pi A_i=(\log g)^{-1}H_i(A)Q(A)^{-2}B(A)\,dZ_1                \tag{2}
$$
where the operators on the right use pullback of one-forms. This identity follows on horizontal monomials, then by analytic continuation through the first shell. All three indicated operators have norm at most one. In particular this calculation does not assume $Z_1$ takes value zero at a first-shell point.

The estimate for $dZ_1$ saves a full factor $p$. Indeed $\Pi J=\sum_{j\ge1} a_j y^{mj}$, $v_p(a_j)\ge-v_p j$ because $dJ$ is integral. The inequality $(j-1)c/p\ge v_pj$ for $j\ge1$ gives $\|\Pi J\|_\rho\le\rho^m$. On the Gauss circle strictly between the first two shells use the true quotient $u=c_p\Phi_1/\Phi_0$. The norms are $\|\Phi_1\|_\rho=\rho$, $\|\Phi_0\|_\rho=p\rho^m$, and the Wronskian has norm one. Integral unit-linear parameters preserve all these norms, including the unit derivative in the Wronskian. By Gauss multiplicativity, applied to the analytic differential after cancellation at the nodes,
$$
       \left\|\frac{dZ_1}{dy}\right\|_\rho
        =\left\|\frac{(\Pi J)\operatorname{Wr}}{\Phi_0\Phi_1}\right\|_\rho
        \le \frac1{p\rho}.
$$
Since $v_p(\log g)=1+t$, (2) proves (1) on the principal sector. On every other tame component $\Omega^-=dJ$ is integral, the full operator $D^{-2}$ is integral invertible (unit tame part plus strict wild contraction), and $\sigma_{\gamma_i}^*-1$ has norm at most one. This proves (1) for the complete raw differential.

**The ordinary estimate.** The notation $S=\sigma_{1+p}-1,\ e=p^t,\ Q_e(X)=((1+X)^e-1)/X$ agrees with R91; $A=S Q_e(S)$. The original Mellin transform has one exact zero without any Selmer hypothesis. For the $j$-th unit annulus let the centered, bounded $G_j$ be the Amice transform of its divided principal measure $M_j(T)/T$, with its value at one subtracted. All have integral coefficients by (1)–(2) of the all-annuli calculation. The contribution on the $j$-th rescaled unit annulus to the centered primitive is
$$
       H_i(A)Q(A)^{-2} Q_e(S)^{-1}G_j .
$$
To recover the unscaled primitive pull this back by $w\mapsto w^{p^j}$ and multiply by $p^{-j}$. Upon differentiation, the derivative of that map in the $d\log w$ frame cancels the $p^{-j}$. The R91 spectral-radius proof on the chosen ST disk gives $\|e Q_e(S)^{-1}\|_\rho\le1$; $H_i,Q(A)^{-2}$ also have norm at most one on scalar functions. Differentiating the bounded scalar primitive costs at most $\rho^{-1}$, and multiplication by $w$ or by the integral unit of physical frame $d\log w/dz$ costs at most one. Substitution $w^{p^j}$ can only reduce the positive-degree norm. Nonprincipal tame parts are treated integrally by applying the invertible differential pullback operator to the original $\Omega^-$.

For each fixed finite jet it is enough to sum finitely many annuli and the one rescaled central ball. Its rescaled measure $C^j\mu$ is bounded uniformly; after applying the horizontal multiplier $r_n=(\gamma_i^n-1)/D(n)^2$ its first $H$ coefficients have a common bound depending only on $H,p$ (use its bounded moments, $n!$, the finite list $D(n)$, and the fixed log chart). The multiplier at $n=1$ is integral, since $D(1)$ is a unit on these primes. Every nonconstant coefficient of $(1+x)^{p^j}-1$ through degree $H$ tends to zero as $j\to\infty$. Thus the one central-ball contribution after substitution is integral through degree $H$ for large enough $j$; it preserves the bound (1). Equivalently the same bound follows by applying the all-annuli gluing whenever $t=0$. This proves the ordinary assertion for $h_i$, including $t>0$.

**The full finite-place ledger.** At all other good places R91's bounded baseline in $u$ up to the first shell and the fixed unit $du/dz$ there give, for the *same* physical germ,
$$
 h_v(H)\le\left\lfloor H/m\right\rfloor+
       \max_{1\le n\le H+1}\bigl(2v(D(n))-v(\gamma_i^n-1)\bigr)_+ .   \tag{3}
$$
The Cayley and ST normalizations have unit-linear physical coordinate in this estimate. At a residual quintic degree-five place with $m_0$ the joint order of the four direction reductions, the symbol term is zero outside $m_0\mid n$. On $m_0\mid n$ it is $(1+2t_p-t_{p,i}+v_pn)_+$, where $t_{p,i}=v_p(\log\gamma_i^m)-1$. This is the integral binomial lifting formula and independence of $1,\xi,\xi^2,\xi^3$ in the residual compositum. At the remaining quintic-split places (3) retains all possible additional cancellations in $D(n)$, including at $p>H+1$; the factor $\gamma_i^n-1$ need not cancel them. All archimedean embeddings and the finitely many fixed bad places have exponential coefficient bounds from R91 and the fixed commensurator pullbacks. A direct prefix bound at every finite place still costs $O(H^2)$ in logarithmic common denominator, by summing the heights of the actual $D(n)$. The summable defect on the subset indicated in (1) neither estimates the complementary places nor yields an adelic algebraization. No scarcity of simultaneous Wieferich primes or of nonprincipal resonances was assumed.
