# The two prescribed normals force an overhang on the long sleeve

Take the new physical hard data in [the stationary wall](R938-a-stationary-wall-and-the-entire-Enneper-disk-at-radius-two-fifths.md). A closed candidate satisfying the revised reach bound contains the following two open normal balls as forbidden sets. The proof uses $\tau=13/50=0.26$, strictly below $D/10$ since the complete rim has $D\ge2R_b>2.6398$.

On the unchanged disk take the point at $(r,\phi)=(3/4,0)$. Its exact position and upward normal are
$$
 q=(39/64,0,9/16),\qquad n_q=(-24/25,0,7/25).
$$
At the marked rim point $p=(R_b,0,-11/10)$ the upward unit normal is $e_z$. Set $C=q-\tau n_q$ and $B=p+\tau e_z$. Thus $C_x=39/64+(24/25)\tau$, $C_z=9/16-(7/25)\tau>0.48$, $B_x=R_b$ and $B_z=-.84$. Both open balls of radius $\tau$ are disjoint from the surface.

Suppose that the moving cap, including the hard disk, is a single continuous height graph over the closed horizontal disk bounded by the outer rim. In particular its restriction to the ray $y=0$ has a single continuous height $f(x)$ for $39/64\le x\le R_b$. The same conclusion applies whenever the horizontal projection of the embedded closed cap is injective: its boundary projects homeomorphically to the stated circle, and its interior covers the bounded disk by degree one or by planar invariance of domain and the Jordan curve theorem.

In the slice $y=0$, for each $x$ in the open projection interval $(C_x-\tau,C_x+\tau)$, avoiding the open $C$-ball requires either $f(x)\ge C_z+\sqrt{\tau^2-(x-C_x)^2}$ or $f(x)\le C_z-\sqrt{\tau^2-(x-C_x)^2}$. Between these two closed branches there is a strictly positive gap. At $x=q_x$ the upper alternative holds since $q_z-C_z=7\tau/25>0$. The entire segment from $q_x$ to $x_*=109/100$ lies in the open interval: $|q_x-C_x|=24\tau/25<\tau$ and $0<x_*-C_x<.232<\tau$. Continuity therefore gives $f(x_*)\ge C_z$. Equally the segment from $R_b$ back to $x_*$ lies in $(R_b-\tau,R_b+\tau)$ since $|R_b-x_*|<.231$. At its rim end $f(R_b)=B_z-\tau$. Avoiding the open $B$-ball forces the lower branch throughout, hence $f(x_*)\le B_z$. This contradicts $C_z>B_z$.

This excludes every such graph regardless of its induced metric, angular labels or choice of graph height. At every phase the same two material markers can be rotated together with the hard disk in this axial family. The phase-zero contradiction already suffices. A viable moving cap must lose horizontal injectivity while retaining spatial embedding. The existing $45$ Cartesian perturbation columns can change that projection. The geometric obstruction concerns the graph candidates within this larger space.
