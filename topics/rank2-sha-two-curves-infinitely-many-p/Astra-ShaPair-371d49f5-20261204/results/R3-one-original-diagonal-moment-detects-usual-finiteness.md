# R3: One original anticyclotomic diagonal moment at each depth detects usual finiteness in both directions

**Proved.** Fix $d=137$ or $219$, a sufficiently large ordinary split prime $p$ and the original local embedding over $\bar\pi$. Let $k_h=(p-1)p^{h-1}$. Then
$$
 \Sha(E_d/\mathbf Q)[p^\infty]\text{ finite}
 \quad\Longleftrightarrow\quad
 \exists h\ge1:\ v_p(S_{k_h,k_h,d})<4h.                             \tag{1}
$$
More precisely, write $b_{d,p}=v_p({\rm CW}_d(\nu_d^-))$ in the integral coordinates of [R45](../../Astra-2Sha-a091f83b-20261203/results/R45-the-full-ordinary-anticyclotomic-product-and-separated-linear-weights.md) and [R46](../../Astra-2Sha-a091f83b-20261203/results/R46-one-fixed-rational-function-and-the-ordinary-etale-fourier-test.md). In the finite case it is finite and $v_p(S_{k_h,k_h,d})=2h+b_{d,p}$ for every $h>b_{d,p}$. In the infinite case $v_p(S_{k_h,k_h,d})\ge4h$ at every depth. The two rows can be tested separately at any sufficiently large split prime, irrespective of the two signs.

**Three quadratic coefficients from the original branch.** Let $F(X,Y)$ be the Mellin series of the actual measure $P_{d,p}$ from [the R68 full-grid supplement](../../Astra-TwoSha-421b40c0-20261203/results/R68-supplement-original-two-euler-factors-and-full-divisibility-grid.md), restricted to both unit factors and to trivial tame characters. We use positive moment coordinates: the integrand is $(1+X)^{\ell(v)}(1+Y)^{\ell(x)}$, with $\ell(u)=\log_p(u)/\log_p(1+p)$ on units. At central nonnegative integral weights take $X=(1+p)^k-1$, $Y=(1+p)^l-1$. This integral $F$ lies in $(X,Y)^2$ by the original lower moments. In the conventions of R68/R46 the opposite cohomological group variable acts on this actual weight by $(1+p)^{-k}$; hence equal positive arithmetic weights specialize in the anticyclotomic direction of the localized class.

Write $A=[X^2]F(X,0)$ and $B=[XY]F(X,Y)$. Use the common-generator normalization of R68 and use the original class coefficients $a,b,c$ of R45; the quadratic common-generator coefficients are $d$ times the original ones by R46's change-of-frame paragraph. Set $K_d=d(1-\epsilon/\pi)/(p-1)$, a unit at these primes. Then
$$
                          A=K_d {\rm CW}_d(a),\qquad
                          B=-K_d {\rm CW}_d(b).                        \tag{2}
$$
For $B$, this is the product of the two linear logarithmic weights, so R46 (3), second congruence, gives the equality on passing to all precisions. For $A$, take first the undepleted formal mass $M(X,0)$, i.e. the Mellin integral in the étale unit variable before omitting $p\mathbf Z_p$ in the formal variable. Equation (5) of the R68 supplement gives as analytic series
$$
               F(X,0)=\left(1-(\epsilon/\pi)(1+X)^{-\ell(\pi)}\right) M(X,0).
$$
Indeed it gives the equality on all positive weights divisible by $p-1$; these have an accumulation point inside the disk. The factor's constant term $1-\epsilon/\pi$ is a unit. Thus $M(X,0)$ also has zero constant and linear terms. Its quadratic coefficient is its integral of $\binom{\ell(v)}{2}$. The weight $J(\ell(v))$ in R46 (3), first congruence, has the same integral since it differs by at most a linear polynomial, so that this coefficient is $d{\rm CW}_d(a)/(p-1)$. Multiplication by the constant term of the displayed factor yields (2). In particular the formal Euler omitted at the axis has been accounted for.

For $k,l>0$ divisible by $p-1$, [R70 (5)](../../Astra-TwoSha-421b40c0-20261203/results/R70-actual-kronecker-kernel-and-nonzero-original-finite-moment-matrices.md) gives $\alpha^k S_{k,l,d}=\alpha^l S_{l,k,d}$, $\alpha=d(1-i)^3$. The two Euler factors in the full-grid supplement (2) are interchanged by swapping the weights, and the common Igusa power is symmetric. Writing $u=-\lambda_p\alpha\in\mathbf Z_p^\times$ gives $u^kF(X,Y)=u^lF(Y,X)$ at these weights, including when the values vanish. The convergent integral series $(1+X)^{\ell(u)}F(X,Y)$ is therefore symmetric by the identity principle in each variable. Since the multiplier has constant term one and $F\in(X,Y)^2$, the two pure quadratic coefficients of $F$ are equal. In particular
$$
                  [X^2]F(X,X)=2A+B=K_d{\rm CW}_d(2a-b)
                                           =K_d{\rm CW}_d(\nu_d^-).    \tag{3}
$$
The final equality uses the original relation $c=a$ in R45, not a change to the conjugate or cyclotomic localization.

By R45 (2) and the integral isomorphism R46 (2), (3) is nonzero precisely in the usual-finite case. All coefficients of $F(X,X)$ are integral and $v_p((1+p)^{k_h}-1)=h$. If $b_{d,p}<\infty$ and $h>b_{d,p}$, the quadratic term has valuation $2h+b_{d,p}<3h$, and all higher terms have valuation at least $3h$. The full-grid interpolation formula at $k=l=k_h>0$ has two unit Euler factors and only additional unit frame factors. This gives the asserted exact valuation of the raw $S$. If the usual group is infinite, the full-grid supplement (6) gives the lower bound $4h$ at every depth. This proves (1).

**A single classical value.** With $\psi_1((w))=w$ for the primary Gaussian generator and $\chi_d=(\frac{\cdot}{d})$ pulled back by the norm, this same diagonal is
$$
 S_{k,k,d}=-\frac{4\alpha\,\pi_{\mathbf R}^{k}k!}{\beta^{2k+1}}
                 L(\psi_1^{2k+1}\chi_d,k+1),\qquad k>0,\quad4\mid k.    \tag{4}
$$
Indeed [the R69 integral supplement (2)](../../Astra-TwoSha-421b40c0-20261203/results/R69-supplement-integrality-of-the-original-raw-kronecker-array-at-all-good-primes.md) gives $k!(\pi_{\mathbf R}/\beta^2)^k$ times the marked Eisenstein--Kronecker sum with zero phase, parameter $-T$, and summand $\bar z^k/z^{k+1}$. Reflection from $-T$ to $T$ contributes $-1$. As in R17 the signed pair contributes $4$ and $z=(\beta/\alpha)w$ with $w$ primary. The scaling of the summand is $(\alpha/\beta)(\alpha/\bar\alpha)^k=\alpha/\beta$. Finally $\bar w^k/w^{k+1}=\bar w^{2k+1}/(Nw)^{k+1}$ and conjugation permutes all primary generators. Grouping is justified first with the continuation factor $|z|^{-2s}$ for large real $s$, then at $s=0$. This proves (4) with the original raw normalization.

Equation (1) does not prove that the indicated diagonal has a detecting depth at infinitely many primes. Its left side concerns the usual Tate--Shafarevich group over $\mathbf Q$ and no replacement local conditions enter the passage to (3).
