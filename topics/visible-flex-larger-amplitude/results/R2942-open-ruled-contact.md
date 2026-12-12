# R2942. Failure of descent forces an open double patch or an open ruled patch

For the fixed initial metric of R2902, a positive peak below one can be **strictly reduced to first order**, unless at some positive time there is an open double-contact patch or an open patch of single contacts foliated by straight image segments in their active direction. This uses only spatial $C^2$, even for a closed nowhere-dense contact set of positive area. In the latter case of the alternative the straight rulings are required on the moving image.

**Proof.** Take the two nonnegative stresses of R2906, with equal nonzero ambient divergence supported on the simultaneous contacts. In an orthonormal principal frame $u,v$ of the relative form on the moving image near such a point write the stresses $u^{\otimes2}m,v^{\otimes2}n$. As in R2906, take coordinates $(s,r)$ with $u=a\partial_s,v=b\partial_r$ and positive continuous $a,b$. Use the pushforwards of the measures in these coordinates, without changing their names. Put $k_u=v\cdot D_u u,\ k_v=u\cdot D_v v$. Projection of the divergence identity onto $u,v$ gives
$$
 \partial_s(am)=k_v n,\qquad \partial_r(bn)=k_u m .
$$
The normal projection is $h_{uu}m=h_{vv}n$ with $h$ the second form. If this last measure is nonzero, both normal curvatures are simultaneously nonzero at some point of its support. Comparability on a smaller box gives an open double patch by R2906.

Otherwise the common divergence has a nonzero tangential component. Interchange the two roles if necessary and orient $r$ so $k_u>c>0$ on a rectangle meeting the support of $m$. Take a nonnegative smooth cutoff $\chi\le1$ of $r$ supported strictly inside the rectangle, giving nonzero mass to $am$. The projection of $\chi am$ on $s$ has locally BV density because its derivative is a measure by the first identity. A nonnegative nonzero such density is bounded below almost everywhere on some open subinterval $I$ by a positive constant, by choosing a positive continuity point of its BV representative. Hence the projection of $\chi k_u m$ dominates $\epsilon\,ds$ on $I$ for some $\epsilon>0$.

Now let $\psi\ge0$ be any smooth test supported in $I$. The projection of $\psi bn$ on $r$ has a nonnegative nondecreasing density since its derivative is the projection of $\psi k_u m$. Above the support of $\chi$ the density is at least $\epsilon\int_I\psi\,ds$. Thus **the support of $n$ fills an open strip**. It lies in the closed negative contact set. In absence of a double patch there is an open subrectangle disjoint from positive contacts. There $m=0$, so $h_{vv}=k_v=0$ throughout by full support and continuity. Consequently $D_vv=0$ there, as asserted.

In particular it suffices to exclude open constant relative spectra with both signs and open straight rulings. There is no need to rule out all curves on the zero-mean-curvature locus or impose analyticity of a trial correction. This provides no uniform step size.
