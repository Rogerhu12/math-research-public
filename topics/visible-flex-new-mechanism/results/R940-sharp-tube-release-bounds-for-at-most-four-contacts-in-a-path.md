# Sharp tube release bounds for at most four contacts in a path

**Proved.** Use the position and strain price $m$ from [the free-endpoint theorem](./R940-the-exact-free-endpoint-price-for-releasing-a-tube-is-a-scalar-problem-on-paths-and-cycles.md). Thus $m$ is the infimum of $\max(\|V\|_\infty,r\|E(V)\|_\infty)$ at unit rate of tube increase, unchanged if we also require arbitrarily small tangential velocity and arbitrarily small finite $L^p$ costs. On [one fixed analytic middle](./R940-a-single-analytic-middle-bounds-every-contact-path-by-four-arcs.md) every nonempty component is a path of at most four arcs, and at most three outside countably many radii. Let $0<d<\pi$ bound the central angle of every arc of the given pose and put $W=\sec(d/2)-1$.

If a path has at most $j$ arcs, $1\le j\le4$, its contribution to the scalar price is at most $M_j(d)$, the exact value for $j$ equal arcs of angle $d$. These numbers satisfy
$$
                M_j(d)< \min\{j,\gamma_j W\},
          \qquad \lim_{d\downarrow0}\frac{M_j(d)}W=\gamma_j,\qquad
                       \lim_{d\uparrow\pi}M_j(d)=j ,                           \tag{1}
$$
where
$$
 \gamma_1=\tfrac12,\quad
 \gamma_2=8(1-1/\sqrt2)^2,\quad
 \gamma_3=25/32,\quad
 \gamma_4=2\left(2+\sqrt2-\sqrt{(2+\sqrt2)^2-4}\right)^2<.837507 .
$$
Consequently even the four-arc bound gives $m<4$ and a uniform factor improvement on $W$. Sharpness here concerns the scalar path problem without additional geometric constraints. It is not an assertion that paths with the extremal data occur on a particular embedded sphere.

The first value is $M_1(d)=\tan^2(d/4)$. The next three are the **smallest positive roots** $m$ of the following respective equations:
$$
\begin{aligned}
  1&=(1-m)\cos d+2\sqrt m\sin d,\\
  2&=(1-m)\cos d+2\sqrt m\sin d+(1+m)\cos(d/2),\\
  2&=(2-m)\cos d+(2\sqrt m+\sqrt{m(m+2)})\sin d.
\end{aligned}                                                                \tag{2}
$$

## Convert an edge to a sum of two angles

For a trial price $m\ge0$ set
$$
          B=1+m,\qquad \phi(q)=\arccos((1+q)/B),\qquad -m\le q\le m .
$$
If the two endpoint variables on an edge are $q_i,q_{i+1}$ and the sign is $\sigma$, the [free-endpoint comparison](./R940-the-exact-free-endpoint-price-for-releasing-a-tube-is-a-scalar-problem-on-paths-and-cycles.md) is exactly
$$
                           \ell\le\phi(\sigma q_i)+\phi(\sigma q_{i+1}).          \tag{3}
$$
Indeed divide the sine interpolant of $1+\sigma q$ by $B$ and denote its endpoint values by $\cos\alpha,\cos\beta$. We require it to be at most one. If $\alpha\ge\ell$, the function $\cos(\ell-t)$ majorizes the interpolant by endpoint comparison and positivity of the two sine weights. For $0\le\alpha<\ell$, compare with $\cos(t-\alpha)$, which has the same initial value. If $\beta\ge\ell-\alpha$ this is a majorant. If $\beta<\ell-\alpha$, the interpolant exceeds one at $t=\alpha$ for $\alpha>0$ and has positive initial derivative for $\alpha=0$. This proves (3), including when a signed endpoint value of $1+\sigma q$ is negative.

Thus increasing edge lengths only tightens the problem. A shorter path can be viewed as a prefix of a longer alternating path and one can reverse all vertex signs. Taking independent vertex lists on the components gives the claimed bound for an entire graph even with countably many components.

## Equal arcs

Start with sign $+$ and number vertices from zero. The feasible endpoint sets at a fixed price are convex by the original linear interpolation inequalities. Reversing the vertex list and multiplying it by $(-1)^{j-1}$ preserves feasibility. Average with this image and choose the free ends as favorably as possible. The lists to consider are
$$
   (-m,-m),\qquad (-m,0,m),\qquad (-m,x,x,-m),\qquad (-m,x,0,-x,m) .
$$
Write $p=\phi(-m)$ and $q=\phi(0)$. The four maximum feasible common angles, capped at $\pi$ if larger, are
$$
\begin{aligned}
 D_1(m)&=2p,\qquad D_2(m)=p+q,\\
 D_3(m)&=\max_{|x|\le m}\min\{p+\phi(x),\,2\phi(-x)\},\\
 D_4(m)&=\max_{|x|\le m}\min\{p+\phi(x),\,q+\phi(-x)\}.
\end{aligned}                                                                \tag{4}
$$
In the last two cases the decreasing and increasing entries agree at a unique $x\in(0,m)$ for $m>0$, since $p>q>0$. The uncapped functions are continuous and strictly increasing: increasing $m$ strictly increases each angle of an optimal list except possibly those with negative $1+\sigma q_i$, so one must account for the changing endpoints. To do this keep the **fractions** $q_i/m$ fixed. For every fraction $s<1$ the ratio $(1+ms)/(1+m)$ decreases strictly. In the displayed optimal lists all per-edge signed fractions are strictly less than one. This proves strict increase.

At $m=j$ the uncapped value is $\pi$. In the last two cases use $x=1$ for $j=3$ and $x=2$ for $j=4$ in (4); in the first cases this follows from the explicit angles. Since $D_j(0)=0$, there is exactly one solution $D_j(m)=d$, strictly below $j$. This proves the large-angle limits.

Taking cosines of the individual angle relations gives (2). For example for four arcs
$$
     1+x=B\cos(d-p),\qquad 1-x=B\cos(d-q).
$$
Add these and use $B\sin p=2\sqrt m$, $B\sin q=\sqrt{m(m+2)}$. The three-arc equality instead uses $1-x=B\cos(d/2)$. For two arcs the equation is $1=B\cos(d-p)$. To see that no smaller root was introduced, take a smaller trial price so that the uncapped $D_j(m)<d$. For $j=3,4$ use the optimal balancing $x$ at this price. We have $0\le D_j(m)-p<d-p<\pi$, and in the fourth case likewise for $q$. Replacing $D_j(m)$ by $d$ strictly decreases the cosine sums. The same argument works for two arcs. This proves the root prescription.

## The uniform factors

For $m=\gamma W$, $x=\delta W$, set
$$
         t=\sqrt{\frac{W}{2(1+W)}},\qquad
           \phi(s W)=2\arcsin\left(\sqrt{\gamma-s}
                             \sqrt{\frac{1+W}{1+\gamma W}}\,t\right),
                 \qquad d=4\arcsin t .
$$
Choose $\gamma=\gamma_j$ and $\delta=1-\gamma_3$ for three arcs, $\delta=4-4\sqrt{\gamma_4}$ for four arcs. In both cases $0<\delta<\gamma$. In each row of (4) and on each edge, the two corresponding square roots $\sqrt{\gamma-s}$ sum to two. Explicitly, for two arcs this is $\sqrt{2\gamma}+\sqrt\gamma=2$; for three arcs $\sqrt{2\gamma}+\sqrt{\gamma-\delta}=2$ and $\sqrt{\gamma+\delta}=1$; for four arcs $\sqrt{2\gamma}+\sqrt{\gamma-\delta}=2$ and $\sqrt{\gamma+\delta}+\sqrt\gamma=2$. For one arc both roots equal one. Since $\gamma<1$ the factor multiplying these roots is strictly greater than $t$. Convexity of arcsine on $[0,1]$ gives strict feasibility on every edge. By continuity a smaller price suffices, proving the strict factor bounds.

Finally as $d$ tends to zero the bounded ratios $m/W$ and $x/W$ of the optimal lists have subsequential limits. Dividing the equality relations in (4) by $2t$ gives exactly the square-root equations just displayed because $\arcsin z/z\to1$. They have the unique admissible solutions indicated above. In the four-arc equation the larger algebraic root is excluded by the already proved upper bound. This proves the remaining limits.
