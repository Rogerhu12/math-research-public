# R1918. Combining support and curvature at the first loss of a whole normal tube

**Proved.** The two-point restriction of [R1914](R1914-the-whole-tube-localizes-to-the-nonpositive-curvature-set.md) admits a one-point test that also works for **variable induced metrics**, with no inversion, fixed material chart, or star-shapedness assumption. The inward test permits a support deficit paid for by a curvature term. In the simplest outward test ordinary support may be negative by almost the whole radius. An application to the balanced joining problem is given below.

## Tests on individual points

Let $F_t$ be a continuous path of $C^2$ immersions of a connected closed orientable surface in the spatial $C^2$ topology. Use a continuous normal starting with the outward orientation of the initial embedding, $S=dn$ in the ambient tangent plane, $2H=\operatorname{tr}S$, $K=\det S$. Assume initial reach at least $R>0$ and $\|S\|\le1/R$ throughout. No time derivative is needed.

For $\varepsilon=1$ (inward) and $\varepsilon=-1$ (outward) set
$$
 C_\varepsilon=F-\varepsilon Rn,\qquad
 J_\varepsilon=1-2\varepsilon RH+R^2K.
$$
At each time choose two continuous scalar functions $p_\varepsilon(C,n)$ odd in $n$ and two continuous nonnegative symmetric operators $A_\varepsilon(C,n)$ on $n^\perp$, even in $n$. They need only be defined on a neighborhood of the relevant values, invariant under normal reversal. The pointwise sufficient tests are
$$
 J_\varepsilon p_\varepsilon(C_\varepsilon,n)+
 \varepsilon\,\operatorname{tr}\big(A_\varepsilon(C_\varepsilon,n)
                    (S-\varepsilon RK I)\big)>0.                 \tag{1}
$$
For $A_\varepsilon=0$ one can simply test $p_\varepsilon>0$, including at focal equality. The functions may be different at different times.

For the inward test, if there are no negative definite shape operators, it is enough to impose (1) where $K\le0$. For the outward test $A_-=0$, $p_-=C\cdot n$ it suffices that
$$
                         F\cdot n>-R.                            \tag{2}
$$
Whenever the indicated tests hold at every time, the whole path consists of embeddings with reach at least $R$.

## First-contact proof

Use a trial $0<r<R$ sufficiently close to $R$. All strictly positive conditions persist with $r$ replacing $R$. For each fixed time, compactness of the surface supplies a neighborhood in both radius and time on which its chosen tests hold. For the restricted tests use closedness of the set $K\le0$ in the compact material space times the time interval. A finite subcover supplies one uniform radius interval. We can use different tests from this cover at different contacts. For $r<R$, $I-\varepsilon r S$ is positive definite and (1) is exactly
$$
 p_\varepsilon(F-\varepsilon r n,n)+
 \varepsilon\operatorname{tr}\big(A_\varepsilon S(I-\varepsilon rS)^{-1}\big)>0
                                                                    \tag{3}
$$
by the two-dimensional adjugate formula. At a focal equality for $R$ the undivided version is the one used for persistence.

Use the actual induced distance $d_t$. Its continuity follows by uniform metric comparison near every time. An intrinsic minimizing segment of length at most $\pi r$ has chord strictly greater than $2r\sin(d_t/(2r))$ for distinct endpoints, since its tangent turns with speed at most $1/R<1/r$. The midpoint proof in R1914 works for each induced metric. For a $C^2$ immersion the metric is $C^1$ and a unit-speed minimizer is $C^2$ by the first variation in coordinates, first giving an absolutely continuous metric momentum and then the continuous geodesic equation.

At the initial time no pair with $d_0\ge\pi r$ has chord at most $2r$. Otherwise the reach-distance inequality cited in [R1890](R1890-the-actual-graph-cap-reach-is-its-minimum-principal-radius.md) gives $d_0\le 2R\arcsin(r/R)<\pi r$. If such pairs later exist, choose their first time by compactness. Every offending chord then has $d_t>\pi r$ by strict short-segment comparison, and length exactly $2r$ by continuity from earlier times. The surface at this first time is still embedded, since a coincidence is impossible at both short and long distances. The chord is an unconstrained local minimum. Its open segment contains no third surface point, by adding the two strict short-segment comparisons as in R1914. In particular the normals are opposite.

Write $P-Q=2\varepsilon r n_P$. The two centers $P-\varepsilon r n_P$ and $Q-\varepsilon r n_Q$ are **identical**. The sign is inward for a chord lying inside and outward otherwise. The second variation for arbitrary tangent vectors in their common plane gives
$$
 2\big(\langle B_Pu,u\rangle+\langle B_Qv,v\rangle\big)-|u+v|^2\ge0,
 \qquad B_i=I-\varepsilon r S_i .
$$
Take $u=B_P^{-1}w$, $v=B_Q^{-1}w$. For $D=B_P^{-1}+B_Q^{-1}>0$ this reads $2D-D^2\ge0$, hence $D\le2I$. Equivalently
$$
 \varepsilon\big(S_P B_P^{-1}+S_Q B_Q^{-1}\big)\le0 .              \tag{4}
$$
When $\varepsilon=1$, taking $u=v$ in the original variation also gives $S_P+S_Q\le0$. With no negative definite points this excludes positive definiteness of either end, leaving only $K\le0$ at both.

Add (3) at the two ends. At the identical center the odd terms cancel and the nonnegative matrix multiplying (4) is the same. This contradicts the positive sum. Consequently there is no first contact. For each such $r$ the chord criterion gives embeddedness and reach at least $r$ throughout, and taking the supremum proves the assertion.

## A scalar inequality for the actual joining problem

For the exact R1808 continuation starting at its aligned first endpoint the directed sign of R1914 and the fixed intrinsic $K$ exclude any negative definite point. Put $R=.33134$. On $K\le0$ choose a constant symmetric matrix $W$ and a fixed $\gamma\ge0$. Taking $p_+=(W C_+)\cdot n$ and $A_+=\gamma I/2$ gives the single condition
$$
 (1-2RH+R^2K)\big(F\cdot Wn-Rn\cdot Wn\big)
                      +\gamma(H-RK)>0 .                           \tag{5}
$$
Thus positive $H-RK$ can compensate for a negative weighted support margin. Conversely the support can compensate where even this adjusted mean curvature is negative. The choice $W=0,\gamma>0$ yields a curvature-only inward test. If a pure support test is preferred, use the strict support inequality without the focal factor. Nonconstant weights depending on the candidate center and on the *unoriented* normal line are also allowed. Choosing weights independently for the two ends of a potential chord would invalidate the proof.

For two R1878 graph caps it is enough for (2) on the north cap that its horizontal projection contain zero and the minimum rim height be positive. Indeed the concave upper graph over its convex domain has positive height on the axis and the supporting tangent plane lies above this point. The reflected statement applies at the other end. This reduces the cap check for (2) to projected rim winding and height, even if the pole itself is not on the axis. Together with the R1898 true rim curvature test, full shoulder principal bounds, (2) on the shoulders and (5) on $K\le0$, these conditions would certify the complete closed tube. For a variable-metric numerical continuation one must check the absence of negative definite points directly or use the unrestricted inward test. This lemma supplies neither the isometry nor those physical inequalities for an unsolved shoulder.
