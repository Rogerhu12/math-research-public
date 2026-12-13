# Exact $C^1$ motions with arbitrarily little chord contraction on all scales

**Proved.** Keep the [fixed polynomial $X$, enlarged middle $H$, its metric $g$, observation times and short movie $Z_0=c_tX_t$](./R940-a-fixed-short-seed-can-retain-a-lower-chord-test-at-every-spatial-scale.md). For *every* $\tau>0$ there is a movie $Y$ of $C^1$ embeddings, continuous in that topology, with exact middle, time exchange, and
$$
  Y_t^*e=g,\qquad \|Y-Z_0\|_\infty<\tau,\qquad
  \|dY-dZ_0\|_{g,\mathrm{op}}<.074 .
$$
It has both strict displacement tests and the strict initial diameter test with fixed slack. **Simultaneously on all material chords and at all times**
$$
       (1-\tau)d_{Z_0}\le d_Y\le 1.000109\,d_X .                     \tag{1}
$$
In particular the first bound holds with $d_X$ on the right of the factor as $c_t\ge1$. One can take spatially smooth movies converging to this movie in uniform spatial $C^1$, and also polynomial movies converging in this sense, each with positive all-time reach, retaining (1), the middle and the strict tests. Their uniform operator errors can be taken strictly decreasing to zero or already zero. We obtain neither $C^2$ regularity nor the required positive radius for the limiting movie.

## Finite stages with controlled overlap

Work on the first half of time, then extend by exchange. At stage $n$ start with a smooth-in-space movie $Z_n$ continuous in the smooth topology, with
$$
 0\le P_n=g-Z_n^*e\le m_n g,\qquad
                  m_n=.000218\,(10^{-4})^n.
$$
At any time the deficit either vanishes everywhere or is positive definite everywhere. This holds at zero by the cited proof. With $p_n(t)$ the spatial maximum of its operator norm, use a continuous cutoff $\chi(t)$ between zero and one, zero for $p_n\le m_{n+1}/4$ and one for $p_n\ge m_{n+1}/2$. Decompose
$$
                 (1-10^{-5})\chi^2 P_n=\sum_i a_i^2 d\phi_i^2
$$
as in the [primitive construction](./R940-fixed-middle-and-all-observations-at-arbitrary-accuracy-with-a-free-positive-tube.md), with at most **twelve** active summands at any point of time and material together. Indeed three fixed coordinate covectors with positive coefficients suffice on each small product patch of the compact active region. Add the inactive open set $p_n<m_{n+1}/4$ to this cover of the half cylinder. Take a sufficiently fine finite triangulation, for example by subdividing the product of an interval with the radially projected boundary of an octahedron, so each open vertex star is subordinate to the cover. At each point only the vertices of its carrying simplex have stars there. Use a smooth squared partition on the stars (take finite smooth bumps covering by their positivity sets, sum bumps assigned to each star, and normalize by the square root of the sum of squares). This gives the desired support and coefficients by multiplying by the cutoff and taking the indicated positive roots. The trace gives
$$
           b_i=a_i^2|d\phi_i|_g^2,\qquad \sum_i b_i\le 2m_n .
$$

Realize the summands successively with arbitrarily small uniform metric remainders. The accumulated error can be taken less than $m_{n+1}/10$ and less than $10^{-6}$ times the minimum eigenvalue of $P_n$ relative to $g$ on $p_n\ge m_{n+1}/4$, positive by compactness when the set is nonempty. Outside that set no change occurs. Thus the stage ends with the required deficit bound and strict definiteness wherever the deficit is nonzero. At intermediate steps the metric is at least $.999g$. Every finite stage is unchanged near the middle relative to $Z_0$.

## A primitive with an arbitrarily small tangential loss

For each successive primitive choose any prescribed small relative chord budget $\epsilon>0$. Sum these budgets over the entire countable construction to less than $\min(\tau/4,10^{-4})$, for example by allocating a geometric series between stages and dividing within each finite stage. In the notation of the primitive proof, $z=1/|d\phi|_G$ for the current metric $G$ and $q=a^2/z^2<.001$. Replace $\sin u$ in the turning angle by a smooth $2\pi$-periodic $w(u)$ with $w(u+\pi)=-w(u)$, $|w|\le1$, and $|w|=1$ except on a fraction $\nu<\min(10^{-4},\epsilon/10)$ of the period. One can smooth the sign of the sine with a sufficiently short even convolution kernel. Choose $\theta$ by
$$
             \left\langle\cos(\theta w)\right\rangle=(1+q)^{-1/2}.
$$
The left side decreases from one to below $.6$ for $0\le\theta\le1$, with nonzero derivative in $\theta^2$ at zero, so the smooth signed choice proportional to $a/z$ near zero works as before. The normal component has mean zero. The old unit direction $T$ in the primitive plane is replaced, to leading order, by
$$
         (1+A)T+B N=\sqrt{1+q}\big(\cos(\theta w)T+\sin(\theta w)N\big).
$$
From $(1-\nu)(1-\cos\theta)\le 1-(1+q)^{-1/2}\le q/2$ and the difference of minimum from mean cosine we obtain
$$
           A\ge-\sqrt{1+q}\,\nu(1-\cos\theta)\ge-\nu q,\qquad
                       A^2+B^2=q-2A\le (1+2\nu)q.                   \tag{2}
$$
Use a periodic primitive divided by its frequency as in the finite construction. This yields a leading change in the differential of operator norm at most $\sqrt{1+2\nu}\sqrt{b_i}$ relative to $g$, since the old $T$ component is $z\,d\phi_i$. The differential remainder and the total position change can be taken arbitrarily small. The derivative in this assertion is spatial only.

For a short chord with old unit direction $e$ lift the straight segment by nearest projection to the old surface, using arclength on the *segment* as parameter. At a point of the lifted path the velocity $\xi$ is $e+O(d)$ for old chord length $d$: normals have component $O(d)$ along $e$ by the normal ball bound and their Lipschitz estimate, and the inverse parallel map differs from identity by $O(d)$ on the tangent plane. Constants here are uniform for this particular old movie. Projecting the leading change onto $e$ gives
$$
        (\xi\cdot T)(A\,e\cdot T+B\,e\cdot N)
                    = A(e\cdot T)^2+O(d)\ \ge-\nu q-O(d).
$$
The estimate uses only bounds on the coefficients, independent of frequency. Integrating and making the differential remainder small proves retention of a factor $1-\epsilon$ of all sufficiently short chords. Longer chords retain this factor by taking the position change small enough. Each step thus stays embedded and has a positive all-time tube by smooth compactness.

## Limit and smooth approximations

At each point the sum of leading differential changes within a stage is bounded in norm by $\sqrt{(1.0002)\,24m_n}$, by overlap and Cauchy-Schwarz. The sum over $n$ is below $.0731$. Make all differential remainders summable with sum less than $.0001$ and all position changes summable with arbitrarily small total. This gives uniform spatial $C^1$ convergence, time continuity and the claimed differential bound. The deficits tend to zero, and the chord factors multiply to at least $1-\min(\tau/4,10^{-4})$. Thus the limit is an isometric embedding at every time.

For the upper chord bound the intrinsic length comparison at every completed stage and in the limit costs at most $1.000055/\sqrt{1-.000107}<1.00010851$ relative to $X$. For short chords the intrinsic distance on $X$ divided by the chord is uniformly $1+o(1)$ by the fixed reach bound. On the complementary chords use the arbitrarily small total position change from $Z_0$ and $c_t\le1.000055$. Both estimates leave a uniform strict relative slack in the upper bound of (1). The three geometric observations have uniform slack by the choice of $Z_0$ and small position changes.

Finally approximate each smooth stage separately in spatial $C^2$ by polynomials keeping the exact middle and exchange as in the linked construction. The induced chord changes divided by $d_X$ are uniformly arbitrarily small by integrating the differential error on short paths on $X$ and using position error on longer pairs. This preserves (1), and positive reach can be retained separately at every stage. Convergence of errors to zero permits the asserted subsequence. In particular the loss of reach in a limiting argument cannot be attributed solely to the contraction of some chord by a prescribed positive fraction relative to the short movie.
