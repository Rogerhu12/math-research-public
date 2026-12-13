# Identical whole rim clocks still leave a pointwise interior conformal-density test at scale \(e\log(1/e)\)

Let two actual physical annuli have the same conformal modulus and identical harmonic rim clocks on their matched material edges, modulo the common angular origin. Exponentiating their genuine cylinder coordinates gives one plane annulus \(A=\{1<|z|<R\}\). Write the metrics there as \(m_i(z)|dz|^2\). Suppose some registration extending the rim matching makes the two metrics fit one positive tensor to relative error \(e<1\). The unknown map \(F:A\to A\) in the true coordinates fixes both boundary circles pointwise. Set \(K=(1+e)/(1-e)\). Its physical area distortion is in \([K^{-1},K]\); its Euclidean singular-value ratio is at most \(K\), since the two physical factors are conformal. In particular \(\|\mu_F\|_\infty\le e\).

For \(z,z'\in\overline A\) let \(h=|z-z'|>0\) and set
\[
  d=3.54Re,\qquad  u(h)=\frac{2e}{1-e}\log(6R/h),\qquad h_\pm=h\,e^{\pm u(h)} .
\]
Then
\[
        |Fz-z|\le d,\qquad h_-\le |Fz-Fz'|\le h_+.                    \tag{1}
\]
These estimates control the actual registration point by point and at the scale of any chosen probe disk. They only require the true rims to match; the interior can be freely registered. If the physical rim correspondence is orientation reversing, first change the sign of the angular coordinate of one annulus to obtain the orientation-preserving map in this statement.

## The normalized Beltrami estimate

Extend \(F\) by the identity to the complementary disk and the exterior. The extension is quasiconformal; the boundary traces agree and the weak derivatives glue across the two smooth curves. For \(0<e<1\) solve the plane Beltrami equation for \(\mu_\lambda=\lambda\mu_F/e,\ |\lambda|<1\), with principal normalization \(f_\lambda(z)=z+O(1/z)\) at infinity. The principal solutions are homeomorphisms and \(f_\lambda(z)\) is holomorphic in \(\lambda\) for each \(z\); \(f_0(z)=z\), and uniqueness gives \(f_e=F\). One may equivalently pass from maps normalized at three points to the principal normalization using the exterior Laurent coefficients. [L. Ahlfors and L. Bers, *Riemann's mapping theorem for variable metrics*, Annals of Mathematics 72 (1960), 385–404](https://doi.org/10.2307/1970141).

All \(f_\lambda\) are univalent on \(|z|>R\). After scaling by \(R\), write the exterior expansion as \(w+\sum_{j\ge1}a_jw^{-j}\). The area theorem gives \(\sum j|a_j|^2\le1\): integrate the area enclosed by the image of \(|w|=s>1\) via the Laurent series and let \(s\downarrow1\), using nonnegative enclosed area. Hence on \(|z|=2R\),
\[
       |f_\lambda(z)|\le R(2+\sqrt{\log(4/3)})<2.54R .
\]
The entire image of \(|z|\le R\) satisfies that same bound because it lies inside the image of the larger circle. For fixed \(|z|\le R\), Schwarz's lemma applied to \(f_\lambda(z)-z\) yields the displacement in (1). For distinct \(z,z'\) the difference \(f_\lambda(z)-f_\lambda(z')\) is holomorphic and nowhere zero. The positive harmonic function
\[
         \lambda\longmapsto\log(6R/|f_\lambda(z)-f_\lambda(z')|)
\]
has value \(\log(6R/h)\) at zero. Harnack's inequalities at \(\lambda=e\) give the two chord bounds in (1). At \(e=0\) the principal map is the identity.

## Physical local areas

Consider \(D_h(z)\) compactly inside \(A\), and assume the comparison disks \(D_{h_+}(Fz)\) lie inside \(A\), for instance by imposing boundary clearance \(d+h_+\). By the Jordan boundary and (1),
\[
     D_{h_-}(Fz)\subset F(D_h(z))\subset D_{h_+}(Fz).
\]
Consequently the exact necessary test at these scales is
\[
 \frac1K\int_{D_{h_-}(Fz)}m_1
      \ \le\ \int_{D_h(z)}m_0
      \ \le K\int_{D_{h_+}(Fz)}m_1,\qquad Fz\in D_d(z).              \tag{2}
\]
One may minimize and maximize the two target disk integrals over the explicit possible center window, without estimating any derivatives of a putative registration.

For example, if \(|\Delta m_i|\le B_i\) on the indicated compact neighborhoods, disk averages differ from the center value by at most \(B_i h^2/8\) at radius \(h\), by radial integration of the mean-value identity. If \(L_1\) bounds the gradient of \(m_1\) on the center window, (2) implies the pointwise upper test
\[
  m_0(z)\le B_0 h^2/8+
       K e^{2u(h)}
       \big[m_1(z)+L_1d+B_1h_+^2/8\big].
\]
The lower test uses \(-B_0h^2/8+K^{-1}e^{-2u(h)}
[m_1(z)-L_1d-B_1h_-^2/8]\). On any fixed compact subannulus with fixed bounds on the densities and these derivatives, take \(h\) proportional to \(\sqrt e\) to get \(|m_0(z)-m_1(z)|\le C e\log(1/e)\) as \(e\downarrow0\). Bounds on first derivatives alone give the same order by pricing the disk mean error by \(L_i h\) and taking \(h\) proportional to \(e\). The curvatures or smoothness of the unknown registration enter none of the estimates.

A small common metric error in the given conformal registration is a sufficient upper test when the true densities are close. Inequality (2) supplies the complementary necessary test under arbitrary freedom in the interior. An [actual four-cylinder example](R940-growing-two-small-bulges-detects-more-than-six-ppm-with-the-outer-clocks-exactly-fixed.md) prices a definite violation in this latter setting.
