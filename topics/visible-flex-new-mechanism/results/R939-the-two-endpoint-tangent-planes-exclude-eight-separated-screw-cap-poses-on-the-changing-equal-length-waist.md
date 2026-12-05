# The endpoint tangent planes exclude eight screw-cap poses that pass the two hard-set distance screens

**Status.** Proved for the eight supplied terminal sets on the exactly joined initial sphere of the ring-23 construction. These poses retain the four actual equal-perimeter waist deformations and two registered spherical disks. The complete connecting surface and its material coordinates are otherwise arbitrary.

Suppose a closed realization has reach at least $D_0/10$ and some common material metric with relative tensor tolerance $\epsilon=10^{-6}$. The certified initial diameter allows the necessary test radius $r=.29627$. For any two labels take an upper bound $U_0$ for their true initial intrinsic distance, and put $U=\sqrt{(1+\epsilon)/(1-\epsilon)}U_0$. If the later points are $X,Y$ with unit normals $N_X,N_Y$, every fixed unit vector $W$ must obey
\[
 W\cdot(Y-X)+r\sum_{i=X,Y}(\alpha_i-\sin\alpha_i)\le U,
 \qquad \alpha_i=\min(\arcsin|W\cdot N_i|,\,U/(2r)).
\]
Indeed a minimizing later geodesic has length $L\le U$ and unit tangent with rate of turn at most $1/r$. Its initial and final halves have disjoint interiors. For the first $r\alpha$ units next to an endpoint the projection of the tangent is bounded by $\cos(\arcsin|W\cdot N_i|-s/r)$. Integrating, or weakening its angle to $\min(\arcsin|W\cdot N_i|,L/(2r))$, gives the displayed bound with $L$ in place of $U$. The right-hand side after subtracting the two charges is nondecreasing in its length argument: each unsaturated charge has derivative $(1-\cos\alpha_i)/2\le1/2$. This also covers a test direction equal to a normal and paths shorter than the angular budget. Both normals may be reversed independently.

For each of the eight poses from [the forward path and reverse separation fit](R939-the-original-gap-between-the-two-spherical-disks-and-the-waist-forces-a-full-diameter-of-rolling-clearance-at-every-new-pose.md), the following lower bounds on the **excess over** $U$ are positive. In each case one true waist-to-cap pair suffices. Indices $0,\dots,47$ designate the upper waist or cap and $48,\dots,95$ their reflected lower counterparts, in the original material order.

| Waist template | Waist phase in turns | Cap fit within that pair | Waist and cap indices | Excess, lower bound |
|---:|---:|---:|---:|---:|
| 0 | 0 | 1 | 13, 4 | 0.0246315 |
| 0 | 0 | 2 | 36, 46 | 0.0210833 |
| 3 | 1/4 | 1 | 12, 22 | 0.0257476 |
| 3 | 1/4 | 2 | 60, 50 | 0.0165960 |
| 1 | 11/60 | 1 | 13, 4 | 0.0228160 |
| 1 | 11/60 | 2 | 84, 94 | 0.0195236 |
| 2 | 13/60 | 1 | 60, 50 | 0.0119571 |
| 2 | 13/60 | 2 | 83, 92 | 0.0331842 |

For the second fit in the first row pair, a lower bound for the projected displacement is $1.66191785$, the respective losses exceed $.01994085$ and $.00318061$, and $U<1.66395594$. This is the same pose whose entire hard sets had previously satisfied the two rolling-ball inequalities and the reverse clearance requirement at every time. The endpoint-turn obstruction applies even if the actual free annulus is replaced in full. Other waist shapes, cap positions or material phases require their own tests.

The [directed verifier](../scripts/r939_price_both_endpoint_tangent_planes_on_the_new_bidirectionally_separated_waist_and_its_marked_screw_disks.py) normalizes the candidate binary directions in Arb. For the waist normal it bounds the signed cross product on the tangent-angle interval between the incoming and outgoing chords of the strictly convex positively or negatively oriented 192-point curve. If the endpoint signs differ it uses zero; otherwise the minimum of the two absolute values is a lower bound, since the intervening turn is less than $\pi$. The required turn bound follows from strict convexity of the inscribed polygon and the true tangent direction at the vertex lying between its two directed edges. Disk points and normals use the complete registered material azimuth, pitched primitive and world pose. Route upper bounds extend the verified integer costs on the original sphere by the two short-arc comparisons on its certified tube. Float-valued screening scores only choose test vectors and indices; all the lower bounds in the table use outward Arb output. Run 47560828370, job 145801459630, took 0.225410 seconds for the new verifier and returned all three route-block results for each pose. Its summary has SHA-256 `303d2484902289f8037004e730970c2db7769c8d488a4799dc7a600f4215386d`. Artifact 15949873046 contains 41,108 bytes with SHA-256 `ed56996e62f019fad839f236054bad52c9064ffa14b1c2390a161690e3beb8c0`, including the route ceilings for subsequent pose searches.
