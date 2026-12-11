# Both signs of the rational trace force large adjacent even contact supports

**Proved.** Keep the rational traces $w_\alpha$ of [the common quadratic torus](R2119-a-common-quadratic-torus-for-the-unsquared-oriented-theta-quotients.md). Write $w_\alpha=a/b$ in lowest terms, $b>0$. Put $H=h(J)$. For all but $o(p)$ marked slopes one has
$$
         \log b=(1/2+o(1))H,\qquad
         \log|a-b|=(1/2+o(1))H,\qquad
         \log|a+b|=(1/2+o(1))H.                                     \tag{1}
$$
Moreover $(a-b)(a+b)$ is in the common square class $D_*$, and $\operatorname{den}(J)^{1/p}\mid a-b$. The latter two assertions hold for every slope.

There is a fixed finite set $\Sigma$ of rational primes such that, writing $\beta=(\alpha-1)/(\alpha+1)$, for **each** $\sigma\in\{1,-1\}$ one has
$$
   \sum_{\substack{q\notin\Sigma,\ q\ne p,\ v_q(J)\ge0\\
              v_q(w_\alpha-\sigma)>0,\ \beta\ {\rm even\ split}}}
                  t_{\beta,q}\log q\ \ge\ (1/12-o(1))H              \tag{2}
$$
outside $o(p)$ slopes. The two prime supports for the same $\alpha$ are disjoint. One can also prescribe the removal of any $O(p^{1-\epsilon})$ primes and of as many primitive norms for $\beta$, for any fixed $0<\epsilon<1$. The lower bound persists outside $o(p)$ slopes, uniformly in these sets. Thus from any positive-proportion family of fourfold classes one may select two lists of length $\lceil p^{1-\epsilon}\rceil$ of adjacent even contacts with specified opposite signs, with the distinctness conditions of [the nearly linear matching theorem](R2119-nearly-linear-disjoint-matchings-without-any-height-or-denominator-restriction.md).

## 1. The local rational identity

Let $t^0_{\alpha,q}$ and $t^{\mathrm{ev}}_{\alpha,q}$ denote the splitting depth when the special projector for $\alpha$ is of zero type, respectively of either even type, and zero otherwise. Use $t^{\mathrm{odd}}_{\alpha,q}$ similarly. At $q\notin\Sigma$, $q\ne p$, of integral $J$, we have
$$
 \begin{aligned}
        t^{\mathrm{odd}}_{\alpha,q}&=t^{\mathrm{odd}}_{\beta,q},\\
        v_q(w_\alpha^2-1)
            &= 4t^0_{\alpha,q}+2t^{\mathrm{ev}}_{\beta,q}
                                          -2t^{\mathrm{odd}}_{\alpha,q}. \tag{3}
 \end{aligned}
$$
These follow from $T_\alpha=T_\beta$ and
$(w_\alpha^2-1)^4=2^8 S_{0,\alpha}^2 F_\beta/T_\alpha$, using the integral valuations in [the three-type proof](R2119-three-separate-projector-types-their-individual-masses-and-the-forced-binary-line.md) and [the height identities](R2119-the-two-separate-arithmetic-height-identities-on-the-original-graph-surfaces.md). Include $2,3$ and their fixed possible vertical errors in $\Sigma$. Thus a negative valuation of $w_\alpha$ is precisely an odd contact here, and its negative is $t^{\mathrm{odd}}_{\alpha,q}$. A positive valuation on the second line of (3) is assigned to exactly one of $w_\alpha-1,w_\alpha+1$, since $q$ is odd.

At the excluded integral primes, including the level prime, the analogous bound is
$$
   |v_q(w_\alpha^2-1)|\ll 1+t_{\alpha,q}+t_{\beta,q}.
$$
Indeed all individual good-frame orders are bounded below up to fixed constants and their sum is eight times the total splitting depth up to these constants. The differential pullback factors cancel by weight. This bound controls the absolute valuations of both $w_\alpha\pm1$ up to a bounded extra term at two, since their difference is two. The negative part of $v_q(w_\alpha)$ is likewise controlled.

At a true pole put $M_q=-v_q(J)/p$. In the cusp chart of the adjacent identity the three products $S_{0,\alpha},F_\beta,T_\alpha$ have orders $2,4,4$ in the $p$-th root of the Tate parameter, with unit leading coefficients. Hence $v_q(w_\alpha^2-1)=M_q$. The two cyclic products in $s_\alpha$ have **equal** initial terms: each has one theta constant with zero first vector and one with each of the two single nonzero first coordinates, with no sign from the second vector on the nonzero coordinate. Their ratio has constant term one and integral subsequent terms after division by the common initial monomial, since $q\nmid 2p$. Thus $w_\alpha\equiv1$ and $v_q(w_\alpha-1)=M_q$. The chart may be chosen at each pole since inversion of $s$ preserves $w$. This proves the denominator divisibility. The common square class follows directly from $w_\alpha^2-1=D_*v_\alpha^2$.

## 2. Heights and the two signs

Apply the uniform deletions of the nearly linear matching theorem to both slopes, which is allowed since adjacency is a bijection. The excluded integral primes account for $o(H)$ off $o(p)$ slopes. Thus (3) and the odd mass give $\log b=(1/2+o(1))H$. At the complex place the logarithms of the absolute values of $S_{0,\alpha},F_\beta,T_\alpha$ are each $o(H)$ on the same type of set, so $\log|w_\alpha^2-1|=o(H)$. In particular $\log^+|w_\alpha|=o(H)$, and using the product of $w_\alpha-1$ and $w_\alpha+1$ shows separately $\log|w_\alpha\pm1|=o(H)$. This proves (1).

The finite positive contributions to either $\log|a-\sigma b|$ from true poles are at most $\log\operatorname{den}(J)/p=o(H)$. Removing the excluded integral primes costs $o(H)$ again. On the remaining primes the contribution of $4t^0_{\alpha,q}$ to either sign is bounded by the entire zero-type mass times four, or $(1/3+o(1))H$. At least $(1/6-o(1))H$ of each numerator must therefore come from $2t^{\mathrm{ev}}_{\beta,q}$. This proves (2). The additional deletions cost $o(H)$ for the adjacent slope by the same uniform estimates. Finally prescribe the successive used primes and norms and omit the used fourfold classes as in the nearly linear selection. At each step a positive sum of the required sign remains. This proves the two simultaneous lists.
