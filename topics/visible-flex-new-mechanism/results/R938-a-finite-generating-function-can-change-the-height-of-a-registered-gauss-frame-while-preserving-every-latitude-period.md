# A finite generating function changes the registered tangent frame on the Gauss sphere

**Proved.** Let a marked Gauss field and its parallel tangent frame on a rotational annulus have spherical coordinates $(\Theta,Z)$ and tangent angle $\phi$. Write $t=-P_s$. Assume $|Z|<1$ on the working chart and
$$
 d\phi=t\,du-Z\,d\Theta,\qquad e=\cos\phi\,e_\Theta+\sin\phi\,e_Z,
 \qquad T=N\times e .
$$
The following sphere maps preserve the signed Gauss area and this connection identity. With the mirror hypotheses below, they also preserve the zero spatial period of every latitude while changing the integrated meridian height. They apply directly to a registered field given in its original material coordinates, including when the new longitude ceases to be an increasing angular parameter.

Let $g$ be an odd, $\pi$-periodic smooth function of longitude and let $\chi$ be smooth with compact support in $-1<Z<1$. If $a$ is a real number with $|a|\|g'\|_\infty\|\chi'\|_\infty<1$, define
$$
  Z=z+a g'(\Theta)\chi(z),\qquad
  \theta=\Theta+a g(\Theta)\chi'(z),\qquad
  A=a g(\Theta)\bigl(z\chi'(z)-\chi(z)\bigr).
$$
For every $\Theta$, the first equation has exactly one $z$ and is the identity near both poles. For every $z$, the second equation is strictly increasing in $\Theta$ and has degree one. Solving them in the opposite order thus gives the global inverse. On the complement of the spherical chart extend by the identity at the poles. With $G(\Theta,z)=\Theta z+a g(\Theta)\chi(z)$, one has
$$
 dG=Z\,d\Theta+\theta\,dz,\qquad z\,d\theta-Z\,d\Theta=d(z\theta-G)=dA.
$$
The last expression is single valued on the circle. Taking an exterior derivative proves preservation of spherical area. Set $(\bar\Theta,\bar Z,\bar\phi)=(\theta,z,\phi-A)$ and form the new frame using the spherical basis at $(\theta,z)$. It satisfies $d\bar\phi=t\,du-\bar Z\,d\bar\Theta$. All changes vanish in any collar whose normal image stays outside the closed support of $\chi$. The same applies to any finite composition; its potential is the sum of the successive potentials evaluated at the successive image points.

For each original material coordinate derivative, the exact formulas for the two new spherical coordinate derivatives are
$$
 D=1+a g'(\Theta)\chi'(z),\qquad
 dz=\frac{dZ-a g''(\Theta)\chi(z)d\Theta}{D},\qquad
 d\theta=D\,d\Theta+a g(\Theta)\chi''(z)dz .
$$
They determine both derivatives of the actual normal and, with the connection identity, those of both tangent vectors. For example, with $b=\sqrt{1-z^2}$ and the standard orthonormal latitude-longitude basis one has $d\bar N=b\,d\theta\,e_\theta+(dz/b)e_z$, where $e_z$ here denotes the unit spherical tangent of increasing height. These identities give actual curl and normal-derivative diagnostics of the composed field.

Suppose the half turn shifts the input longitude by $\pi$ and rotates the horizontal world vectors by $\pi$. Suppose the material reflection reverses longitude and tangent angle, preserves height, and reverses the oriented latitude tangent under the corresponding world reflection. Oddness of $g$ and evenness of $g'$ show respectively that $(\theta,z,A)$ transforms to $(-\theta,z,-A)$ under reflection and $(\theta+\pi,z,A)$ under the half turn. Thus the transformed $P e$ has identically zero horizontal angular mean by the half turn and identically zero vertical angular mean by reflection. This proves the full spatial period at every latitude under these exact symmetry hypotheses. A finite surrogate with symmetry error needs its own period measurement.

In any interior region where $g=\pm1$ and $\chi=1$ on neighborhoods, the map fixes the normal and changes $\phi$ by $\pm a$. The opposite phase changes on paired material regions preserve the angular period. The preferred right pole changes according to the actual integral of the resulting $P\bar T$. Both true height and the size of the two normal derivatives depend on the field on the transition regions. The identities alone give neither a permitted end height nor a curvature or tube bound there.

[Parallel frame and Cartesian integration](R938-one-registered-Gauss-field-gives-a-clamped-Cartesian-annulus-and-a-frequency-resolved-bound-on-its-actual-metric.md)
