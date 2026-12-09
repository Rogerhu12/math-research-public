# A bounded one-sided extension sews a prescribed metric disk to an existing $C^2$ world

Consider two $C^2$ parametrized positions $F,P$ in common annular material coordinates $(x,\theta)$. Suppose $F$ is available on both sides of $x=b$, while $P$ has the prescribed complete metric on $x\ge b$. The data needed by the following correction are the positions and two derivatives of $D=P-F$ at points of $[b,1]\times S^1$. It only samples $P$ on that closed subdomain.

Put $h=b-x\ge0$, fix $0<\delta<(1-b)/2$, take $v=(1+(h/\delta)^2)^{1/2}$ and $d=h/v$. Set $D_j=D(b+jd,\theta)$ for $j=0,1,2$. For any $\tau>0$ define
$$
E=D_0-v(D_1-D_0)+\frac{v(v+1)}{2[1+(h/\tau)^2]}(D_2-2D_1+D_0).
$$
All sampling arguments lie in $[b,b+2\delta]$. Choose a $C^2$ cutoff equal to $1$ with zero first and second derivatives at $b$ and zero with zero first two derivatives at $b-w$, where $w>0$. The new position is $P$ on $x\ge b$ and $F+\chi E$ on $x\le b$. The result is $C^2$ and has the complete prescribed metric on $x\ge b$. Away from the cutoff it agrees with $F$.

Indeed, at $h=0$ the three sampling weights are $3,-3,1$. Since $d(0)=0$, $d'(0)=1$, $d''(0)=0$ and $v'(0)=0$, the first and second $h$ derivatives of $E$ at the seam are $-D_x$ and $D_{xx}$. Terms with the second derivatives of the weights sum to zero, because their sum is identically one; with the tension factor present this identity still holds. The angular and mixed derivatives follow from the same formulas through total order two using $D_\theta,D_{x\theta},D_{\theta\theta}$. This avoids an assumption on the existence of angular derivatives of the edge's transverse curvature. The untensioned extrapolant reproduces every quadratic in $x$ exactly even when the sample spacing $d$ saturates.

## Frozen metric and actual nonround sphere

The [reference metric](R940-the-frozen-elliptic-target-has-one-exact-thick-closed-revolution-sphere-and-a-separate-nonround-physical-realization-problem.md) is flat on $.95\le x\le1$ with true radius $.30+L(1-x)$. A [developable donor](R940-disjoint-cylindrical-bends-realize-a-whole-flat-polar-disk-with-a-fixed-open-seat-and-variable-noncircular-boundary-jets.md) can therefore be used as $P$ for any $.95\le b<1$. The physical baseline is recovered from the actual 185-step coefficients in the same fixed target coordinates. Two successive material charts must be inverted in the reverse order, and the positions must be differentiated after the coordinate changes. No metric refitting is involved.

The real parent was obtained by run 48263299600, job 148162303981, trigger 1129185e27251dc83034cc96c873e474c62938e6. Its artifact 16263792435 has 15012 bytes and archive SHA256 1e26bc8cf283c48cca1666996dd8ed7018927b3665edf043415ccda3eb1b2fc3. It took 54 accepted physical and material steps after 131, with independent signed errors .19725854 and .19734364, largest radius times absolute curvature .98936603 and inward support above .38335315. The actual pullback and inverse evaluation of the first and second world derivatives closed respectively within $2.7\,10^{-15}$ and $3.6\,10^{-14}$. A direct blended replacement of the whole flat portion failed focal tests on all five previously tried overlap widths. These are finite physical results. The independent all-cell proof for the 50-step movie remains attached to that earlier physical surface.

For a sewn field, further physical perturbations may be supported in $x<b$ with vanishing two-jets at $b$. Subsequent invertible comparison maps supported on the same side leave the exact cap in place. A finite successful extent, a continuous two-sided tube for the *new* sphere, and exactness on the remaining complete annulus are separate questions.
