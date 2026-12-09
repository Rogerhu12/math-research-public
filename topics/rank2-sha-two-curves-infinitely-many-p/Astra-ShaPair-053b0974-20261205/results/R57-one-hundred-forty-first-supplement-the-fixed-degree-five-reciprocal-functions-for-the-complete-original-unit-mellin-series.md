# The fixed degree-five reciprocal functions for the complete original unit Mellin series

**Status: proved.** These are identities for the complete original Mellin series and its quadratic coefficient; horizontal nonvanishing remains unproved.

Let $E:y^2=x^3-x$, $K=\mathbb Q(i)$, $T_0=(0,0)$, $T_+=(1,0)$ and $w=y/x$. Take the exact marked points and signs of [R6](https://github.com/Rogerhu12/math-research-public/commit/5d6dee71ae6b10db023076615340280e5d6102c5):

$$
 P_b=\tau_d+U_b,\quad \chi_b=\left({N(1+\bar\lambda b)\over d}\right),
 \quad f_d(z)=2\sum_b\chi_b w(P_b+z),\qquad d=137,219 .
$$

Here $\lambda=(1+i)^3$, $2\tau_d=T_0$, $U_b$ traverses the primitive odd components on the nonzero support of $\chi_b$, and $z$ is the strict elliptic logarithm with $dz=dx/(2y)$. Writing $P+z$ means translation by the formal exponential. Write $D_z=d/dz$. We give a complete unit Mellin identity over the entire ordinary coefficient ring, and a characteristic-zero $p$-adic limit for the quadratic coefficient. They use two fixed degree-one Gaussian polynomials at reciprocal arguments. The auxiliary functions, exponents and old marks below are independent of the study prime.

## Lifting the marked argument through $1+i$

Put $t=-1/w$ and $X=-4t^4$. For a primary odd Gaussian $\alpha$, let $\phi_\alpha(t)=tG_\alpha(X)$ represent multiplication by $\alpha$ on this quotient. With $e_\alpha=(N\alpha-1)/4$, the normalization proved in [R140](https://github.com/Rogerhu12/math-research-public/commit/18ace3248c6e8326caa81f756674f9ce14e3f6fd) is

$$
 G_\alpha(X)={X^{e_\alpha}B_\alpha(1/X)\over B_\alpha(X)},\qquad B_\alpha(0)=1.
$$

For $\beta=-1+2i$, the two fixed polynomials are $B_\beta(X)=1+\beta X$ and $B_{\bar\beta}(X)=1+\bar\beta X$.

On the original elliptic curve put $V(P)=x(P)^{-2}$. For every such $\alpha$ the following is an identity of rational functions, with no multiplicative constant:

$$
 {x([\alpha]P)\over x(P)^{N\alpha}}
    =\left({B_\alpha(V(P))\over B_\alpha(1/V(P))}\right)^2.                 \tag{1}
$$

Indeed take a generic $Q$ with $[1+i]Q=P$. The chord formula gives $x(P)=-i w(Q)^2/2$, so $X(Q)=V(P)$. From $w([\alpha]Q)=w(Q)/G_\alpha(X(Q))$ it follows that $x([\alpha]P)=x(P)/G_\alpha(V(P))^2$. Now $V^{2e_\alpha}=x^{1-N\alpha}$, giving (1). The two possible lifts differ by $T_0$, which negates $w$ and preserves $X$. The reciprocal is genuinely $X(Q+T_+)$, since $t(Q+T_+)=-1/(2t(Q))$. Thus (1) does not impose a choice of independently oriented lifts over different old marks.

At a physical $P_b$ the $[1+i]$ preimage has one more dyadic factor in its annihilator. Neither this lift nor its reciprocal needs to be fixed by a Gaussian endomorphism. In particular on the opposite-sign ray of R135, $[\pi]P_b=T_0-P_b$ at 219 sends $x$ to $-1/x$ and exchanges $V$ and $1/V$. The formula on $P_b$ uses both arguments throughout and does not apply the fixed-point equation of R140 separately to them. There are no zeros or poles of any $x(P_b),x([\beta]P_b),x([\bar\beta]P_b)$: the isogenies are prime to $d$ and their images retain primitive odd part. Similarly the individual linear factors in (1) are nonzero and finite there, since their vanishing would give a zero or pole in (1), whose two linear factors are coprime.

## The complete comparison over the ordinary ring

Define the fixed marked rational function

$$
 H_d(z)=\prod_b
       \left({x([\beta](P_b+z))\over x([\bar\beta](P_b+z))}\right)^{\chi_b}.
$$

By (1) this is the product of the squares of

$$
 { (1+\beta V(P_b+z))(1+\bar\beta/V(P_b+z))\over
   (1+\beta/V(P_b+z))(1+\bar\beta V(P_b+z))}
$$

with the same exponents. The original unshifted product $\prod_b x(P_b)^{\chi_b}$ equals 1: the involution $P_b\mapsto T_0-P_b=\tau_d-U_b$ preserves the sign and has no fixed point here, and $x(P_b)x(T_0-P_b)=-1$. The characters sum to zero since the norm-quadratic character on the primitive odd components is nontrivial. For example multiply those components by a unit of nonsquare norm at one odd factor and square norm at the others, using the surjectivity of the finite-field norm or the product norm at a split factor. Thus the sum of the signs over one representative of each involution pair also vanishes. In particular the value of $H_d$ at the original centre is 1. More directly, both $\beta$ and $\bar\beta$ fix $\tau_d$, and their two permutations of the primitive odd components have the same norm character $\epsilon_d=(5/d)$. This gives equality of the two products at the centre independently of their common value.

The identity $D_z\log x=2w$ and the same permutations give exactly

$$
 D_z\log H_d(z)=\epsilon_d\big(\beta f_d(\beta z)
                                  -\bar\beta f_d(\bar\beta z)\big),
 \qquad \epsilon_{137}=-1,\quad\epsilon_{219}=+1.                           \tag{2}
$$

In fact $(5/137)=(2/5)=-1$ and $(5/219)=(5/3)(5/73)=(-1)(-1)=1$. The norm-$5$ denominator in (1) cancels when taking the ratio of the two isogenies in $H_d$.

Fix any sufficiently large ordinary study prime $p>5$ of $E$ and its chosen embedding of $K$ into $\mathbb Q_p$. No opposite-sign old ray is required for (2) or what follows. Keep the original integral Igusa chart with differential factor $\lambda_I$ and the topological generator $b_0$ of $\mathbb Z_p^\times$. For a unit $x$ put $\ell(x)=\log(x^{p-1})/\log(b_0^{p-1})$. Write $\mathscr F_d(T)$ for the original unit Mellin series of the bounded additive measure with Amice transform $f_d\circ\theta$, and $\mathscr H_d(T)$ for the one formed from $(D_z\log H_d)\circ\theta$ in the same chart. Equation (2) makes the latter a bounded measure. Multiplication by $\beta$ in the formal group pushes forward the additive measure by $x\mapsto\beta x$ because $\theta$ is an isomorphism of formal groups with the chosen action at the ordinary place. The same applies to $\bar\beta$. Both multipliers are $p$-adic units. Therefore

$$
 \mathscr H_d(T)
   =\epsilon_d\left(\beta(1+T)^{\ell(\beta)}
                 -\bar\beta(1+T)^{\ell(\bar\beta)}\right)\mathscr F_d(T).
                                                                                \tag{3}
$$

The factor is integral with constant $\epsilon_d(\beta-\bar\beta)=4i\epsilon_d$, a unit. Thus the two series generate the same ideal in the full integral power-series ring. Since $\mathscr F_d\in T^2$ unconditionally by R123(3), their quadratic coefficients satisfy $[T^2]\mathscr H_d=4i\epsilon_d M_{2,d}$, where $M_{2,d}=[T^2]\mathscr F_d$. This is an equality of full $p$-adic values.

## An exact limit of the paired fixed old jets

For $k\ge1$ let

$$
 J_{\alpha,b,k}=[z^k]\log\!\left[
   {1+\alpha V(P_b+z)\over1+\alpha/V(P_b+z)}
   {1+\alpha/V(P_b)\over1+\alpha V(P_b)}
 \right],\qquad \alpha=\beta,\bar\beta .
$$

Each logarithm is a formal logarithm of constant term one. Taking the $(k-1)$st derivative of (2), or the $k$th derivative of $\log H_d$, gives

$$
 2k!\sum_b\chi_b(J_{\beta,b,k}-J_{\bar\beta,b,k})
       =\epsilon_d(\beta^k-\bar\beta^k)\,D_z^{k-1}f_d(O).                    \tag{4}
$$

Define $t_n=(p-1)p^n$, $k_n=t_n+1$ and $\delta_n=b_0^{t_n}-1$. Then

$$
 M_{2,d}=\lim_{n\to\infty}
 {2k_n!\lambda_I^{t_n}\sum_b\chi_b(J_{\beta,b,k_n}-J_{\bar\beta,b,k_n})
  \over \epsilon_d(\beta^{k_n}-\bar\beta^{k_n})\delta_n^2}.                  \tag{5}
$$

Indeed $\beta^{k_n}-\bar\beta^{k_n}\equiv4i\bmod p$, since both reduce in $\mathbb F_p^\times$. After (4) the numerator divided by this isogeny factor equals the full $t_n$th additive moment in the chosen chart. The unit part equals $\mathscr F_d(\delta_n)$ since $x^{t_n}=(1+\delta_n)^{\ell(x)}$ there. The integral over $p\mathbb Z_p$ has valuation at least $t_n$ by bounded integrality. As $v_p(\delta_n)=n+1$, its contribution after dividing by $\delta_n^2$ has valuation at least $t_n-2n-2$, tending to infinity. Finally $\mathscr F_d\in T^2$ gives $\mathscr F_d(\delta_n)/\delta_n^2\to M_{2,d}$. The differential factor and the factorial in (5) have been retained at each level.

A nonzero limit in (5), even of positive finite valuation, rules out the corresponding fourth-order vanishing required under simultaneous usual-primary infinity. The value $H_d(O)=1$ provides no nonzero linear form in logarithms at the centre. The preceding identities do not prove a nonzero complete limit for either original row at infinitely many study primes.
