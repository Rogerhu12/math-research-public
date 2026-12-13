# R3252. Simultaneous steps through the clocks and the later Cartesian correction

Use the fixed $X=F_0$ and $g_*$ of R2151. Keep $F,A,P,P_0$ from R3128. Allow $Q$ to be any continuous time mixture of $P$ and $P_0$. For a concrete later position take the R3220 Cartesian field $U$ on $[t_{12},t_{27}]$ with zero extension. Let $Y$ be any continuous time mixture of $P+U$ and $P_0+U$, independently of the mixture in $Q$.

The physical refinement now admits all simultaneous steps
$$
 Z=w_F F+w_A A+w_Q Q+w_Y Y,\qquad w_i\ge0,\quad \sum w_i=1 .
$$
The weights may depend continuously on time. The positions remain embeddings with reach $>.33066>D_0/10$, $\delta_{\rm mat}>.6636544$ and $\delta_E>.0653544$ in the original normalization. The estimate below compares the true whole-motion errors, in ppb.

## A common tube

For this geometric assertion one can enlarge the family. On the early time interval $[0,1/16]$ allow either fine position to have an independent signed combination of the 30 words of R3216 and the eight words of R3224. Require total absolute coefficient at most one per combination, continuity in time, zero coefficients at zero and off the early interval. The common position, differential and covariant Hessian bounds from R3216 remain valid, respectively $113,3565,929000$ in nanounits on $a=F^*e$, because the R3224 bounds are smaller and norms are subadditive. For these vertices the curvature comparison in R3216 gives a bound $3.023802$ on the early interval.

Thus with six vertices, counting the two unmodified and two modified fine positions separately, take $K=3.02423$ as common curvature bound. On $a$-unit directions denote by $\nu_i,B_i$ the norm bounds of the differential and covariant Hessian of the difference from $F$. We can take
$$
 \nu_i\le\epsilon=.0000155,\qquad
 (B_i)=(0,.128,.005,.005,.006,.006).
$$
Indeed the two unmodified fine positions have first derivative bound $.0000109$ for this difference. Use the remaining R3128 bounds before adding the extra fields. For nonnegative weights $p_i$ summing to one, R3128 bounds the new curvature by
$$
 K+\frac{K\epsilon^2}{(1-\epsilon)^2}
 +\frac{2\epsilon}{(1-\epsilon)^3}\sum_i p_i(1-p_i)(B_i+K\nu_i)
 <3.024232 .
$$
Use $p_i(1-p_i)\le1/4$ separately. The position difference from $F$ is below $3\cdot10^{-7}$. The normal chord is below $.000032$ by projecting a new normal onto the old tangent plane, with the orientation fixed by the differential homotopy. Thus the R3116 support loss at $.3308$ is still below $.11476$. The two offset maps give the claimed reach, since $1/3.024232>.33066$. The corrections vanish at the terminal time and the R3128 witnesses apply. All positions remain continuous in spatial $C^2$.

## Signed estimates on the same directions

For the metric comparison return to the specified R3220 field. Write $H_0,H_1,L$ for the R3184 prices including the native remainder, and let $u$ be a bound on $E(P+U)$ on the whole clock, including the unchanged part. For $u<10$ we may take $T=u+.000166$ as the bound on $E(Y)$ by R3104. Use the same whole-clock convention for every $E$.

At any fixed time and initial unit direction write $J(V,W)=10^9|d(V-W)|^2$ on that direction. R3128 and R3216 give
$$
 J(F,A)<.062,\quad J(F,Q)<.118,\quad J(A,Q)<.0172,\quad J(Q,Y)<.01177.
$$
For the last bound add the full $8.289\cdot10^{-14}$ interpolation difference to $1.00001\cdot3429\cdot10^{-9}$ before squaring. For $J(A,Q)$ retain also the sharper local $J_i$ from R3184. The triangle inequality gives $J(F,Y)<.205$ and $J(A,Y)<.0576$ by taking square roots.

For each ordered pair of vertices $V_i,V_j$ with $i<j$, the variance term on the contracting sign is $w_i w_j J(V_i,V_j)$. On the expanding sign the term is nonpositive. Charge each positive term only to the later vertex $j$. Its total cost, divided by $w_j$ when positive, is bounded by the largest cost to any preceding vertex since the preceding weights sum to at most one. In particular for the order $F,A,Q,Y$ the whole price satisfies
$$
 E(Z)\le\max_t\big\{
 w_F E(F)+w_A(2.530153+.062)+w_Q(H_1+.118)+w_Y(T+.205)\big\}.
$$
For the order $A,Q,Y$ on the face $w_F=0$ use the actual local contraction prices and the sharper $J_i$ at the $Q$ vertex. For the last edge use the common R2300 witness on $Q$, which is unchanged at knot 19. This gives
$$
\begin{aligned}
 E(A)-E(Z)&\ge\min_t\{w_Q(L-H_0)+w_Y(L-T-.0576)\}, && w_F=0,\\
 E(Q)-E(Z)&\ge\min_t w_Y(1.49281027626-T-.01177), && w_F=w_A=0 .
\end{aligned}
$$
No endpoint in one comparison has to use the same choice of the background mixture as the other endpoint. In particular the positive term on the final Cartesian edge does not have to be added to the variance of the entire first refinement.


## A fourth comparison on the true supremum

At the selected $Q$ put $H=Q+hU_c$ using the R3148 compact hat and its physical array $U_c$. This correction changes only the closed shoulder region over intervals 18 and 19. At their first boundary time $t_{18}=.012001338359569583$ the new position agrees with $P$. The [old 320-bit witness](https://github.com/Rogerhu12/math-research-public/actions/runs/48995238459/job/150698750186) there at
$$
 (x,q)=(.023134275446070218,.2610577919340639)
$$
gives $E(H)>1.48150946718$ ppb, by R3124. In particular the new strict upper comparison of R3184 still leaves a witness available for another step.

For the segment from $H$ to $Y$, R3148 supplies curvature below $3.02426$ on the modified shoulder and the old bounds elsewhere. The differential and Hessian of the added hat are bounded on $a$-unit vectors by $9.689\cdot10^{-8}$ and $2.036\cdot10^{-5}$, respectively. Thus on this segment the two vertices can use the same $\epsilon$ as above and $B_i=.006$ for each. The curvature comparison with $K=3.02426$ gives a bound below $3.024261$. With the same support estimates this proves reach $>.330655>D_0/10$. The endpoint witnesses remain unchanged.

On every $g_*$-unit direction the cost of interpolation is bounded by
$$
 J(H,Y)\le10^9\left(1.00001(3429+96.89)\,10^{-9}+8.289\cdot10^{-14}\right)^2
 <.01245.
$$
It uses the actual Cartesian arrays and remains valid for distinct choices of the fine background mixtures in $H$ and $Y$. R3236 on the fifteen intervals together with R3184 on the unchanged exterior gives $u=1.405964$ ppb and hence $T=1.406130$ ppb. For $0<s\le1$ let
$$
 \Delta_s(V,W)=E(V)-E((1-s)V+sW).
$$
All four comparisons in ppb now hold on the same marked sphere, with unrestricted physical time and direction,
$$
 \begin{aligned}
 \Delta_s(F,A)&>.027989s+.062s^2,\\
 \Delta_s(A,Q)&>.01749s+.00020s^2,\\
 \Delta_s(Q,H)&\ge .000169s,\\
 \Delta_s(H,Y)&>.06292s+.01245s^2 .
 \end{aligned}
$$
The first uses R3156, the second and third R3184. The fourth follows from the displayed witness and the variance bound $s(1-s)J(H,Y)$. This proves $E(F)>E(A)>E(Q)>E(H)>E(Y)$ for the **actual** maxima. The lower bound used at each starting vertex need not be at the next vertex's maximizing direction.

One can retain the actual background $F$ at all five stages by setting both mixtures to $P_0$. First use the even clock and then prolong its whole correction to the fine clock as in R3128. On the fine clock include the compact tensor field and then enlarge the space by the fourteen fields of R3220. The last step can set the previous compact coefficient to zero. The parameters, endpoint witnesses and common initial metric are preserved throughout. Each partial-step assertion compares to its own starting vertex. This proves a finite sequence of strict refinements, leaving convergence to the specified solver tolerance open.
