# Even central zeros selected by the two actual quadratic characters on the binary marking

**Proved.** Let $E/\mathbf Q$ be non-CM at an exceptional prime $p>37$. Write $\chi$ for the imaginary Cartan character, $\delta$ for the sign of $E[2]$, and $\varepsilon$ for the quadratic character of discriminant $p^*=(-1/p)p$. For $a,b\in\{0,1\}$ put $\theta_{a,b}=\delta\chi^a\varepsilon^b$. For **every** sufficiently large order split parameter $\alpha$ satisfying
$$
                    \alpha(-1)=(-1)^a(-1/p)^b
$$
there exists a non-CM weight-two newform $f$ of trivial character and exact level $4p^2$ with specified split parameter $\alpha$, such that
$$
 \begin{aligned}
    L(f\otimes\theta_{a,b},1)&=0,\\
    W(f\otimes\theta_{a,b})&=\delta(-1)
                 (-1)^{\mathbf1_{2\mid D_{\delta\chi^a}}}.      \tag{1}
 \end{aligned}
$$
In particular if one and only one of $\delta$ and $\delta\chi$ ramifies at two, then for one choice of $a$ every such parameter yields a positive-sign zero, with both choices of $b$ subject to the displayed compatibility. If they have the same dyadic ramification status, both choices of $a$ give positive sign when $\delta$ is even and unramified at two, or odd and ramified at two. All these conclusions allow ramification at $p$ of the binary sign.

## Proof

Take the one-dimensional label $\chi^a\varepsilon^b$ on the actual normalizer. On the nonidentity element of its intersection with the Borel, a split reflection of determinant square class $-1$, this has value $(-1)^a(-1/p)^b$. Apply [the binary two-sided theorem](R2119-every-prescribed-split-parameter-on-the-binary-marking-alone-and-almost-linearly-many-types-per-rotation.md). It gives a nonzero projection of the binary difference in precisely this one-dimensional label at a coefficient embedding of an $f$ as stated. The projector is rational on the normalizer and commutes with arithmetic Galois. Galois acts by deck operators on the original point, so the projected class transforms through $\delta\chi^a\varepsilon^b$. A nonzero rationalized point over this character gives a nonzero rationalized point on the twist by $\theta_{a,b}$. Hence the central value vanishes by the modular rank-zero theorem, in the form of J. Nekovář, *Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two* (2012), Theorem B′, applied to the twisted newform.

For any quadratic character $\theta$ write $u=\mathbf1_{2\mid D_\theta}$. At $p$ the inverse pair gives
$$
                          w_p(f\theta)=\alpha(-1)\theta_p(-1)
$$
by local duality, including ramified twists. At primes outside $2p$ the same formula with the unramified pair gives $\theta_q(-1)$. At two [the local binary calculation](R2119-the-binary-sign-forces-an-exact-level-four-times-p-squared-zero-at-every-original-point.md) gives $w_2(f\theta)=(-1)^{1+u}\theta_2(-1)$. The weight-two infinite factor contributes $-1$. Thus
$$
                    W(f\theta)=\alpha(-1)\theta(-1)(-1)^u .
$$
Now $\chi(-1)=-1$ since complex conjugation is a split reflection, and $\varepsilon(-1)=(-1/p)$. The compatibility condition cancels both contributions, and $\varepsilon$ is unramified at two. This proves (1) and the case distinction. In the positive cases the analytic order is at least two. For each compatible parity there are $\gg p$ distinct finite types of sufficiently large order, since a split parameter is identified only with its inverse. The count need not double on including the determinant partner, which can describe the same twist.
