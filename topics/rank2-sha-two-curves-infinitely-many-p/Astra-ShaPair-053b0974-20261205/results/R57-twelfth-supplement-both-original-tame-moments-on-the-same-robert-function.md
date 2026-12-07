# Both original mixed central coefficients on the same normalized Robert function

Use the notation and the positive real periods of [R160](R160-one-fixed-miller-function-for-both-original-wild-derivatives.md). Write $K=\mathbf Q(i)$, $d_1=137,\ d_2=219,\ K'=K(\sqrt{d_1d_2})$, and write $\sigma$ for the nonidentity element of ${\rm Gal}(K'/K)$. On $E_j:y^2=x^3-d_j^2x$ let $\omega_j=dx/(2y)=dz_j$, $\Omega_j=\Omega/\sqrt{d_j}$, and $D_j=d/dz_j$. The symbols $E_1,E_2$ in this note refer to the curves with parameters $137,219$. The old Gaussian generators are precisely those of R160: $f_j$ generates $((1+i)^3d_j)$, $F=f_1d_2$, and $b_j=F/f_j$. The fixed kernel of the character $\epsilon_j(t)=\psi_j((t))/t$ is the full positive old packet at $F$. Let $g_{j,F}$ on its own $E_j$ have value 1 at $O$ and divisor
$$
   \sum_{\epsilon_j(t)=1}([-T_t]-[T_t]),\qquad T_t=\Omega_j t/F,
$$
where $t$ runs through $(\mathbf Z[i]/F)^\times$. R160 proves that it is principal. On $E_1$ take its actual function $g=g_+$ from R160, with the same value and divisor sign. With $r=\sqrt{137/219}>0$, the isomorphism $\phi(x,y)=(r^2x,r^3y):E_2\to E_1$ satisfies
$$
 g_{1,F}=g\,\sigma g,\quad g_{2,F}=(g/\sigma g)\circ\phi,\quad
 \phi^*\omega_1=r^{-1}\omega_2,\quad \Omega_2/r=\Omega_1 .
 \tag{1}
$$
In particular the isomorphism preserves the two labeled auxiliary torsion grids after converting to the specified uniformizers.

Let $s,\ell$ be distinct inert auxiliary primes on the original ray, $p$ a sufficiently large good study prime different from them, and $m=p^a\mid(s+1,\ell+1)$. Write $j_q:(\mathbf Z[i]/q)^\times\to\mathbf Z/m$ for the chosen original projective angle. Its value on $\mathbf F_q^\times$ and on $\mu_4$ is zero. Use the Artin sign in the preceding fixed-rational-function formula, so evaluating the formal group-ring element at $\chi$ gives the central value twisted by $\chi^{-1}$. Put
$$
 U=\sum_{x\in(\mathbf Z[i]/s)^\times,y\in(\mathbf Z[i]/\ell)^\times}
 j_s(x)j_\ell(y)\,(D_1\log g)\bigl(\Omega_1 x/s+\Omega_1 y/\ell\bigr)\pmod m .
 \tag{2}
$$
Here $D_1\log g=(dg/g)/\omega_1$ is an algebraic rational function. Every evaluation is integral at the allowed places because all three old, $s$- and $\ell$-torsion groups remain disjoint off zero in good reduction. Take $\sigma$ to act trivially on the entire physical $E_1[s\ell]$: $K(E_1[s\ell])/K$ is unramified at 73 and $K'/K$ ramifies there. This specifies a single automorphism of the compositum, even when it exchanges two completions above $p$. All congruences may first be read semilocally there.

Define the fixed old factors
$$
 e_j=\prod_{\mathfrak l\mid(b_j)}
     \left(1-\frac{\psi_j(\mathfrak l)}{\mathbf N\mathfrak l}\right).
$$
For $j=1$ this includes the inert ideal at 3 and both primes above 73; for $j=2$ it includes both above 137. These factors are nonzero by the complex absolute values $\sqrt{\mathbf N\mathfrak l}$, and are units outside finitely many fixed study primes. If $\epsilon_m\mathscr H_{d_j}$ denotes the genuine mixed coefficient in the preceding fixed rational formula, normalized by $1/\Omega_j$, then
$$
  e_1\epsilon_m\mathscr H_{137}=\frac{(1+\sigma)U}{2Fs\ell},
  \qquad
  e_2\epsilon_m\mathscr H_{219}=\frac{(1-\sigma)U}{2rFs\ell}.
 \tag{3}
$$
Both curves admit the same pair in the two-variable point-lattice theorem, with the same $m$. Its simultaneous basis-of-evaluations choice is available by the Chebotarev choice of the second prime. This statement does not place a size bound on that second prime. For general $s,\ell$ on the admissible ray the two algebraic formulas (3) still hold, while the point-lattice generator and the usual-primary conclusions use the hypotheses of their respective theorems.

## Normalized differential and the full finite distribution

Write $a_t=\epsilon_j(\bar t)=\epsilon_j(t)^{-1}$, $H_{j,F}=D_j\log g_{j,F}$, and let $E^*(z;\Lambda)$ denote the continued weight-one Eisenstein sum of the preceding paper. On the complex uniformization one has exactly
$$
 \sum_{t\in(\mathbf Z[i]/F)^\times}a_t E^*(z+T_t;\Omega_j\mathbf Z[i])
       = H_{j,F}(z)+H_{j,F}(-iz).                              \tag{4}
$$
Indeed $\sum_t a_t=0$, so the left side is elliptic and meromorphic. Its residue at $-T_t$ is $a_t$. The first logarithmic derivative has at those points residues $1,-1,0$ according as $\epsilon_j(t)=1,-1,\pm i$. The second has the remaining residues since $a_{it}=ia_t$ and substitution of $-iz$ multiplies a simple-pole residue by $i$. Thus the two sides differ by a constant. For any rational integer $n>1,\ n\equiv1\bmod(F)$, taking the sum over all translates by $E_j[n]$ sends the left side to $n$ times its value at $nz$. Before continuation the series with exponent $h$ scales by $n^{2h-1}$: this follows by partitioning the lattice into its $n^2$ cosets, absolutely for $\Re h>3/2$. The old points satisfy $nT_t=T_t$. On the right, $\prod_{V\in E_j[n]}g_{j,F}(z+V)$ and $g_{j,F}(nz)$ have exactly the same divisor and thus differ by a constant. A logarithmic derivative, followed also by the permutation $V\mapsto-iV$ for the second term, gives the same $n$-distribution. A constant in (4) would satisfy $n^2\kappa=n\kappa$. Hence it vanishes.

For each $j$ take the full sum over $x,y$ in (2), temporarily replacing its integral angle weights by the group elements $[\langle x\rangle_s,\langle y\rangle_\ell]$. Equations (4) and the CRT Eisenstein formula give
$$
 E_{j,\mathrm{extra}}\,\mathscr R_{d_j}
  =\frac{\epsilon_j(s\ell)}{2Fs\ell}\!
   \sum_{x,y}H_{j,F}(\Omega_j x/s+\Omega_j y/\ell)
                     [\langle x\rangle_s,\langle y\rangle_\ell],        \tag{5}
$$
where
$$
 E_{j,\mathrm{extra}}=
 \prod_{\mathfrak l\mid(b_j)}
 \left(1-\frac{\psi_j(\mathfrak l)}{\mathbf N\mathfrak l}
                  [\operatorname{Fr}_{\mathfrak l}]^{-1}\right).
$$
This is equality of full finite elements in characteristic zero and after specialization at any allowed study prime. To verify the normalization with the possibly nonreal $F$, in the ideal sum use $\overline w/|w|^2=1/w$, first continuing the absolutely convergent grouped sums. Passing from $b+Fs\ell k$ to the uniformizer $\Omega_j b/(Fs\ell)+\Omega_j k$ gives $1/(4Fs\ell)$; the four counts the generators per ideal. In CRT coordinates $b/(Fs\ell)=t/F+x/s+y/\ell$, the extra scalars $F\ell,Fs$ in the two projective angle coordinates act trivially. Indeed $F/\bar F\in\mu_4$ and thus $F^4$ is real up to sign, which suffices on the odd quotient. The old $\epsilon_j$ contributes $\epsilon_j(s\ell)=1$, as $\psi_j((q))=-q$ at both inert primes. The substitution $(x,y)\mapsto(-ix,-iy)$ preserves the group element term by term and permutes the full grid, producing the factor two from (4). The factors on the left remove precisely the extra old primes and preserve the forced inert Euler factor $1+1/q$ at each trivial auxiliary coordinate. This proves (5) at every pair of finite characters, including axes and center, hence in the full group ring.

Both primitive numerator elements belong to the ideal $(u-1)(v-1)$: their two axes have odd central sign, and their center is the original rank-two central zero. Therefore the mixed coefficient of multiplication by $E_{j,\mathrm{extra}}$ is exactly $e_j\epsilon_m\mathscr H_{d_j}$. Under (1), the logarithmic derivatives in (5) become $(1+\sigma)D_1\log g$ and $r^{-1}(1-\sigma)D_1\log g$, respectively, at the indicated common points. This proves (3) with all formal phases fixed.

There is also an exact fixed-order check at the origin. Formula (4) at $O$ has value $4F L_{(F)}(\psi_j,1)/\Omega_j=0$ for both $j$. Consequently (1) gives $D_1\log g(O)=0$. The left side of (4) is invariant under $z\mapsto iz$. Its fourth derivative at zero is
$$
   24(F/\Omega_j)^5 \sum_{(b,F)=1}\frac{\epsilon_j(\bar b)}{b^5}\ne0.
$$
After four derivatives the defining sum converges absolutely. Units give four copies of the same ideal summand, and its Euler product has absolute local size $(\mathbf N\mathfrak l)^{-5/2}<1$; it converges to a nonzero value. Thus the two original invariant functions have exactly order four at the origin. This verifies a nonzero Taylor coefficient at a specified point of the fixed functions. The mixed coefficient (2) instead uses the specified punctured $s,\ell$ grids. On a successful common packet, the new point-lattice comparison and (3) imply that a nonzero $U\bmod p^a$ gives a nonzero original numerator for at least one curve and the finite-depth point criterion applies. R160 uses the very same $g$ for its split-prime wild Kummer product with weights $-\log_{1+p}\langle a/b\rangle/b$ on a different division grid. No nonvanishing of (2), nor an equality of those two different weighted values, is assumed here.


## The simultaneous truncated length at ordinary study primes

For a sufficiently large split study prime write $L_j=\operatorname{length}_{\mathbf Z_p}\Sha(E_j/\mathbf Q)[p^\infty]$, allowing $L_j=+\infty$. Give a semilocal element valuation $v_m$ equal to the largest $0\le b\le a$ for which it belongs to $p^b$ times the entire semilocal integral ring modulo $p^a$. On an actual simultaneous basis packet of the tenth supplement, (3) implies
$$
                    v_m(U)=\min(a,L_1,L_2).
$$
Indeed $2,F,s,\ell,r,e_1,e_2$ are units at the places under consideration, and the two integral idempotents $(1\pm\sigma)/2$ sum to the identity. Thus $U$ is divisible by $p^b$ exactly when both its projected original moments are. The tenth supplement, using the already proved R83/R89 comparisons, gives their truncated valuations $\min(a,L_j)$.

Consequently, at a fixed sufficiently large split prime, there exists a finite depth and a simultaneous basis packet with $U\ne0$ if and only if at least one original usual primary group is finite. By R160, equation (5) and its proved wild comparison, this is also equivalent to the existence of a finite depth at which its actual wild product $W(g_+)$ is nontrivial. This is an equivalence of existential statements through the same original usual-primary condition. It identifies neither the two finite values nor their depth parameters, and supplies no nonzero value for a new study prime.
