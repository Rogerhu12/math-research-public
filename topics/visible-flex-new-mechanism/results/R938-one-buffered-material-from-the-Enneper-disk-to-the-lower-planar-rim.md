# One buffered material from the Enneper disk to the lower planar rim

This is a new closed-shell input at the one-tenth-diameter criterion. The complete original hard disk through its true $1/200$ extension and its fixed angular mark are retained. The former artificial tilted ring and short cone, which imposed additional internal boundary data on the R914 construction, are released. The outer planar open end, the stationary material, and its physical position are those of the [new stationary wall](R938-a-stationary-wall-and-the-entire-Enneper-disk-at-radius-two-fifths.md). The following schedule fixes the active metric once for all shapes and phases.

## Complete radial law

Use $g=ds^2+d(s)^2d\phi^2$. Start at the disk coordinate $r_0=3/4$ and use its true Enneper continuation for $0\le s\le a=1/200$ by
$$
 r+r^3/3=r_0+r_0^3/3+s,\quad
 d=r+r^3,\quad U=d_s=(1+3r^2)/(1+r^2),\quad A=d_{ss}=4r/(1+r^2)^3 .
$$
Write $d_a,U_a,A_a$ for the three values at $a$. Set $h=1/4$, $j=1/32$ and $S(v)=10v^3-15v^4+6v^5$ on $[0,1]$. On $s=a+hv$ prescribe $d''=A_a(1-S(v))$ and integrate twice from the true jets at $a$. The end data are
$$
 u=U_a+h A_a/2,\qquad d_0=d_a+hU_a+(5/14)h^2 A_a .
$$
Indeed $\int_0^1(1-v)(1-S(v))\,dv=5/14$. On the next three consecutive intervals of length one prescribe the slopes, in the local unit variable $v$, by
$$
 U=(1-S)u+Sw,\qquad U=w,\qquad U=(1-S)w+S .
$$
With $d_1=R_b-j$, use
$$
 w=(d_1-d_0-(u+1)/2)/2 .
$$
The three increments sum to $(u+1)/2+2w$, so this single constant gives exactly the required final radius. Continue $U=1$ for a full open collar of width $j$ to the flat rim. This defines the material on the entire active annulus, with total length $a+h+3+j$. The position, slope and acceleration of $d$ match everywhere. At the outer rim the continuation $d=R_b+s-s_{\rm end}$ agrees with Euclidean arclength on the planar flange, including its full angular scale.

For verification $r(a)\in(.753,.754)$, $1.17<d_a<1.19$, $1.71<U_a<1.74$, $.75<A_a<.81$. Hence $1.80<u<1.85$, $1.61<d_0<1.65$ and $-.90<w<-.85$. The initial buffer has $0\le d''\le .81$. In the first decreasing-slope ramp its radius is greater than $d_0+w/2>1.16$, since $S\ge0$ has integral $1/2$ and the other slope term is nonnegative. The last increasing-slope ramp satisfies $d(v)=d_1-\int_v^1 U\ge d_1-\int_v^1 S>d_1-.501>.787$. The intervening constant-slope segment has its minimum at the right. On the two ramps $|d''|$ is bounded respectively by $(1.85+.90)15/8$ and $1.90(15/8)$. Everywhere, including the true Enneper patch and planar continuation, the intrinsic Gaussian curvature satisfies $|K|=|d''/d|<4.6<1/(2/5)^2$. The Enneper disk itself has $|K|\le4$. These are necessary curvature checks on the fixed material, independent of any candidate's spatial curvatures.

The first new elliptic circle lies strictly beyond $s=a+h$. The signed-sector transport test from the hard Enneper disk has available bound at least $2h/(2/5)=1.25$ at the beginning of this interval, greater than either transmitted signed sector integral (absolute value at most one). The last transition has $K\le0$. This comparison removes the previous short-transport contradiction and makes no assertion that the Gauss–Codazzi equations have been integrated.
