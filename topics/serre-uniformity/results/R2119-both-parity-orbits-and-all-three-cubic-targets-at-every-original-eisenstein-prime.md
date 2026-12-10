# Both parity orbits and the third cubic target at an original Eisenstein prime

**Proved.** Let $E/\mathbf Q$ be non-CM, let $p>37$ be an actual nonsplit-normalizer prime with rotation field $M=\mathbf Q(\zeta_3)$, and put $n=p+1$. Thus $p$ is inert in $M$. Use $A_t:Y^2=X^3+t^2$, $A=A_1$, $\psi_{A_t}=\psi_A\kappa_t^{-1}$, and the actual oriented cubic class $b$ of [the three-source theorem](R2119-three-cm-sources-for-a-single-actual-eisenstein-character-and-the-height-at-infinity.md). One may always take $z=J=j(E)$. When the two-division sign field is $M$ one may also take either $z=U$ or $z=V$, where $J=27UV,\ U+V=16$, with the actual binary and three-partition characters as in [the four-row theorem](R2119-four-actual-cm-character-spaces-from-one-archimedean-cusp.md).

Take each of the following rows separately:
$$
 (k,x)=(1,z),\qquad (-1,z/b),\qquad (3,zb).
$$
All twists $x$ are rational cube classes. Put
$$
 R_x=\prod_{q\ge5,\ q\ne p,\ 3\nmid v_qx}q,\qquad
 e_x=v_3N(A_x),\qquad
 Z_{x,k}=W_2(A_{4^k x})W_3(A_x)\left(\frac{-3}{R_x}\right).
$$
For sufficiently large $p$, every one of these rows satisfies
$$
 e_x\ {\rm even}\ \ \text{or}\ \ Z_{x,k}=+1
    \quad\Longrightarrow\quad p\ll_\eta(1+R_x)^{1+\eta}
                    \qquad(\eta>0).                              \tag{1}
$$
There is no restriction on $\omega(n)$, on $v_p x$, or on the other rows. For example if $[z]\in\langle[b]\rangle$ in $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$, the member of $z,z/b,zb$ that is a cube at 3 always passes (1), since $N(A)=36$. If two of the three classes are equal this tests their actual row with its indicated $k$.

More precisely, for $\theta$ of either exact order $m=n$ or $m=n/2$ on $T=(O_M/p)^\times/\mathbf F_p^\times$, take the entire half-orbit $\theta(\zeta_3)=\zeta_3^{-1}$. Both such halves exist: the exponent $-2$ applied to any member of the full-order half gives the required order and orientation in the second half. Write $\Xi_\theta=\theta(\psi_A\bmod p)$. For every rational invariant the character $(\psi_{A_x}\Xi_\theta^k/\psi_A)^{-1}$ occurs in the point module of $A$ in the chosen CM type, for every member of either half. The corresponding root signs for $m=n,n/2$, respectively, are
$$
                (-1)^{1+e_x}Z_{x,k},\qquad Z_{x,k}.              \tag{2}
$$
In particular the $zb$-row uses $A_{zb}$ itself at two since $4^3$ is a cube. The use of signs of both parities was already made for the two actual faithful orientations under different marking and support hypotheses in [the faithful-orientation theorem](R2119-faithful-cubic-orientations-at-every-actual-eisenstein-prime-including-a-bad-coefficient.md). Here every original rational invariant is included, for the three targets separately.

## 1. Nonvanishing for both orders on the same original point

Apply [the all-angle theorem, (1)](R2119-every-nontrivial-cm-angle-of-the-original-eisenstein-rotation-at-finite-and-infinite-cusps.md) to a fixed faithful anchor $\vartheta$ of the chosen half. Write $\theta=\vartheta^j$. Both orders under consideration have $j\equiv1\bmod3$, so for each $k$ above we may use $d=jk\bmod n$, which is nonzero for large $p$. Then
$$
            \kappa_{z b^{1-d}}\Xi_\vartheta^{-d}
                =\kappa_x\Xi_\theta^{-k},
$$
as required. This step uses the finite-pole part of that theorem for every nonintegral invariant and its infinite-cusp part for integral invariants. In particular no fixed physical source is required to have a good coefficient at all poles. Nor does the argument divide by three in the index group when taking $k=3$.

## 2. The actual local signs and the positive central value

At two the finite character of $\Xi_\theta$ is $\kappa_4^{-1}$, including the unramified value, by comparison with the good curve $A_4$ of scalar Frobenius $-2$ over $\mathbf F_4$ and the prescribed action on $\mu_3$. On rational ideles the projective $\Xi_\theta$ is trivial, so the induction of $\Phi_\theta=\psi_{A_x}\Xi_\theta^k$ has trivial nebentype and is its own $\chi_M$ twist. At 2 its full local character gives $A_{4^k x}$, as seen above. At three $\Xi_\theta$ is unramified and takes $\sqrt{-3}$ to $\delta_\theta=-1$ for full order and $+1$ for half order. Indeed the projective trace-zero class at $p$ has order two, and the cubic factor at two takes $\sqrt{-3}$ to one because its square is rational. Reciprocity on $\sqrt{-3}$ gives this local value as in [the Cardano sign calculation, §1](R2119-both-original-integral-cardano-sides-have-positive-rational-rank.md). Since $k$ is odd, unramified twisting multiplies the local root sign by $\delta_\theta^{e_x}$.

At $p$ the inducing character on residue units has order tending to infinity, even after the possible cubic twist from $A_x$ and after the cube in $k=3$. It has conductor one over the unramified quadratic extension and is trivial on rational residue units. The normalized character on the uniformizer is $-1$, by the rational central restriction and inertness of $p$ in $M$. Its finite character on a trace-zero unit is $\delta_\theta$, since projective cubic characters are trivial on order two and $k$ is odd. The local induced sign is therefore $-\delta_\theta$, by the inert tame Gauss sum in the faithful-orientation theorem §3. Equivalently the Gauss sum on trace fibres for a nontrivial residue character trivial on rational units equals $p$ times its value at a trace-zero unit, giving the stated sign together with the uniformizer. All $q\ge5$ outside $p$ give $\left(\frac{-3}{R_x}\right)$ in product. Indeed precisely the nontriple valuations of $x$ have cubic tame inertia, and the reference projective rotation is unramified there. Infinity contributes $-1$. Multiplying gives $\delta_\theta^{1+e_x}Z_{x,k}$, proving (2). The rational conductor is $p^2C_x^2$, $C_x\asymp 1+R_x$, since the cube classes at 2 and 3 range over fixed finite sets.

For precision the positive central mean at $k=3$ still uses genuine prescribed labels. With an anchor $\theta_*$ in that order-half and $g=\gcd(6,m)$ the varying character on the exponent progression is $\Theta=\Xi_{\theta_*}^{gk}$. It is unramified away from $p$ and is read on the projective residue of a generator of each eligible ideal of $M$: the factor from the six units is killed since $3\mid g$ and the character is projective. Its kernel on the cyclic residue torus has order
$$
                   a=(n/m)\,(m,gk)\le36 .
$$
Indeed the members are $\theta_*^{1+gj}$, with one forbidden residue at each prime dividing $m$ that is prime to six. The complete $j$-progression is modulo $m/g$; passing to the order of $\Theta$ can only drop a factor dividing $|k|$, hence at most three. When this factor is three that primary coordinate had no exclusions. At all $\ell\ge5$ in the exclusion set the progression is still exactly one omitted residue mod $\ell$. Consequently the normalized orthogonality and primitive four-products proof in [the primitive central-value theorem, §§1–3](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md) applies verbatim with this absolute bound for $a$. The representative character has rational-ideal coefficient $h\chi_M(h)$, the same conductor and same sign across the half, and only Euler factors of the actual product are removed as required there. Thus $p>c_\eta(1+R_x)^{1+\eta}$ implies a nonzero central value on each positive-sign half. By the rank-zero theorem and the quadratic self-twist this forces vanishing of the very inverse CM-type character space already proved nonzero. Under the condition of (1), formula (2) supplies such a half; this completes the proof.

