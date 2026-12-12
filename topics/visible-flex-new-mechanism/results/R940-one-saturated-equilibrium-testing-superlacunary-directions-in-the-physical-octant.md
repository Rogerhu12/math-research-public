# One saturated equilibrium testing superlacunary directions in the physical octant

**Proved.** We may choose the weighted objective of [the actual saturation theorem](./R940-actual-principal-curvature-saturation-almost-everywhere-with-no-exception-for-other-contacts.md) so that the limiting shape variation has a much larger transverse derivative and probes an arbitrary dense sequence of directions. This version will test open families of circular arcs. It retains the same log window, initial object, prescribed axes, and double displacement condition. Existence of a positive infimum is independent of this change of objective.

Let $\mathcal H$ be the eight coordinate sign changes. Take a fixed smooth nonnegative function $\chi$ supported in the closed positive octant, strictly positive on its interior with bounded derivatives, for example the product in the three coordinates of $\exp(-1/x^2)$ for $x>0$ extended by zero elsewhere. Let $d_l$ be unit directions from a countable dense set containing the three coordinate directions, each repeated infinitely. Put
$$
 \begin{split}
     K_l&=2^{8^l},\qquad a_l=K_l^{-1/4},\\
     B_l(X)&=\sum_{P\in\mathcal H}\int
         \chi(PX) f(d_l\cdot PN)\sin(K_l d_l\cdot PX)\,dA,\\
     S(X)&=\tfrac12+\pi^{-1}\arctan\sum_{l\ge1} a_l B_l(X).
 \end{split}                                                       \tag{1}
$$
Use the same cutoff $f$ as in [the local variation estimates](./R940-almost-every-point-of-a-critical-limit-must-saturate-curvature-or-have-an-actual-distinct-contact.md), in particular $f(y)=y$ for $|y|\le .7$ and $f=0$ for $|y|\ge.9$. In the initial octant, on a support with $|d_l\cdot N|<.7$, the variation of the corresponding summand is
$$
   \int (\nabla\chi\cdot d_l\sin(K_l d_l\cdot X)
             +K_l\chi\cos(K_l d_l\cdot X))\,N\cdot V\,dA .          \tag{2}
$$
This is the flux variation of the ambient field $\chi(x)d_l\sin(K_l d_l\cdot x)$. The other copies give the same contribution on an equivariant velocity with reflected supports. The letter $P$ acts on outward normals, with no choice of orientation sign in the reflected integral.

Use (1) in place of $S$ in the **zero heat weight** problem. Then for almost every allowed $R$ a positive infimum gives a single limiting sphere with (1)–(3) of the actual saturation theorem, for this new $S$, with the focal and diameter decomposition and the same conclusions on the measures. The focal mass lower bound there becomes $c h^{13/4}$ at $h=K_l^{-1}$ along the appropriate subsequence at almost every point.

## A finite truncation in the smoothing step

A direct infinite series differentiation along mean curvature flow would require a new estimate. Instead use the sequence of auxiliary objectives in (1) of [the smooth equilibrium theorem](./R940-an-equilibrium-of-true-reach-contacts-at-smoothness-above-two-derivatives.md) with $\tau_n=1/n$ and the **first $n$** summands inside the arctangent. The mean curvature derivative of each truncated $S_n$ is bounded by $C_n$ by the first estimate below and bounded speed. The constants of smoothing and of compactness may depend on $n$. For all $l$ one has with uniform $C$
$$
        |DB_l[V]|\le C K_l\int|V|,\qquad
        |DB_l[V]|\le C\int(|V|+|dV|).                             \tag{3}
$$
Indeed work with the rotated unit direction in the two estimates (3) of the local variation proof. The extra smooth cutoff has uniformly bounded derivative in space and contributes only the indicated lower order terms. In particular the derivative tail tends to zero uniformly on bounded $C^1$ velocities. This also applies to the iterated calibration test involving the approximating embeddings and the smoothings of the limiting one.

The infima are uniformly bounded nondecreasing functions of $R$ converging to the new infimum uniformly, by the denominator bounds, bounded area in the common log window, the vanishing heat coefficient and $\sum_{l>n}a_l\to0$. Thus the same Fatou subsequence in [the contact selection proof](./R940-vanishing-heat-weight-gives-a-nonzero-contact-stress-calibrated-by-the-limiting-immersion.md) gives uniformly bounded multipliers at almost every $R$. Only the common coefficient $c$, bounds on the costs and slope bounds enter that estimate. In passing to the limit on fixed variations use (3), first keeping finitely many terms then taking the uniform tail bound. All log compactness and contact formulas are unchanged.

For the small bumps in the selection and calibration arguments, take a point off the mirrors and the finite net and choose its image representative in the positive octant. There $\chi$ has a local positive lower bound. Use a repeated coordinate direction with normal component less than $.7$ in absolute value. Formula (2) then gives a lower bound of order $a_l h^3=h^{13/4}$ on the principal variation with an $O(a_l h^4)$ cutoff cost. The same Taylor tolerance absorbs the tapered displacement by (3). Both series errors are smaller order since
$$
      h^4\sum_{i<l}K_i^{3/4}=o(h^{13/4}),\qquad
      h^3\sum_{i>l}K_i^{-1/4}=o(h^{13/4}).
$$
The net and diameter terms remain $O(h^4)$. This supplies successively the nonzero mass needed for calibration, the circumferential redistribution of short contacts, and the exclusion of any positive-area exceptional set exactly as in the linked arguments. The multiplier of $D\sum a_l B_l$ in $b DS$ is a strictly positive constant for the one limiting sphere. It is the same for all subsequent tests.
