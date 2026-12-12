# R2926. Positions alone suffice without a derivative modulus in the fixed sphere tests

**Reduction for the actual R2151 constants.** Retain $M,X,F,g,\tau,R,c$ of R2894. The prescribed unit normals $\nu$ need only be continuous with spatial Lipschitz constant $K=3.024$ in $g$, and $\nu_0=n_X$. No derivative of a trial field is an unknown in the following finite convex tests.

Use nested finite point sets with dense union and finitely many relatively compact material charts covering $M$. Fix $0<a<10^{-11}$, $b=\sqrt{1+a}$ and any common nonnegative modulus $\omega(h)\to0$. At a dense set of times require feasibility on arbitrarily high levels. Use just three real variables $z_p$ per sample, with $|z_p-F_t(p)|\le .000137$. For each ordered pair of distinct points close in a common chart put $h=|q-p|_{g(p)}$ using coordinate difference, $v=(q-p)/h$, $w=(z_q-z_p)/h$. Require
$$
 |w|\le b+\omega(h),\qquad
 2c_t(p,v)\cdot w-|c_t(p,v)|^2\ge 1-a-\omega(h),\qquad
 |\nu_t(p)\cdot w|\le\omega(h).
$$
One fixed sufficiently small positive cutoff for $h$ suffices. Then the full geometric and error conclusions of R2894 hold, without its unknown uniform second derivative bound or a Lipschitz constraint on the jets.

**Weak maps.** At any time take a diagonal subsequence through tested times tending to it and levels tending to infinity. The first inequality extends the positions continuously and locally Lipschitzly. At any differentiability point approach a short coordinate segment of length $s$ in any prescribed unit direction by sampled pairs with endpoint errors $o(s)$. The extension has almost everywhere
$$
 |dz(v)|\le b,\quad 2c\cdot dz(v)-|c|^2\ge1-a,\quad
 \nu\cdot dz(v)=0,\quad |dz(v)-c|\le e=\sqrt{2a}.
$$
Here and below $v$ is $g$-unit. In particular $|c|\le b+e$ by continuity. Use $X$ itself at zero. There is no continuity assumption on this selection.

**Smoothing with a bounded normal component.** Choose a finite subordinate partition in smaller charts in which Euclidean and $g$ lengths differ by factors below $1.01$. Use a smooth decreasing radial probability kernel $\rho$ supported in the unit disk with
$$
 \int|\nabla\rho|\le4,\qquad \int|u||\nabla\rho(u)|\,du=2.
$$
For example use a smooth nonincreasing cutoff equal to one through radius $.9$ and normalize. The second identity follows by parts. At scale $r$ convolve each selected map in these charts and combine by the partition. Use a time mesh so fine that the changes of $\nu$ within each time interval are $o(r)$, those of $c,F$ are $o(1)$, and interpolate the smoothed maps linearly in time. Leave $X$ unsmoothed. Write $Y$ for the result. All estimates are uniform as $r\downarrow0$.

Position changes from smoothing are $O(r)$. Both metric inequalities for $dz$ pass to $dY$ with $o(1)$ errors by convexity and continuity of the data, translating and renormalizing each vector in its convolution chart. Differentiating partition weights costs $O(r)$ here by subtracting the same unsmoothed map. Thus $|dY(v)|^2$ lies between $1-a-o(1)$ and $1+a+o(1)$.

Fix $(t,x,v)$ and a contributing time $s$. Write $v$ as a constant coordinate vector in one convolution chart. Inside its averaging disk put $D(y)=dz_s(y)v$, $C=c_t(x,v)$, $N=\nu_t(x)$. Then
$$
 |D-C|\le e+o(1),\qquad |N-\nu_s(y)|\le 1.01K|x-y|+o(r).
$$
Consequently $|N\cdot dY(v)|\le1.01Kb r+o(r)$. Indeed the differentiated partition terms after projection cost $O(r^2)+o(r^2)$ by integrating the normal component along short segments from $x$. To see this even for exceptional segments, on the whole local disk the scalar function $N\cdot z_s$ has weak gradient $O(r)$ and hence that Lipschitz bound on smaller convex disks. The unit normal $n$ of $Y$ chosen towards $N$ therefore satisfies $|n-N|\le3.1r$ for small $r$, by the lower singular value estimate.

For the local second directional derivative integrate $D$ against $\partial_v\rho_r(x-y)$. Subtracting $C$ bounds its norm by $4.04(e+o(1))/r$. For its $N$ component use
$$
 N\cdot D=(N-\nu_s(y))\cdot C+(N-\nu_s(y))\cdot(D-C).
$$
In the first term move the derivative onto $\nu_s$ in the weak sense. Since the length of the translated $v$ is $1+o(1)$, the contribution is at most $K(b+e)+o(1)$. The second term costs at most $2(1.01)^2Ke+o(1)$ by the weighted kernel identity. Moving from $N$ to $n$ costs at most $3.1\cdot4.04e+o(1)$.

These normal bounds combine by the partition and time weights. Terms from a fixed connection or coordinate change use first derivatives with normal component $O(r)$. Terms differentiating a partition weight once have the same property and those differentiating it twice cost $O(r)$ by subtracting the common value before smoothing. For the exact initial map use its bounded Hessian and normal curvature at most $K$ directly. Hence the absolute principal curvatures are at most
$$
 \frac{K(b+e)+2(1.01)^2Ke+3.1\cdot4.04e}{1-a}+o(1)
 <3.02413<1/.33066 .
$$

For small scales the position cost is below $.000138$, and the strict slack $a<\tau$ gives the desired full relative spectral bound. The long and short chord arguments of R2894 now give embedded images, reach at least $.33066$ and the same two displacement bounds. Spatial smoothing and finite time interpolation give continuity in spatial $C^2$. This sufficiency theorem does not supply feasible arrays or a measured refinement sequence.
