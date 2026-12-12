# Nonlinear local solvability for finite tuples with a moving common tensor

**Proved.** Let $M$ be a closed oriented smooth surface, $X^*=(X_i^*)$ a finite tuple of smooth immersions in $\mathbb R^3$, $g^*$ a smooth symmetric form and
$$
       \mathcal F_i(X,g)=dX_i^t dX_i-g .
$$
Assume the [escape condition](./R940-escaping-shared-asymptotic-rays-give-a-global-inverse-modulo-smooth-stresses.md) at $X^*$ and no nonzero smooth simultaneous stress there. These hold on the [residual set of finite tuples](./R940-the-simultaneous-free-metric-derivative-is-onto-for-a-generic-finite-tuple-of-immersions.md). Given any fixed bound on the $H^{114}$ norm of smooth tensor data $y$, there exists $\eta>0$ such that
$$
     \|y-\mathcal F(X^*,g^*)\|_{H^{14}}<\eta
$$
implies an exact solution $\mathcal F(X,g)=y$ as close as prescribed to $(X^*,g^*)$ in $H^{14}$, with $\eta$ depending on the requested proximity. It is enough that $y\in H^{114}$. In particular this gives classical $C^2$ solutions, and one can retain open geometric conditions. The numbers 14 and 114 are convenient, with no effort to minimize them.

This is a nonlinear statement with loss of derivatives. It uses finite regularity and smoothing. For the broader method see Richard S. Hamilton, [*The inverse function theorem of Nash and Moser*, 1982](https://www.ams.org/journals/bull/1982-07-01/S0273-0979-1982-15004-2/S0273-0979-1982-15004-2.pdf), Part III. We give the estimates and iteration here. The size of $\eta$ depends on the **actual base tuple**, including its stress estimates. The conclusion applies to $y=0$ only if that tuple is sufficiently close to the common metric level in this norm. It makes no uniform assertion for refining time grids.

## A uniform graph inequality near the base

Use fixed background densities and inner products. Write $T_i$ as symmetric contravariant tensor densities and $b_i=dN_i\cdot dX_i$. Use the first order differential operator
$$
 P_X T=\left((\operatorname{div}_{g_i}T_i)_i,\ 
     ((1,\nabla)(b_i:T_i))_i,\ (1,\nabla)\sum_i T_i\right),
 \qquad g_i=dX_i^t dX_i .
$$
Here $(1,\nabla)z$ denotes the pair $(z,\nabla z)$ in the background connection. The density divergence has leading part $\partial_a T_i^{ab}$ independent of $X$. The graph norm is equivalent at a fixed smooth tuple to the adjoint graph norm of the escape proof. In particular a distributional $L^2$ kernel at $X^*$ is smooth. One can apply the regularizing identity in that proof directly with zero right side and zero distributional adjoint output, or approximate by smoothing the differential graph in charts.

Uniformly for smooth $X$ sufficiently close to $X^*$ in $C^8$, we have for smooth $T$
$$
 \|T\|_2\le C\|P_XT\|_2,\qquad
 \|T\|_2\le \epsilon\|P_XT\|_2+C_\epsilon\|T\|_{H^{-1}} .          \tag{1}
$$
In the second assertion the neighborhood may shrink for each fixed $\epsilon>0$. Only finitely many such choices will be used. A change in the leading coefficients cannot simply be treated as a small bounded operator on the base graph.

To prove (1), let $X_k\to X^*$ in $C^8$ and $T_k$ be bounded in $L^2$ with $P_{X_k}T_k$ bounded. For weakly null $T_k$ we claim strong convergence to zero. The microlocal localization off the shared sets in the escape proof still holds. Applied to $P_{X^*}$ the left multipliers have order $-1$ and $(P_{X^*}-P_{X_k})T_k\to0$ in $H^{-1}$.

Here are details for the one unbounded scalar operator in that proof. Fix the pose and suppress its index. Let $\Pi$ have order zero and symbol orthogonal projection onto $v\otimes v$ in the background frame. Then $(1-\Pi)T_k$ is bounded in $H^1$ by the common leading divergence equations. Indeed this symbol factors through the divergence symbol by a smooth multiplier of order $-1$, leaving an operator of order $-1$. Take the background $\Lambda$ of that proof. We have
$$
          \Lambda(b_k:\Pi T_k)=O_{L^2}(1),\qquad b_k=b(X_k).
$$
In a local frame apply a fixed order-zero operator with symbol $v\otimes v$ to this scalar density, with chart cutoffs understood. Its principal symbol on $T_k$ is $|\xi| b_k(v,v)\Pi$. Adding the complementary part acting on $(1-\Pi)T_k$ gives a scalar-principal operator
$$
                  Q_k=\sum_\alpha b_{k,\alpha}Q^\alpha
$$
with $Q^\alpha$ fixed scalar-principal order-one operators for the components of $b$ and the fixed chart cutoffs. Its $L^2$ output stays bounded. To see the uniformity, commute the multiplication by each $b_{k,\alpha}$ to the left through the fixed order-one product. The remaining order-zero symbol remainders for each fixed component are independent of $k$. Choose real principal symbols, and replace $Q_k$ by its selfadjoint part, which changes the output by a uniformly bounded operator.

For any fixed order-zero multiplier $B$ with scalar principal symbol as used in the escape proof, $[Q_k,B]\to[Q_*,B]$ in $L^2$ operator norm. The elementary commutations just used are bounded by a constant times the $C^6$ norm of a scalar multiplier: for a fixed order $r=0,1$ operator $D$, $[D,a]$ maps $H^{r-1}$ to $L^2$ with this bound. One verification in a cut-off chart is to expand $a$ into Fourier modes. Modulation by frequency $j$ shifts the symbol by $j$. The mean value estimate for the shifted difference and its derivatives in the base variables gives an $L^2$ bound after right multiplication by $\langle D_x\rangle^{1-r}$ of $C(1+|j|)^2$. For $r=0$ use the mean value estimate when $|\xi|>2|j|$ and the undifferenced bound otherwise. The $L^2$ estimate follows by summing the uniformly decaying Fourier coefficients in the base variables, using four base derivatives of the fixed symbol. The $C^6$ decay of the multiplier coefficients is summable with the indicated weight in dimension two. Smooth off-chart kernels obey the same bound. This also treats the adjoint correction. Thus the small multiplier at $X^*$ works on this sequence with bounded $\|Q_k T_k\|_2$ and unchanged limiting commutator. The conclusion $T_k\to0$ follows precisely as for a fixed tuple.

For the second inequality in (1), failure gives a normalized sequence with $\|P_{X_k}T_k\|\le1/\epsilon$ and $\|T_k\|_{H^{-1}}\to0$, impossible. For the first, failure gives a normalized sequence with $P_{X_k}T_k\to0$. A weak limit lies in the distributional kernel at $X^*$ and hence is zero. This too is impossible.

## Finite order inverse with separated low and high norms

For smooth $X$ nearby put $P=P_X$. We spell out the dependence on high derivatives needed below. Use a number $L\ge1$. Assume
$$
   \|X\|_{C^{j+3}}\le A L^{\max(j-1,0)}\quad(0\le j\le114)
$$
with a fixed $A$, and also a fixed bound on $\|X\|_{C^{17}}$. Then for $D\mathcal F(X,g)(W,H)=f$ there is a linear solution with
$$
 \|(W,H)\|_{H^{13}}\le C\|f\|_{H^{14}},\qquad
 \|(W,H)\|_{H^{113}}\le C' L^{114}                              \tag{2}
$$
where the second estimate assumes $\|f\|_{H^j}\le A L^j$ for $0\le j\le114$. Constants can depend on $A$ and the base, but not on $L$. The small $C^8$ neighborhood needed here depends only on the base, once bounds on low coefficients have been fixed.

To prove it, solve $P^*PT=f$ in the fixed identifications. First augment $P$ by the extra rows $\rho(1,\nabla)$, $0<\rho\le1$, and denote this by $P_\rho$. The augmented problem has a unique weak solution by coercivity and is elliptic of order two, so smooth data give a smooth solution. The $L^2$ bound on $T$ and $P_\rho T$ follows from (1), uniformly as $\rho\to0$. For $1\le j\le114$ we show by induction
$$
            \|T\|_{H^j}+\|P_\rho T\|_{H^j}\le C_j L^j .           \tag{3}
$$
The coefficients of $P_\rho$ and its adjoint, with $l$ derivatives, are bounded by $C_l L^{\max(l-1,0)}$. In local coordinates the first order coefficients use at most second derivatives of $X$ and the zeroth order ones at most third derivatives. The bounds follow by the ordinary product and chain rules, since the immersions have a uniform lower singular value.

Use a finite set of localized coordinate derivatives $D$ of order $j$ controlling the $H^j$ norm modulo lower orders, acting in fixed bundle frames with the same cutoffs on all components. The commutators with $P_\rho,P_\rho^*$ satisfy
$$
 \|[D,P_\rho]T\|_2\le C_j^0\|T\|_{H^j}+C_j^1 L^j,\qquad
 \|[D,P_\rho^*]P_\rho T\|_2\le C_j^0\|P_\rho T\|_{H^j}+C_j^1 L^j .
$$
A derivative hitting a leading coefficient once only uses the bounded low norm. If $l\ge2$ derivatives hit it, the remaining order is at most $j-l+1$, already controlled and carrying total exponent at most $(l-1)+(j-l+1)=j$. The constants $C_j^0$ multiplying the unknown highest norms need only the base neighborhood in $C^8$.

Let $U=\|T\|_{H^j}$ and $V=(\sum_D\|P_\rho DT\|_2^2)^{1/2}$. The commutator estimate implies $\|P_\rho T\|_{H^j}\le C(V+U)+C' L^j$. Pair $D(P_\rho^*P_\rho T)=Df$ with $DT$ and sum. Commuting the two factors as above gives
$$
         V^2\le C(UV+U^2)+C' L^j(U+V).
$$
Applying (1) to $DT$, with lower norms from the induction, gives $U\le\epsilon V+C_\epsilon' L^j$ after adjusting $\epsilon$. Choose it sufficiently small and absorb to prove (3). This uses only finitely many neighborhoods in (1), since the constants multiplying $U,V$ depend only on low coefficients. At orders through 14 apply the same argument with $L=1$, normalizing the datum by $\|f\|_{H^{14}}$ and using just the uniform $C^{17}$ bound. The $L^2$ term with $j=0$ and the zero datum are covered by coercivity.

Take a weak limit as $\rho\to0$. The extra terms vanish in the weak equation. The solution is unique in $H^1$ by (1) and testing the difference against itself. Finite Sobolev data follow by density. Thus $P^*(PT)=f$. In $P^*$ the divergence row gives the Lie derivative by lowering or raising the tangential index with $g_i$ and inserting the factor $-1/2$. The normal and common rows give a scalar times $b_i$ and a common symmetric form after at most one background derivative, with factors $1/2$ and $-1$ to match (1) of the escape result. Convert these unknowns to $W_i=dX_i V_i+w_i N_i$ and $H=h$. The same product estimates give (2). This argument uses the differential graph specifically to keep all high-order commutations local.

## Actual nonlinear corrections and convergence

Take $N_{l+1}=N_l^{3/2}$ with $N_0$ large. Start at the base pair and use $N=N_l$ in a step. Use spectral cutoffs $S_N$ for fixed background first order positive elliptic operators, retaining eigenvalues up to $N$. In these equivalent Sobolev scales the elementary estimates are
$$
 \|S_N z\|_{H^b}\le C N^{\max(0,b-a)}\|z\|_{H^a},\qquad
 \|(1-S_N)z\|_{H^a}\le C N^{a-b}\|z\|_{H^b}\quad(b\ge a).
$$
The current error is $e=y-\mathcal F(X,g)$. Maintain $\|e\|_{H^{14}}\le N^{-12}$. Solve the exact linearized equation at the current tuple with right side $e$ by (2), then add $(\Delta X,\Delta g)=S_N(W,H)$. The low estimate gives for all fixed $r$ used here
$$
   \|(\Delta X,\Delta g)\|_{H^r}\le C_r N^{\max(0,r-13)-12}.     \tag{4}
$$
The neighborhood and coefficient bounds used for this low estimate persist by summing (4) through $r=19$, since $H^{19}$ controls $C^{17}$ in dimension two. For example first fix bounds one above the base norms in $C^{17}$ and then take $N_0$ large enough to stay within those bounds and the required $C^8$ neighborhood.

At the start of a step put $L=N^{2/3}$. Except at the first step this is the previous cutoff. Summing (4) through the preceding steps with $r=j+5$ gives
$$
 \|(X,g)\|_{C^{j+3}}\le C_j L^{\max(0,j-1)}\qquad(0\le j\le114).
$$
Indeed each summand has exponent at most $\max(0,j-8)-12$. Negative powers are summable uniformly, positive powers are dominated by the last one, and in the zero exponent case $j=20$ the number of summands is bounded by a constant times $L$. For the first step use the smooth base bounds. By the product rule $\|e\|_{H^j}\le C_j L^j$ through order 114 using the given bound on $y$. These constants use (4) from the low estimate alone. Thus (2) gives $\|(W,H)\|_{H^{113}}\le C N^{76}$.

There are only two errors after the update. The old linearized operator applied to the discarded correction is bounded in $H^{14}$ by
$$
 C\|(1-S_N)(W,H)\|_{H^{15}}\le C N^{-98+76}=C N^{-22}.
$$
The exact remaining nonlinear term is $d(\Delta X_i)^t d(\Delta X_i)$ for each pose. Its $H^{14}$ norm is bounded by $C\|\Delta X_i\|_{H^{15}}^2\le C N^{-20}$ since $H^{14}$ is an algebra. For large $N_0$ the sum is at most $N^{-18}=N_{l+1}^{-12}$. Choose $\eta=N_0^{-12}$ after these choices. This closes the induction. The pairs converge even in $H^{19}$ by (4) and their limit has the prescribed errors. The requested proximity follows from the same summable series.

For the closed motion problem this removes the nonlinear derivative loss at a fixed finite tuple **provided** the initial data meet a sufficiently small high-norm bound relative to the inverse estimates. A small pointwise strain alone does not check that bound. Neither the radius of this open image nor the construction of one common tensor for infinitely many prescribed times is settled by this theorem.