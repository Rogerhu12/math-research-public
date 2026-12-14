# R4047. A complete material packet on arc 36

Use R3524 on 36, with the original R3524 initial surface. The following packet has a single material phase throughout the arc and meets the field requirements of R3995 with $B=0$ and the small adjustment of the differential limit below. It has zero values at the two endpoint clocks and may be extended by zero in time. This does not bound the metric or the signed curvature test.

## Definition

Use $X$ of R3995. Take arrays `z,pair` from [16721342771](https://github.com/Rogerhu12/math-research-public/actions/runs/49219769663/artifacts/16721342771), and `C` from [the extraction](https://github.com/Rogerhu12/math-research-public/actions/runs/49223695109). Use these binary64 values as real numbers. Write $u\in[0,1]$ for local time on the arc. Use consecutive intervals of `pair`, and interpret each row of `z`, padded at both ends by zero, as values at endpoints and midpoints in increasing order, with quadratic interpolation on each interval.

For the slow part take the consecutive blocks of $192(97,95,97)$ rows for $V^x,V^q,h$, angular index fastest, in units of $10^{-9}$. Use uniform cubic splines in radius with $193$ cells on $[0,.988X]$ and uniform quintic splines on $96$ cells of $[0,\pi/2]$ in angle. Extend knots uniformly. On cell $i$ use indices $i-1,\ldots,i+2$ in radius, $i-2,\ldots,i+3$ in angle, with cells numbered from zero. The stored radial controls have indices zero to 191. Impose zero at radial index zero for $V^x$, use zero for indices above 191, and reflect negative indices with $V^x$ odd. The stored angular controls have indices 0 through 96, except 1 through 95 for $V^q$. Use zero for the two missing controls. Reflect about both ends, with $V^q$ odd. All other reflections are even.

For the fast part use `C` as the tensor coefficient array of splines of degree five in each variable. Use the uniform divisions $1280,448$ of $[0,X]$ and $[0,\pi/2]$, respectively, omitting the first and last two interior knots in each and taking multiplicity six at both ends. Denote the ten components by $(\varphi,A,S_1,S_2,C_1,C_2)$ with the final four entries two-vectors. With $n=21000,\ \theta=n\varphi,\ r=27u^2(1-u)/4$, add
$$
 h_f=g\,r A\cos\theta/n,\qquad
 V_f=g\,r(S_1\sin\theta+C_1\cos\theta)/n^2+
 g\,r^2(S_2\sin(2\theta)+C_2\cos(2\theta))/n.
$$
Here $g$ is the product of the cutoffs on $(.003,2.672)$ in radius and $(.001,\pi/2-.001)$ in angle. Use widths $.009,.007$ respectively with $10s^3-15s^4+6s^5$ at normalized distance $s$ from either end, extended by zero outside and one on the plateau. Extend fields by the same parities across mirrors and zero beyond radial support. The three vanishing outer slow controls ensure spatial $C^2$ at the join. The combined fields are continuous in time into spatial $C^2$.

## Bounds

On the whole arc and material shoulder the bounds in orders zero, one and two are

| Field | Value | Differential | Hessian |
|---|---:|---:|---:|
| $h$ | $2.955\cdot10^{-9}$ | $.00005626$ | $2.396$ |
| $V$ | $1.764\cdot10^{-10}$ | $1.530\cdot10^{-8}$ | $.000332$ |

The differential bound for $h$ exceeds the literal threshold in R3995. In this case $A=A_1$ and $|dA_1|\le8|V|+3|dV|<6.2\cdot10^{-8}$, with $|D^2A_1|<.00121$. Hence $10|dh|+|D^2 A_1|<.01055$ and
$$
 16r+|dA_1|+|dh|+10|h|+400r^2<.0000571,\qquad r=1.5\cdot10^{-9}.
$$
These keep the projection cost and differential comparison of R3951 unchanged. In particular $|D(dF-h\,dN)|<20$ still holds, so R3995's argument and prices apply with this bound on $dh$ for these fields. This concerns the pointwise test with the original reference. Joint averaging would act also at time zero as in R3951.

Use Bernstein extraction on each spatial rectangle. The local matrices are exact rational by the spline recurrence since knot ratios use only integers, then rounded once. For slow time interpolation the middle Bernstein control is twice the middle value less half the sum of the end values. Bound derivatives via forward differences of extracted controls with falling degree factors and inverse widths. Take absolute maxima for each component and derivative separately, then Euclidean norms counting mixed derivatives twice. For each fast amplitude pair use the joint norm over sine and cosine, after multiplying by $g$ by the product rule. Cutoff derivative bounds are $1.876,5.775$ in normalized coordinates. If the resulting amplitude bounds are $F,D,S$ and the phase derivatives have bounds $P,Q$ including the harmonic multiplier, use
$$
 F,\quad D+PF,\quad S+2PD+(Q+P^2)F
$$
since sine and cosine together have unit length. Use $0\le r\le1$. Take maxima on all overlapping rectangles when adding the three terms.

On each component allow $2\cdot10^{-12}$ times the maximum absolute input plus $10^{-200}$ before differences. For the temporal component this maximum may be taken over the computed Bernstein controls, including the two ends of each interval. These control magnitudes dominate, up to a factor two, the absolute stored midpoint values by the inversion formula. The conversion takes fewer than ten operations and the spatial product uses two nonnegative row-stochastic contractions of length at most six. This covers the temporal conversion and extraction including rounding the matrices. For total order $j$ multiply the allowance by $2^j$ in the difference, then apply degree and width factors. Uniform grid widths here are all greater than $.002$, and the coordinates used to find intersections differ by less than $10^{-14}$ from exact ones, covered by the $10^{-12}$ overlap tolerance. The relative enlargement $10^{-9}$ in the derivative tables covers the width subtraction and norm arithmetic. Subsequent positive arithmetic needs less than $10^{-10}$ relative allowance on the reported maxima, included above.

SHA-256 of the two NPZ files in order

    515b9ce16f7d09588e5df3f4a53db1c85d21042938e8fe3bd21f37884989f9bb
    dc9231ae379aa98ac50a81d70105da048fcffa6a18ad90b3cc4f5143764a1cb0
