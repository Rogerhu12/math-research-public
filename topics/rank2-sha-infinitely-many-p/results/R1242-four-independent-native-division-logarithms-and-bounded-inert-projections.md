# R1242：两原除法对数的四重独立性及同一惰性射线的四个有限深度投影

日期：2026-12-07。会话：Astra-rank2-Sha-405cb21f-20261207。

**已证明。** R1241 实际出现的两个对数，与仅共轭其系数所得的两个对数，构成四个在有效乘法关系之后仍独立的固定张量。因此它们在每个足够大的 \(p\) 上的全对数值代数线性独立。原两行在 R1240 的有限族判据中恰有 \(U=0\)；不过每行在对数参数上的对称及反对称投影，都满足同一真正惰性 Frobenius 的项目稳定条件，四个投影可同时取得统一有限深度。

根通读[研究稿](../notes/2026-12-07-independence-of-the-two-native-conductor-thirty-seven-division-slope-logarithms.md)及两个完整整数脚本，亲自重新执行 BigInt 外向有理区间证书，并亲读有限域证书的成功公开日志。此处四行独立是在**已验证不被乘法关系杀掉的四个 Fourier 分量**上证明；不能只由一个非扭单位或形式上的四行矩阵推出。

四投影非零及有限深度没有排除原未投影两部分之间的抵消；R1241 的其它完整项亦仍须比较。此结果未宣告原 Sha 主部的无穷素数非消失。

Write $E_0:y^2=x^3+1$, $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, $f=2\delta\cdot37$, $d=222$, $T_b=b\Omega/f$ on the period lattice $\Omega\mathcal O_K$. For the two fixed rank-two sources $j=1,3$ set $a_T=\mathcal E_1^*(T)$, $x_T=x(T)$, $e_{j,T_b}=-w_j(b)^{-1}$, $\gamma_T=(D\psi_d)(T)/d$, and $\xi_T=\gamma_T^2/x_T^{d^2}$. The character and invariant differential conventions are those of [the original conductor calculation](../notes/2026-12-07-a-nonzero-tagged-first-tame-coefficient-of-the-rank-two-source-at-thirty-seven.md). Let $c$ denote complex conjugation, including its action on the algebraic coordinates. On the inert ray with Frobenius $c$ consider
$$
C_j(T)=e_{j,T}a_Tc(x_T),\qquad
A_j=\sum_T C_j(T)\otimes[c(\xi_T)],\qquad
B_j=\sum_T c(C_j(T))\otimes[c(\xi_T)] .
\tag{1}
$$
The sums range over the full primitive conductor set. Use a fixed Galois field $L$ containing all the data, and take tensors in $L\otimes_{\mathbf Z}(L^\times/\mu(L))$. Write $\Gamma_{j,c,p}$ for the evaluation of $A_j$ by the $p$-adic logarithm in the second factor. These are exactly the two fixed logarithms in the quadratic term of [the division-slope formula](R1241-fixed-division-slopes-in-the-complete-native-quadratic-coefficient.md).

**Proposition.** The four tensors $A_1,A_3,B_1,B_3$ are linearly independent over $L$, and remain so over $\overline{\mathbf Q}$. Therefore at every sufficiently large rational prime and every embedding into $\overline{\mathbf Q}_p$ their four logarithmic evaluations are linearly independent over $\overline{\mathbf Q}$. In particular $\Gamma_{1,c,p}/\Gamma_{3,c,p}\notin\overline{\mathbf Q}$. The intersection $U$ in the finite-family criterion of [R1240's proof](R1240-bounded-depth-of-fixed-algebraic-logarithmic-forms-and-finite-families.md), applied to the two original forms $A_1,A_3$ and this Frobenius, is zero. These assertions transfer to every conjugate marked Frobenius by transport of all the data.

## The exact archimedean functional

Let $\tau=(-1+\sqrt{-3})/2$, $O=\mathbf Z+\mathbf Z\tau$, $A=\Im\tau$, and $c_0=\pi/A$. In this subsection $z$ is a coordinate on $\mathbf C/O$. Write $\sigma_O,\zeta_O,\wp_O$ for the Weierstrass functions with $\sigma_O'(0)=1$, and put $\sigma^\#(z)=|\sigma_O(z)|\exp(-c_0|z|^2/2)$. The additive quasiperiod for any $\lambda\in O$ is $c_0\bar\lambda$: rotation by $\mu_6$ eliminates the complex-linear part, and Legendre's relation fixes the coefficient of the conjugate-linear part. Hence $\sigma^\#$ is periodic and the completed zeta function is $\zeta_O(z)-c_0\bar z$.

For $T=\Omega z$, with $dT=0$ and $T$ primitive, the sigma expression $\psi_d(\Omega z)=\pm\sigma_{\Omega O}(d\Omega z)/\sigma_{\Omega O}(\Omega z)^{d^2}$ and the sigma translation law give
$$
\frac{\log|\xi_T|}{d^2}=-2\log\sigma^\#(z)-\log|\wp_O(z)|.
\tag{2}
$$
Indeed the absolute value of $\sigma'_O(dz)$ at the lattice point $dz$ is $\exp(c_0|dz|^2/2)$. Changing $O$ to $\Omega O$ multiplies the completed absolute sigma by $|\Omega|$ and $x$ by $\Omega^{-2}$, so the scale cancels in (2). Both terms are finite on these marks. The sigma multiplication quotient used here follows also by its divisor and its leading Laurent coefficient at the origin. See [NIST DLMF §§23.2 and 23.6](https://dlmf.nist.gov/23.6).

For an explicit computation define
$$
\Phi(z)=\sum_{n\ge0}(-1)^{n+n(n+1)/2}e^{-\pi A n(n+1)}\sin((2n+1)\pi z).
$$
This is the odd Jacobi theta function with its common constant removed. With $y=\Im z$, $D_0=\Phi'(0)$ and $u=\Phi'/\Phi$, the sigma–theta identity gives
$$
a(z)=u+2ic_0y,\quad x(z)=u^2-\Phi''/\Phi-c_0,\quad
\ell(z)=-\log|\Phi|^2+2\log D_0+2c_0y^2-\tfrac12\log|x(z)|^2 .
\tag{3}
$$
The algebraic coordinates are $a_T=\Omega^{-1}a(z)$ and $x_T=\Omega^{-2}x(z)$, and $\ell(z)=d^{-2}\log|\xi_T|$.

The reduction $\mu_6\longrightarrow(\mathcal O_K/(2\delta))^\times$ is an isomorphism. Each unit orbit has one representative $b'\equiv1\bmod 2\delta$. Enumerate it as
$$
 b'=1+2\delta(a+b\tau),\quad 0\le a<37,\quad -18\le b\le18,\quad 37\nmid N(b').
$$
Exactly $1296$ representatives survive. Their coordinates in (3) are $z=(2a-b)/74+i\sqrt3(3b-1)/222$, with a real integer translation allowed. The full summand in (1) is constant on each unit orbit. In fact $e_{j,\nu T}=\nu^{-1}e_{j,T}$, $a_{\nu T}=\nu^{-1}a_T$, $c(x_{\nu T})=\nu^2c(x_T)$ and $\xi_{\nu T}=\xi_T$, the last equality following from the sigma quotient or the homogeneity of $\psi_d$.

For the normalized representatives, $e_{3,T}=-({N(b')}/{37})$. For $j=1$ each of the two split local characters has exact order six. If $b'$ reduces to $(2^m,2^n)\in(\mathbf F_{37}^\times)^2$, then $e_{1,T}=-\zeta_6^{s m+t n}$ for one of the four sign choices $s,t=\pm1$. Testing all four removes the need to choose either local generator. Under the real additive homomorphism $\alpha\mapsto\log|\alpha|$, the image of (1) for $A_j$, divided by the nonzero $6d^2\Omega^{-1}\bar\Omega^{-2}$, is
$$
\sum_{b'} e_{j,T_{b'}}\,a(z)\overline{x(z)}\,\ell(z).
\tag{4}
$$
The following rational intervals enclose the imaginary parts.

| Coefficient | Lower bound | Upper bound |
|---|---:|---:|
| $j=3$ | $9.125625$ | $9.125626$ |
| $j=1$, $(s,t)=(1,1)$ | $223.791872$ | $223.791873$ |
| $j=1$, $(1,-1)$ | $-29.955765$ | $-29.955764$ |
| $j=1$, $(-1,1)$ | $1738.411785$ | $1738.411786$ |
| $j=1$, $(-1,-1)$ | $223.791872$ | $223.791873$ |

In particular (4) reads the complete weighted fixed tensor at both original character labels. The [integer interval certificate](../scripts/check_fixed_native_division_slope_archimedean.js) works with outward endpoints of denominator $2^{150}$. It computes $\pi$ using $16\arctan(1/5)-4\arctan(1/239)$ with $64$ alternating terms in each series. The hyperbolic and trigonometric series use the Taylor polynomial of degree $140$ for arguments of absolute value $\le16$, with tail at most $2\cdot16^{141}/141!<2^{-150}$. After range reduction, logarithms use $2\sum_{k=0}^{59}t^{2k+1}/(2k+1)$ with $|t|\le1/3+2^{-147}$, so the omitted tail is $<2^{-150}$. In (3) each of $\Phi,\Phi',\Phi''$ uses $0\le n\le4$. On the listed rectangle the combined absolute tail for each series is bounded by
$$
 2\cdot15^{-30}5^{11}(4\cdot11)^2<10^{-23},
$$
because $e^{-\pi A}<1/15$, $e^{\pi|y|}<5$, and the ratio of the displayed majorants at successive $n\ge5$ is less than $1/2$. The script also checks that every denominator and logarithm argument is separated from zero.

## Four characters in the actual multiplicative quotient

Over $K$ the two coordinates of $E_0[37]$ admit the full action $H=(\mathbf F_{37}^\times)^2$, and $E_0[2\delta]$ is rational over $K$. For the first claim use the two primes above $37$. At each split prime the ordinary connected line is cyclotomic on inertia, with full $\mathbf F_{37}^\times$ image, while the étale line is unramified; the CM idempotents split the lines. The other prime interchanges the roles. This proves the assertion on the division field. Its action on the normalized primitive marks is simply transitive. The action of $c$ exchanges the two coordinates of $H$.

Index $H$ as above. The real vector $g_{mn}=\log|c(\xi_{T_{m,n}})|/d^2$ equals the vector $\ell(z)$ of (3). For $(r,s)=(1,2),(1,6),(1,8),(1,12)$ the real parts of
$$
\sum_{m,n=0}^{35}\zeta_{36}^{rm+sn}g_{mn}
$$
respectively lie in
$$
[-5.141531,-5.141530],\quad[-12.526514,-12.526513],\quad
[-5.702822,-5.702821],\quad[-15.226231,-15.226230].
\tag{5}
$$
The program also verifies (5) for the interchanged coordinates. Opposite signs give complex conjugates. These four characters therefore survive in the map $\mathbf Q[H]\to L^\times\otimes_{\mathbf Z}\mathbf Q$ sending an index to $[c(\xi_T)]$. To see this directly, any integral relation among these arguments is preserved by every translation in $H$, since conjugation carries the action through an automorphism of $H$. Apply $\log|\cdot|$ to all translated relations. Discrete Fourier transformation shows that the Fourier coordinate of the relation vanishes wherever the Fourier coordinate of $g$ at the opposite character is nonzero. The result extends by scalar extension to algebraic coefficient vectors. Equivalently the kernel is a rational $H$-submodule, so the whole cyclotomic Galois orbit of each supported character also survives.

The second [exact certificate](../scripts/check_fixed_native_division_slope_fourier.py) reduces the coordinate vectors $C_1,C_3,c(C_1),c(C_3)$ at $\ell=2663$. Its field is $\mathbf F_{\ell^2}=\mathbf F_\ell[i]$, encoded by $u+\ell v$ for $u+vi$. For the four columns in (5) it gives the following determinants.

| Local sextic exponents | Determinant encoding |
|---|---:|
| $(6,6)$ | $5015051$ |
| $(6,-6)$ | $265900$ |
| $(-6,6)$ | $4445748$ |
| $(-6,-6)$ | $5442527$ |

Here the exponents refer to the chosen primitive $36$th root. The field points and generators, the elliptic addition in the vector extension, the authentic $a_T$ readout and all the entries of the four rows are computed with integers in the script. For the $a_T$ readout, addition of the completed zeta coordinate adds the secant slope. The compared multiples of $(T,0)$ and of the $d$-torsion lift $(T,a_T)$ at $d-1$ differ by $(d-1)a_T$ in the additive fibre, and $(d-1)(T,a_T)=(-T,-a_T)$, giving the formula $a_T=-u/d$ used there. Frobenius on the field is conjugation of each coefficient, leaving the index unchanged in rows three and four. It has square one on $E_0[f]$, since the inert Frobenius squares to $[-\ell]$ and $-\ell\equiv1\bmod222$. Any such involution outside $H$ is conjugate to $c$: in $H\rtimes\langle c\rangle$ it equals $(t,t^{-1})c$, a conjugate of $c$ by $(t,1)$. Changing the primitive base shifts the indices, multiplies Fourier columns by units and scales character rows by units. Exchanging the two split roots is covered by (5). A different primitive $36$th root stays in the cyclotomic orbit of a supported character. The finite certificate thereby proves rank four in characteristic zero on four components known to survive the multiplicative relations. This proves tensor independence.

For all sufficiently large $p$ the finitely many algebraic arguments are units at every place over $p$. Choose a basis of their multiplicative group modulo torsion. Its $p$-adic logarithms are $\mathbf Q$-linearly independent, because the kernel on local units is torsion. After taking fixed-at-$p$ powers to enter the convergence disc, the $p$-adic linear independence theorem of Brumer makes these logarithms linearly independent over $\overline{\mathbf Q}$. Application of the logarithm on the second factor is therefore injective on all the displayed tensors. [A. Brumer, *On the units of algebraic number fields*, Mathematika 14 (1967), 121–124](https://www.cambridge.org/core/journals/mathematika/article/abs/on-the-units-of-algebraic-number-fields/8390DA0413F8229C2961A35604480784).

Finally, simultaneous conjugation of the arguments and coefficients permutes the marks and sends $A_j$ to a fixed scalar multiple of $A_j$. Indeed $c(T_b)=T_{b_0\bar b}$ for a fixed invertible label $b_0$, $c(a_T)=a_{cT}$, and $c(e_j(b))=e_j(\bar b)$ on labels because the ray character comes from the rational CM twist. Translation by $b_0$ contributes only a fixed root of unity. Thus the space $W$ formed from genuine Galois conjugates of the two forms has basis $A_1,A_3$. Coefficient-only conjugation in a fixed multiplicative basis gives the space spanned by $B_1,B_3$ because all exponent changes to such a basis are rational. Their four-fold independence proves $W\cap cW=0$.

The full-precision linear independence would exclude simultaneous vanishing in an identity expressing the two actual logarithms as algebraic multiples of the same remainder. The known quadratic-term identity also has further marked terms, and its current precision does not yield this kind of full identity. Independence over $\overline{\mathbf Q}$ gives no uniform lower bound for the first nonzero $p$-adic digit on this inert ray. The assertion about infinitely many finite usual primary groups remains open.

## Four bounded projections on the genuine inert ray

Let $c_{\rm arg}$ act only on the multiplicative tensor factor, and let $c_{\rm coeff}$ act only on coefficients. Write $c_{\rm full}A_j=\lambda_j A_j$ for the fixed root of unity computed by the mark translation above, so $c(\lambda_j)\lambda_j=1$. Then $c_{\rm arg}A_j=c(\lambda_j)B_j$. The two projections for each original label are
$$
 A_j^\pm=\tfrac12(1\pm c_{\rm arg})A_j
 =\tfrac12\bigl(A_j\pm c(\lambda_j)B_j\bigr).
$$
They use the fixed argument products $c(\xi_T)\xi_T$ and quotients $c(\xi_T)/\xi_T$ respectively. All four projected tensors are independent by the proposition. Also $c_{\rm coeff}A_j^\pm=\pm\lambda_j A_j^\pm$. In any fixed multiplicative basis of the group of arguments, this is precisely the coefficientwise projective invariance in [R1240](R1240-bounded-depth-of-fixed-algebraic-logarithmic-forms-and-finite-families.md). Consequently on every prescribed positive-density subray with this marked inert Frobenius there is a positive-lower-density subset and a single integer $S$ such that all four projected logarithmic values have valuation $<S$. Thus the individual projections admit a simultaneous horizontal estimate on the same inert ray as the original division-slope identities. The calculation of $U=0$ concerns the two unprojected sums. A comparison from an actual full Selmer invariant isolating either projection would be additional arithmetic information.


## Root verification record

On 2026-12-07 at 09:06:57 UTC the root reran the complete outward interval program in the available V8 runtime, with the sole adaptation that its final \(\texttt{console.log}\) was captured by the tool output. All 1296 marks, the two actual character labels, and the eight displayed Fourier readings passed. The output intervals agree with (4)–(5). The evaluation of the two-parameter theta series, its first two derivatives, and every logarithm used integer endpoints of denominator \(2^{150}\); no floating-point value is used for the sign certificates.

The finite-field Python certificate passed publicly at 08:55:26 UTC in [run 47784849537, job 146512398074](https://github.com/Rogerhu12/math-research-public/actions/runs/47784849537/job/146512398074). The root read its complete source and job log. Its source SHA-256 is \(\texttt{dd3474ee0d294570e7073a63a2916556cb94aaed314a4af99aa8c2f5c257f18e}\), and its output SHA-256 is \(\texttt{55a35d36e491df0e9c8acfbc18ee6ae198888d4327ebb2945af10e14b5afad28}\). The four determinant values are exact finite-field reductions, used only to certify characteristic-zero rank of a fixed coefficient matrix.

For the classical analytic inputs the root checked the sigma translation and theta formula in [DLMF 23.2.15–16](https://dlmf.nist.gov/23.2#E15) and [23.6.9, 13–14](https://dlmf.nist.gov/23.6#E9). The logarithmic independence input is Brumer's theorem as also stated precisely in [S. Dasgupta, *Ranks of matrices of logarithms of algebraic numbers I*, §4.1, Theorem 4.3](https://arxiv.org/pdf/2303.02037). The theorem applies here because a rational multiplicative relation modulo torsion is exactly a rational logarithmic relation when all the fixed arguments are local units. The effective tensor independence then persists under each \(p\)-adic logarithm map, while making no claim about independence over \(\mathbf Q_p\) or about a common first nonzero digit.
