# The exact first nonzero shell value of the crossed compact theta

Keep the R65 crossed section, the R68 full toric vector, and the R72 horizontal coefficient $h_m=P_{137,m}P_{219,m}/m!$. For every sufficiently large good inert $p$ put $M=p+1$. Use the *geometrically normalized* elements $A_{d,p}^{\rm geom}$ of 421b R33 in their actual signed components. Write $r_d=\operatorname{ord}_T A_{d,p}^{\rm geom}$ and $a_d=[T^{r_d}]A_{d,p}^{\rm geom}$, with $1+T$ a generator of $(1+p\mathcal O_{\mathbf Q_{p^2}})/(1+p\mathbf Z_p)$. Put $s=(r_{137}+r_{219})/2$, the integer of R72. For $k\le s$, $C_{k,p}$ is the value of R72's $Z_k=\Pi I_k$ at its first shell $x_*$, in the original horizontal frame. Then
$$
 C_{k,p}=0\quad(0\le k<s),\qquad C_{s,p}\ne0,\qquad
 v_p(C_{s,p})=s+\tfrac12 v_p(a_{137}a_{219}).                       \tag{1}
$$
Here $v_p(p)=1$. In particular the first failure of a shell zero always occurs at the signed-order index. At $k=s+1$ the differential $dZ_{s+1}=-(Z_s/M)d\log\Psi$ has residue $-C_{s,p}$ at $x_*$, since $\Psi$ has order $M$ there. Thus the normalized horizontal primitive $Z_{s+1}$ cannot be holomorphic through that point. The result assesses a tame-averaged *actual* primitive on the compact discriminant-six deformation disk. An undivided algebraic-frame primitive acquires the additional R70 Hodge factor.

## A single old factor calibrated at a split prime

Write $L_a(m)=L(\bar\psi_a^{\,2m+1},m+1)$. Let $b=1,3$ be the references for $d=137,219$, and retain $\kappa_{b,m}$ in the original marked R23 frames. For $4\mid m$ where the four displayed $L$-values are nonzero, the actual polarization of R72 (3)–(5) gives
$$
 \mathcal Q_m=
 \frac{h_m^2}{\Lambda^m\kappa_{1,m}\kappa_{3,m}}\,
 \frac{L_1(m)L_3(m)}{L_{137}(m)L_{219}(m)}
       = \sum_i c_i B_i(\mathbf z_m),                                  \tag{2}
$$
where the $B_i$ are fixed algebraic rational functions regular at $\mathbf1$, $\mathbf z_m$ is the tuple of $m$-th powers of the fixed old Gaussian angles, and $\Lambda\ne0$ is R72 (5). The scalar $c_i$ is initially complex, from the fixed marked vector and global pairing. Equation (2) applies at the indicated algebraic weights before a study prime is chosen. Include in the calibration system all the inert no-carry rows with nonzero numerator ratios used in R72 and the ordinary rows at one sufficiently large split prime $l$ specified below. Their right-hand target $\mathcal Q_m$ is algebraic, by 421b R23, 4ec5 R9 at the ordinary weights, and 421b R33 at the inert weights. Alternatively, algebraicity of both ratios of critical values follows directly from their common angular periods as in these comparisons. A finite basis of the row vectors $(B_i(\mathbf z_m))_i$ over $\overline{\mathbf Q}$ supplies a consistent finite system with algebraic matrix and right side. Solve it over $\overline{\mathbf Q}$. Row dependence and the complex identity then give one algebraic rational function $Q=\sum_i c_i^{\rm alg} B_i$ that satisfies (2) at *all* the chosen rows. It is regular at $\mathbf1$. This recalibrates a simultaneous solution of the finite old equations; there is no need to identify its individual coefficients with those of an earlier choice.

We prove $Q(\mathbf1)\ne0$ using the actual ordinary interpolation. Choose one split $l$ outside the finite exceptional sets of all the fixed rows, scales and comparisons below. At $m=(l-1)l^t$ write $T_m=(1+l)^m-1$. Let $M_d^\circ(T)$ denote the principal Mellin series of the unit restriction of the *original* integral R43 Jacobi measure at this prime, and $r_d^\circ=\operatorname{ord}_T M_d^\circ<\infty$. The full primitive-cone proof, source blob $\mathtt{1563136a6564f20f32f2be4a761ee38070fa4dad}$, gives $\theta_d=(e_d/2) M_d^\circ(M_d^\circ)^\#$ and $\operatorname{ord}_T F_d=2r_d^\circ$ for the original Katz series $F_d$ in 4ec5 R9. In particular this comparison uses one doubling of orders. The true moments satisfy
$$
 \Omega_l^m P_{d,m}=M_d^\circ(T_m)+O(l^m).
$$
The frame $\Omega_l$ is an $l$-unit. The error is the full part on $l\mathbf Z_l$ and $l-1\mid m$ kills the tame character on units. Because $v_l(T_m)=1+t$, for both original rows $v_l(P_{d,m})=r_d^\circ(t+1)+O_l(1)$, with finite values for all sufficiently large $t$. The same valuation argument and 4ec5 R9 (1)–(2) give
$$
 v_l(L_d(m)/L_b(m))=2r_d^\circ(t+1)+O_l(1).
$$
Indeed $F_b(T_m)$ is a unit and both primitive ordinary Euler factors are units, using the matched orientations for numerator and reference and their common period.

For clarity, the reference factorial is needed twice. Put $D_b=Z_b'(0)f_b/\bar f_b$, so that $\kappa_{b,m}/\kappa_{b,0}=D_b^m L_b(m)/L_b(0)$ by R72 (4). Let $\Omega_\infty,\Omega_l^{\rm Katz}$ be the common period pair of 4ec5 R9 (1), with Gaussian discriminant $-4$. Then
$$
 \frac{m!\kappa_{b,m}}{\kappa_{b,0}}=
 \left(\frac{D_b\Omega_\infty^2}{\pi_{\mathbf R}(\Omega_l^{\rm Katz})^2}\right)^m
 \frac{F_b(T_m)}{F_b(0)}
 \left(\frac{E_{b,0}}{E_{b,m}}\right)^2 .
$$
In the parenthesized factor the algebraic numerator $D_b\Omega_\infty^2/\pi_{\mathbf R}$ is embedded $l$-adically. It is a fixed nonzero algebraic number: R72 proves $Z_b'(0)$ is an algebraic multiple of $\pi_{\mathbf R}/\beta_b^2$, with $\beta_b=\beta/\sqrt b$, and $\Omega_\infty/\beta$ is fixed algebraic in the shared oriented Gaussian period model. At our chosen prime all factors and $\kappa_{b,0}$ are units, including $E_{b,0}$ by nonanomaly for both rank-zero references. Consequently $v_l(\kappa_{b,m})=-v_l(m!)$. In (2) the two copies precisely cancel the factorial in $h_m^2$; the orders $2r_d^\circ$ also cancel separately for each $d$. Since $\Lambda$ is an $l$-unit,
$$
                    v_l(Q(\mathbf z_{(l-1)l^t}))=O_l(1).
$$
The old Gaussian angles are $l$-units in $\mathbf Q_l$, so their $(l-1)l^t$-th powers tend to one. Regularity and continuity give $Q(\mathbf1)\ne0$, without a finiteness assumption at the anchor. This proves nonvanishing of a fixed old algebraic factor. In particular its value is a unit at all sufficiently large primes. This value is independent of the finite-system choice already allowed in R72. Indeed any two such calibrations agree at every sufficiently deep no-carry row for one fixed good inert prime. Those old angle tuples tend to the identity. Continuity of the two regular algebraic rational functions shows that their values at the identity agree in that completion and hence as algebraic numbers.

## No-carry weights and the first nonzero residue

Return to a sufficiently large inert $p$; exclude the fixed supports of $Q(\mathbf1)$, its field and old scales. Put $j=p^\nu$, $m=Mj$. Now every old angle has residue in $\mu_{p+1}$, so $\mathbf z_m\to\mathbf1$ and $Q(\mathbf z_m)$ is a unit for $\nu\gg_p1$. The two *different* marked references in 421b R27, §“No-carry nonvanishing of the reference”, give $v_p(p^j\kappa_{b,m})=0$: $j+pj$ has no base-$p$ carry. For $d,b,\ell=(137,1,137),(219,3,73)$, 421b R33 (1) with the corresponding R23 central square reads
$$
 A_{d,p}^{\rm geom}(\vartheta^m)=C_d\sqrt\ell\,\ell^{-m}(R^\theta_{d,m})^2
              = C_d\ell\,\frac{L_d(m)}{L_b(m)}.
$$
All constants on the last line are fixed units at these $p$. If $g$ maps to the chosen generator of $\Gamma^-=(1+p\mathcal O)/(1+p\mathbf Z_p)$, then $v_p(\log(g/\bar g))=1$. This follows by the logarithm and the trace-zero projection, since $p$ is odd and the unramified quadratic extension has distinct residue eigenspaces. Hence $v_p(\vartheta(g)^m-1)=1+\nu$. In the bounded power series $A_{d,p}^{\rm geom}$ its first term then dominates for $\nu\gg_p1$, with valuation $r_d(1+\nu)+v_p(a_d)$, so all sufficiently deep no-carry rows belong to the calibration. Substitution into (2) gives the exact equality
$$
             2v_p(p^j h_{Mj})
                =(r_{137}+r_{219})(1+\nu)+v_p(a_{137}a_{219}).              \tag{3}
$$
Finally insert $k=s$ into the *original* horizontal R72 (7). Its left side $p^j c_p^{Mj}h_{Mj}/(Mj)^s$ has the finite constant valuation in (1), by (3) and the actual unit $c_p$. Its right side is $-C_{s,p}B_j+O_p(j)$, where $B_j$ is a unit by R72 (6) and Lucas's theorem at these no-carry weights. The error tends to zero $p$-adically. This proves (1), including the assertion of nonvanishing. The proof does not need convergence of the individual unit sequence $B_{p^\nu}$. Changing the generator scales the first coefficient of each signed series by a unit and preserves the valuation.

For the simultaneous-infinity hypothesis, the fourth center is nonzero if $s=4$ and zero if $s>4$. The argument does not establish a frequency for either alternative or rule out common global initial coefficients for the several-direction inverse. It does not prove infinitely many finite usual primary components.

## Exact registered sources and review

The actual ordinary Katz formula and the two unit reference series are [4ec5 R9, equations (1)–(2)](../../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md), source blob `4ca5913594ab0a801851af658afa048344f4e756`. The order doubling is [the complete R43 toric measure](R43-supplement-the-full-original-toric-measure-is-the-jacobi-autocorrelation.md), blob `1563136a6564f20f32f2be4a761ee38070fa4dad`. The actual reference frame and no-carry values are [421b R23](../../Astra-TwoSha-421b40c0-20261203/results/R23-fixed-weight-one-theta-section-and-original-signed-central-roots.md) and [421b R27](../../Astra-TwoSha-421b40c0-20261203/results/R27-inert-signed-central-slope-and-actual-cauchy-period.md). The precise signed quotient is [421b R33, equation (1)](../../Astra-TwoSha-421b40c0-20261203/results/R33-exact-original-central-square-interpolation-and-residue-parity.md), blob `dfa04941e18891db434774cea393c9cdc031c2bc`. The shell residue is exactly [R72, equation (7)](R72-the-original-signed-orders-on-the-first-gross-hopkins-shell.md). Root and the independent global reviewer checked the full draft `11a4770d7d84b4f319e192330908f81c93ab0b1e`, the ordinary reference factorial, both order factors, the old unit exclusions, and the residue sign; the calibration-independence argument above was checked separately.
