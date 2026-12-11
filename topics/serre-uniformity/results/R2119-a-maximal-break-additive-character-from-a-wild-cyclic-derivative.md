# A maximal-break additive character from a wild cyclic derivative

Let $p>67$, let $K$ be a finite extension of $\mathbf Q_p$ with absolute ramification index $p+1$, containing $\mathbf Q_p(p^{1/(p+1)})$. Use integer-normalized valuations on each local field. Let $\mathcal A$ be the one-dimensional height-two formal factor in [the actual local model theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md). We use only its good integral model and the two factors of multiplication by $p$,
$$
      \mathcal A\xrightarrow{q}\mathcal B=\mathcal A/C
                         \xrightarrow{h}\mathcal A,\qquad h q=[p],
$$
where $C=\mathbf F_p$ is the rational line and $\ker h=\mu_p$ on generic fibers. The two derivatives have valuations $p-1,2$ respectively by [the isogeny calculation](R2119-exact-local-isogeny-selmer-conditions-and-the-moving-ray-class-group.md), §1. Each reduction has initial degree $p$ because both order-$p$ kernels are connected in the supersingular reduction. One may equally start with these formal-group data.

Let $L/K$ be cyclic totally ramified of degree $p$ with unique break $p+1$, let $\sigma$ generate its group and put $\Delta=\sigma-1$ acting by formal subtraction. Assume $A\in\mathcal A(\mathfrak m_L)$ has $h$-Kummer class equal to the restriction of $[\beta]$ with $\beta\in K^\times$ satisfying $v_K(\beta-1)=1$. This condition only concerns the multiplicative projection of its full $p$-Kummer class.

**Theorem.** One has $v_L(A)=p-1$. The full $p$-Kummer class of $\Delta^{p-2}A$ is the image of a unique additive class
$$
                    D_L\in H^1(L,\mathbf F_p)
$$
with ramification break exactly $2p+1$. If $D_L$ is the restriction of a character on $K$, **every** such descent has break $p+2$, hence conductor exponent $p+3$. This is the largest possible break for an additive character of $K$. The calculation does not require a norm-zero condition; such a condition can be used in the separate descent question.

## 1. Two elementary break calculations

For either degree-$p$ map $\phi$ in the statement, the terms of degrees $1,\ldots,p-1$ have coefficients divisible by the derivative at zero. Indeed the pullback of an integral invariant differential equals the derivative times an integral invariant differential, with the series factors units; integrate through degrees prime to $p$. Over a field $B$ rationalizing the kernel, write $a$ for the common valuation of a nonzero kernel parameter. All nonzero kernel points have the same valuation by multiplication by units, and $v_B(\phi'(0))=(p-1)a$ by Weierstrass preparation. If an image parameter has valuation $0<k<pa$ with $p\nmid k$, a preimage parameter $s$ has valuation $k/p$ by the Newton polygon. Thus its extension is totally ramified of degree $p$, cyclic since the kernel is rational. In extension valuation, $s$ has order $k$ and any nonidentity conjugate differs by order $pa$, using formal translation by the kernel point. A uniformizer is $s^i\varpi_B^j$ with $ik+pj=1$. Its relative conjugate difference has order $pa-k$ since $i$ is a unit modulo $p$. The unique break is therefore
$$
                                   pa-k .                          \tag{1}
$$
Here a relative difference means $\sigma(u)/u-1$.

For the field $K^+=K(\mu_p)$ write $d_0=e(K^+/K)=(p-1)/2$ and $e_0=e(K^+/\mathbf Q_p)=(p^2-1)/2$. The ramification index follows by tame base change (there can also be an unramified factor). Put $L^+=LK^+$. The break of $L^+/K^+$ is $d_0(p+1)=e_0$. The Kummer extension for $\beta$ over $K^+$ has break
$$
                 p e_0/(p-1)-d_0=(p^2+1)/2=e_0+1.
$$
Indeed apply (1) to the multiplicative formal group, using $v_{K^+}(\beta-1)=d_0$. These extensions are distinct, with elementary abelian compositum. Restriction of the latter character to $L^+$ has break
$$
                             e_0+p                                \tag{2}
$$
by the Herbrand function of the former extension. Explicitly, above a cyclic degree-$p$ break $b$ the inverse Herbrand function is $u\mapsto b+p(u-b)$, and the higher character stays nonzero on the corresponding upper groups since they are already in the kernel of the lower character. We use the standard upper-numbering rules of J.-P. Serre, *Local Fields*, Chapter IV.

## 2. Reading the actual formal order

Put $k=v_L(A)$. The derivative of $h$ has order $2p$ over $L$, and the nonzero kernel parameters have order $p$ over $L^+$ since $2pd_0/(p-1)=p$. If $1\le k\le 2p+2$ and $p\nmid k$, then $d_0 k\le p^2-1$ and (1) gives break $p^2-d_0 k$ over $L^+$. Comparing with (2) forces
$$
                            k=(p^2-e_0-p)/d_0=p-1.
$$

If $k\ge2p+3$, the point is in the image of $h$ already over $L$. On inputs of order at least three, scale the input by a uniformizer cubed and the output by its $(2p+3)$-rd power. All nonlinear terms then vanish on reduction while the linear coefficient is a unit. Hensel proves the assertion. Finally if $k=p,2p$, subtract the image by $h$ of a point of order $k/p$. The leading term is the degree-$p$ term with unit coefficient, so this can raise $k$ by perfection of the residue field. It preserves the class and can be repeated at most twice before arriving at a case above. Since the only allowed final depth is $p-1$, neither starting value is possible. This proves the claimed order.

## 3. From a multiplicative projection to an additive class

For any parameter of positive integer order $s$ prime to $p$, application of $\Delta$ gives order $s+p+1$. Indeed the leading uniformizer power has precisely this difference by the break of $L/K$; the coefficient can be taken in unramified representatives and all later terms have larger difference. Formal subtraction differs from ordinary subtraction by a unit. In particular $R=\Delta A$ has order $2p$. Its $h$-Kummer class is zero because $[\beta]$ descends. Hence $R=h R'$ with $R'\in\mathcal B(\mathfrak m_L)$, necessarily of order two by the initial terms of $h$. We have
$$
            \Delta^{p-2}A=h S,\qquad S=\Delta^{p-3}R',\qquad
            v_L S=2+(p-3)(p+1)=p^2-2p-1 .
$$
Every input order in this iteration is prime to $p$, being congruent to $2+j$ for $0\le j\le p-4$.

Now use (1) for $q$ directly over $L$, where $a=p$ and $v_L S$ is prime to $p$. The $q$-Kummer character of $S$ has break $p^2-(p^2-2p-1)=2p+1$. Its image in full $p$-Kummer cohomology is the class of $hS$ by $hq=[p]$. It is unique since $\mu_p(L)$ is trivial by ramification degree. This proves the assertion on $D_L$.

Any descent to $K$ has break strictly larger than $p+1$, since restriction of an upper break at most $p+1$ cannot have the break just computed. The same Herbrand rule gives $p+1+(2p+1-(p+1))/p=p+2$. To see maximality, the local units of depth $p+3$ are $p$-th powers: on units of depth two the logarithm and exponential are inverse isometries since $2>(p+1)/(p-1)$ and multiplication by $p$ raises depth by $p+1$. Local reciprocity now gives the upper bound. In particular this character cannot be produced by the ordinary $q$-Kummer map on formal $K$-points, whose nontrivial orders give break at most $p-1$ by (1) and the depth bound for that isogeny.
