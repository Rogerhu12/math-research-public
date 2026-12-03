# R12 — The ordinary first shell for the same conductor-800 elliptic germs

**已证明的中间结论；主目标尚未完成。**

Use the fixed original maps $F_d:C\to A$ and $G_d:C\to A'_d$, their based invariant elliptic logarithms $J_F,J_G$, the full tame test vectors from [common-conductor R67, (2)](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md), and the ordinary original Katz ratio $A_{d,p}$ of [#17 R9](../../Astra-ShaPair-4ec5e805-20261203/results/R9-ordinary-integral-katz-ratios-and-cross-weight-central-squares.md). Work at a sufficiently large good **split** $p$. All markings, endomorphisms and constants use the same choice of the physical/dual Igusa bases. Write $q=1+s$, with $q=1$ at the target canonical square. [R49, (1)](../../Astra-TwoSha-421b40c0-20261203/results/R49-ordinary-serre-tate-measure-and-the-original-signed-square.md) gives $X_b=C\log q$, $C\in W^\times$, and $A_\gamma:q\mapsto q^\gamma$ for the prime-to-$p$ Gaussian angles. The first nontrivial shell has $|q-1|=p^{-1/(p-1)}$; the disk enlarged up to the next shell is
$$
                   \mathscr D=\{|q-1|<p^{-1/(p(p-1))}\}.
$$
The extra bound $R>p^{-1/p}$ below only chooses a closed disk for the proof of a complete-root trace.

For $D=q\,d/dq$ and $J=J_F,J_G$, the analytic function $DJ(q)$ belongs to $W[[s]]$ after the same fixed good-prime exclusions: it is the fixed algebraic differential $dJ/dt$ evaluated in the étale deformation chart and multiplied by $q\,dt/ds$ integral. Let $\mu_{DJ}$ be its bounded Amice measure, $DJ(q)=\int q^x d\mu_{DJ}(x)$. For $0\le a<p-1$, write $\omega_p$ for Teichmüller reduction on $\mathbf Z_p^\times$, $\lambda_p(x)=\log_p(x)/\log_p(1+p)$, and set
$$
 H_{J,a}(T)=\int_{\mathbf Z_p^\times}\omega_p(x)^a x^{-1}
                               (1+T)^{\lambda_p(x)}d\mu_{DJ}(x).
$$
Write $H_J=H_{J,0}$. These are bounded integral power series. For positive $m\equiv a\bmod(p-1)$ and $T_m=(1+p)^m-1$,
$$
 D^mJ(1)=m! C^m[X_b^m]J
       =H_{J,a}(T_m)+O(p^{m-1}),                                      \tag{1}
$$
since $D^{m-1}(DJ)(1)=\int x^{m-1}d\mu_{DJ}$ and the omitted terms are on $p\mathbf Z_p$. We use (1) at growing $m$.

**The actual constant terms on a general ordinary ray.** Here
$$
            H_{J_F}(0)=0,\qquad H_{J_G}(0)\ne0.                         \tag{2}
$$
The finite analytic trace computation below gives $H_J(0)=-p^{-1}\sum_{\zeta^p=1}J(\zeta)$ for centered $J$. All these logarithms are well-defined on the whole residue disk: the fixed map minus its center lands in the target formal group and the elliptic logarithm converges there. The $p$ roots in (2) are precisely the étale-side outgoing quotient points over the canonical center, with root $1$ the horizontal étale target $O_e$. Use the source with the inverse transported marking to obtain the specified target chart, as in [R50, first paragraph and complete $p$-root trace](../../Astra-TwoSha-421b40c0-20261203/results/R50-ordinary-moving-hecke-trace-of-the-fixed-gaussian-germ.md). Denote the canonical source by $O_s$ and the other, **connected** horizontal target by $O_c$.

On the global modular parametrization, the sum of the unbased points over all $p+1$ outgoing cyclic quotients equals $[a_p]$ times the map at the source, modulo a fixed normalization constant which is torsion. Indeed on its differential this is the usual unweighted sum of the pullbacks for the weight-two Hecke correspondence, with eigenvalue $a_p$ of the respective elliptic target; a resulting constant point is torsion on evaluating at a cusp with the normalized parametrization. This is the same modular-Jacobian convention as the inert $a_p=0$ computation in R67. For $F_d$ all three horizontal CM images are torsion, proving the first equality of (2). For clarity about nontrivial markings, both horizontal quotient markings and the source marking are true Gaussian torus translates of one another: on the canonical square the two horizontal kernels are the two CM ideal kernels at $p$, and their maps on the full prime-to-$p$ level are those of the corresponding Gaussian ideals. Class number one identifies the canonical elliptic curves while retaining these level transports. On canonical-model CM points the transports are Artin elements of $G_I$ by the same marked reciprocity used in [R6, fixed reference character](R6-single-original-secondary-reading-with-minimum-valuation.md). In particular $F_d$ sends these translates to torsion, and R6 gives for the true nonzero reference point $G_d(O_e)$
$$
 G_d(O_s)=[\epsilon_s]G_d(O_e),\qquad
 G_d(O_c)=[\epsilon_c]G_d(O_e)
 \quad\bmod\text{torsion},\qquad \epsilon_s,\epsilon_c\in\mu_4 .
$$
The contraction by the actual CM endomorphism commutes with $G_I$. Subtracting the connected-side point and the $p$ copies of the *target* center gives
$$
  H_{J_G}(0)=\frac{p+\epsilon_c-a_p(A'_d)\epsilon_s}{p}\,
                                      \log_{A'_d}G_d(O_e) .             \tag{3}
$$
All terms are in the target invariant-differential embedding. On the full ray the two phases are $1$. On any ray the scalar is nonzero for large $p$ by $|a_p|\le2\sqrt p<p-1$ in a complex embedding and $|\epsilon_s|=|\epsilon_c|=1$. The elliptic logarithm of the fixed nontorsion point is nonzero on its finite local field of definition. This proves (2), without claiming its nonzero reference value is an integral unit.

**Comparison on the original ordinary weight disk.** Let $\beta_d=\bar u_d$ be the split Gaussian factor of $\ell$ occurring in common-conductor R67, (2), and let $c_d$ be its fixed calibration. Then the analytic identity is
$$
 A_{d,p}(T) H_{J_G}(T)^2
        =c_d^2(1+T)^{2\lambda_p(\beta_d)}H_{J_F}(T)^2 .                 \tag{4}
$$
Indeed for each large positive multiple $m'$ of $p-1$ the common-conductor equation (2) is $(c_d\beta_d^{m'}j_{F,m'}/j_{G,m'})^2=(R^\theta_{m'})^2$. The original ratio $A_{d,p}(T_{m'})$ is this signed square times $(E_{d,m'}/E_{b,m'})^2$, with the exact primitive Euler factors and $v_p(E_{a,m'}-1)\ge m'$ in [R49, proof of (6), using #17 R9(3)](../../Astra-TwoSha-421b40c0-20261203/results/R49-ordinary-serre-tate-measure-and-the-original-signed-square.md). The factorial $m'!$ and $C^{m'}$ in (1) cancel on the two elliptic maps on the **same** original chart. Cross-multiply and fix $m\ge0$ divisible by $p-1$; use $m'=m+(p-1)p^\nu$. The omitted nonunit moments tend to zero by (1), the Euler ratio tends to one, and $\beta_d^{m'}\to(1+T_m)^{\lambda_p(\beta_d)}$ at the Gaussian split completion. The identity theorem on the trivial tame weight branch now proves (4), because these $T_m$ accumulate at $0$. The large supported positive weights have nonzero reference in the complex comparison by the input in R67; no division by $H_{J_G}$ away from $0$ is needed. At $0$ equation (3) shows that $\operatorname{ord}A_{d,p}=2\operatorname{ord}H_{J_F}$. In particular the previously proved usual-infinity implication in #17 R9 gives $H_{J_F}'(0)=0$. Its nonvanishing proves usual finiteness at this split $p$.

**Exact orbit tests, including proper tame subgroups.** Let $\beta$ be any nontorsion Gaussian angle, integral at $p$, defining the true marked action above (also a product of fixed such angles). Put $\delta_\beta h=h(q^\beta)-h(q)$ and let $Y_1,Y_2$ be the unique centered characteristic-zero germs with $\delta_\beta Y_1=J$, $\delta_\beta Y_2=Y_1$. The diagonal in $\log q$ is $\beta^m-1\ne0$. For the original $J$ we have
$$
 \boxed{\quad Y_2\text{ analytic on }\mathscr D
    \iff H_{J,a}(0)=H_{J,a}'(0)=0
       \ \text{for every }0\le a<p-1\text{ with }\bar\beta^{\,a}=1 .
       \quad}                                                          \tag{5}
$$
Here $\bar\beta$ in (5) means *residue* at this chosen ordinary embedding, not Gaussian conjugation. No primitivity of the principal component of $\beta$ is needed.

First, for a centered analytic $f$ on $\mathscr D$, the based inverse $\delta_\beta^{-1}f$ extends analytically throughout $\mathscr D$ if and only if the sum of the actual values $f(\zeta)$ is zero on each orbit of $\langle\bar\beta\rangle$ on the nontrivial $p$th roots. On any strict disk use the cyclic-average limit $\mathcal A_\beta f$ of R50's convergent bounded-operator construction; the proof uses $\beta^{s p^j}\to1$ for $s=\operatorname{ord}(\bar\beta)$, without specifying a principal-unit index. Its value on each root is the orbit mean and its germ at $q=1$ in $\log q$ is $\log_p\beta\cdot D_X\delta_\beta^{-1}f$, $D_X=X\partial_X$. Thus the differential of the based inverse is $(\log_p\beta)^{-1}\mathcal A_\beta f\,d\log\log q$. The only poles of $d\log\log q$ are simple at $\mu_p$ in this disk. The center has zero average, and the stated orbit sums cancel the others. Integration on a slightly larger strict interior disk yields the centered primitive on each smaller disk. Necessity follows by summation of $\delta_\beta h=f$ over each finite orbit. All strict disks used are stable under unit powers $q\mapsto q^\beta$.

Next let $f$ be any centered analytic function on $\mathscr D$ and choose $p^{-1/p}<R<p^{-1/(p(p-1))}$. On this closed disk write $f(q)=\sum_{v=0}^{p-1}q^v f_v(q^p)$ using the finite free power map of degree $p$ from R50. On the $v$th component $D=v+pD_w$ with $w=q^p$ and $\|pD_w\|\le p^{-1}R^{-p}<1$. For $a>0$ take $m_\nu=a p^\nu$, and for $a=0$ take $m_\nu=(p-1)p^\nu$. Thus $m_\nu\equiv a\bmod(p-1)$ and $m_\nu\to0$ $p$-adically and to infinity as integers. The powers of $D$ tend on $v\ne0$ to multiplication by $\omega_p(v)^a$, and on $v=0$ to zero. Fix a primitive root $\zeta_p$ and compute $f_v(1)=p^{-1}\sum_{b=0}^{p-1}\zeta_p^{-bv} f(\zeta_p^b)$ by Fourier inversion. Hence
$$
 \mathcal L_a(f):=\lim_\nu D^{m_\nu}f(1)
 =\begin{cases}
 -p^{-1}\sum_{b=0}^{p-1} f(\zeta_p^b),&a=0,\\[2mm]
 \displaystyle{\tau_a\over p}\sum_{b=1}^{p-1}\omega_p(b)^{-a}f(\zeta_p^b),
      &a\ne0 ,
 \end{cases}
 \quad \tau_a=\sum_{v=1}^{p-1}\omega_p(v)^a\zeta_p^{-v}\ne0 .          \tag{6}
$$
For $a=0$ centering was used. For $a\ne0$ nonvanishing is the usual finite Fourier Gauss identity $\tau_a\tau_{-a}$ equal to a unit character factor times $p$. Fourier inversion on $\mathbf F_p^\times/\langle\bar\beta\rangle$ shows that the orbit sums of $f$ vanish precisely when all $\mathcal L_a(f)$ for the indicated $a$ vanish.

By (1), $\mathcal L_a(J)=H_{J,a}(0)$. Therefore all the first stated equations in (5) are exactly the analyticity condition for $Y_1$. Once they hold, (6) also applies to $Y_1$. At each indicated $a$, $\omega_p(\beta)^{m_\nu}=1$, and $D^{m_\nu}Y_1(1)=D^{m_\nu}J(1)/(\beta^{m_\nu}-1)$ coefficientwise in $\log q$. The quotient of the exponentially negligible error in (1) by this denominator still tends to zero. Since $H_{J,a}(0)=0$ and $\log_p\beta\ne0$,
$$
    \mathcal L_a(Y_1)
           =\frac{\log_p(1+p)}{\log_p\beta}\,H_{J,a}'(0).               \tag{7}
$$
Applying the proved orbit test to $Y_1$ proves both implications in (5).

The true degree-four symmetry $J(iX_b)=J(X_b)$ forces $H_{J,a}(T)$ identically zero when $4\nmid a$: at growing positive classical weights of this residue class the exact left side of (1) vanishes, and the convergent subsequences through each weight on the branch give the zero Mellin series. Explicitly for $m\equiv a\bmod(p-1)$ use $m+(p-1)p^\nu$, so $4\nmid m'$ throughout. Consequently the ordinary usual-infinity implication supplies every condition in (5) as soon as $\langle\bar\beta,\mu_4\rangle=\mathbf F_p^\times$. On a smaller quotient the extra branches with $4\mid a$, $a\ne0$, are genuine tests for which (4) alone gives no vanishing. The full tame hypothesis (or this weaker quotient version) is a condition on the studied prime; it is not a statement about cofinite generation by a fixed finite list. In fact split primes completely split in the fixed normal closure of $I(\mu_3,\gamma_1^{1/3},\ldots,\gamma_r^{1/3})$ have positive density by Chebotarev. There $12\mid p-1$, every fixed angle and every fourth root of unity is a cube in $\mathbf F_p^\times$, and the nonzero exponent $a=(p-1)/3$ is divisible by four and annihilates their residues. Thus an uncontrolled residual branch really occurs in the list of required conditions at infinitely many split primes; this does not specify the value on that branch.

**The same finite Gaussian vector.** At each good split $p$ choose the one product $\beta_p$ generating the closure of the fixed angles, as in [the global vector](R9-supplement-one-global-vector-and-weighted-product-denominators.md) (and use the same fixed vector there). If the residual angles generate the whole ordinary tame group modulo $\mu_4$, then usual infinity of the original numerator row implies enlarged ordinary analyticity of its fixed vector throughout $\mathscr D$. Indeed the local vector is a finite sum of polynomial angular translates of $Y_2$. The fixed global vector differs from it by integral $t$-series, which remain analytic throughout the ordinary ST residue disk because $t=t(s)$ is an integral change of parameter. Conversely if this entire vector extends through $\mathscr D$, use its identity $J=\sum\delta_i\delta_j V_{ij}$ and the following cyclic-generator fact. For the closed unit subgroup generated by the angles, decompose the analytic disk algebra into tame characters of its cyclic torsion and the principal generator action. On a nontrivial tame block $\delta_{\beta_p}$ is a unit in the Iwasawa algebra $\mathcal O[[T]]$; on the trivial block it is $T$ times a unit, since $\beta_p$ generates its own principal factor. Each $\delta_i$ is divisible by $T$ there. The continuous bounded substitutions give $T$ topologically nilpotent on each strict disk (some $p$th-power iterate is close to identity by R50, then reduce its binomial expansion), exactly as in the previously proved fixed-joint-operator argument. Thus the sum of the double-difference images is the image of $\delta_{\beta_p}^2$ on centered analytic functions, by compatible inverses on the nested disks. The unique centered formal inverse $Y_2$ then extends, giving (5). In particular for a jointly tame-full prime the enlarged ordinary continuation is equivalent to $H_{J_F}'(0)=0$. Failure of that continuation proves finiteness of the usual group at this $p$.

The argument retains the ordinary Euler factors until the limiting identity (4), the source/target marking phases in (3), and the nontrivial residual characters in (5). It does not assert that these ordinary or inert second derivatives are nonzero for infinitely many arithmetic primes.
