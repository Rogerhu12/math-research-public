# A common frame, a factor-nine slope gap and no tangential splitting at a pressure junction

**Proved.** In the setting of the [free Lipschitz arc theorem](./R940-a-free-Lipschitz-pressure-arc-is-analytic-and-advances-along-a-fixed-axis.md), suppose a point $o$ has a punctured neighborhood in which the position support is a finite disjoint union of nonempty free graph arcs ending at $o$. Each extends analytically to $o$. There is one orthogonal frame of **lines** $e_1,e_2$ in the tangent plane at $o$ for all the outgoing arcs, the respective limiting positive and negative pressure directions. Write the outgoing unit tangents as $c_i e_1+d_i e_2$ after orienting the frame arbitrarily. All $c_i d_i$ are nonzero. Within each open quadrant any two different outgoing branches satisfy
$$
                \max\left(\frac{c_i/d_i}{c_j/d_j},
                          \frac{c_j/d_j}{c_i/d_i}\right)\ge 9.       \tag{1}
$$
In particular no two branches leave with the same tangent. The assertion also holds for a junction with infinitely many arms if its finite force and moment balances and free incident germs are given. We prove the balances for the finite junction. The area load of the cited theorem has no mass on this local support.

## Equations up to the endpoint

Dilate to $r=1$. Work on each arc in outgoing arclength. Use $J,K,\mu,T,N,W,a,b$ from the arc proof and write $\zeta=J\cdot N$. Let $B_0$ be the symmetric trace-free tangent endomorphism with first column $(a,2b)/\mu$ in $(T,W)$. It squares to identity. The matrix $B$ in that proof has eigenlines those of $B_0$ since $B=(aI+\mu B_0)/2$. The two pressure directions are therefore the plus and minus eigenlines of $B_0$. We have
$$
    N'=-B_0 T,\quad J=\mu T+\zeta N,\quad K-x\times J=N\times(\mu B_0T).
$$
The length bound and the uniform positive lower density of that proof show that $x,N$ have limits at the finite endpoint and the analytic system there is nonsingular. Its solution extends past that point as an analytic germ; we claim membership of the old surface only on the original side.

Use $\nabla_s$ for ambient differentiation along the curve followed by tangential projection, also for the induced derivative of tangent endomorphisms. Differentiating the two conserved vectors gives
$$
       \nabla_s(\mu T)=\zeta B_0 T,\qquad
       \nabla_s(\mu B_0 T)=\zeta T .
$$
The second formula follows since $N'$ is parallel to $B_0T$ and $-T\times J=\zeta N\times T$. Hence $(\nabla_s B_0)T=0$. Being symmetric and trace free, this derivative is zero. Take local parallel eigenvectors $e_1,e_2$ and write $T=c e_1+d e_2$ with signed components. Since both pressure weights are positive and $B(W,W)=0$, neither vanishes even at the endpoint, by $|K\cdot J|>0$. In ambient space
$$
        e_1'=cN,\qquad e_2'=-dN,\qquad N'=-c e_1+d e_2,
        \qquad (c/d)'=2(c/d)\zeta/\mu.                               \tag{2}
$$

## The balances identify the same eigenlines

Use transitions of a translation or a rotation equal to the rigid field near $o$, then zero along each outgoing arc. The pressure functional at $o$ itself vanishes on rigid fields, even before excluding any atom. By the definitions of the two constants the contribution on each arc is minus the appropriate pairing with $J_i$ or $K_i$. The region contains no external load since it is supported on this union of arcs and a point and is absolutely continuous in area. Thus
$$
                      \sum_i J_i=0,\qquad\sum_i K_i=0.
$$
With $E_i=c_i e_{1,i}$, $D_i=d_i e_{2,i}$ at the endpoint, taking the tangent part of the first equation and the moment about $o$ of the second gives
$$
             \sum_i \mu_i E_i=0,\qquad\sum_i\mu_i D_i=0.
$$
For $P_i=x_i+N_i$ and $Q_j=x_j-N_j$ the opposite unit balls satisfy $|P_i(s)-Q_j(t)|\ge2$ by disjoint interiors. With $s=t$ small the squared distance minus four has quadratic coefficient $-8 D_i\cdot E_j$. Indeed $P_i'=2D_i$, $Q_j'=2E_j$ at the junction and the pure quadratic terms cancel against the normal accelerations from (2). Thus $D_i\cdot E_j\le0$ for all $i,j$. The positive balances force equality throughout. This gives the common frame of lines.

## Opposing centers on different arcs

Take any two branches in the same quadrant and orient the frame so both components are positive on both. Translate $o$ to zero. Parametrize $P_i$ by $u=\int_0^s d_i\,ds$ and $Q_j$ by $v=\int_0^t c_j\,dt$. Let $p=(c_i/d_i)(0)$, $q=(d_j/c_j)(0)$, and use dots for the derivatives of these ratios in $u,v$ respectively at zero. At the endpoint the expansions of the centers have the following terms; the fifth-order tangential terms do not contribute to squared distance through degree five:
$$
\begin{aligned}
 P_i(u)&=N+2u e_2-u^2N+\tfrac13 u^3(p e_1-e_2)
       +\tfrac1{12}u^4((1+p^2)N+\dot p e_1)
       +\tfrac1{20}p\dot p u^5N+O_T(u^5)+O(u^6),\\
 Q_j(v)&=-N+2v e_1+v^2N+\tfrac13 v^3(q e_2-e_1)
       +\tfrac1{12}v^4(-(1+q^2)N+\dot q e_2)
       -\tfrac1{20}q\dot q v^5N+O_T(v^5)+O(v^6).
\end{aligned}
$$
Here $O_T$ is tangent at $o$. For instance $P_u=2e_2$, $P_{uu}=-2N$, $N_u=e_2-p(u)e_1$, $(e_1)_u=p(u)N$. Hence the fourth derivative is $2(1+p(u)^2)N+2p'(u)e_1$ and the fifth derivative has normal coefficient $6p\dot p$. The other expansion follows by exchanging the principal directions and reversing the normal.

The quartic term of $|P_i-Q_j|^2-4$ is
$$
          \tfrac13\left((p u^2-2uv+q v^2)^2+2(1-pq)u^2v^2\right).
$$
It must be nonnegative on the positive quadrant. Use $u/v=\sqrt{q/p}$ and divide by $u^2v^2$. This gives $2(\sqrt{pq}-1)(\sqrt{pq}-3)/3\ge0$. Ordering the branches so that $pq\ge1$ proves the gap apart from equality of slopes.

In that remaining case use $v=pu$, where the quartic vanishes. The degree-five term before substitution is
$$
        (p\dot p u^5+q\dot q v^5)/5
               -(\dot p u^4v+\dot q uv^4)/3 .
$$
After substitution it is $-2p(\dot p+p^3\dot q)u^5/15$. By the change of variable along branch $j$, $-p^3\dot q$ is its own derivative of $c_j/d_j$ in the parameter $\int d_j\,dt$. Hence the derivative on branch $i$ is no greater than that on $j$. Reversing roles gives equality. By (2) both initial ratios $\zeta/\mu$ agree. The normalized constants $J/\mu(0),K/\mu(0)$ are now identical by the initial frame and tangent formulas. Multiplying both constants by the same positive number leaves the differential equation of the arc proof unchanged. Uniqueness with the same initial $x,N$ forces identical outgoing germs, contrary to the disjointness assumption.

For example, if on every branch both pressure fractions are strictly between $1/10$ and $9/10$, each quadrant contains at most one outgoing branch since the fractions are $c^2,d^2$. The proof does not exclude all possible junctions.
