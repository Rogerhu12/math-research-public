# R416. Local tangential smoothness of the genuine positive boundary response

**Proved.** Fix the actual positive disk of [R399](R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md) on the R395 metric. Let its primitive $Q$ belong to either R399 box, with the usual global $C^{1,1}$ and reflection assumptions. On every open material arc $I$ on which $Q$ is $C^\infty$, the actual circular curvature $C[Q]$ is $C^\infty$ on $I$. This includes zeros of $Q'$ in the arc. In particular, if the smoothness holds on the entire circle, the whole circular boundary row is smooth. On each compact subarc the positive side has smooth material jets of every order up to the rim. This conclusion concerns the positive disk.

The proof is local in angle, including when $Q$ has only its original regularity immediately outside $I$. It concerns tangential derivatives of one genuine solution. A derivative of the response with respect to the prescribed input or a Sobolev inverse for the transmission problem needs its own estimates.

## The true collar system

Use the fixed-period mass label $\beta$ of [R413, equations (10)–(16)](R413-classical-root-curvature-and-strong-continuity-of-the-complete-mixed-chart.md). Write $\vartheta(y,\beta)$ for the lifted material angle, $T_*>0$ for the period in $\beta$, $J>0$ for the flow Jacobian with $J(0)=1$, $a$ for the metric radius, $K$ for the positive Gaussian curvature, and $b=a_y/a$. Set
$$
 V=\vartheta_y,\qquad T=\sqrt K\,\vartheta_\beta,\qquad Z=J^{-1}.
$$
On a sufficiently small fixed collar $a$ has positive upper and lower bounds and $c y\le K(y)\le C y$. Equations (13)–(15) of R413 give, in divergence form,
$$
 \begin{split}
 \partial_y(a^2 J V)+\partial_\beta(a^2\sqrt K\,Z T)&=0,\\
 (a^2 J V)(0,\beta)&=-m(\beta)\vartheta_0'(\beta),
                   \qquad m=Q'(\vartheta_0),\\
 J_y&=b a^2(JV^2+ZT^2),\\
 Z_y&=-b a^2(ZV^2+Z^3T^2).                                  \tag{1}
 \end{split}
$$
Indeed in that notation $e=-a^2J\vartheta_y$, $v=\vartheta_\beta$, $e_y=a^2K(v/J)_\beta$, and $e_0=\partial_\beta Q(\vartheta_0)$. Equation (14) gives the last two lines. The affine increment of $\vartheta$ is $\pi$ in each $\beta$ period. Its mean slope can be subtracted when forming nonzero Fourier blocks.

The actual collar lower bound on $aC$ and the geometric $C^{2,\gamma}$ bound for any $\gamma<2/3$ in R413 imply
$$
 X=(V,T,J-1,Z-1)\ \in L^\infty_y C^{1/2}_\beta,\qquad
            |J-1|+|Z-1|\le C y.                               \tag{2}
$$
For the coordinate assertion, the flow and inverse angular maps are uniformly Lipschitz in angle. The exact spatial derivative $bG_\alpha$ of the flow field is $b\,aA/(aC)$ in material coordinates, hence uniformly $C^{1/2}$ in angle on this same collar. Integrating the scalar Jacobian equation along the flow gives the angular bound on $J$ and its reciprocal. Then $V=-p/(a^2 P)$ and $\vartheta_\beta=J/P$, with $P=aC>c$, give the remaining bounds. Only angular Hölder norms occur in (2). Formula (1) is valid weakly up to $y=0$ with the displayed flux: the factors have continuous traces there by R413 and tangential integration by parts passes to the boundary.

## Local Fourier estimates

Take real even smooth inhomogeneous dyadic Fourier blocks on the circle of length $T_*$. Let $\Delta_N$ denote a nonconstant block of frequency comparable to dyadic $N\ge1$, with a smooth compactly supported symbol away from zero. Its kernel, or the kernel of a slightly wider block, decays to arbitrary order off its diagonal after rescaling. This follows from repeated integration by parts on the real line and periodization. The low block is bounded in all uses below. Write $\widetilde\vartheta=\vartheta-\pi\beta/T_*$ and $w_N=\Delta_N\widetilde\vartheta$.

We give the two local estimates used in the argument. In the first, suppose the factors $f,g$ have uniform angular $C^\alpha$ bounds, $0<\alpha<1$, and on a wider arc and collar each has localized blocks bounded by $C N^{-s}$ in $L^2(dy\,d\beta)$, where $s\ge0$. Then on a smaller arc, with a smooth supported cutoff $\chi$,
$$
 \|\chi[\Delta_N(fg)-f\Delta_Ng-g\Delta_N f]\|_2
                                  \le C N^{-s-\alpha}.          \tag{2a}
$$
The same rule for a polynomial in a bounded vector of such factors gives the sum of its ordinary partial derivatives times their blocks, with a remainder of the same size. Here and below an angular cutoff or a loss to a smaller collar is allowed only inside the region on which the previous estimate holds.

For proof, first use periodic factors. In a low-high product $S_{k-3}f\, g_k$, the block $\Delta_N$ couples only to $2^k\asymp N$ (a fixed larger gap may be used for the chosen block supports). The commutator with $S_{k-3} f$ costs $C N^{-1}\|\partial_\beta S_{k-3} f\|_\infty\|g_k\|_2\le C N^{-\alpha}\|g_k\|_2$, by the first moment of the kernel. Replacing that low factor by $f$ costs the same. Interchange the factors for the high-low term. The remaining comparable-frequency products sum over $2^k\gtrsim N$ and cost at most $C\sum_{2^k\gtrsim N}2^{-k\alpha}2^{-ks}$. This proof uses the uniform norm in $y$ only on the Hölder factor and the integrated $L^2$ norm on the other factor. It gives the polynomial version by induction, including the $N^{-s}$ block bound for the products themselves.

For localization one can multiply all factors by a cutoff equal to one on a neighborhood of the desired smaller support. Multiplication by this cutoff preserves the preceding local $N^{-s}$ bounds as global block estimates for the extensions: the low cutoff times blocks of frequency $\asymp N$ uses only the wider arc, up to rapidly decaying kernel tails; its high blocks decay to every order. More explicitly $S_{k-3}\chi$ is $O(2^{-kM})$ off any fixed neighborhood of $\operatorname{supp}\chi$, for each $M$, and the analogous estimates hold for its derivatives. Where a smaller cutoff equals one, the original and extended block formulas differ by $O(N^{-M})$ from the separated supports. This applies also to the local estimates below.

The second estimate is one-dimensional on the boundary. On a larger arc suppose a Lipschitz $\vartheta_0$ has local blocks bounded in $L^2_\beta$ by $C N^{-u}$ with $u>0$. If $Q$ is smooth on the corresponding material arc, $m=Q'(\vartheta_0)$ has the same local bounds and is Lipschitz there. Indeed for a localized lift and a smooth extension $F$ of $Q'$ telescope $F(S_k\vartheta_0)$ in $k$. Each difference is a block of $\vartheta_0$ times a bounded factor whose derivatives of order $r$ are $O_r(2^{kr})$, by the integral mean-value formula and the low-pass derivative bounds. Its frequency-$N$ projection is bounded by $C_r\min(1,(2^k/N)^r)\|\Delta_{2^k}\vartheta_0\|_2$, with harmless neighboring blocks. Take $r>u$ and sum; the lowest piece is smooth. A compactly supported extension of the lift and of $F$ suffices on any smaller arc. Then
$$
 \|\chi[\Delta_N(m\vartheta_0')-m\,\partial_\beta w_N(0)]\|_{L^2_\beta}
                                              \le C N^{-u}.     \tag{2b}
$$
In fact low $m$ with frequency-$N$ derivative of $\vartheta_0$ costs $N^{-1}\|m'\|_\infty\,C N^{1-u}$ by the commutator. High $m$ with a low derivative costs $C N^{-u}\|\vartheta_0'\|_\infty$. The comparable high-high tail is summable since $u>0$, using the $2^{-ku}$ bound on $m_k$ and the uniform bound on the derivative blocks. The omitted high part of $m$ multiplying $\partial_\beta w_N$ is bounded in $L^2_\beta$ by $C N^{-u}\|\vartheta_0'\|_\infty$. The constant mean slope contributes at most this same bound. These estimates prove (2b), including localization. None of them requires $m$ to be nonzero.

## The gain on a smaller arc and collar

Let $U$ be a relatively compact mass-coordinate arc in $\vartheta_0^{-1}(I)$. Say that the angular block bounds of order $s$ are available on a collar over $U$ when the local $L^2(dy\,d\beta)$ bounds on $X$ are $C N^{-s}$. Order zero is immediate from (2). Starting from an order $s$ on a wider arc of positive collar width, we prove order $s+1/4$ on any compactly contained smaller arc, on a possibly shorter collar. Each use of cutoffs can be made on one of finitely many nested intermediate arcs and strips.

First the available order $s$ gives, locally,
$$
 \|w_N\|_{L^2(dy\,d\beta)}\le C N^{-s-2/3},\qquad
 \|w_N(0)\|_{L^2_\beta}\le C N^{-s-1/3}.                      \tag{3}
$$
Indeed $(w_N)_y=\Delta_N V$ and $\sqrt K (w_N)_\beta=\Delta_N T$. Inverting $\partial_\beta$ on a slightly wider frequency annulus costs $C/N$ in convolution norm. With nested cutoffs and the separated-support kernel bounds this gives $\|\sqrt y\, w_N\|_2\le C N^{-s-1}$ and $\|(w_N)_y\|_2\le C N^{-s}$. For $l=N^{-2/3}$ the part $y>l$ gives $\|w_N\|_2\le C N^{-s-2/3}$. On $0<y<l$, integrate the first derivative from an averaged point in $[l,2l]$. This bounds the near $L^2$ norm by $C\|w_N\|_{L^2([l,2l])}+C l\|(w_N)_y\|_2$ and the trace by $C l^{-1/2}\|w_N\|_{L^2([l,2l])}+C l^{1/2}\|(w_N)_y\|_2$. This proves (3); finitely many frequencies with $2l$ larger than the collar width are harmless. In particular (2b) is available with $u=s+1/3$.

Let $\eta(y)$ be smooth, nonnegative, nonincreasing, equal to one near zero and supported in $[0,Y)$, with $Y$ smaller than the prior collar width; take $\chi$ a smooth angular cutoff supported on an intermediate arc and equal to one on the desired smaller arc. All $L^2$ norms below are on this strip, with angular Lebesgue measure. Put
$$
 \begin{split}
 E_N&=\|\eta\chi(w_N)_y\|_2+
                   \|\eta\chi\sqrt K(w_N)_\beta\|_2,\\
 L_N&=\|\eta\chi\Delta_NJ\|_2+\|\eta\chi\Delta_NZ\|_2.
 \end{split}
$$
Both quantities are finite for each $N$ on the actual disk. At the root $\Delta_N J=\Delta_N Z=0$. Applying (2a) to the two polynomial ordinary differential equations in (1), and integrating in $y$, gives
$$
              L_N\le C Y(E_N+L_N)+C_s Y N^{-s-\alpha},
                    \qquad \alpha=\tfrac12.                   \tag{4}
$$
For this estimate write the projected right side as bounded coefficients times the four blocks of $X$, plus its local remainder. Since $\eta(y)\le\eta(t)$ for $t\le y$, the Volterra integral from $0$ to $y$ has $L^2_y$ operator norm at most $Y$ after placing $\eta$ on its integrand. The angular multiplication by $\chi$ commutes with that integral. This is an integrated estimate, with no supremum in $y$ on its left. Choose $Y$ small enough to absorb the term $CYL_N$.

The principal fluxes in (1) have the constant-in-angle parts $(w_N)_y,\sqrt K(w_N)_\beta$ and the errors
$$
 D_1=\Delta_N((J-1)V),\qquad D_2=\Delta_N((Z-1)T).
$$
By (2), (2a) and (4),
$$
           \|\eta\chi D_1\|_2+\|\eta\chi D_2\|_2
                       \le C Y E_N+C_s N^{-s-\alpha}.          \tag{5}
$$
For example the two principal product terms of $D_1$ are $(J-1)\Delta_NV$ and $V\Delta_NJ$. The first has coefficient $O(Y)$, and the second is covered by (4). The same argument uses $Z-1$ for $D_2$.

Test the projected divergence equation (1) by $\eta^2\chi^2 w_N$. Integration by parts gives an interior leading term comparable below to $E_N^2$, since $a$ is bounded away from zero. The errors paired with differentiated $w_N$ cost at most $C E_N(C YE_N+C_s N^{-s-\alpha})$. Where a derivative hits either cutoff, its factor of $w_N$ has $L^2$ norm at most $C_{s,\eta,\chi}N^{-s-2/3}$ by (3), and the other factor is controlled by $C(E_N+\|\eta\chi(D_1,D_2)\|_2)$. In the angular term a factor $\sqrt K$ goes on the cutoff derivative and is bounded. In particular the artificial top of the strip costs only the known norm of $w_N$ on the larger strip. No high derivative in the mass label on the top boundary is used.

The bottom boundary term is $\int\chi^2 w_N(0)\Delta_N(m\vartheta_0')\,d\beta$. Its leading part is
$$
 \int \chi^2 m w_N(0)\partial_\beta w_N(0)\,d\beta
          =-\tfrac12\int(\chi^2m)'w_N(0)^2\,d\beta .
$$
It is $O(N^{-2s-2/3})$ by (3). Its remainder has the same bound by (2b) and (3), using a wider cutoff for the commutator. All angular blocks are smooth in angle at each $N$. Radial integration is justified first away from zero by the divergence equation in distributions and bounded radial derivative of $w_N$, and then by the continuous bottom flux and trace in (1). Equivalently use a smooth radial cutoff tending to the bottom. Thus the energy test does not assume the desired higher regularity.

After decreasing $Y$ to absorb the $C Y E_N^2$ term, Cauchy's inequality gives
$$
                    E_N\le C_s N^{-s-1/3}.
$$
Constants on the terms of lower angular order can depend on both cutoffs and on the prior strip. The coefficient of $Y E_N^2$ uses only the bounded principal coefficients in (1), (4), (5) and ellipticity of $a^2$; cutoff derivatives occur only in previously bounded terms. Returning to (4) gives the same bound for $L_N$. This proves the asserted gain of $1/4$ on the substrip where $\eta\chi=1$; the displayed estimate actually gives $1/3$ there.

For any prescribed finite order iterate this argument on finitely many nested neighborhoods of a given compact subarc. Each iteration leaves a positive collar width and gives the trace bound (3) for the next order. Thus $\vartheta_0$ belongs locally in angle to $B^u_{2,\infty}$ for every finite $u$. By the dyadic Bernstein inequality $\|\partial_\beta^k f_N\|_\infty\le C_k N^{k+1/2}\|f_N\|_2$, the localized derivatives of each finite order converge uniformly on a smaller arc. It follows that $\vartheta_0$ is smooth there. Finally R413 gives $\vartheta_0'=1/(a_* C[Q]\circ\vartheta_0)$ with strictly positive bounded derivative. Inversion of this smooth coordinate map proves the asserted material tangential smoothness of $C[Q]$. The prescribed mixed row, the rank-one Gauss relation and the angular Darboux frame equation then prove the last boundary claim.

For a finite-order uniform version, fix a compact subarc $I'\Subset I$ and an integer $k\ge0$. A common $C^{k+6}(I)$ bound on the primitives in a common R399 box, together with a common global $C^{1,1}$ bound, gives a common $C^k(I')$ bound on the returned circular rows. To see the derivative count, stop at $s=k+3/2$, attained with quarter steps, and use (3) once more. The resulting angular trace exponent $u=k+11/6$ exceeds $k+1+1/2$, as needed to bound $k+1$ derivatives of $\vartheta_0$ by Bernstein and summation. In the composition argument one may take $r=k+3$ throughout, using at most $r+1$ derivatives of $F=Q'$ in its telescoping factors. Local smooth extensions, on smaller arcs if necessary, require only these finite bounds. The preimage distance between nested material arcs is uniformly bounded below in terms of their material separation because $\alpha_0'=a_* C[Q]$ is uniformly positive. R413 supplies the common geometric bounds, range of periods and initial collar. The finitely many cutoff widths and successive strip heights can therefore be chosen uniformly. This finite estimate also applies to a single primitive with that finite regularity on $I$.

## One-sided jets and dependence on smooth-arc inputs

On a compact subarc, for each finite $r$ choose the order $s>r+2$ in the block argument. Summing the geometric series for the localized blocks gives $V,T,J,Z\in L^2_y H^{r+1}_\beta$ on a smaller strip. The right sides of the two ordinary differential equations in (1) lie in $L^2_y H^r_\beta$. This is the product bound obtained by the same low-high splitting, placing one high factor in $L^2_y H^r_\beta$ and the others in their uniform sup norms; alternatively use the spare angular order in the blocks. Equation (1) also gives $(a^2 JV)_y=-a^2\sqrt K\,\partial_\beta(ZT)\in L^2_y H^r_\beta$. Thus, after localizing, $J,Z,a^2JV$ are $H^1$ in $y$ with values in $H^r_\beta$, and extend continuously in that space to the boundary. Since $a,J$ are bounded away from zero, this gives the same continuous extension for $V$ (use $r\ge1$, when $H^r$ is an algebra). The unscaled derivative $\vartheta_\beta$ follows from $\vartheta_\beta(y)=\vartheta'_0+\int_0^y V_\beta(t)\,dt$ with one more available angular order.

For radial differentiation write the system with smooth radial coefficients,
$$
 \vartheta_y=V,\qquad
 J_y=b a^2(JV^2+K\vartheta_\beta^2/J),\qquad
 V_y=-(2b+J_y/J)V-\frac KJ\,\partial_\beta(\vartheta_\beta/J).
$$
There is no division by $K$ at the endpoint. Successive radial derivatives therefore exist and are continuous up to the rim with any prescribed finite number of tangential derivatives, by induction from the preceding estimates with sufficiently many angular orders. For each finite jet a smaller positive strip is sufficient. Inverting the angular coordinate, using its positive derivative, gives smooth one-sided jets of $P=J/\vartheta_\beta$ and $p=-a^2JV/\vartheta_\beta$ in the original material chart. Hence $C=P/a$, $B=p/a^2$, and $A=(K+B^2)/C$ have the same property. The material Gauss–Weingarten equations give the claimed positive immersion jets. The positive material immersion is smooth at all its interior points, so each of these one-sided derivative extensions is the extension of its actual interior derivative.

For a quantitative form of continuity on smooth arcs, take $I'\Subset I$, integers $0\le k<l$, and two primitives with common global box and $C^{1,1}$ bounds and a common $C^{l+6}(I)$ bound. Write $g=C[Q_1]-C[Q_2]$, $\Delta=\operatorname{osc}(Q_1-Q_2)$. The finite estimate above gives a uniform $C^l$ bound on $g$ on an intermediate arc. Use a compactly supported smooth unit-mass kernel with moments of orders $1,\ldots,l-1$ zero, constructed for example by adding suitable derivatives of a unit-mass bump in increasing order. At scale $d$ inside the intermediate arc the mollification error on the $j$th derivative, $0\le j\le k$, is $O(d^{l-j})$ by Taylor's formula. The actual R414 estimates on the **original** angular circle give $|\langle g\rangle|\le328\Delta$ and $\|(-\partial_\theta^2)^{-1}(g-\langle g\rangle)\|_\infty\le121\Delta$. Therefore the mollified $j$th derivative costs at most $C\Delta d^{-j-2}$ plus the mean for $j=0$. Taking $d=\Delta^{1/(l+2)}$ for small positive $\Delta$, with a fixed admissible scale for the rest, yields
$$
 \|C[Q_1]-C[Q_2]\|_{C^k(I')}
     \le C\,\Delta^{(l-k)/(l+2)} .
$$
At $\Delta=0$ the operators of R399 agree by uniqueness. This proves local $C^\infty$ continuity on sets with uniformly bounded smooth-arc seminorms, with every exponent strictly below one available for each prescribed finite output order by taking $l$ large. It uses the [weak transfer bound of R414](R414-interior-energy-transfer-of-the-full-weak-circular-response.md) without differentiating the nonlinear response map.
