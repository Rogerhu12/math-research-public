# A finite-field resultant and the absolute normalization of the original one-value Hamilton table

In the notation of R132 the primitive R108 scaling has
$$
                              A=-2.                                          \tag{1}
$$
Consequently (1) of R132 has the explicit coefficient $-e s_Q/\bar\pi$, and (2) there has coefficient $-e s_Q(1-\bar\pi^{-1})/4$. The following resultant computes the actual angular products without taking any discrete logarithms. The inputs are the two fixed Taylor series of R42–R43 and the split prime. Its comparison with the separate Poincaré product of R113 remains open.

Write $Q=\pi\bar\pi\equiv1\bmod8$, take the $X$-residue at the ideal $(\bar\pi)$, and put $i_Q=i\bmod\bar\pi$, $\delta=11-4i$, $r_0=i_Q$, $e=(Q/137)$ and $s_Q=a_Q(\Pi)/(\bar\pi+e\pi)$. Here $\pi,\bar\pi$ are the two actual $E_1$ primary Frobenius roots, and the generator of the $X$-ideal is the one which reduces to zero under this $i_Q$. Let $m=Q-1$, $n=m/4$. For any $C\in\mu_n\subset\mathbf F_Q^\times$ put
$$
 T_Q(C)=e s_Q\sum_{j=1}^{n-1}
       P_{137}^{(m-4j)}(0)\,U^{(4j)}(0)\,(\bar\delta_X^4)^j C^{-j}.
                                                                            \tag{2}
$$
Reduce exponents modulo $n$ to write $T_Q\in\mathbf F_Q[C]/(C^n-1)$. For every sufficiently large such $Q$ and every $x\in\mathbf F_Q^\times/\mu_4$,
$$
                         H_Q(x)\bmod\bar\pi=T_Q(x^4).                         \tag{3}
$$
Thus the small, fixed Gaussian alphabet of the actual coefficients can be recovered from a reduction at the auxiliary prime itself. More precisely let $\mathscr D$ be twice the full signed alphabet of the primitive $142$-coordinate R108 function, including both signs. For $g\in\mathscr D$ set
$$
 G_{Q,g}(C)=\operatorname{monic\,gcd}(C^n-1,T_Q(C)-g\bmod\bar\pi).
$$
The choices of representatives of $T_Q$ do not change these polynomials. Then for either $L=\Re$ or $\Im$, the fourth power in $\mathbf F_Q^\times$ of the original angular class is
$$
 B_{L,Q}^{\,4}
     =\prod_{g\in\mathscr D}
             \left((-1)^{\deg G_{Q,g}}G_{Q,g}(0)\right)^{L(g)}.              \tag{4}
$$
There is no rounding in (4). The fourth power identifies the original quotient with $\mu_n$. For large $Q$ reduction at $(\bar\pi)$ is injective on the fixed alphabet: each difference has fixed nonzero Gaussian norm. For such $Q$, (3) gives exactly the fibres $H_Q(x)=g$ as $x^4$ ranges through $\mu_n$. The polynomial $C^n-1$ is separable and splits over $\mathbf F_Q$, so the signed constant coefficient in (4) is the product over that fibre. This proves (4) once (1)–(3) are established.

## Reduction of the trace in the actual opposite torsion frame

The two opposite generators in R87 (8) satisfy $S_U=137 S_P$ at depth one. Sum over $T=a S_P$ in R132 (1). The zero term is zero, and this sum is over the entire connected group $E'[\bar\pi]$ at the opposite embedding. The second argument becomes $[b]T$ with $b\equiv137r_0/(\delta_X x)=\bar\delta_X r_0/x\bmod Q$; use any integral representative $b$. The smooth formal values are exactly the original ones. Specifically R85's section ratios for all Gaussian multiplications identify the opposite arithmetic value with the evaluation of the integral smooth germ there, and identify the rigidification at the origin. On this entire formal neighbourhood put
$$
 g_b(t)=P_{137}(L(t))\,U(bL(t))
$$
as an identity of formal compositions, with $L$ the formal logarithm in the original algebraic tangent. Evaluate $g_b$ on torsion by its integral power series in the smooth parameter, not by substituting a torsion logarithm into the additive Taylor series. This local trivialization is sufficient: the entire kernel lies in the residue disk of the origin. No rationalization of the positive-degree theta line on the global elliptic curve is involved.

Here is a direct evaluation of the divided trace, including its sign. Identify $E'$ with the $E_1$ model via $z=2z_1$ and take an integral local parameter with $L'(0)=1$, possible at every odd good place. Average it with the character of degree one under the genuine $\mu_m\subset\mathbf Z_Q^\times$ endomorphisms of the formal group. These are defined over $\mathbf Z_Q$ by $Q$-adic completion of integral multiplication. Since $m$ is invertible the resulting $t$ has the same first derivative and has $t([\omega(a)]T)=\omega(a)t(T)$. Thus $L(t)=t+O(t^Q)$ in characteristic zero. Here $\omega$ is the Teichmüller lift. The endomorphism $[\bar\pi]$ at this prime specializes to the actual $Q$-power Frobenius, with no fourth-root multiplier: the ordinary endomorphism algebra is $K$, the Frobenius polynomial has the two R42 primary roots with trace $a_Q(E_1)$, and only $[\bar\pi]$ has zero tangent reduction at the indicated embedding. The rational period-doubling isomorphism transports this statement to $E'$. Because the coordinate $t$ is defined over $\mathbf Z_Q$ its special-fibre pullback is $t^Q$. In the tame-linearized parameter this gives
$$
 [\bar\pi](t)=\bar\pi t+v_1t^{1+m}+\sum_{h\ge2}v_h t^{1+hm},
 \qquad v_1\equiv1\bmod\bar\pi,\quad v_h\in\mathbf Z_Q.
$$
Every nonzero $t_\star$ in the kernel has $v_Q(t_\star)=1/m$ and $t_\star^m/\bar\pi\equiv-1$ in the residue field, by division of this equation by $t_\star$. All its unit multiples have coordinates $\omega(a)t_\star$. The integral coefficients of $g_b$, including $g_b(0)=0$, now give
$$
 \frac1{\bar\pi}\sum_{T\in E'[\bar\pi]}P_{\rm ar}(T)U_{\rm ar}([b]T)
  = \frac{m}{\bar\pi}\sum_{h\ge1}[t^{hm}]g_b\,t_\star^{hm}
  \equiv[t^m]g_b=[z^m]P_{137}(z)U(bz)\pmod{\bar\pi}.                       \tag{5}
$$
The congruence of the two elements of the ground field may first be taken in an algebraic closure's residue field. Only $h=1$ remains, and its multiplier is one since $m\equiv-1$. The last equality is exact in characteristic zero by $m<Q$. This computation proves the required trace in the integral torsion frame and is also the one-variable Cartier trace on the formal disk.

Before any absolute calibration (5) gives
$$
 H_Q(x)\equiv\frac{2}{Aes_Q}
   [z^m]P_{137}(z)U(\bar\delta_X r_0 z/x).
                                                                            \tag{6}
$$
Interpreting the right side as an equality after multiplying by $A$ avoids presupposing local invertibility of $A$. Both unaries have only degrees divisible by four. Wilson's theorem gives $k!(m-k)!\equiv-1$ when $4\mid k$, since the binomial coefficient $\binom{Q-1}{k}$ is then $1$. The endpoints vanish: $P(0)=0$ and R43 gives $Q\mid P^{(Q-1)}(0)$; the latter also follows from zero reference-free connected trace for $P$ by (5) with $b=0$. Also $r_0^{4j}=1$. Thus (6) and (1) imply (2)–(3).

## A bounded denominator and a bounded complex norm for the common scalar

We give explicit bounds to turn finitely many exact congruences into (1). At any odd prime away from $Q$, every nonzero $Q$-primary point specializes away from the old $2$-primary divisors on the good model (at an odd $\ell\ne Q$ the reduction on all $Q$-power torsion is injective). R85's intersection formula for $U_{\rm ar}$ makes it a unit there since the four preimages of $T_0$ under $[2]$ and the origin have disjoint reduction. Write $P=U^{137}A_{137}(X)$ with the true integral polynomial of R43 and $X=\wp(z)^{-2}$. On $E'\simeq E_1$ this is the pullback of $1/x^2$ by $[2]$ with the original good equation and no odd vertical divisor, hence gives integral values at these points.

At $2$ pass to a fixed finite extension of good reduction, keeping $v(2)=1$. It is supersingular, so all the dyadic torsion below is in the formal group. Write $D_U=E'[(1+i)^3]\setminus E'[2]$, the four simple zeros of $U$: they are precisely the $[2]$-preimages of the nonzero $(1+i)$-torsion point. For a good integral parameter $t_0$, Weierstrass preparation on $[\beta](t_0)/t_0$ gives
$$
 \sum_{S\in E'[\beta]\setminus\{0\}}v(t_0(S))=v(\beta)
 \quad(\beta=2,(1+i)^3).
$$
The special-fibre isogenies are purely inseparable; hence the distinguished polynomial accounts for the entire indicated kernel, and the constant term on the power series side is its tangent $\beta$. The intersection at the origin with $D_U$ is consequently $3/2-1=1/2$. A nonzero point of odd $Q$-power order has nonzero reduction, so R85's formula gives $v(U_{\rm ar})=-1/2$ there.

For completeness $X$ introduces no additional dyadic denominator at such points. Its horizontal divisor on the good model is $4(E'[2]-D_U)$, counting all four points of $E'[2]$ including the origin. Write the integral model change from a good equation to $y^2=x^3-x$ with parameter scaling $u$. Its discriminants give $v(u)=1/2$ since the original discriminant is $64$. The differential of the original equation is $u^{-1}$ times the good one. Since $z=2z_1$ on the doubled period curve, the leading coefficient of the fourth-order zero of $X$ in $t_0$ has valuation $4v(2/u)=2$. Subtract from this the intersections with the other positive horizontal components and add those with the negative ones. The vertical order is
$$
 4v(2/u)-4v(2)+4(1/2)=0 .
$$
All components in this computation specialize to the special identity. Thus $X$ is a unit at each odd $Q$-power point with nonzero reduction, and the integral $A_{137}$ gives
$$
                     v(P_{\rm ar}U_{\rm ar})\ge-69.
$$
The product bound is also valid when the two factors are evaluated at different unit multiples of a common nonzero point; at zero the product is zero.

R132 gives, at every cofinal $j$,
$$
 A\,\Phi(\text{sampled vertex})=
 \bar\pi^{-j}\sum_a P_{\rm ar}^{\rm op}(aS_{P,j})
                       U_{\rm ar}^{\rm op}(caS_{U,j}).
$$
The nonbacktracking coverage in R100 on the genuine special-unitary finite set supplies some unit value of $\Phi$: R108 has an entry of value $1$, all nonzero entries are in the norm component supporting the extension $A\Phi$, and removing the rational and compact factors of a representative changes its value only by a sign. On that component strong approximation and the cofinal even-vertex coverage apply, at any one sufficiently large split $Q$. For each odd place of the coefficient field choose such a $Q$ different from its residue characteristic. The preceding estimates, followed by the dyadic estimate, give
$$
                            2^{69}A\in\mathbf Z[i].                           \tag{7}
$$

For the complex estimate, the norm of the unmarked theta $U$ is at most one in its Gaussian metric. The triangle inequality on its $\vartheta_3$ sum bounds it by $\sum_n e^{-\pi(n+y)^2}/\sum_n e^{-\pi n^2}\le1$, the last inequality following from Poisson summation. R43 writes $P(z)^2=J_{137}(z,z)$ as at most $138$ norm-$137$ quaternion translates of the twofold $U$ tensor, with weights of absolute value at most one. Because the original matrices respect the indicated Hermitian polarizations, $\|P\|_\infty^2\le138$ and the original two-variable tensor has probability $L^2$ norm at most $\sqrt{138}$. The R99 chirp is an isometry for this norm onto its changed Gaussian lattice. In the coordinates scaled by $D^{1/2}$, $D=\operatorname{diag}(548,4)$, the new lattice has least length at least one by its integral positive Hermitian form, and its real covolume is $\det D=2192$. The Euclidean ball of radius $r=1/2$ at the origin embeds up to boundary. Holomorphic submean, followed by the Gaussian metric bound on this ball, gives the square of the evaluation norm at most
$$
             \frac{2\cdot2192\,e^{\pi r^2}}{\pi^2 r^4}.
$$
Here $\pi$ in the real constants denotes the circle constant. The scalar relating this evaluation to $W_j/c_{P,Q,j}$ has absolute value one. At a unit-valued sampled vertex this gives $|A|<2^{11}$. Consequently
$$
                N_{K/\mathbf Q}\big(2^{69}(A+2)\big)<2^{162}.                \tag{8}
$$

## Exact finite certificate

The [companion exact certificate](../scripts/r133-absolute-calibration.mjs) uses the original R43 complete $A_{137}$ table and the single R108 old state having dyadic identity and first-column slope $13$. Its value is $(1,0)$ in the primitive normalization, verified by executing the existing exact $142$-coordinate certificate. For each of eighteen primes it supplies a norm-$Q$ integral quaternion $a+bi+cj+dk$ with $4\mid c,d$ and
$$
    c-37d=13(a-37b)\bmod137,\qquad a-37b\not\equiv0\bmod137.
$$
The conjugate quaternion used for return to the old table has dyadic component in $\mathbf Z_2[i]^\times(1+4\mathcal H_2)$, and its first-column slope and signed scale are $13$ and $(a-37b\mid137)$. Thus the actual sublattice value is the sign $\phi=(a-37b\mid137)$, and the angular coefficient is $2\phi$. At the auxiliary prime the first nonzero column of the quaternion gives the physical slope $r$, hence $b_{\rm arg}=\bar\delta_X r$ in (5). The primary generator $\alpha=x+iy$ with $x+iy\equiv0$ in $X$ is $\bar\pi$; thus $s_Q=(x+37y\mid137)$ by the R108 eigenvalue formula. For each row the script verifies
$$
  A\equiv e s_Q\phi\,[z^{Q-1}]P(z)U(b_{\rm arg}z)=-2\pmod{\bar\pi}.
$$
It computes the ordinary Taylor coefficients from $R=1/\wp$, $R''=2-6R^2$, $(U'/U)'=R$ and $P=U^{137}A_{137}(R^2)$. All required denominators are checked modulo $Q$; calculations use exact integers.

Here these finite primes are genuinely admissible: they exceed $548$ and are prime to $2\cdot137\cdot32640$. After R132's *global* fixed-vector equality has been obtained, the arithmetic comparison at an individual such prime uses the integral ordinary sigma and R42's exact split Hecke identity, R43's nonzero leading unit $32640$ for the $P$ row and the leading unit $1$ for $U$, and inversion of $4\cdot137$ in the generator formula. These local hypotheses give the measure identities and R87's actual Fourier/phase argument in both directions; any interpolation or Selmer exclusions used to establish nonvanishing of the fixed global function need not be reimposed in this finite verification. The cofinal frame uses one deep fixed old modulus supported at $2,137$ and is available at each listed prime. No division by a residue of the descendant polynomial or its toric period is required: the phase cancellation and descent to depth one take place in characteristic zero. In particular (6) multiplied by $A$ is valid at every witness, and (7) makes $A$ locally integral there.

The complete witnesses are listed here; the last column is the exact residue of $A$ computed by the stated algorithm.

| $Q$ | $a$ | $b$ | $c$ | $d$ | $A\bmod\bar\pi$ |
|---|---|---|---|---|---|
| 569 | -13 | 0 | 12 | 16 | 567 |
| 593 | -9 | -16 | 0 | -16 | 591 |
| 601 | 0 | 21 | 4 | -12 | 599 |
| 617 | -5 | 4 | 0 | -24 | 615 |
| 641 | -15 | -12 | 4 | 16 | 639 |
| 761 | -24 | 13 | 0 | -4 | 759 |
| 769 | 17 | -4 | 8 | 20 | 767 |
| 809 | 0 | 3 | 4 | 28 | 807 |
| 857 | 16 | 21 | 4 | 12 | 855 |
| 881 | -15 | 16 | 0 | -20 | 879 |
| 929 | 9 | -28 | 0 | -8 | 927 |
| 937 | -5 | 28 | 8 | -8 | 935 |
| 953 | -5 | 0 | 12 | 28 | 951 |
| 977 | 12 | 7 | 0 | -28 | 975 |
| 1009 | 17 | 12 | 0 | -24 | 1007 |
| 1033 | 19 | 16 | 4 | 20 | 1031 |
| 1049 | 0 | -29 | 8 | 12 | 1047 |
| 1097 | -20 | 11 | 0 | -24 | 1095 |

Their rational norm product is
$$
27868734400447683065683142636414389413670982528570009>2^{162}.
$$
They are distinct prime ideals in (7). The norm divisibility and (8) force $2^{69}(A+2)=0$, proving (1). This fixes the phase as well as the absolute size of the actual coefficient. It does not use the numerically observed equality of the two angular and Miller products.

## Registered inputs and verification

The signed source and its exact table are [R132](R132-the-original-hamilton-table-as-a-signed-unary-theta-correlation.md) and [R108](R108-one-value-brandt-pair-for-the-original-137-resolvent.md). The algebraic smooth values and their exact intersection valuations are [R85](R85-the-original-signed-fourier-cells-as-a-bounded-height-opposite-division-tower.md), the fixed complete polynomial is [R43](R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md), and the changed integral polarization and its norm are [R99](R99-a-fixed-gaussian-alphabet-for-the-original-principal-cross-correlation.md). Cofinal coverage is the last part of [R100](R100-cofinal-signed-discriminant-three-brandt-test.md). Root and the dedicated global reviewer each independently executed the eighteen exact congruences using the previously committed primitive old-state certificate. The finite checks prove this fixed scalar because of (7) and (8); they supply no statement about the frequency of nontrivial angular products.
