# Two terminal hard balls force unmarked motion of any admissible completion of diameter at most ten

Use the actual mixed-curvature translation disks of [the four planar seats](R940-one-complete-positive-curvature-metric-disk-unfolds-by-a-large-finite-amount-without-material-relabeling-and-fits-a-true-reflected-hard-window.md), with the lower disk reflected in \(z=h=-1.015\). For a completed family let \(D\) be the true initial diameter and suppose the terminal closed embedded sphere has reach at least \(D/10\) with the prescribed hard outside normals. For **every** such completion with \(D\le10\), the terminal image has larger diameter, and its Hausdorff distance from the initial image after *any* Euclidean rigid motion is greater than \(0.000268600470\). The bound increases to \(0.021235040731\) when \(D\le9.94046\). For \(D\le9.85\) it is \(0.053102761415\), and for \(D\le9.74\) it is \(0.091875487931\).

Let \(x=3297/1000,\ y=98289/100000\). The exact quantity \((x/3.3)^{128}+y^{128}\) belongs to \([.999911184068,.999911184069]\), so these are interior material points even on the open disk. Write \(A,U\) and \(B,V\) for its two planar generators at \(\lambda=.02\), where the horizontal parts are odd and the vertical parts are even. The upper point at \((x,y)\) is \((A,B,U+V)\), with specified outer normal \((n_x,n_y,-n_z)\). Set \(Z=U+V-h\). The lower point at \((-x,-y)\) has opposite horizontal coordinates, the reflected height and the corresponding reflected normal. For \(r=D/10\) the two interior rolling balls have center half-difference
\[
 W(r)=(A-rn_x,\ B-rn_y,\ Z+rn_z).
\]
The two balls lie in the bounded domain of the completed sphere. Its diameter equals that of its boundary (maximize projection onto the direction of a diametrical pair). Taking \(r'\uparrow r\) also covers equality at the reach. Thus \(D_{\rm end}\ge 2|W(r)|+2r\). Diameter is 2-Lipschitz in Hausdorff distance and invariant under \(O(3)\) and translations. Consequently
\[
 \delta_E \ge |W(D/10)|-2D/5 .
\]
The right side decreases by at least \(0.3(D_2-D_1)\) from \(D_1\) to \(D_2\), since its affine vector argument moves by \((D_2-D_1)/10\). This permits use of an *upper* bound for the actual initial diameter without assuming any stronger rolling radius than \(D/10\).

## A directed check at the original material labels

All geometry at the two points is one-dimensional. For either generator, let \(e\) denote its clipping threshold, \(k\) its rate, \(c\) its coefficient, and \(b(s)\) the actual clipped station of the hard model. Its tangent is \((\sqrt{1-v^2},v)\), where \(v=c\tanh(k b(s))\). The two triples \((e,k,c)\) are \((3.2,.99,.02)\) and \((.85,.3,2/3)\). The hard clipping has \(|b'|\le1,\ 0\le b\le e+.02\); its value is precisely \(e\) whenever \(s\ge e+.02\). On the two transition halves put \(t=(s-e)/.02\), \(z=2t\) on the first and \(z=2t-1\) on the second, \(p=z^3(1-z/2)\). The normalized station increment on the first half is \(t-3p/4\); on the second it is \(1/8-(t-1/2)/2+p/4\).

The tangent angle has absolute derivative at most \(ck/\sqrt{1-v^2}\), below \(1/49\) on the first generator and \(0.21\) on the second. For the second bound use \(\tanh(.3 b)\le .3(.87)\). The midpoint rule on a segment of length \(l\) split in \(n\) therefore costs at most \(L l^2/(4n)\) for each component, by integrating the distance to the midpoint. Each core interval uses \(4096\) panels, each true transition half uses \(32\), and the constant tail is exact. The true upper unit normal follows from the negative cross product of these exact two unit tangents. Its normalization denominator is \(\sqrt{1-v_x^2v_y^2}\).

The [integer verifier](../scripts/r940_bound_the_unmarked_diameter_gain_at_two_true_antipodal_donor_points_of_the_unfolded_translation_disks.cjs) uses 84-bit outward dyadics, integer square roots, and the positive exponential series to degree 62. Its tail for \(0\le x\le7\) is bounded by \(7^{63}/63!\cdot64/57\). No floating-point special function enters a bound. Reproduce with Node on source blob 169d13ebc4b0abe585d671bcdd97d4d1aa00922a (commit 0eebf705a947f82c3a88133f1956c1444c92f374). The complete integral enclosures are
\[
\begin{split}
 A&\in[3.296529216520,3.296554790501],\\
 B&\in[.977019127020,.977038304389],\\
 Z&\in[1.160544461234,1.160589212582].
\end{split}
\]
Their largest individual coordinate integration errors are \(1.279\times10^{-5}\) and \(9.589\times10^{-6}\). For \(D=10\) the certified componentwise lower bounds of \(W\) are \(3.276877714350,\ .810642629469,\ 2.146410922538\). Taking its Euclidean norm and subtracting four gives the first quoted bound.

This certificate applies to any choice of bridge obeying the two physical endpoint requirements. The closed U-shaped finite references and the fixed common-metric equations retain their independent hard-contact, reach and metric checks. In particular the bound supplies the unmarked displacement term as soon as a qualifying terminal closure exists.
