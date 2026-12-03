# R11 — A geometric basis of the actual local unit lattice and the entire normalized mixed family

**已证明的中间结论；主目标仍未解决。**

Fix either original source at a sufficiently large inert prime, with the objects and normalization of R8. Write $q=p^2$, $k_0=\mathbf F_q$, $\mathcal O=\mathbf Z_{p^2}$, $\Phi=\mathbf Q_{p^2}$, and use R5's unramified unit lift $\eta$ of $\eta_p$. Write $s_d=2+\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$. There exists a restricted analytic function $\mathscr U_d(Z)$ in $\mathcal O\langle Z\rangle$ satisfying
$$
 \mathscr U_d(j)=\eta^{-j}\frac{h_{j,pj,d}}{j!}\quad(j\ge1),\qquad
                   \mathscr U_d\in(pZ)^{s_d}\mathcal O\langle Z\rangle.       \tag{1}
$$
The reference divisors at $b=1,3$ of the R5 supplement give units for every one of these normalized readings. In particular the valuation in (1) is additional to the full $v_p(j!)$ for all $j$, including $j=p^h$. All $h_{j,pj,d}$ with $j>0$ are entries of the genuine positive-row array. We do not identify $\mathscr U_d$ with the already constructed signed central Rubin function.

## Two genuine auxiliary geometric units give an integral basis

Use the actual norm-compatible Coleman module at $\Phi(E[p^\infty])$ and the externally linear tame $e_\omega$ projection before the inverse CM twist, as in R8, #16 R20, and #17 R27–R28. The resulting local module is free of rank two over $\Lambda=\mathcal O[[\Gamma]]$. The residue at its maximal ideal $(p,I)$ is detected by the two finite Taylor rows $\rho_0,\rho_1$ from #17 R27 (2)–(4). In its strict coordinate $w$, the residues of $1-w,1-w^m$ for $m=(p+1)q-1$ give a basis. To realize the same rows, we require agreement of each residue function through degree $m$, since its logarithmic derivative through degree $m-1$ is then determined.

Let $t=-x/y$ be the algebraic parameter at the identity of the common elliptic curve. The strict local parameter of #17 R27 is an invertible series in $t$ over $k_0$ after reduction. For $1-w$ and $1-w^m$ respectively take the truncation in $t$ through degree $m$, an element of $k_0[t]$ with constant one. These are rational functions on the special curve, regular and nonzero at the identity. Every geometric point in either divisor is prime-to-$p$ torsion: the curve over a finite field is torsion on geometric points, and supersingularity gives $E[p](\overline{k}_0)=0$. Lift each marked point by the unique prime-to-$p$ torsion lift to the unramified integers, retaining the integer multiplicities. These lifts commute with addition and with Galois; choose a common prime-to-$p$ order. Degree zero and the elliptic group sum zero persist, so the lifted divisor is principal on the generic fiber. Its Galois invariance gives a defining rational function over $\Phi$ (for example by the rationality of the origin and base change on the one-dimensional space of sections). Scale by its value at the identity. On the good model this rational function restricts at the special fiber to exactly the given rational function: any vertical multiple is removed by the normalization at the identity, where the lifted divisor is absent. Specialization of the other horizontal divisors preserves their disjoint support.

On this supersingular model the $q$-Frobenius over $k_0$ is $[-p]$. Its permutation of the lifted prime-to-$p$ marks agrees with the permutation of their reductions. The norm of the defining function under $[-p]$ therefore differs from it by a constant $c$. Modulo $p$ the finite flat norm of a rational function defined over $k_0$ under $q$-Frobenius is the same underlying function on the target: at the function fields the norm of $g$ pulls back to $g^q=\operatorname{Fr}_q^*g$. Consequently $c\equiv1\bmod p$. Multiplication by the unique root in $1+p\mathcal O$ with $(q-1)$st power $c^{-1}$ makes the function norm-fixed and preserves the required residue. Its formal germ is a genuine Coleman unit by Tsuji's Theorem 2.1. The prime-to-$p$ lifted marks are torsion points of the original globally algebraic CM curve; the constant need only be local and drops out of every logarithmic derivative.

The two resulting units have the exact required reductions in the finite rows, including R27's Frobenius before external scalar extension. Their projected, twisted classes give an integral $\Lambda$-basis by Nakayama and rank-two freeness. Denote them temporarily by $B_1,B_2$. With $f_R(0)=(d\log R/dz)(0)$, the first central readout is a unit. By a constant integral change $B_2\gets B_2-(f_{B_2}(0)/f_{B_1}(0))B_1$ we arrange $f_{B_2}(0)=0$ **in characteristic zero**. Here and below linear combinations of unit logarithmic derivatives are taken with external coefficients, after projection. Each resulting basis element is represented by a fixed finite linear combination of the auxiliary geometric units at this $p$. These units furnish a local basis; the target class remains the original marked Robert source.

## Unbounded factorial payment for every geometric input used in the basis

For any of these genuine principal divisors with multiplicities $r_T$, define $H_k$ by R5's Kronecker sum completed by $e^{-uV}$. Its $H_0$ is exactly $f_R$. Indeed a principal degree-zero divisor satisfies $\sum r_TT=P\in\Lambda_{\mathbf C}$ for any complex lifts. The product $e^{c\bar Pz}\prod_T\sigma(z-T)^{r_T}$ is periodic by the Legendre relation, and hence differs from $R$ only by a constant; its logarithmic derivative is the sum of the constant terms of the marked theta translates, as claimed. No antisymmetry of the auxiliary divisor is needed.

The integrality proof in R5 applies locally at this chosen $p$ to every $H_k$ for the auxiliary divisor, even though the auxiliary order may depend on $p$. Specifically apply the integral torsion specialization in #14 R69 supplement (3) at all base points of order prime to the marked order and $p$, away from the identity. The excluded integral-frame primes belong to the one common elliptic curve, its CM and its Hodge basis. The extra marked and test orders are invertible by construction, and adjoining their torsion requires only unramified extensions at $p$. The weight function is integral with total sum zero, exactly as required by the Kings–Sprang specialization. At a canonical lift of such a test point one obtains the values of the actual completed $H_k$. Their values at arbitrary integral vertical translates remain integral by the finite binomial expansion in lower $H_i$. The union over test points and all finite unramified vertical translates is dense in the geometric special fiber; normality excludes any vertical pole (as in R5). Thus all the $H_k$ are integral on the common open away from their marked fibers. This argument uses no central desmoothing formula requiring the auxiliary divisor to be odd. The actual point of evaluation is disjoint from the divisor.

Let $L=\partial_U$ and $\Theta=(\mathcal D^p-\eta L)/p$. Both commute with $\mathcal D,L$ and preserve the integral open algebra by R5. The lowering identity $LH_k=kH_{k-1}$ and the binomial expansion of $(\eta L+p\Theta)^j$ give the exact equality
$$
 \eta^{-j}\frac{h_{j,pj,R}}{j!}
    =\sum_{v=0}^{j}\binom jv\,\frac{(p/\eta)^v}{v!}
                             (\Theta^v H_v)(O).                         \tag{2}
$$
For general $k,b$ the same expansion before choosing $k=j,b=0$ gives
$$
 \frac{h_{k,pj+b,R}}{j!}
    =\sum_{v=0}^j \frac{p^v}{v!}\eta^{j-v}\binom{k}{j-v}
                    (\Theta^v\mathcal D^b H_{k-j+v})(O)
$$
with negative-index terms zero. In particular every entry in (2) is integral after division by its full factorial. Replacing $j$ in the binomial by a variable $Z$ and summing (2) for all $v\ge0$ gives a function $\mathscr U_R\in\mathcal O\langle Z\rangle$. Indeed the coefficients of the $v$th polynomial have valuations at least $v-2v_p(v!)$, tending to infinity. For $v\ge1$ this number is at least one at the study primes, and the polynomial has a factor $Z$. Hence
$$
       \mathscr U_R(Z)-f_R(0)\in pZ\mathcal O\langle Z\rangle.           \tag{3}
$$
This also holds on finite external linear combinations. The formula is for the unprojected geometric inputs. The characters of the mixed readouts at integer $j$ already project them to $e_\omega$, so it defines the same interpolated functions for their projected versions.

## Interpolation on the full local lattice and on the original global class

For $j\ge1$ use R8's mixed functional $\mathcal T_{K,J}$ with $K=pj+1$, $J=j$. It has $K-pJ=1$ and $r=K-J=1+(p-1)j\ge3$. On a norm-fixed geometric unit above, its value is $h_{j,pj,R}$ by the same exact smoothing comparison as in R8. Choose an integer congruent to one modulo the common prime-to-$p$ marked order, prime to six and $p$, with nonzero residue other than one modulo $p$. The complete divisor is fixed under $[-p]$, hence the translate sum of the universal theta expression is norm-fixed and its specialization is the smoothed raw unit up to a harmless scalar. The smoothing multiplier has unit residue $u^2-u$, because $r=1\bmod(p-1)$. Tsuji's comparison therefore desmooths on the true local input. This uses only the degree-zero principal divisor and norm permutation checked above. No comparison between two different archimedean markings or two different supersingular periods is made.

The twisted principal character for this reader is
$$
        \chi_j(\gamma)=(\gamma^p/\bar\gamma)^j .
$$
Define $\operatorname{sp}_Z:\Lambda\to\mathcal O\langle Z\rangle$ by $\gamma\mapsto\exp(Z\log(\gamma^p/\bar\gamma))$; replacing the group action by the inverse throughout changes the sign of its logarithm only. Each principal generator minus one maps into $pZ\mathcal O\langle Z\rangle$. The images of the augmentation variables are strictly contracting in the Gauss norm, so the full completed group ring acts. The integral basis just proved now pays the full factorial **on the entire original local lattice**: for each integer $j\ge1$ the multiple $\eta^{-j}\mathcal T_{pj+1,j}/j!$ sends $P B_1+Q B_2$ to the specialization at $Z=j$ of
$$
       \operatorname{sp}_Z(P)\,\mathscr U_{B_1}(Z)
       +\operatorname{sp}_Z(Q)\,\mathscr U_{B_2}(Z).
$$
This follows by the eigencharacter on all local units from R8 and by (2) on the basis. In particular a denominator estimate on just one nonzero reference is not being substituted for this lattice assertion.

For the actual source, #16 R20 proves order at least $s_d-1$ in the integral augmentation ideal, and every local homogeneous coefficient of that degree is on the genuine finite line. That line is the kernel of $f_0$ integrally by #17 R28 (1). In the present integral basis this is exactly $P_d\in I^{s_d}$, $Q_d\in I^{s_d-1}$: the second basis augmentation lies on the line, and the first has unit $f_{B_1}(0)$. Formula (3) gives $\mathscr U_{B_2}\in pZ\mathcal O\langle Z\rangle$. The displayed combination consequently lies in $(pZ)^{s_d}\mathcal O\langle Z\rangle$. Its values at all positive integers agree with (2) for the actual marked unit. The rigid identity theorem, or the accumulating sequence $j=p^n$ at zero, identifies the analytic functions and proves (1). For the actual rank-zero references, (3) and their nonzero fixed $f_b(0)$ prove the stated unit property outside the fixed marking exceptions.

## Finite exact order and the original deep slope

The analytic family is nonzero on **every** positive integer. Use $\alpha_d=d(1-i)^3$, the lattice $\beta\mathbf Z[i]$ with $\beta>0$, and $A_\Lambda=\beta^2/\pi_{\mathbf R}$ as in the R5 supplement. [R69 supplement, (2)](../../Astra-TwoSha-421b40c0-20261203/results/R69-supplement-integrality-of-the-original-raw-kronecker-array-at-all-good-primes.md) and its exact marked-divisor convention give
$$
 h_{j,pj,d}=-4(pj)!A_\Lambda^{-j}
       \frac{\alpha_d^{pj+1}}{\beta^{(p-1)j+1}\bar\alpha_d^j}\,
           L(\bar\psi_d^{(p+1)j+1},pj+1) .                         \tag{4}
$$
Indeed the lattice summand is $\bar z^j/z^{pj+1}$, an odd function of the lattice argument, and the sign $(-1)^{(p+1)j}$ is positive. Combining the positive and negative marked classes therefore contributes the factor $-4$ as in the signed diagonal calculation. Substitute $z=\beta\gamma/\alpha_d$ on each positive primary congruence class. Now $\bar\gamma^j/\gamma^{pj+1}=\bar\gamma^{(p+1)j+1}/N(\gamma)^{pj+1}$; the finite Jacobi character is unchanged on taking the odd power $(p+1)j+1$. The remaining sum is the primitive Gaussian Hecke series, indexed by its unique odd primary generators prime to the conductor. Its multiplication by fixed marking constants has been displayed in (4). After unitarizing, the Euler product is evaluated at $((p-1)j+1)/2>1$. Absolute convergence and nonvanishing follow. This computation needs no nonvanishing theorem at a central point.

Define $e_{d,p}=\operatorname{ord}_{Z=0}\mathscr U_d$. We have proved $s_d\le e_{d,p}<\infty$. Write $c_{d,p}=[Z^{e_{d,p}}]\mathscr U_d\ne0$. For every sufficiently large $h$ the first nonzero term strictly dominates the analytic tail, giving the exact valuation
$$
     v_p\!\left(\frac{h_{p^h,p^{h+1},d}}{(p^h)!}\right)
       =h e_{d,p}+v_p(c_{d,p}).                                   \tag{5}
$$
The omitted factor $\eta^{-p^h}$ is a unit. Thus an upper slope at most three for either true marked input at infinitely many inert primes would imply the required assertion about its usual primary group. The Euler product in (4) supplies finite order, and (1) supplies its lower bound; neither supplies that upper bound.

## Source locations and normalization audit

The original local module and its integral augmentation statement are [#16 R20](../../Astra-2Sha-a091f83b-20261203/results/R20-joint-local-tate-pairing-of-the-two-original-robert-units.md). Its two finite residue coordinates and exact finite line are [#17 R27](../../Astra-ShaPair-4ec5e805-20261203/results/R27-two-exact-augmentation-coordinates-for-the-original-local-module.md) and [#17 R28](../../Astra-ShaPair-4ec5e805-20261203/results/R28-exact-finite-line-and-termwise-original-low-word-vanishing.md). The operators and all-depth mixed comparison are [R5](R5-inert-kronecker-block-and-its-exact-rank.md) and [R8](R8-integral-mixed-readouts-of-the-original-local-units.md); the signed conventions and the two rank-zero references are in [R5 supplement](R5-supplement-signed-diagonals-and-noncentral-congruences.md).

For the geometric basis, the published inputs are Tsuji's Coleman isomorphism and integral universal lift, numbered Theorem 2.1 and Proposition 2.2 in [his seminar exposition](https://swc-math.github.io/dls/DLSTsuji1.pdf), and Kings–Sprang's integral specialization and explicit value, Definitions 2.24, 2.26, 2.28 and Corollary 3.28 in the [author manuscript](https://arxiv.org/pdf/1912.03657), published in [Annals of Mathematics 202 (2025)](https://annals.math.princeton.edu/2025/202-1/p01). These are used for degree-zero weights on a prime-to-p divisor, not only odd weights. The separate [geometric lattice audit](../notes/r11-geometric-lattice-and-kings-sprang-audit.md) checks that specialization, the principal-divisor phase, the external tame projection and the fixed-prime quantifiers.
