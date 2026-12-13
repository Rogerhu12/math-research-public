# Opposed tangent extensions give an intrinsic shortcut beyond two rolling radii and exclude the high translating return

**Proved.** Suppose two feet $p,q$ lie on a closed $C^2$ embedded surface of reach at least $r$. If their chord of length $d$ is tangent to both tangent planes and $0<d<\sqrt{12}\,r$, then
$$
 d_{\rm in}(p,q)\ \le\
 2r\arctan\frac d{2r}
 +2r\arcsin\frac{\sqrt{d^2+4r^2}-2r}{2r}.                              \tag{1}
$$
The estimate uses only the two endpoint tangent planes, not a prescribed material geodesic between the two feet. It gives a finite constraint even when the usual radius-$r$ short-chord test is unavailable. On the actual [high stadium return](R940-the-taller-two-pole-gate-has-one-common-all-phase-distance-for-every-hard-foot-and-short-chord-chain.md), the initial intrinsic distance of two fixed hard material labels must be $<.833$ in **every admissibly thick closed completion**, while their later physical chord exceeds $1.055$. Thus this high gate in its present position excludes common relative errors $e\le .23$, despite its [unbranched witness for all ordinary hard short-chord tests](R940-the-high-two-pole-gate-has-one-unbranched-spherical-target-realizing-all-hard-short-chord-bounds.md).

## Continue both tangent directions before applying the reach inequality

Allow the unit chord direction $w$ and its negative to make angles at most $\alpha$ with chosen unit tangents at $p,q$, respectively. Continue unit-speed geodesics from these tangents for length $r\theta$ with $\alpha+\theta\le\pi/2$ and $2r\theta\le d$. Each ambient velocity turns by at most $s/r$ over a geodesic segment of length $s$. Hence the forward displacement along its intended chord direction is at least $r(\sin(\alpha+\theta)-\sin\alpha)$, and the perpendicular displacement has norm at most $r(\cos\alpha-\cos(\alpha+\theta))$. The two forward displacements also sum to at most $2r\theta$, so their subtraction from $d$ stays nonnegative. The continued feet have chord at most
$$
 B=\sqrt{\big[d-2r(\sin(\alpha+\theta)-\sin\alpha)\big]^2
                  +4r^2\big[\cos\alpha-\cos(\alpha+\theta)\big]^2}.       \tag{2}
$$
Whenever $B<2r$, join the continued feet by the true intrinsic short path of length at most $\Phi_r(B)=2r\arcsin(B/(2r))$. Appending the two geodesic pieces gives $d_{\rm in}(p,q)\le 2r\theta+\Phi_r(B)$. For a $C^2$ embedding these geodesics exist from any tangent: the induced connection is continuous, the geodesic equation has local solutions, speed is conserved and compactness gives continuation. Uniqueness of the chosen solutions is unnecessary. Their ambient accelerated components are purely normal and bounded by $1/r$.

For $\alpha=0$ choose $\theta=\arctan(d/(2r))$. Then $2r\theta\le d$ and (2) equals $\sqrt{d^2+4r^2}-2r$. The condition in (1) is exactly that this upper bound be strictly smaller than $2r$.

## Two hard labels of the higher closed model

Use the initial back-gate label at $x=.53$, $y=-.35$, $z=.700$, and the waist label at the same initial horizontal position on the back straight side and reference height $z=.024$. The gate foot is exactly on its rigid strip. The true saddle waist and its tangent columns can be taken within $.0002$ of the reference ruled cylinder over all phases, with arbitrarily better accuracy available before selecting the actual strip. The two initial straight legs have the same vertical tangent plane, the ideal chord is vertical of length $.676$, and the true chord is between $.675$ and $.678$. Its unit direction lies within angle $.002$ of unit tangents at both true ends with the appropriate signs. This follows, for example, by bounding the tilt of the true chord by $\arcsin(.0002/.675)$ and the plane tilt by normalizing the two nearly orthonormal tangent columns.

The retained opposite long tip marks force the diameter of every initial closed completion to exceed $2.59$. Thus a completion reaching a tenth of its diameter must have reach at least $.259$. In (2) put
$$
           r=.259,\qquad \alpha=.002,\qquad \theta=.9 .
$$
The hypotheses hold even at the lower endpoint of the initial chord window. Substituting its upper endpoint in (2) gives $B<.337<.518$ and $2r\theta+\Phi_r(B)<.833$ using the unrounded bound $B<.33626$. The numerical values can be checked just with the alternating Taylor series for sine and cosine on $[0,1]$: for the last strict inequality it suffices to check $B<.518\sin((.833-.4662)/.518)$.

At phase $.28$ both reference feet still lie on the two straight sides ($.53+.406=.936<.95$ on the waist). The rigid upper gate moved $-.406$ and the true bottom belt foot moved within $.0002$ of $+.406$, giving a chord greater than $1.055$. Any common metric to relative error $e$ would give
$$
         1.055<.833\sqrt{\frac{1+e}{1-e}},\qquad e>.23 .
$$
The continuation feet in this proof can lie in the missing part of the material disk; only the two labelled ends and their tangent planes were prescribed. This is why all inequalities using only the directly observed chord pairs, even on one consistent intrinsic metric space, can be satisfied while every thick closed near-isometric completion of these fixed frames fails. A future connector has to alter at least one of the retained frames, clocks or placements, or separate them enough to pass the extended-foot test.