# Opposite normals and squared distance on a certified intrinsic net

Let $S$ be a connected embedded compact $C^2$ surface without boundary in three-dimensional Euclidean space. Choose a continuous orientation. Assume $\|II\|_{\rm op}\le B$ and that the sets of intrinsic radius $e_i$ about explicitly enclosed stations $a_i$ cover $S$.

Suppose the reach $t$ is strictly below the local focal radius. The two-point rolling-ball quotient $|q-p|^2/(2|N_p\cdot(q-p)|)$ has infimum $t$. As $q\to p$, its lower limit is at least the focal radius, by the uniform second-order Taylor bound on the compact surface. Thus two distinct points attain $t$. Choose the sign of $N_p$ toward the tangent empty ball at $p$. Differentiating the quotient with respect to $p$ gives $(I+t\,dN_p)^T(q-p)=0$ on $T_pS$. This tangent endomorphism is invertible below the focal radius. It follows that $q-p=2tN_p$. Differentiation at $q$ gives normal tangency there. The connected open empty ball belongs to one component of the complement. Its inward direction at its two poles therefore gives **opposite** values of the consistently oriented unit normal at $p,q$. A global change of the chosen orientation preserves this test.

Take $a,b$ covering $p,q$, write $s=|q-p|$, $e=e_a+e_b$, $d=b-a$, and use consistent station normals. Normal variation on the two minimizing geodesics yields
$$
 |N_a+N_b|\le Be,\quad |d\times N_a|\le e+sB e_a,\quad |d\times N_b|\le e+sB e_b.
$$
At a pole the original chord is normal. Its scalar product with the displacement to its own station, after division by $s$, has magnitude at most $B e_i^2/2$. This follows by twice integrating the acceleration bound along the unit-speed ambient geodesic. Consequently
$$
 |d|^2\le s^2+sB(e_a^2+e_b^2)+e^2,\qquad
 s\ge\sqrt{\bigl(|d|^2-e^2\bigr)_+}-\tfrac12 B(e_a^2+e_b^2).
$$
These bounds allow a range $0<s\le2r$ in a single search. Rectangular interval enclosures of the whole pair of positions and normals propagate through a tree. The code clips each component of the cross product against its directed threshold before squaring. It includes pairs of stations with equal indices. It uses the orientation carried by the complete global parametrization and needs no ordering convention for the patch indices. Every surviving leaf pair is saved by its two indices.

If the intrinsic cover is complete, the minimum of the prescribed cutoff and the lower bounds for surviving pairs bounds all potential nonfocal reach events. Combining this with a separately proved focal radius certifies reach. A coarse global bound $B$ on the *same* surface by itself pays the focal radius $1/B$. A sharper focal proof is needed to claim any larger bound using this test. These statements apply independently at each time for which the required cover and curvature data have been proved. The complete evolving surface requires an additional argument across time.
