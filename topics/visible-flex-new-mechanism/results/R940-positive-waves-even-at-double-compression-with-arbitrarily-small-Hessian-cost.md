# Positive spatial metric changes even at double compression with arbitrarily small Hessian cost

**Proved.** This local-to-global lemma uses a uniform modulus of the **geometric** second fundamental forms. It needs no regularity of the material parametrizations beyond that of each input movie separately. No mirrors are imposed in this lemma.

Consider smooth embedded closed oriented surfaces varying continuously in spatial $C^2$ with a common reach bound from below and a uniform modulus of continuity in space for $DN$ on the surfaces. Here $N$ denotes the outward normal extended by nearest projection. Use compact spatial bounds. Equivalently the derivative on the surface is the shape matrix extended by zero along its normal. Fix a small Hessian allowance $\delta>0$. At scale $h$ suppose there is a smooth spatial partition by squares $\sum\chi_i^2=1$ near the surfaces with $0\le\chi_i\le1$, continuous in time with its derivatives. Use finitely many colors with disjoint closed supports per color at any time, and bounds $|D^j\chi_i|\le C_j(Lh)^{-j}$ through order three, with a fixed color count and constants. It suffices that the sum equal one at all tested points, and be bounded by one elsewhere.

Assign unit tangent test lines on the surface of two kinds, called lower and upper. One may have arbitrarily many at a point. Each partition term has one of three assignments, fixed over its active times.

* Inactive, with no lower tests on its support.
* Pure, with no upper tests. The tangent planes and shape matrices are within a small tolerance of a fixed plane and a fixed symmetric matrix on that plane.
* Mixed, with fixed orthogonal unit vectors $d_-,d_+$ in a fixed plane and a fixed shape matrix there. The same geometric tolerance applies, and every lower and upper test on the support is respectively within the tolerance of the indicated lines.

The matrices here are extended by zero on the perpendicular. All fixed shape matrices have norm at most $\Lambda$, with $\Lambda\ge1$ fixed. There are constants $c>0$, a sufficiently small tolerance and a sufficiently large $L$ so for all sufficiently small $h$ there is a continuous-in-time spatial modification $z\mapsto z+D(z)$, smooth in space, with
$$
        \|D\|_\infty\le C h^2,\quad \|D'\|_\infty\le Ch,\quad
                        \|D''\|_\infty\le\delta .
$$
On all tested unit tangents $w$ it satisfies
$$
 \frac{|w+D'w|^2-1}{h^2}\ \begin{cases}
                  \ge 3c &\text{on lower tests},\\
                  \le c &\text{on upper tests}.
                         \end{cases}                                  \tag{1}
$$
It is zero when all active assignments have zero weight. The constants depend on the geometric bounds, partition constants and allowance, with no bound on the number of time intervals required.

## Formulas for simultaneous waves

Use a finite list per color of positive scaled frequencies $k$. A wave with phase gradient $n$ a constant unit vector of the assigned plane has scalar displacement
$$
        f=h^2 A a\,(\sin(k\,n\cdot z/h)+b)/k .
$$
Here $A>0$ is constant, $a\ge0$ is an envelope from the partition, and $b=0$ or $2$. We may replace the normal by its negative through an overall sign on $f$. Use the normal displacement $(\sum f)N_h$, where $N_h$ is the even smoothing at scale $h$ of the nearest normal with a distance cutoff inside the uniform tube. Its norm is at most one. On the surface $N_h-N=o(h), DN_h-DN=o(1)$, and globally $hD^2N_h=o(1)$ in uniform norm. Indeed the derivative of the extended normal on a parallel surface is the old matrix times $(I+sDN)^{-1}$ at signed distance $s$, with uniformly Lipschitz projection on a smaller tube. Thus the cutoff extension has a common $C^1$ modulus. Even smoothing gives the estimates by subtracting the affine jet. All smoothings are continuous along each movie.

For now freeze the envelopes when differentiating and use the fixed shape form $B(w,w)=\langle w,DN w\rangle$ in a cell. The normalized change for this wave at leading order is
$$
          2(f/h^2)B(w,w)+ A^2a^2\cos^2(k n\cdot z/h)(n\cdot w)^2.
$$
Add the spatial vector $-h^3 A^2 a^2\sin(2k n\cdot z/h)n/(8k)$. Its linear change replaces the cosine square by $1/2$. To remove the oscillatory **linear** normal term as well, it suffices to have a constant vector $v$ such that
$$
               B(w,w)=(n\cdot w)(v\cdot w)
$$
on the directions to be controlled. Add $h^3 A a\cos(k n\cdot z/h)v/k^2$ with the same sign convention as the normal wave. We do this only with zero bias. For all directions of a plane such a vector exists whenever the perpendicular line to $n$ in that plane is null for $B$: in coordinates $n,n^\perp$ take $(B_{11},2B_{12})$. For just the two mixed directions it exists whenever $n$ has nonzero components on both, by taking each component of $v$ equal to the corresponding diagonal value divided by the component of $n$.

For every pair with $k_i>k_j$ add $-f_i\nabla f_j$ to the spatial displacement. This cancels the cross product of scalar gradients and leaves the normalized tensor $-2h^{-2} f_i D^2 f_j$, bounded at leading order by
$$
             6(A_i a_i)(A_j a_j) k_j/k_i .                             \tag{2}
$$
We specify frequencies below. Components with disjoint supports do not interact. All corrections beyond the normal term have size $O(h^3)$, gradient $O(h^2)$ and Hessian $O(h)$ for a fixed finite list, including the displayed pair corrections.

## Uniform choices of waves for all shapes

Use $\sum (Aa)^2$ as the local sum of squared amplitudes. We first construct the choices whose positive gain is a fixed fraction of this sum and then the choices for saddles. All constants below can be made arbitrarily small where required.

**Nearly flat and nearly semidefinite cells.** Use two possible wave slots per color, including both for a nearly flat cell. Fix $Q$ very large, for example $10^5$. Reserve distinct residues $m$ modulo an integer $M$ for these slots, taking $0\le m<M$. Use frequencies
$$
                         k=Q^{Mj+m},\qquad j=0,1,\ldots .
$$
Every two overlapping different waves of this group have ratio at least $Q$. To accommodate weights tending to zero use a smooth nonnegative square partition in $\chi$ with bands at $\chi\sim Q^{-Mj}$. Concretely for $x=-\log_Q\chi/M\ge0$ use translates at the nonnegative integers of a bump supported in $(-1,1)$ and positive on $[-.6,.6]$, normalized by the square root of the sum of their squares. Write $a_j=\chi$ times these weights. At positive $\chi$ we have $\sum a_j^2=\chi^2$, at most two nonzero terms and constants $0<k_0<1<k_1$ with
$$
               k_0\le\chi k\le k_1,\quad
      \sum a_j/k\ge\chi^2/k_1,\quad \sum a_j/k\le2\chi^2/k_0 .
$$
The sums here are per slot. We truncate this list only at the end. In particular an envelope term always has $k a_j\le k_1$.

Use a common amplitude $A_f$ small enough that the total Hessian contribution of this group, even with every color present and two bands in each slot, is below $\delta/4$ at leading order. For $\|B\|\le d$ use the two orthogonal coordinate waves of zero bias with this amplitude. Take $d>0$ so small that $8d A_f/k_0<A_f^2/8$. The absolute linear contribution is below $A_f^2\chi^2/8$, and the mean quadratic part is $A_f^2\chi^2 I/2$.

Otherwise reverse the normal sign if needed and take the eigenvalues $\kappa_1=\|B\|\ge d$, $\kappa_2$ in order. For $\kappa_2\ge-\zeta$ use just one slot, along the second axis, with bias $2$ and amplitude $0<A_p\le\min(A_f,d/k_1)$. In the first direction the linear term contributes at least $2A_p d\chi^2/k_1$. In the second it contributes at worst $-12 A_p\zeta\chi^2/k_0$; the mean square contributes $A_p^2\chi^2/2$ there. Choose $0<\zeta<d$ with $12\zeta/k_0<A_p/8$. These two cases have gain at least $1/8$ times their squared-amplitude sum in every direction, before pair errors. The band construction matters: a negative cost linear in a vanishing cutoff would not be controlled by its square.

**Saddle cells.** In the remaining case take both unit phase gradients perpendicular to the two null lines of $B$, using zero bias and the all-direction linear cancellation. Use $a=\chi$ for each, and unit amplitude, say. The sum of their two half-squares is positive definite with smallest eigenvalue at least $\zeta/(2\Lambda)$: the eigenvalues are $|\kappa_2|/(\kappa_1+|\kappa_2|)$ and $\kappa_1/(\kappa_1+|\kappa_2|)$. Set $m_*=\min(1/8,\zeta/(4\Lambda))$. Use distinct constant frequencies **below one** separated by a factor $Q_*$ from each other and from one, one per color and slot. We may take $Q_*$ arbitrarily large after $\zeta$ has been fixed. This makes the total Hessian contribution here less than $\delta/4$. Having very small frequencies causes no problem because $h$ is chosen last.

**Pair costs.** In the first group alone (2) costs at most $6/(Q-1)$ times the squared-amplitude sum, by $2xy\le x^2+y^2$ and summing a geometric series on either side. All remaining pure pairs cost at most $12/(Q_*-1)$ times the total squared-amplitude sum by the same bound, using ratio $Q$ within the first group when summing from a saddle slot into it (increase the constant to $24$ if necessary). Choose $Q_*$ so this is below $m_*/4$. Thus the pure choices have a uniform gain $g_0\chi^2$ per cell on all directions after paying for these pairs, for some $g_0>0$ independent of the cell data.

**Mixed cells.** Choose $0<g\le\min(g_0,1)$, a phase gradient proportional to $d_-+.1 d_+$, envelope $\chi$ and amplitude $2\sqrt g$. Use the two-direction linear cancellation. The gains on $d_-,d_+$ before pair errors are respectively greater than $1.9g\chi^2$ and less than $.02g\chi^2$. Use a further, still lower set of distinct frequencies per color for these terms. By (2) and the geometric sum, their pair errors including those against the earlier groups can be made less than $g/20$ in absolute norm, since the total squared amplitudes are bounded. Take their total leading Hessian cost below $\delta/4$ as well.

## Uniform remainder bounds

Truncate the first group after a fixed sufficiently large band index. An omitted term has $a_j\le\chi\le Q^{-M(j-1)}$. Its leading linear and mean-square costs tend uniformly to zero in total. The pair bounds used above still apply and may use the original untruncated sums on the right. Truncate with loss below $g/20$. All retained envelopes are smooth functions of $\chi$, identically zero near zero for the band terms. All frequency and inverse frequency bounds and all constants in the linear cancellations are now finite. Choose the geometric and directional tolerance small enough to cost below $g/20$ by continuity of the fixed formulas. In the saddle cancellation there is no division by the angle between the two null lines.

At the scaled derivative orders in the leading coefficients, each derivative falling on an envelope in place of an oscillation costs $O(1/L)$ for this fixed list, with the same conclusion for the leading Hessian estimate. Choose $L$ sufficiently large and then $h$ small. The errors from normal smoothing and the lower order terms vanish as $h\to0$ with the list fixed. Thus we can keep the remaining error below $g/20$ and the full Hessian below $\delta$. All bounds use only the color count at any point. At lower tests each nonzero weight is pure or mixed, giving a total at least $.8g$ after the errors. At upper tests no pure weight occurs, giving at most $.22g$. Taking $c=g/4$ proves (1). The finite formulas give time continuity even when a whole color disappears, by using the fixed individual terms and continuous weights. This completes the lemma.
