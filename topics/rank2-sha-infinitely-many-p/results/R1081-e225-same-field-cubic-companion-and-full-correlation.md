# R1081：E225同CM域同深度三次参考与原144点完整平移恒等式

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**同深度固定参考、全144点主除子、完整平移/Weil恒等式及固定非零代数量已证明；原bad Selmer到该全平移和的比较未完成。** χ15与χ45不是同一个角色；不因其共用K、conductor或q商而识别。固定rank≥2目标仍为E225。

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\omega=(-1+\delta)/2$, $\mathcal O=\mathbf Z[\omega]$. Write $E_b:y^2=x^3+b$, $E_*=E_1=X_0(36)$, with differential $dz=dx/(2y)$, $[\omega](x,y)=(\omega x,y)$, and period lattice $\Omega\mathcal O$ in this differential. The normalization of $X_0(36)$ sends the cusp $0$ to $(2,3)$ and $\infty$ to the origin (Cai–Shu–Tian, Proposition 2.2). All uses of a unit with coefficients in $K$ below take place in the multiplicative group tensored over $\mathbf Z$ with $K$. Thus an exponent in $K$ acts on the tensor factor. We use additive notation for those exponents and the usual product notation for functions.

## K1. The two depth-nine characters and the common horizontal field

For a positive rational number $n$, let $\chi_n(\sigma)=\sigma(\sqrt[3]n)/\sqrt[3]n$ on $G_K$. Fix arithmetic Frobenius for Hecke characters. The map
$$
 \phi_n:E_{n^2}\longrightarrow E_*,\qquad
 (x,y)\longmapsto (x/(\sqrt[3]n)^2,y/n)
$$
obeys $\sigma\phi_n=[\chi_n(\sigma)]\phi_n$. Consequently the physical CM Hecke character is $\psi_n=\psi_*\chi_n^{-1}$. If $\psi_n((t))=t/\epsilon_n(t)$ on integers prime to its conductor, the finite principal ideal character is $\epsilon_n=\epsilon_*\chi_n$, with the Kummer character evaluated at $(t)$. In particular $\epsilon_n(u)=u$ for every $u\in\mu_6$.

The character $\chi_3$ has conductor $(9)$ and is trivial on rational local units and on the global $\mu_6$ in the 3-component. Indeed the cubic field of $\sqrt[3]3$ has discriminant $-243$ (the Eisenstein cubic $X^3-3$ is an Eisenstein generator at 3, and no other prime divides its polynomial discriminant). Its permutation representation is $1\oplus\operatorname{Ind}_K^\mathbf Q\chi_3$, giving $3N\mathfrak f_{\chi_3}=243$. The character is anticyclotomic and trivial on the rational ideles; outside 3 it is unramified. Its restriction to $1+3\mathcal O$ modulo $1+9\mathcal O$ is therefore
$$
 \chi_{3,3}(1+3v)=\omega^{\kappa [\delta]v},
 \quad v\in\mathcal O/3=\mathbf F_3[\delta]/\delta^2,\qquad
 \kappa\in\mathbf F_3^\times .
$$
Here local factors denote those of the finite principal ideal character $t\mapsto\chi_n((t))$; taking the reciprocal convention everywhere reverses both exponents. The Kummer character $\chi_5$ has a primitive cubic unit character $\eta$ at 5 on $\mathbf F_{25}^\times/\mathbf F_5^\times$, and a nontrivial cubic character $\alpha$ on $(\mathcal O/3)^\times/\mathbf F_3^\times$ at 3, trivial on $1+3\mathcal O$. These assertions, including the two inverse unit actions, follow from Cai–Shu–Tian, Proposition 2.7 and its local norm proof. In particular $\alpha(u)\eta(u)=1$ on diagonal $\mu_6$.

The three cubics $\chi_3,\chi_5,\chi_3\chi_5$ lie on the same ring-class tower over $K$. The first two are independent by ramification at 5. The ring class number of conductor 45 is $45(1+1/5)/3=18$, so its maximal 3-power subfield is precisely $K(\sqrt[3]3,\sqrt[3]5)$. The primitive characters $\chi_{15}=\chi_3\chi_5$ and $\chi_{45}=\chi_3^2\chi_5$ have the same conductor $(45)$. Including $\epsilon_*$, their curves and the inverse curves have Hecke conductor $(90)$. The conductor of $E_*$ as a Hecke character is $2\delta\mathcal O$, the character at 3 of order at most two; the depth-nine and the 5-component remain primitive. A horizontal ring-class $p$-quotient at a split prime $q$ for $p>5$ is common to these fixed characters after the same underlying class field is chosen. Complex conjugation inverts both cubic characters. It does not identify $\chi_{15}$ with $\chi_{45}$.

## K2. Exact nonzero and zero Rankin factors at this conductor

Use $C^{(n)}:X^3+Y^3=2nZ^3$, isogenous over $\mathbf Q$ to $E_{n^2}$. The Rankin polynomial factorization follows directly from the previous induced characters:
$$
 L(E_*/K,\chi_n,s)=L(E_{n^2},s)L(E_{n^{-2}},s).
$$
Thus the factors for $\chi_{15}$ are $E_{225},E_{50625}$, and those for $\chi_{45}$ are $E_{2025},E_{5625}$. Twist indices are taken modulo rational cubes before squaring.

John Cremona's allgens original file, blob c2d3526c12bae9ab221ab23391afb8692c3ae249 in JohnCremona/ecdata, gives $24300x1=E_{225}$ with free generators $(-6,3),(6,21)$, $24300k2=E_{50625}$ with $(-36,63)$, $24300g2=E_{2025}$ with $(-9,36)$, and $24300z1=E_{5625}$ of rank zero. All have rational torsion of order 3. The rank-two lower bound is already part of R1074. For $24300z1$, the original allbsd blob 82cedcaff918d366259eee9c65aea50411840f03 has Tamagawa product $27$, torsion order $3$, analytic Sha order $1$. The rank-zero rational factor is exact by the author's Table Four, hence
$$
 L(E_{5625},1)/\Omega^+_{5625}=27/3^2=3.
$$
This uses the real period in that table. No rank-one floating-point leading term is needed.

For the two odd curves one can check nonvanishing by a uniform elementary bound. The Birch–Stephens sign of $x^3+y^3=N$ for cubefree $N$ is minus the product of local signs; away from 3 the sign is negative exactly at prime divisors of $N$ congruent to 2 modulo 3. The sign at 3 is negative exactly for $N= \pm1,\pm3\bmod9$. Thus $N=90,450$ give sign minus and $N=30,150$ sign plus. For an odd-sign weight-two curve here put $t=2\pi/\sqrt{24300}$ and $E_1(x)=\int_x^\infty e^{-u}du/u$ in the next display only. Splitting the completed Mellin integral at the Fricke fixed point and differentiating gives
$$
 \frac{L'(1)}2=\sum_{n\ge1}\frac{a_n}{n}E_1(nt).
$$
We have $1/25<t<1/24$, $a_1=1$, and only $n=1\bmod6$, coprime to $30$, can occur. CM gives zero at odd exponents of inert primes; multiplicativity and the good-prime quadratic recurrence give $|a_n|\le d(n)\sqrt n$. Below 49 the only possible $n>1$ are $7,13,19,31,37,43$, all prime. The leading term exceeds $\log24-3/5>2.55$. For the first three primes bound $E_1(x)\le-\gamma-\log x+x$ at $x=n/25$, with $\gamma>1/2$. For the other three use $E_1(x)\le e^{-x}/x$. The corresponding upper bounds for $2E_1(n/25)/\sqrt n$ are respectively $0.82,0.39,0.25,0.09,0.06,0.04$. For the rest $d(n)/\sqrt n\le2$ and the whole progression starting at 49 costs at most
$$
  \frac{2e^{-49/25}}{(49/25)(1-e^{-6/25})}<0.71 .
$$
These strict bounds leave $L'(1)>0$. Thus $L'(E_*/K,\chi_{45},1)\ne0$. By contrast $L(E_{225},1)=0$ by the rank-zero theorem and its two independent points. Its sign is positive. Therefore $L'(E_*/K,\chi_{15},1)=0$. This contrast compares the primitive characters at the same depth.

## K3. A principal 144-point divisor whose full translate is the rank-zero unit

Use the fixed lattice marking $T_t=\Omega t/90$ for $(t,90)=1$, and $S_s=\Omega s/15$, $(s,15)=1$. Let $U_n$ be the multiplicative tensor on $E_*$ with divisor $\sum_t\epsilon_n(t)[T_t]$ and origin value 1. Its existence follows by clearing the exponent 90 of the marked group and using the Miller functions with divisors $90[T_t]-90[O]$. Each complete nontrivial character sum has degree zero. The functions with this normalization obey $U_n(-Z)=U_n(Z)^{-1}$.

On the smaller marks set $b_s=\alpha(s\bmod3)\eta(s\bmod5)$. It is invariant under $\mu_6$. It has zero total mass and is the finite principal-ideal character attached to $K(\sqrt[3]5)/K$. Define
$$
 B_5(Z)=\prod_{s/\mu_6}\bigl(x(Z)^3-x(S_s)^3\bigr)^{b_s}.
$$
There are $6\cdot24=144$ primitive marked points and 24 six-point orbits. Every factor has exactly the displayed six distinct simple zeros, since these odd primitive 15-points have no stabilizer in $\mu_6$. The order at the origin cancels and the leading coefficient there is 1. Thus $\operatorname{div} B_5=\sum_s b_s[S_s]$, with $B_5(O)=1$. In the chosen $K$-coefficient convention the absolute $G_K$-action on this tensor is $\chi_5^{-1}$, since $\sigma T_t=T_{\psi_*(\sigma)t}$ on prime-to-conductor unramified Frobenius elements and $\chi_5((\psi_*(\mathfrak a)))=\chi_5(\mathfrak a)$. The same conclusion on all elements follows by the CM reciprocity law (or Frobenius density). All root-of-unity choices above are in $K$.

The complete equality of normalized functions is
$$
 \prod_{s}U_{15}(Z-S_s)^{b_s}=U_{75}(Z)^{15}. \tag{K3}
$$
To prove it, a translation has $t$ replaced by $t-6s$. Modulo 2 this leaves the marking unchanged. At 5 the coefficient for $t\ne0$ is $J(\eta,\eta)\eta^2(t)$. At $t=0$ it is zero because $\eta^2$ is nontrivial. On $\mathbf F_{25}$ use the trace additive character. A nonzero trace-zero vector has square in $\mathbf F_5^\times$ and hence has cubic value 1. The sum of $\eta$ along the zero trace line is 4; the sum on each nonzero trace fiber is $-1$, by scaling and total mass zero. Both Gauss sums $G(\eta),G(\eta^2)$ are therefore $4+1=5$. Their quotient gives $J(\eta,\eta)=5$.

At 3, primitive lower labels have unique lifts $u\in\mu_6$ modulo 3 since $\mu_6\longrightarrow(\mathcal O/3)^\times$ is an isomorphism. Write $t=u(1+3v)\bmod9$. A translation changes $v$ to $v-2s/u\bmod3$ and preserves $u$; it cannot turn a nonunit lower label into a unit. Write $s/u=s_0(1+k\delta)$ with $s_0=\pm1,\ k\in\mathbf F_3$, and $\alpha(1+k\delta)=\omega^{A k}$ with $A\ne0$. The local sum multiplies the original weight by
$$
 \alpha(u)\sum_{s_0=\pm1}\sum_{k\in\mathbf F_3}
              \omega^{(A-2\kappa s_0)k}=3\alpha(u).
$$
This inverts the cubic $\alpha$ component in $\epsilon_{15}$, keeps the full depth-nine $\chi_3$ and the original $\epsilon_*$, and leaves no imprimitive term. Consequently the full divisor is $15\,\operatorname{div} U_{75}$. At the origin the left side has value 1 by pairing $s,-s$ and using oddness of $U_{15}$. This proves (K3) without a hidden multiplicative constant.

For $f_H=D\log H$ in the invariant differential on $E_*$, full Weil reciprocity with $U_{15}(Z-P)$ and $B_5(P)$ gives, first away from intersections and then as an equality of functions,
$$
 \prod_s U_{15}(Z-S_s)^{b_s}
     =\prod_t B_5(Z-T_t)^{\epsilon_{15}(t)}.
$$
No supports meet at $Z=O$, so
$$
 \sum_s b_s f_{U_{15}}(S_s)
     =-\sum_t\epsilon_{15}(t)f_{B_5}(T_t)
     =15 f_{U_{75}}(O)\ne0 . \tag{K4}
$$
Here $f_{U_{15}}$ is even and $f_{B_5}$ is odd. For the last assertion, the logarithmic derivative of a normalized tangent Miller function gives $X(z-T)-X(z)$, where $X$ is the completed Weierstrass zeta function for $\Omega\mathcal O$. The complete character sum at $O$ is $-\sum_t\epsilon_{75}(t)X(T_t)$. Evaluating the weight-one lattice sum by continuation gives $-6(90/\Omega)L(\bar\psi_{75},1)$ for the chosen complex generator of the physical lattice. Indeed away from the conductor the principal ideal $(b)$ contributes $\epsilon_{75}(b)/b$, and its six generators have the same summand. The rank-zero CM value in K2 above is nonzero. In particular (K4) is a fixed nonzero algebraic number and has nonzero reduction away from a finite set of primes.

## K4. The matching physical Heegner eigenspace and regular research primes

Let $L_5=K(a)$, $a^3=5$, $\sigma a=\omega a$, and $g=\operatorname{Ind}_{K}^{\mathbf Q}\chi_5$. Induction gives exactly
$$
 V(E_{225})\otimes g \simeq V(E_{5625})\oplus V(E_9)
$$
in characteristic zero (at each good research prime). The two index parameters $15\cdot5=75$ and $15/5=3$ account for both summands. For $E_9$, corresponding to the cube sum $N=6$, the sign is minus and the conductor is 972. For a direct strict derivative bound here, $2\pi/\sqrt{972}>1/5$ and $<1/4$, so the first exponential integral exceeds $\log4-3/5>0.78$. Every possible $n>1$ has the form $7+6j$, $j\ge0$; the complete old tail, including $25$, is at most $2e^{-7/5}/((7/5)(1-e^{-6/5}))<0.51$. Thus $L'(E_9,1)>0$. Together with the exact $E_{5625}$ value this gives $L'(E_{225}/K,\chi_5,1)\ne0$.

The general Yuan–Zhang–Zhang height theorem, in its $\mathrm{Hom}$-on-the-appropriate-Shimura-curve formulation recalled by Cai–Shu–Tian §3, gives a nonzero traced Heegner eigencycle with this finite character on the actual elliptic curve $E_{225}$. This assertion chooses admissible local test vectors; it does not assert that an arbitrary level-$24300$ classical newvector has nonzero projection. At the physical CM embedding, the $\sigma=[\omega]$ subspace of $E_{225}(L_5)\otimes\mathbf Q$ descends to $E_{5625}(K)\otimes\mathbf Q=0$. The $\sigma=[\omega^2]$ subspace descends to $E_9(K)\otimes\mathbf Q$, which has $K$-dimension one by the analytic rank-one theorem and the CM quadratic self-twist. It contains
$$
 P=(-2a^2,5)\in E_{225}(L_5).
$$
Indeed $(-2,1)\in E_9(\mathbf Q)$ maps under $(x,y)\mapsto(a^2x,5y)$ to $P$. Its double is $(40,-253)$ and the abscissa of its fourth multiple is nonintegral since $506$ does not divide $4800$ after cancellation of the factor 2. Nagell–Lutz proves it is nontorsion. In physical $K$-linear notation the nonzero Heegner line is $K P$, with the inverse cubic character also carried by $B_5$. If coefficients are extended independently on the right, the conjugate embedding must be retained as usual. The rational function $B_5$ transports to $E_{225}$ over $L_5$ without a cubic differential ambiguity: it depends only on the invariant $x^3$, which is scaled by $1/225$.

A positive-density choice of research primes is the 3-cycle class in $\operatorname{Gal}(L_5/\mathbf Q)=S_3$. Such a prime $p>5$ splits in $K$ and $g$ has two distinct $p$-stabilization roots $\omega,\omega^2$. Each of the four physical curves here has rational 3-torsion and at a split prime $p\equiv1\bmod3$ has $a_p\equiv2\bmod3$; for $p>5$ this excludes the ordinary anomalous congruence $a_p=1\bmod p$: here $p\ge7$, $p-1>2\sqrt p$, so Hasse leaves only the integer $a_p=1$, contrary to $a_p\equiv2\bmod3$. Frobenius at $p$ permutes the smaller labels and acts on $B_5$ with the displayed cubic twist.

At an independent split auxiliary $q$, take a generator $\lambda\equiv1\bmod90$ and choose its two research coordinates $d,d^{-1}\bmod p^b$, $d\ne1\bmod p$. Such primes follow from the ray theorem for $K$. Both fixed cubic characters are then trivial on the two $q$-Frobenii. For a spherical $q$-component, the full nonaxis split torus orbit of $q-1$ neighbors is the Hecke sum with the two CM axes subtracted. Its trace on each fixed character is $a_q-2$, a research unit since $a_q\equiv d+d^{-1}\bmod p$. This applies to $E_*$ and to $E_{225}$ since $\chi_{15}(\lambda)=1$. The statement is for the full local orbit with multiplicities; if using CM orbit integrals the stabilizer volumes must be retained. The auxiliary ring-class fields are unramified at both research places. For each such field $H$, we have $E_*(H)[p]=E_{225}(H)[p]=0$, since ordinary inertia at the two split research places kills the two different CM lines of a fixed point. Thus a fixed point primitive modulo $p$ in the parent field stays primitive in these fields.

Equations (K3) and (K4) use all 144 shifts. The bad usual-Selmer hypothesis for $E_{225}$ controls the original $\epsilon_{15}$ Robert class at the research tower. It does not directly control each $U_{15}(S_s+Z)$ nor the above $\chi_5$-Heegner twist. The outstanding comparison is with precisely the weighted whole of (K4), or with a genuine global pairing involving its matching $K P$ and the research Tate character. The local normalizer of a conductor-nine Cartan, positivity of the fixed rank-one height, and a common indexing of the split-$q$ quotient do not provide that comparison.

Sources: Cai, Shu and Tian, *Cube sum problem and an explicit Gross–Zagier formula*, especially Theorem 1.2, Proposition 2.2, Theorem 2.5, Proposition 2.7 and §3, https://arxiv.org/pdf/1412.1950 ; John Cremona, *Elliptic curve data*, Tables Two and Four, https://johncremona.github.io/ecdata/ ; Birch–Stephens cube root-number formula as restated in *On certain root number 1 cases of the cube sum problem*, https://www.sciencedirect.com/science/article/pii/S0022404925002841 . For the completed weight-one lattice sum see Bannai–Kobayashi, *Algebraic theta functions and the p-adic interpolation of Eisenstein–Kronecker numbers*, §1, https://arxiv.org/abs/math/0610163 .


## Root verification of the exact constants and sources

The author-data rows were read directly at the two blob IDs in K2. In the original allgens rows, the displayed Weierstrass models, free generators and torsion orders agree with K2. In the allbsd row for \(24300z1\), the rank is zero, torsion order is \(3\), Tamagawa product is \(27\), regulator is \(1\), and the analytic Sha factor is the integer \(1\). Cremona's [Table Four format](https://johncremona.github.io/ecdata/) explicitly states that this analytic factor is exact in rank zero. Thus \(L/\Omega^+=27/9=3\) uses that exact rational modular-symbol factor, not a rounded decimal or an assumption of BSD finiteness. The positive-rank leading terms in those rows are not used: the strict Mellin bounds in K2 and K4 supply those nonvanishing claims.

For the scale in K4, choose \(M_T\) with divisor \(90[T]-90[O]\). Dividing its logarithmic derivative by \(90\) gives the normalized third-kind differential
\[
 \frac1{90}D\log M_T(z)=X(z-T)-X(z).
\]
The residues are \(1,-1\); the real-normalized periods agree, so their difference is a holomorphic differential with all periods purely imaginary and is zero. After summing the coefficients the total-mass term vanishes. In the continued weight-one sum,
\[
 X_{\Omega\mathcal O}(\Omega t/90)
 =\lim_{s\to0}\frac{90}{\Omega}
       \left|\frac{90}{\Omega}\right|^{2s}
       \sum_{b\equiv t\ (90)}\frac1{b|b|^{2s}}.
\]
Each ideal prime to \(90\) has six generators with the same \(\epsilon_{75}(b)/b\) summand. Hence the factor is exactly \(6\cdot90/\Omega\), with the sign from \(X(-T)=-X(T)\); clearing the divisor by \(90\) has already been canceled in the differential. Since the functions and marked points are algebraic and their invariant differential is algebraic, the nonzero value in (K4) is algebraic despite this analytic expression.

The full local norm proof in Cai–Shu–Tian Proposition 2.7 keeps both the depth-three character of \(\chi_5\) and its 5-component. The general height theorem invoked in K4 is the admissible-\(\mathrm{Hom}\) formulation in their §3, with the required local test vectors. No claim here identifies it with the original Robert source for \(E_{225}\).
