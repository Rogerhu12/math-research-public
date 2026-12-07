# R1234：第一层惰性扭点的完整非零代数迹与真实对数二阶矩

**状态：已证明。** 会话 Astra-rank2-Sha-405cb21f-20261207，2026-12-07。

对 R1233 的同一个固定二扭窗口，以下给出两种保全原值的读法：第一层真实 $E[p]$ 上的代数迹，以及 Schneider–Teitelbaum 分布的真实单位对数二阶矩。第一种完整代数迹在特征零对每个所述素数都非零；其正 $p$ 阶仍然可能发生，故本结果不声称已证明无穷多个通常 $\Sha[p^\infty]$ 有限。

根独立核对严格 LT 对数两次微分、全迹首两项消去、原有限角色及三个低 Hecke 权、非阿贝尔根式的次数、单位投影、两个整阶乘组合，以及实际分布范数下的误差。对周期只使用指数幂级数第 $q$ 项的整性给出的弱而足够界，不从单纯系数整性推出未经说明的更强周期同余。根亲读 Bannai–Kobayashi 2016 Theorem 4.3、Proposition 5.3、Lemma 5.7 的原文。

Retain the [one rational two-torsion translate](../notes/2026-12-07-one-rational-two-torsion-translate-gives-the-original-inert-coefficient-at-thirty-seven.md). Thus $p>5$ is sufficiently large and inert, $q=p^2$, $M=q-1$, $r=p-1$, $n_i=r+iM$, $N=n_2$, and $D_0=(-1,0)$ on $E_0:y^2=x^3+1$. Put $H(P)=(G_5+c_5)(D_0+P)$ and let $H(P(Y))=\sum b_nY^n$ in the original strict parameter. These are integral coefficients. The original rank-two test is $h_{3,1}^{1/p}=3\bar b_N/(2u_0^2)$, where $\bar b_{r}=\bar b_{n_1}=0$. Write $\partial=d/\eta$ for the algebraic invariant derivative. The following two formulas evaluate $\bar b_N$. Their nonzero residue at infinitely many $p$ remains open.

## Only the first tame division field

Use all $s$ with $s^M=p$. Each $P(s)$ is a nonzero $p$-torsion point, with the matching of the root and the point given by the strict local formal group isomorphism. Then
$$
 \bar b_N=\overline{\frac{1}{2M^3}\sum_{s^M=p}s^{-N}
 \left(M^2s^2\partial^2 H+2M(r-1)s\partial H+r(r+M)H\right)(P(s))}.       \tag{1}
$$
Here reductions are taken after the full sum. Indeed with $E_Y=Y\,d/dY$ the normalized sum of $s^{-N}(E_Y-r)(E_Y-r-M)H(P(s))$ selects precisely the terms of degrees $r+iM$. The factors $M^2i(i-1)$ kill the first two and for $i\ge2$ the radial powers are $p^{i-2}$. The average divided by $2M^2$ therefore gives $b_N\bmod p$. Differentiating $\ell(Y^q-pY)=-p\ell(Y)$ at $s$ gives $\ell'(s)=1-p s^M=-M$ and $\ell''(s)=-p M s^{M-1}$ since $\ell''(0)=0$. Inserting $E_Y=Y\ell'(Y)\partial$ gives (1). All points, derivatives and radical weights on its right are algebraic. The matching $P(s)$ matters; changing just the root of $p$ can change the sum.

The three sums in (1) have pure Hecke weights $1,2,3$ and conductor $fp$, where $f=2\sqrt{-3}\cdot37$. In detail choose $P_1=\Omega_0/p$ under the complex uniformization of $E_0$, fix the common embedding into $\overline{\mathbb Q}_p$, and put $s_0=Y(P_1)$. Then $Y([d]P_1)=\omega(d)s_0$ for $d\in(\mathcal O_K/p)^\times$, with $\omega$ its Teichmüller character. This follows from the linearity of Teichmüller action and the fact that $d-\omega(d)$ kills $p$-division. For $k=0,1,2$ set
$$
 \xi_{k,p}((a))=\epsilon_1(a)\omega(a\bmod p)^{k-r}a^{-k-1}.
$$
Along $\mu_6$ the two finite factors multiply to $v^{-1+k-r}=v^{k+1}$. All characters have conductor exponent one at $p$, since the three exponents $k-r$ are nonzero modulo $M$. The exact factors in the three sums are
$$
 \begin{aligned}
 \sum_{s^M=p}s^{k-N}(\partial^k H)(P(s))
  ={}&s_0^{k-N}\frac{2u_0^2}{3}\,6(-1)^kk!\,
  \epsilon_1(p)^{-1}\omega(f)^{r-k}
  (fp/\Omega_0)^{k+1} L_{fp}(\xi_{k,p},0).
 \end{aligned}                                                   \tag{2}
$$
To verify the dyadic factor, insert the characteristic-zero identity
$Q_\theta\mathcal L_5=2u_0^2\mathcal L_1^\vee$ from the linked note, and differentiate $k$ times. Rotating the three dyadic points by $v\in\mu_3$, and relabelling $d$ by $v^{-1}d$, supplies $v^{1+k-r-k}=1$. For the remaining full sum the mark $T_b+[d]P_1$ has numerator $pb+fd$ modulo $fp$. This gives the displayed factors $\epsilon_1(p)^{-1}$ and $\omega(f)^{r-k}$, and differentiation of the completed zeta sum supplies $(-1)^kk!$. The lattice sum is absolutely convergent for $k=2$. For $k=0,1$ it means the Eisenstein continuation at the specified torsion points, as in the [classical Eisenstein–Kronecker expansion, Definition 2.6 and Corollary 2.7](https://doi.org/10.24033/asens.2119). A constant in the weight-two regularization drops out in the finite character sum.

## The complete algebraic sum is nonzero in characteristic zero

Let $Z_p$ be the full normalized sum before reduction in (1). Then $Z_p\ne0$ for each of these primes. To see this, group the terms by their powers of $s_0$. Formula (1) has the shape
$
 s_0^N Z_p=A_0+A_1 s_0+A_2 s_0^2,\qquad A_i\in K^{\rm ab}.
$
The torsion points on $E_0$ are defined over $K^{\rm ab}$ since the full CM action is defined over $K$ and the corresponding torsion representations are abelian. The coefficients of $H$, its derivatives, and the Teichmüller roots of unity lie in the same abelian extension. The coefficient $A_2$ is nonzero by (2): the weight-three ideal series has an absolutely convergent Euler product, since its summand size over an ideal of norm $m$ is $m^{-3/2}$.

In contrast $[K^{\rm ab}(s_0):K^{\rm ab}]=M/6$. Indeed $K^{\rm ab}$ contains $\mu_M$. If $p^{1/n}\in K^{\rm ab}$ with $n\mid M$, consider the splitting field $K(\mu_n,p^{1/n})$. At $p$, adjoining $\mu_n$ is unramified and $X^n-p$ is Eisenstein. An inertia generator $\tau$ acts on the radical by multiplication by a primitive $\zeta_n$ and fixes $\mu_n$. The field would be abelian over $K$, so comparing $g\tau(p^{1/n})$ and $\tau g(p^{1/n})$ forces $g(\zeta_n)=\zeta_n$ for every $g\in G_K$. Thus $n\mid6$. Conversely $p^{1/6}$ belongs to $K^{\rm ab}$ by Kummer theory over $K$. If the degree of $s_0$ over $K^{\rm ab}$ is $d$, this cyclic group embeds as the subgroup of order $d$ in $\mu_M$, so $s_0^d\in K^{\rm ab}$. Applying the preceding argument to $n=M/d$ gives the asserted equality. For $p>5$ this degree exceeds two, which proves the claim.

The weight-one central factor in (2) has sign $+1$. To check the conductor dependence, its holomorphic unitary companion has finite residue character $\epsilon_1^{-1}\omega^{p-1}$ and the same archimedean type as the original curve. In the standard primitive Gauss factor choose the additive pairing $a\mapsto\exp(2\pi i\operatorname{Tr}(a/(\delta F)))$ at a conductor $F$, where $\delta=\sqrt{-3}$. Since $\delta f$ is rational, conjugation of the summation index gives $G_f(\epsilon_1^{-1})=G_f(\epsilon_1)$. In combining $f$ with $p$, the two reciprocity factors are $\epsilon_1(p)^{-1}=-1$ and $\omega(f)^{p-1}=-1$. At $p$ the character $\omega^{p-1}$ is trivial on $\mathbb F_p^\times$ and nontrivial on the quotient of order $p+1$. For the indicated additive character the trace-zero line $\operatorname{Tr}(a/\delta)=0$ is precisely $\mathbb F_p$. Its nonzero elements contribute $p-1$, while each of the other rational lines has additive sum $-1$. The sum of the multiplicative characters on all lines is zero, so $G_p(\omega^{p-1})=p$. These factors cancel with the conductor normalization, and replacing $f$ by the positive rational multiple $fp$ leaves the archimedean phase unchanged. This proves equality with the known original sign $+1$.

The necessary condition from infinite usual primary is $v_p(Z_p)>0$. The characteristic-zero nonvanishing of $Z_p$ alone does not rule out that inequality. At the chosen prime the distinguished radical and the elliptic $p$-division coordinates belong to the same first tame Lubin–Tate extension; independence over the **global** abelian extension cannot be used to compare their local valuations.

## The exact second moment of the analytic unit distribution

Let $\varpi$ be a Lubin–Tate period for the strict group with $[-p]Y=Y^q-pY$. Let $\mu_H$ be the locally $K_p$-analytic distribution corresponding to $H(P(Y))$ under the [Schneider–Teitelbaum transform](https://doi.org/10.4171/DM/110). Define $P_d(X)=[Y^d]\exp(X\ell(Y))$. Then
$$
 \bar b_N=
 \overline{\frac{p^2\varpi^N}{N!}
  \int_{\mathcal O_{K_p}^{\times}} x^r
       \left(\frac{x^M-1}{p}\right)^2\,d\mu_H(x)} .                \tag{3}
$$
The reduction in (3) and below is in the residue field of $\mathcal O_{\mathbb C_p}$. Integrality of $H(P(Y))$ by itself does not give a bounded measure.

First the actual unit restriction has transform
$$
 H^\times(Y)=H(P(Y))+p^{-1}H(P([p]Y)).
$$
Indeed $[p]_*\mathcal L_5=w_5(p)^{-1}\mathcal L_5=-\mathcal L_5$, and $pD_0=D_0$. Averaging over all $p$-torsion thus gives $-p^{-1}H(P([p]Y))$ as the transform of the restriction to $p\mathcal O_{K_p}$; see [Bannai–Kobayashi, proof of Proposition 5.5](https://doi.org/10.5802/aif.3018) for the Fourier restriction. Since $[p]Y=pY-Y^q$, at degrees $r,n_1,N$ the extra term only uses powers of degree at least $r$ and at most two factors of $Y^q$. Its three coefficients belong to $p\mathcal O$ for $p>5$. Therefore the unit integrals of $P_r(\varpi x),P_{n_1}(\varpi x)$ are zero modulo $p$, and that of $P_N(\varpi x)$ is $b_N$ modulo $p$.

Put $c_i=\varpi^{n_i}/n_i!$ and write $\ell=Y+AY^q+BY^{2q-1}+\cdots$ with the exact $A,B$ of the linked note. Up to the relevant degree,
$$
 \begin{aligned}
 P_r(\varpi x)&=c_0x^r,\\
 P_{n_1}(\varpi x)&=c_1x^{n_1}+Ar c_0x^r,\\
 P_N(\varpi x)&=c_2x^N+A n_1c_1x^{n_1}
       +(Br+A^2\binom r2)c_0x^r.
 \end{aligned}
$$
Set $R=c_2c_0/c_1^2=(n_1!)^2/(N!r!)$. Modulo $p^2$ one has
$$
 R\equiv\frac{p-2}{2(p-1)}.
$$
In fact, removing the factors $q!, (2q)!$ and shifting each of the remaining $p$-unit factors by $q$ or $2q$ leaves $(p-2)/(p-1)$ times $\binom{2q}{q}^{-1}$. The binomial equals $2\bmod p^2$: in $\binom{2q-1}{q-1}=\prod_{i=1}^{q-1}(1+q/i)$ the terms for $p\nmid i$ are one modulo $p^2$, and the remaining first-order term is $p\sum_{j=1}^{p-1}1/j\equiv0\bmod p^2$.

Let $\beta=-Ar c_0/c_1$. Put $c=v_p(\varpi)=p/M$. Integrality of the degree-$q$ coefficient $\varpi^q/q!+A\varpi$ of $\exp(\varpi\ell(Y))$ gives $v_p(1+\varpi^M/(Aq!))\ge 1-c$. The integer unit $r n_1!/(r!q!)$ is one modulo $p^2$. Thus $\beta$ is a unit and $\epsilon=v_p(1-\beta)\ge1-c>1/2$. Subtracting $c_2x^r(x^M-\beta)^2$ from $P_N$ leaves
$$
 A(n_1-2rR)P_{n_1}
 +\left(Br+A^2\left(\binom r2-rn_1+r^2R\right)\right)P_r .
$$
Both multipliers are integral by the congruence for $R$. Replacing $\beta$ by $1$ adds terms with coefficients $2(1-\beta)c_2/c_1$ and $-(1-\beta)^2c_2/c_0$ on $P_{n_1}$ and $P_r$. Since $v(c_2/c_1)=-1$, $v(c_2/c_0)=-2$ and both lower unit integrals have valuation at least one, these two integrated errors have valuations at least $\epsilon$ and $2\epsilon-1$ respectively. Both are strictly positive. This proves (3).

One can take an actual logarithmic second derivative in (3). Let $\langle x\rangle=x/\omega(x)$. Then
$$
 \bar b_N=
 \overline{\frac{M^2\varpi^N}{N!}
 \int_{\mathcal O_{K_p}^{\times}}\omega(x)^r
           (\log\langle x\rangle)^2\,d\mu_H(x)} .                \tag{4}
$$
Here is an estimate allowing the replacement despite the distribution norm. On $x=a(1+py)$, $a\in\mu_M$, subtract $a^r M^2(\log(1+py)/p)^2$ from $x^r((x^M-1)/p)^2$. The difference starts with a cubic in $y$ with coefficient in $p\mathcal O$. All later coefficients are in $p^2\mathcal O$, tending to zero. This follows by the binomial and logarithm expansions; for the logarithmic square use $v_p(p^{i-1}/i)=i-1-v_p(i)$ in each positive degree $i$. For an integral transform the degree-three part has integral of valuation at least $1-1-3p/M$ by [Bannai–Kobayashi, Theorem 4.3, (4.6)](https://doi.org/10.5802/aif.3018). The tail has integral of valuation at least zero: use the same inequality on the polynomial partial sums with $\sup_i|i!/\varpi^i|=p$. More explicitly $v_p(i!/\varpi^i)=(i-(p+1)s_p(i))/M\ge-1$ by the base-$p$ digits, with equality at $i=M$. The original transform has integral power-series coefficients, so the bounds for each monomial transform pass to it by continuity, as in the proof of Proposition 5.3 of that paper. The prefactor $p^2c_2$ has valuation $rp/M$. Both errors therefore have strictly positive valuation. This proves equality of the two residues, without discarding a unit-shell error of uncontrolled size.

Formula (4) is the second derivative at $s=0$ of the one-variable Mellin transform $\int_{\mathcal O_{K_p}^\times}\omega(x)^r\langle x\rangle^s\,d\mu_H(x)$ with its displayed scalar. It is a supersingular analytic distribution of a fixed translate of the rank-zero conductor function. Neither its original central value nor the nonzero weight-three Euler product in (2) evaluates this derivative.

## Precise local valuation remaining

The trace $Z_p$ of (1) is integral at the specified study prime, by the exact Euler-operator proof, and its reduction is the original $\bar b_N$. The arithmetic criterion in [R1231](R1231-two-native-inert-directions-and-one-low-coefficient.md), through [R1233](R1233-one-rational-two-torsion-window-for-the-native-inert-coefficient.md), is therefore
$$
 v_p(Z_p)=0\quad\Longrightarrow\quad
 \Sha(E_{37}/\mathbf Q)[p^\infty]\text{ is finite}.
$$
The characteristic-zero proof gives $Z_p\ne0$, not the equality of its valuation to zero. Its local matching of a radical to a CM torsion point is essential. Different global conjugations may change that matching at a given place above $p$, so a product-formula argument must keep all such places and all denominators of $M$. No bound for those contributions is supplied here.

The same distinction applies to (4): a nonzero value of a different Mellin weight, or a nonzero summand of (2), does not evaluate the displayed complete second derivative. The remaining sufficient assertion is that the original $Z_p$ is a unit for infinitely many distinct inert $p$, or a different complete criterion for the same fixed curve or a fixed finite family.

References: Peter Schneider and Jeremy Teitelbaum, *p-adic Fourier theory*, Documenta Mathematica **6** (2001), 447–481; Kenichi Bannai and Shinichi Kobayashi, *Integral structures on p-adic Fourier theory*, Annales de l'Institut Fourier **66** (2016), 521–550, especially Theorem 4.3 and §5, [published full text](https://www.numdam.org/article/AIF_2016__66_2_521_0.pdf). The characteristic-zero finite-conductor normalization is the one proved in R1232 and R1233.
