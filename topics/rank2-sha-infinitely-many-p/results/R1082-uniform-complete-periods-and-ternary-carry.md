# Uniform unaveraged quadratic-field periods, and the same spherical polynomial on both residue classes

**会话核验：2026-11-30。** 接续 [原 CW–Heegner 指标](R1082-original-cw-heegner-index-square.md)、[同表示完整 CM 包](R1082-same-representation-two-fixed-complete-cm-packets.md)、[真实 finite-log 首项](R1082-actual-cuspidal-first-carry-finite-logarithm.md)。本条对所有指定 tame ray 的平方自由 d 保留完整未平均类群和，不假定 p 不整除类数，也不假定变动扭曲中央值非零。

Fix the original study prime $p=11\bmod56$, sufficiently large in the nonvanishing set, with the fixed positive comparison discriminant $d_0$ a square at $p$. Write $g=\theta(\psi_{137}\eta)$, $I=\mathbf Q(i)$ and $t_p$ for the original Heegner index. The fixed comparison yields $v_p(C)=2v_\lambda(t_p)$ and $v_p(C_{d_0})=0$, where $C=C^{\rm norm}$ on $E_{137}$ and $C_d$ is the corresponding complete normalized trace on $E_{137d}$. Throughout the valuation is at the same physical embedding, with $v_p(p)=1$.

## V1. One representation and every positive discriminant on a fixed tame ray

Let $d>1$ be *any* positive squarefree discriminant, prime to $2\cdot7\cdot137p$, which is a square at $2,7,137$, and put $L=\mathbf Q(\sqrt{-d})$. One can restrict further to any fixed congruence classes at the tame primes to specify the markings. There is no restriction on the class number of $L$ and no central nonvanishing assumption for $E_{137d}$. Work on the definite Hamilton algebra on the same representation $\pi_g$ as $d$ varies. Use the trivial toric character on $L$, maximal local CM orders, and the **unnormalized** sum over all $\operatorname{Pic}(\mathcal O_L)$. Use the prescribed transported test vectors at the common bad places $2,137$, and at $p$ use the primitive nonsplit invariant line if $(d/p)=1$, the split compact invariant line if $(d/p)=-1$. The two $p$-lines can be normalized by actual Teichmüller averages of the same seed, with their reductions equal to one on the residual scalar. Away from these places the vector is spherical. The geometric Hilbert-space normalization is that of the original integral Brandt eigenfunction. Denote this sum by $B(d)$, on the real algebraic realization. With these choices,
$$
              2v_p(B(d))=v_p(C)+v_p(C_d)                         \tag{V1}
$$
for all the indicated $d$, allowing $+\infty$. The equality concerns valuations. In particular the original usual bad hypothesis forces $B(d)\in p^2\mathcal O$ simultaneously on this entire family.

Indeed $\chi_L=\chi_{-4}\chi_d$ and $\pi_g\otimes\chi_{-4}\simeq\pi_g$. The primitive base change with the *trivial* torus character has central value $L(g,1)L(g\chi_d,1)$. For a denominator use the fixed torus $I$ on the same $\pi_g$ with character $\chi_{d_0}\circ N_I$ and its fixed genuine tests. This is the earlier reference period for $\pi_{g\chi_{d_0}}$ on $I$ transported by the exact norm twist. It is a $p$-unit and its primitive central value is $L(g\chi_{d_0},1)^2$. Untwisting $\pi_g$ all the way to the common untwisted module gives the single numerator weight $\chi_{137}\circ N_L$ for all $d$. As another choice, beginning with the representation $\pi_{g\chi_d}$ would give $\chi_{137}\chi_d\circ N_L=(\chi_{137}\chi_{-4})\circ N_L$. Those are genuinely different genus weights; the present argument uses the former throughout.

Here is the uniform local check, including primes $\ell$ of arbitrarily large size dividing $d$. At such an $\ell$ the representation is unramified, $L_\ell$ is ramified, and the actual lattice vertex is an endpoint of the ramified torus edge. In probability measure the two cosets of its projective unit subgroup have equal mass and the toric integral is
$$
     \frac12\left(1+\frac{\epsilon a_\ell}{\ell+1}\right).
$$
One has $\epsilon=1$ on the twisted representation with trivial toric character; the same calculation allows the unramified sign before restoring the twist. At a ramified extension of residue degree one the inverse base-change Euler factor at the central point is $1-\epsilon a_\ell/\ell+1/\ell$. The adjoint correction is
$$
 \frac{L_\ell(1,\pi,\mathrm{ad})}{\zeta_\ell(2)}
 =\frac{\ell(\ell+1)}{(\ell+1)^2-a_\ell^2}.
$$
The ramified local quadratic character has $L_\ell(1,\chi_L)=1$. The three factors multiply to exactly $1/2$ even when numerator and denominator individually have positive $p$-valuation. In the Haar normalization giving the projective unit subgroup mass one the answer is $1$. In Cai--Shu--Tian's quotient of self-dual measures that unit subgroup has volume $\left|\operatorname{disc}(L_\ell)\right|_\ell^{1/2}=\ell^{-1/2}$. Thus the changing local normalized factor is precisely $\ell^{-1/2}$ in that convention. This is an identity in characteristic zero before taking valuations. For primes away from the discriminant and the stated fixed places the unramified normalized factor is one.

The archimedean type is always weight two with the trivial toric character. The fixed local types at $2,137$ agree for every $d$ on the chosen ray. At $p$, for both splitting types the depth-zero compact-induced model has matrix coefficient of its actual finite cuspidal type supported in $\mathbf Q_p^\times\mathrm{GL}_2(\mathbf Z_p)$. Thus the split-torus raw integral sees exactly its projective unit subgroup, and the unramified nonsplit one sees its full projective torus. Both unit subgroups have volume one in the unramified quotient of self-dual measures. The full local base-change Euler factor is $1$ in both cases (the two unramified-quadratic inducing restrictions are ramified, and the original supercuspidal factor is $1$). Consequently the quotient of the normalized split and nonsplit integrals for invariant unit vectors is $(p+1)/(p-1)$, a unit. For the averaging choice of primitive vectors their norm ratio also is a unit: on the original lattice $e_D e_T e_D=1\bmod p$ on its $D$-line. These statements compare actual compact lines inside the compact-induced type, rather than replacing the split torus by an unrelated formal line. The fixed reference tests at primes dividing $d_0$ have unit correction for sufficiently large $p$ by the original fixed comparison. This excludes only a finite set independent of the variable $d$.

For explicit accounting of mass, apply Cai--Shu--Tian, equation (2.1), Lemma 2.3 and the proof of Theorem 1.9 (the opening of §2, Lemma 2.3, and §2.4, in the cited arXiv version), https://arxiv.org/pdf/1408.1733 . Passing to the unaveraged maximal-order sum gives the factor $(h_L/(2L(1,\chi_L)))^2$ multiplying the local product and the primitive central value, with the fixed Petersson, adjoint and compact-volume factors as in their formula. Its field-dependent part is proportional to $w_L^2|\operatorname{disc}L|$ by the class number formula, with $w_L=|\mathcal O_L^\times|$. Combined with the product of the changing $\ell^{-1/2}$, the variation is proportional to $\sqrt d$. In particular no surviving factor $h_L^{\pm1}$ or $\ell+1\pm a_\ell$ is being declared a unit. The fixed numerator and reference tests and the two possible local $p$ factors above have $p$-unit relative correction. The real primitive Brandt model realizes both primal and conjugate periods over the same real coefficient field, as in the original finite-type construction. This gives, up to a unit,
$$
    B(d)^2\ \sim_p\ 
     \sqrt d\,\frac{L(g,1)L(g\chi_d,1)}{L(g\chi_{d_0},1)^2}.
$$
The shared Petersson and adjoint factors are canceled on the *same* representation.

Finally use (I3)--(I5) of the original CW--Heegner index calculation on all three physical models. For these $d$ the tame conductor is exactly $df$ and the period is $\Omega/\sqrt d$. All tame Miller annihilators may be taken prime to $p$, even when $d$ varies with $p$. The normalized functions have pairwise distinct tame sections in the reduced fiber. The norm-quotient formula makes $C_d$ integral. When $d$ is a nonsquare at $p$, the isomorphism of the two Honda formal groups has linear term $1/\sqrt d\in\mathbf Z_{p^2}^\times$. Both reduce with $[-p]=\mathrm{Fr}_{p^2}$. Evaluation on a primitive $[-p]$-division point gives the Teichmüller factor $[1/\sqrt d]$; its $(p-1)$-st power is $-1$ in the nonsquare case and $1$ in the square case. In particular it always is a unit at this same place. The remaining factors of (I3) except the universal $s_1^{p-1}/p$ are likewise units as $p\nmid d$. Combining with $C_{d_0}\in\mathcal O^\times$ proves (V1), including the vanishing case.

## V2. A common ternary polynomial on both types of regular fibers

Write $B^0$ for the trace-zero space of the Hamilton algebra, $Q(x)=\operatorname{nrd}(x)$ and $(x,b)=(Q(x+b)-Q(x)-Q(b))/2$. At $p$ the quadratic space is the actual three-dimensional trace-zero space in $M_2(\mathbf F_p)$. Let $b$ be the true nonsplit oriented vector obtained by conjugating $i$ under any one of the original transported markings, so $Q(b)=1$. Put $h=(p-1)/2$. In the fields of rational functions and polynomials over $\mathbf F_p$ set
$$
 f(Y)=c_0+\frac12\sum_{k=1}^{h}\frac{Y^k}{k},
 \qquad c_0=\mathcal L_1(1/2),\qquad
 P_b(x)=c_0 Q(x)^h+\sum_{k=1}^h
           \frac{Q(x)^{h-k}(x,b)^{2k}}{2k}.
                                                                    \tag{V2}
$$
In particular this is one homogeneous polynomial of degree $p-1$ for all indices. No choice of a varying square root occurs in $P_b$.

For regular $Q(x)\ne0$ write $Y=(x,b)^2/Q(x)$. If $Q(x)$ is a square, $x/\sqrt{Q(x)}=g i g^{-1}$ in the transported frame of $b$. In a quaternion expression $g=a+b'j$, the $i$-coordinate of $g i g^{-1}$ is $(Na-Nb')/(Na+Nb')$. The original nonsplit matrix coefficient after subtracting one and dividing by $p$ is therefore $\mathcal L_1((1+y)/2)$, $y=(x,b)/\sqrt{Q(x)}$. The derivative of this polynomial in $y$ equals $\sum_{k=1}^{h}y^{2k-1}$: multiply by $1-y^2$ to obtain $y-y^p$. Its value at zero is $c_0$. Thus it is $f(Y)$; both choices of orientation give the same value and $f(1)=0$.

If $Q(x)$ is a nonsquare, use the split compact invariant test obtained by averaging over $D_x$. Select in $x^\perp$ a perpendicular nonsplit mark $c$ with $Q(c)=1$; the true split averaging furnishes the same test for every such choice. The split projective torus acts simply transitively on this hyperbola: in its two weight lines the coordinates scale by $t,t^{-1}$ for $t\in\mathbf F_p^\times$. Write $s=1-Y$, which is nonzero because $Q(x)$ is a nonsquare. In those coordinates the inner products of the full orbit of $c$ with $b$ are $(u t+v/t)/2$ with $uv=s$. Both $u,v$ are nonzero. Consequently the complete average of their $2k$-th powers, for $k<h$, equals $\binom{2k}k s^k/4^k$. For $k=h$ this formula has the extra two extreme monomials, whose combined value is $2$ since $u^{p-1}=v^{p-1}=2^{p-1}=1$. As the weight in this last term is $1/(p-1)$, the extra contribution to the averaged carry is $-2$. Using $\binom{2k}k/4^k=(-1)^k\binom hk$ gives
$$
    H(Y)=c_0-2+\frac12\sum_{k=1}^{h}\binom hk
                                   \frac{(-(1-Y))^k}{k}.
$$
Its derivative is $(1-Y^h)/(2(1-Y))=f'(Y)$; its degree is $h<p$ and its value at $1$ is $c_0-2$. Thus the full split carry equals $f(Y)+c_0-2$. This is the actual relative torus average, with the two endpoint terms included. The zeroth-order matrix coefficient is one on both types. The extra constant in the split case is removed only after the scalar complete period is taken: the fixed coefficient-$1$ form for $E_{137}$ has $L(E_{137},1)=0$, so this complete old unweighted period is zero on each such $L$.

It follows that in the integral degree-two Hecke filter of the first coefficient, the same $P_b(x)$ replaces the local entry in each term, with the common factor $Q(x)^h=(Q(x)/p)$ restored, for both types. All auxiliary Hecke neighbors, their coefficients, the true stabilizer action and the original tame factors remain in this replacement. In particular under the original bad hypothesis their complete *unaveraged* sum is zero modulo $p$ for all the squarefree discriminants in V1, even if the ring class number has a $p$ factor. One uses the same auxiliary prime for the one fixed coefficient module at the given $p$; it is independent of $d$. Taking unaveraged sums introduces no denominator depending on $d$.

There are two checks intrinsic to the polynomial. For nonzero isotropic $x$ in the residue quadratic space, $(x,b)\ne0$: the quadratic form on $b^\perp$ is anisotropic, as is seen in the frame $b=i$. Hence $P_b(x)=-1$ there, and $P_b(0)=0$. For the Laplacian dual to $Q$ in orthonormal coordinates one has the polynomial identity
$$
                              \Delta P_b=Q^{h-1}.                      \tag{V3}
$$
Indeed for a homogeneous zonal polynomial $Q^h F(y)$, with $y=(x,b)/\sqrt Q$, the angular part is $((1-y^2)F'(y))'$ and the radial part is $2h(2h+1)F$. Here the latter is zero modulo $p$, the former is $(y-y^p)'=1$. This proves (V3) on the polynomial ring by clearing the formal square root. In particular differences between true marked polynomial entries are harmonic, and each has the same nonzero Laplacian. Neither this fiberwise fact nor its singular-cone value gives nonvanishing of the complete scalar Fourier coefficient in (V1).
