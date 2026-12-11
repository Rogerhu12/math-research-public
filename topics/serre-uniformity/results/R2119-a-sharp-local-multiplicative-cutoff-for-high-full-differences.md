# The high ramification of full local Kummer lifts and a second multiplicative cutoff

Assume the noncyclic second local projective field as in [the multiplicative tower](R2119-exact-multiplicative-descent-throughout-the-noncyclic-tower.md). Use level $i\ge3$, and put
$$
             n=p+1,\qquad s=p^{i-1},\qquad D=s^3,\qquad A=s/p .
$$
At any place over $p$ use $K=L_i$ with a sufficiently large unramified base, so $v_K(p)=nD$. Let $\sigma=\tau^A$ be a terminal translation on the nonsplit axis, $\delta=\sigma-1$. Use $[p]=h q$ on the fundamental component, with the residual sequence
$$
                 0\longrightarrow C\longrightarrow M
                          \longrightarrow \mu_p\longrightarrow0 .
$$
Here $C$ is the constant cuspidal line. For a local class $Y\in H^1(K,M)$ say that it satisfies the ramification bound if
$$
                         Y|_{G_K^u}=0\qquad(u>pD) .                        \tag{1}
$$
The upper groups in (1) act trivially on $M$. Use the largest unit depth of a nonzero multiplicative class, and depth $+\infty$ for zero.

**Theorem.** Every $Y\in\delta^8 H^1(K,M)$ satisfies (1) for sufficiently large $p$, uniformly in $i$. For **any** class satisfying (1) whose multiplicative projection $f$ is $h$-finite,
$$
             Y\text{ is full Kummer}\quad\Longleftrightarrow\quad
                         \operatorname{depth}(f)>(p+2)D .                  \tag{2}
$$
More precisely if $\operatorname{depth}(f)=pD+k$ with $1\le k<2D$, the difference of $Y$ and any full Kummer lift of $f$ is the image of a unique additive character of break exactly $pD+2D-k$.

Apply this to the particular global lifts in §1 of [the local norm calculation](R2119-local-norms-and-the-surviving-endpoint-obstruction-for-full-lifts.md), on the nonroot rows of $F_{\mu,i}$. Over $H_i$ itself their full local Kummer condition at $p$ is exactly the second cutoff (2) on every sibling input and at every place. This part does not need the finite exclusions on the level in that calculation. The criterion concerns the specified lifts before any additive correction.

## 1. The ramification of the residual module

We use $K_1=K_0(p^{1/n})$ with $K_0$ the unramified base. Set $d_0=(p-1)/2$. By [the residual model theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md), the splitting field over $K_1$ is obtained by adjoining $\mu_p$ and a $p$-th root of its cyclotomic unit $\eta$. The tame index for $\mu_p$ is $d_0$ after the unramified enlargement. The unit has depth two in the cyclotomic uniformizer, hence depth $n$ in $K_1(\mu_p)$. This depth is prime to $p$ and the first coefficient is nonzero by (10) there. The normalized wild break over $K_1$ is
$$
                       b_1=\frac{pn}{p-1}-\frac n{d_0}
                                    =\frac{n(p-2)}{p-1}.
$$
In fact the ordinary Kummer break in the tame extension is $d_0 b_1$. This uses the break formula of §3 of [the two-block calculation](R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md).

By [the full ramification filtration](R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level.md), $j<b_1<n$, between the two first jumps. The normalized break over every $L_h$ for $h\ge2$ is therefore
$$
                      b_M=j+p^2(b_1-j)<B_2,\qquad
                      B_h=(j+(n-j)p^2)\frac{p^{3(h-1)}-1}{p^3-1}.
$$
Indeed tame base change scales the jumps by $d_0$. The degree-$p$ character remains nonzero on restriction to the wild tower, with the stated change of break by the inverse Herbrand function, since its break is distinct from every jump in that tower. This follows also by taking the compositum with the cyclic degree-$p$ extension over the tame field and using upper numbering in quotients immediately before and after that distinct jump. In particular $K^*=K(M)$ has absolute index $d_0 p n D$. At $u>b_M$ one has
$$
                \psi_{K^*/K}(u)=d_0\big(pu-(p-1)b_M\big).                   \tag{3}
$$

## 2. High differences of arbitrary residual classes

There is a lift $\tilde\sigma$ acting on $K^*$ and fixing $L_{i-1}(M)$ whose lower break over $L_{i-1}$ is
$$
                    B^*=\psi_{K^*/K}(B_i)
                              =d_0\big(pB_i-(p-1)b_M\big).
$$
To see this, take the last upper jump of $K/L_{i-1}$. It exceeds $b_M$ since even the first jump is $B_{i-1}+jA^3$. In the compositum the upper group at that last jump surjects onto the terminal axis and fixes $L_{i-1}(M)$. Conversion to lower numbering uses the composition of the inverse Herbrand functions, giving the displayed formula. Lower numbering passes to subgroups. In particular the lift acts trivially on the coefficients $M$.

Over $K^*$ the restriction of an arbitrary class consists of ordinary additive characters in a fixed basis of $M$. Their upper breaks are at most
$$
                                \frac{p}{p-1}d_0 p nD
$$
by reciprocity, since units beyond this depth are $p$-th powers. Applying $\delta^8$ evaluates these characters on $(\tilde\sigma^{-1}-1)^8$ of the argument in the multiplicative group, by equivariance of reciprocity. On each positive unit group one such operation raises the depth by at least $B^*$. Thus these restricted characters vanish above the break in (3) for $u=pD$ after applying the differences. Explicitly,
$$
                \psi_{K^*/K}(pD)+8B^*>\frac{p}{p-1}d_0 p n D ,
$$
since $B_i/D\ge(n-j)/p\ge1/3$, $b_M/D=O(p^{-3})$ for $i\ge3$, and $pn/(p-1)-p=2p/(p-1)$. At $u>pD$ the absolute upper group is contained in $G_{K^*}$ and has upper index $\psi_{K^*/K}(u)$ there. This proves (1) for the asserted classes.

## 3. The exact high character of a full Kummer lift

By the local model and §2 of [the good multiplicative calculation](R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level.md) the $h$-finite image is given by unit depth $>pD$. By the additive conductor calculation in [the second-field theorem](R2119-exact-additive-descent-in-the-noncyclic-bad-second-field.md) the $q$-finite condition on an additive character is break $<pD$. These tests apply with absolute index $nD$. Break $pD$ itself is impossible for an additive character since the unit grade there is filled by $p$-th powers from depth $D$ (the binomial leading term is the $p$-th power). Since $\mu_p(K)=1$, the additive map into full residual cohomology is injective. Thus on the kernel of the multiplicative projection (1) is exactly the full Kummer condition.

Suppose $f\ne0$. Represent it by a formal point $P$ of the target of $h$, of order $k$ prime to $p$ with
$$
                        1\le k<\frac{2pD}{p-1}.
$$
The reduction by $h$ to such an order and the formal break formula are given in §3 of the two-block calculation, with $h$ of derivative order $2D$. If $hR=P$, then $N=K(\mu_p,R)$ over $K(\mu_p)$ is cyclic of degree $p$ with break $d_0 b$, where
$$
                b=\frac{2pD}{p-1}-k,\qquad
                \operatorname{depth}(f)=\frac{pnD}{p-1}-b=pD+k .
$$
This last equality compares the formal break with ordinary Kummer theory. One has $v_N(R)=d_0 k$ by the leading term of $h$.

For $Z=\kappa_p(P)$, restriction to $N$ is the image of the $q$-division character of $R$. The nonzero $q$-kernel parameters have $K$-order $D$, thus $N$-order $d_0pD$. As $d_0 k$ is prime to $p$, the same formal break formula gives the **exact** break of this character over $N$,
$$
                                d_0(p^2D-k).
$$
At indices $u>\max(b,b_M)$ over $K$ the absolute upper groups already act trivially on $M$ and lie in $G_N$. Their upper index over $N$ is $d_0(pu-(p-1)b)$. The resulting last index for $Z$ is therefore
$$
                         \frac{p^2D-k+(p-1)b}{p}=pD+2D-k .                \tag{4}
$$
It exceeds both $b$ and $b_M$. This argument makes no inference of injectivity of the additive cohomology map over $N$ itself. On the high absolute groups where the coefficients are trivial the character is literally evaluated in the line $C\subset M$, and changes of cocycle representative vanish.

All full Kummer lifts of $f$ differ from $Z$ by a $q$-finite character. Subtracting one of them from $Y$ gives a unique additive character over $K$. By (1) and (4) this character has the exact break stated in the theorem when $k<2D$, and has break below $pD$ when $k>2D$. Equality $k=2D$ is excluded since $p\mid D$. Together with the zero case this proves (2).

## 4. The global choice of lift

On every nonroot row the lifts of the local norm calculation are sums of $\delta^{p-3}\widehat h_x$ for $i\ge3$. The terminal axis is in the decomposition group at every $p$-place, since the last congruence layer is full and the axis is preserved by the residual normalizer. Thus (1) holds after localization by §2. The tests commute with unramified enlargement. In particular (1) on the upper groups of positive index is unchanged and the full Kummer comparison can also be checked after enlargement. For the latter, once the multiplicative condition holds locally, the remaining comparison is the $q$-test on an additive difference as in §3, unchanged under unramified extension. This proves the application.
