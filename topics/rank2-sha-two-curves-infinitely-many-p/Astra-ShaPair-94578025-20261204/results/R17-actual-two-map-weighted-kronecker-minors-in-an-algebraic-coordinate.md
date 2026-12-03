# R17 — Actual two-map weighted Kronecker minors in an algebraic coordinate

**已证明，中间结果。主目标尚未解决。**

Use the genuine conductor-$800$ numerator maps from [R6](R6-single-original-secondary-reading-with-minimum-valuation.md), after their specified simultaneous transport to the common original $b=1$ source chart. Clear a common fixed denominator. Write $P_i^A$ for the original based points on $A:y^2=x^3-5x$. Fix $a_5^4=5$ in the coefficient field and put $P_i=\iota(P_i^A)$ on the actual R70 target $E_1:Y^2=X_E^3-X_E$, where $\iota(x,y)=(x/a_5^2,y/a_5^3)$. Then $\iota^*(dX_E/(2Y))=a_5\, dx/(2y)$. Throughout this result $\omega=dX_E/(2Y)$, $J_i=\log_{E_1,\omega}P_i=a_5\log_{A,dx/(2y)}P_i^A$, and $w$ is a unit-tangent algebraic parameter on $E_1$. The genuine secondary functionals on $J_i$ are exactly $a_5$ times the original ones by linearity, with the source markings and nodes unchanged. The original usual-infinity implications are therefore unchanged outside the excluded primes. Each based map has order-four contact with unit leading coefficient outside a fixed finite set, and is invariant under the same fourth-order source action of [the common-conductor construction](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md).

The two actual differentials are nonproportional on the specified common geometric component. At $\ell=137$, the first vector is R67's nontrivial quadratic Gauss compact-torus line; the second is spherical. In $K=\mathrm{GL}_2(\mathbf Z_\ell)$ the subgroup $K^1=\mathrm{SL}_2(\mathbf Z_\ell)$ is normal. For this unramified principal series its $K^1$-invariants form exactly its spherical line: by Iwasawa decomposition its restriction to $K$ is induced from the trivial character of the upper triangular compact subgroup. A character of $\det K$ occurring there must be trivial on the determinants of that subgroup, hence trivial. This proves the claim by decomposing the action of $K/K^1$ on smooth fixed vectors. The $K^1$ projector commutes with $K$ and has image the trivial spherical line, so it kills the first vector with its nontrivial **full compact-torus** character, and fixes the second. No nontriviality on the determinant-one torus is used. The projector is a finite average on a sufficiently deep principal level and all its translates preserve the chosen determinant component. A proportionality there would force its nonzero second differential to vanish, contradicting fourth contact. The fixed change $b=3\to1$ at $\ell$ is an integral change of the common good basis.

Fix an algebraic target parameter $w$ with $dw=\omega$ at the identity. Let $C$ normalize the geometric image of $(P_1,P_2)$ on this component. The chosen branch over the first target is étale. Indeed $w(P_1(t))=a t^4(1+O(t))$ with a good-place unit $a$, and $v=t(w(P_1(t))/(a t^4))^{1/4}$ is integral with integral inverse outside a fixed finite set. The source action sends $v$ to $iv$ or its inverse since it fixes $v^4$ and its tangent selects the fourth root. The second point is also invariant, so its coordinates at the origin expand integrally in $v^4=w(P_1)/a$. This gives ramification index one in the completed function field of $C$ over the first target at the mark, after including the finite residue constants in the fixed coefficient field. Thus both original maps give integral local point germs in the actual parameter of the first target.

Write
$$
 L(w)=\log_{E_1,\omega}(w)=\sum_{j\ge1}\ell_j w^j,\qquad
 w_1=w(P_1),\quad w_2=w(P_2)=\eta(w_1).
$$
Thus $\ell_1=1$, $\eta$ is the fixed algebraic two-target germ, and $\eta(0)=0$, $b=\eta'(0)\ne0$. Both $\eta$ and $L'(w)$ are integral power series at all sufficiently large finite places, with one common finite set of exceptions. For $\eta$ this is the integral quotient just proved. For $L'$ it is the regular invariant differential in the étale coordinate $w$. In particular $k\ell_k$ is integral at the good places for **every** $k$, and the fixed weights
$$
                             \lambda_k=k!\ell_k
$$
belong to $(k-1)!\mathcal O_v$ there. These weights are algebraic and independent of the study prime.

## Exact minors and their arithmetic heights

Use precisely the **unprojected all-positive** [R4 matrix](R4-original-wronskian-and-quadratic-global-excess-budget.md), with its rows $1,\ldots,N$ and its first independent columns $j_s$, $1\le s\le N$, and its original determinant $\Delta_{N,d}$. The separately normalized multiples-of-four determinant of the R4 supplement is a different matrix. Put
$$
                  H_l(w)=g_l(L(w))-g_l(0)
$$
for the original column $g_l(x)=\sum_{h\ge0}h_{h,l}x^h/h!$ of the augmented [R70 kernel](../../Astra-TwoSha-421b40c0-20261203/results/R70-actual-kronecker-kernel-and-nonzero-original-finite-moment-matrices.md), with its true positive rows. These are the genuine based target pullbacks. The full matrix with rows $j![w^j]H_{j_s}(w)$ for $1\le j\le N$ has determinant exactly $\Delta_{N,d}$: substitution of $L=w+O(w^2)$ in the centered original functions is unit lower triangular on these consecutive raw rows, and the same fixed original columns are used. For $1\le k,m\le N$, replace row $k$, in that same position, by
$$
             m![w^m]H_{j_s}(\eta(w)).
$$
This uses the original columns on $P_2$ as functions of the genuine local coordinate on $P_1$. Denote this determinant by $M_{N,m,k}$. Expansion of the replacing row in the full rows just specified gives an identity over the original fixed number field
$$
                  M_{N,m,k}=\frac{m!}{k!}[w^m]\eta(w)^k\,\Delta_{N,d}.
                                                                            \tag{1}
$$
Indeed the zero-order row is absent by centering. Only rows $1,\ldots,m$ appear in the expansion, and every retained term with index other than $k$ has a repeated row. This also proves the zero for $k>m$. Each nonzero (1) preserves the original split Vandermonde bound, since $m!/k!$ is an integer and $\eta$ has good integral coefficients.

For $J_i=\log_{E_1,\omega} P_i$ the one fixed global weighted sum is
$$
 \begin{aligned}
 \sum_{k=1}^m \lambda_k M_{N,m,k}
     &=m![w^m]L(\eta(w))\,\Delta_{N,d},\\
 C_{N,m}
  :=\frac{\sum_{k=1}^m\lambda_k M_{N,m,k}-b\,\lambda_m\Delta_{N,d}}{(m-1)!}
     &=c_{m-1}\Delta_{N,d},
 \qquad c_{m-1}=[w^{m-1}]\frac{d(J_2-bJ_1)}{dw_1}.                    \tag{2}
 \end{aligned}
$$
The second formula evaluates in $w=w_1$ and $c_0=0$. The fixed scalar $b$ removes the relative tangent by linearity of the original logarithms. There is no need to realize multiplication by $b$ as a rational endomorphism of $A$. The normalized combination in (2) is globally algebraic and all its good-place valuations are at least those of the **same** $\Delta_{N,d}$.

The derivative $G=d(J_2-bJ_1)/dw_1$ is an algebraic function, namely the quotient of a fixed algebraic differential on $C$ by $dw_1$. Its germ is integral at the good places. At every archimedean embedding and at the fixed excluded finite places it has a positive radius, so $c_{m-1}$ has logarithmic height $O(m)$ by Cauchy bounds. Consequently the single fixed number
$$
                   \Delta_{N,d}
                      \prod_{\substack{2\le m\le N\\ c_{m-1}\ne0}}c_{m-1}
                                                                            \tag{3}
$$
retains the original quadratic budget: the good finite-place valuations only increase; the archimedean upper bound and excluded-place costs increase by $O(\sum_{m\le N}m)=O(N^2)$. Thus the positive split estimate for the same original unprojected R4 minor is fully preserved on (3). This uses a product of actual nonzero factors from (2), dividing out the redundant copies of $\Delta_{N,d}$. It does not multiply the full R4 factorial cost by $N$.

The fixed derivative sequence is nonpolynomial. Otherwise its integral would give a polynomial $Q(w_1)$ with $dQ(w_1)=P_2^*\omega-bP_1^*\omega$ globally on the complete curve $C$. The right hand side is holomorphic and nonzero by the same-component nonproportionality above. A nonconstant rational function has a pole and its differential has a pole in characteristic zero. This is impossible. In particular the support is infinite. Also the derivatives of $G$ belong to the finite separable field extension of $K(w_1)$ defining the image curve, since $d/dw_1$ extends to that field. Linear dependence of finitely many derivatives over $K(w_1)$, clearing fixed denominators and comparing coefficients, gives a fixed polynomial-coefficient recurrence for $(c_m)$. No vanishing property of that recurrence beyond its derivation is assumed.

## The original secondary and the algebraic-coordinate tail

Fix a sufficiently large inert $p$, $M=p+1$, $s=M/4$, and use the true regularized functional $T=\mathcal T_p$ of R67. Write $\mu_{p,m}=T(w_1^m)$ for the powers of the **actual target algebraic coordinate** on the original source. At all $m\ge1$ there is the explicit bound
$$
                v_p(\mu_{p,m})\ \ge\
               r_0-\lfloor\log_p r_0\rfloor,\qquad
                           r_0=\lceil m/s\rceil.                          \tag{4}
$$
For a centered input $B$ write $V(x)=\sum_{r\ge1} v_rx^r$ for its actual tame average at $x=Z^M/p$, and $A=V(x_*)$. The based regularized differential is $(V-A)d\log\Phi-A\,dx/x$, agreeing with the original secondary when $A=0$. The divisor calculation and (2) in [R67, first divided digit](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-first-divided-digit-on-the-elliptic-miller-divisor.md) give $d\log\Phi=M\,dx/(x-x_*)-dx/x+\sum_{e\ge1}l_ex^e\,dx/x$ after averaging the regular unit part, with $v_p(l_e)\ge e-\lfloor e/p\rfloor$. Integrating each monomial to $x_*$ therefore gives
$$
 T(B)=\sum_{r\ge1}v_rx_*^r(MH_r-1/r)+
 \sum_{r,e\ge1}v_rl_ex_*^{r+e}\big((r+e)^{-1}-e^{-1}\big),\qquad
 H_r=\sum_{i=1}^r1/i.
$$
Here $(x^r-x_*^r)/(x-x_*)$ integrates to $x_*^rH_r$. The following valuation bounds also verify convergence on these inputs. The first terms $v_r=p^r[Z^{Mr}]w_1^m$ vanish for $r<r_0$ by fourth contact, and satisfy $v_p(v_r)\ge r$ at every $r$, since $w_1$ is integral in the linearized parameter $Z$. In a single-sum term the denominator loses at most $\lfloor\log_p r\rfloor$. The function $r\mapsto r-\lfloor\log_p r\rfloor$ is nondecreasing. In a double-sum term with index $e\ge1$ the increment in the logarithmic loss is at most $e-\lfloor e/p\rfloor$: in the interval $(r,r+e]$ the distinct positive powers of $p$ are at least $p-1$ apart, so there are at most $\lceil e/(p-1)\rceil\le e-\lfloor e/p\rfloor$ of them. This is paid by $v_p(l_e)$. This proves (4) including all integration denominators.

Simultaneous infinitude of the two usual primary groups, by [the original signed specialization](../../Astra-ShaPair-4ec5e805-20261203/results/R16-central-cauchy-slopes-and-the-original-usual-selmer-group.md) and the common-conductor comparison in R67, implies the two original equations $T(J_2)=T(J_1)=0$. Since in $w_1$ the coefficients of their difference equal $c_{m-1}/m$, the corresponding **same-minor** small form is
$$
      v_p\left(\sum_{m=2}^N\frac{\mu_{p,m}}m C_{N,m}\right)
       \ \ge\ v_p(\Delta_{N,d})
                       +\frac{4N}{p+1}-O_p(\log(N+1)).                 \tag{5}
$$
Indeed on each fixed strict source disk just beyond the first shell, $w_1$ has norm $<1$ by integral fourth contact. The integral derivative for $J_2-bJ_1$ makes its series in $w_1$ converge there, so their series and derivatives converge on smaller strict disks still enclosing the first nodes. The tame average and evaluation are bounded there. The regularized integral is continuous between such strict disks: division of the numerator vanishing at $x_*$ by $x-x_*$ is bounded after shrinking, the based numerator permits division by $x$, and termwise integration costs at most the index while the strict radius loss is geometric. Thus the full sum after applying $T$ is zero. Each term for $m>N$ has valuation at least $r_0-\lfloor\log_p r_0\rfloor-\lfloor\log_p m\rfloor$ by (4) and good-place integrality. This is at least $4N/(p+1)-O_p(\log(N+1))$ uniformly in $m>N$, since $m/s-O_p(\log(m+1))$ is eventually increasing. Multiply by $\Delta_{N,d}$ and use (2). This is a linear form with local secondary moment coefficients; it does not assert that every selected factor in the product (3) has such excess.

The local moment coefficients in (5) need not be global algebraic weights. The globally fixed weights in (2) reconstruct the actual algebraic differential coefficients. The estimate (5) supplies no individual surplus for the nonzero factors of (3), and does not prove the required infinitude of finite usual Tate–Shafarevich primary groups.
