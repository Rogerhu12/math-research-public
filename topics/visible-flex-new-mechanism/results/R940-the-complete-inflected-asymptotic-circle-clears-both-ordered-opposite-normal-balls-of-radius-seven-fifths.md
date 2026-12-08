# Both ordered opposite normal balls on the full inflected asymptotic circle

**Proved.** For the closed spine $\Gamma=(5+\cos 2t)e_r+\sin(2t)e_z$ with the continuous signed binormal $N$ defined in [the periodic-jet construction](R940-an-explicit-closed-inflected-asymptotic-line-supports-a-continuum-of-periodic-transverse-curvatures-and-one-common-higher-metric-jet.md), all ordinary and opposite-ordered ball conditions hold at $r=7/5$. This is a statement about all pairs on the distinguished closed curve. Its containing surface has additional points.

Set $D=\Gamma(q)-\Gamma(p)$, $N_p=N(p)$ and $N_q=N(q)$. The two opposite-center distances are at least $2r$ if
$$|D|^2-2r|D\cdot(N_p+N_q)|-r^2|N_p-N_q|^2\ge0.$$
The ordinary normal balls follow directly from the spine reach bound in the preceding result. For the displayed test write $\delta$ for the shorter angular separation between $p$ and $q$ and $\ell$ for the length of that material arc. One has $\ell\le\sqrt{40}\delta$, $|D|\ge8\sin(\delta/2)$, $|k|<67/200$ and $|\tau|\le3/8$. Put $B=67/200$ and $C=3/8$. The signed frame equations give $|N_q-N_p|\le C\ell$ and
$$ |N_p\cdot D|,\ |N_q\cdot D|\le BC\ell^3/6. $$
Indeed $N_p\cdot T'(s)=k(s)(N_p-N(s))\cdot e(s)$, followed by two arclength integrations. Thus for $0<\delta\le1/8$ the left side of the opposite-center test divided by $\delta^2$ is at least
$$16(1-\delta^2/24)^2-40r^2 C^2-\tfrac23rBC\,40^{3/2}\delta>1.$$
For $\delta\ge 8/5$, $8\sin(4/5)>4r$, so the reverse triangle inequality suffices.

The remaining compact rectangle $0\le t\le\pi,\ 1/8\le\delta\le8/5$ covers both orders and all longitudes. Under a simultaneous half-turn the positions rotate by $\pi$ and the signed normals acquire one common minus sign after rotation. Using absolute values covers reversal of both normal signs. The Arb kernel included both ordinary-foot tests and the opposite-center test, each divided by $\delta^2$ and evaluated separately on every closed box. At 105-bit precision 11,294 visited boxes give 6,927 accepted leaves, depth at most seven, with no pending boxes. Directed lower bounds after rounding down are $8.5074,\ 6.7642,\ .0050049$. The diagonal is tangent contact.

Native run 47946271212, job 147072447894, artifact 16116616208, 384 bytes, SHA-256 0295a3a6211253969a0b14fa81b947cb105598b8e8de12ad537272e0fb52b2d0. The exact rational box endpoints, expressions, and subdivision rules are in [the directed checker](../scripts/r940_enclose_the_two_opposite_normal_centers_at_every_pair_on_a_complete_inflected_asymptotic_space_curve.py).
