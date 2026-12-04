# The regular-pole balance at every potential spherical receiving latitude

For a rotational material metric \(dt^2+p^2du^2\) let \(v=p_t,\ K=-p_{tt}/p,\ \mathcal E_c=v^2+p^2K\). Orient the meridian and its mixed second-form entry \(m\) consistently. A half-turn invariant annulus has nonconstant Fourier frequencies \(k=2,4,\ldots\). Assume the hypotheses on regularity of the [signed curvature-gradient balance](R938-a-signed-curvature-gradient-balance-for-a-complete-waist-to-pole-annulus.md), including both Codazzi equations. In that notation
\[
 L_0=p\langle\ell\rangle,\quad M_0=p^2\langle m\rangle,\qquad
 L=p\ell=L_0+\operatorname{Re}\sum_{k>0} L_k e^{iku},\qquad
 M=p^2 m=M_0+\operatorname{Re}\sum_{k>0}iB_k e^{iku},
\]
\[
 H_k=(v/p)B_k-kL_k,\qquad
 I=L_0^2+v^2+M_0^2/p^2+\tfrac12\sum_{k>0}|L_k|^2.
\]
Use the same denominator at **every** interior latitude:
\[
 Z=I-\tfrac12\sum_{k>0}\frac{|H_k|^2}{k^2-1}.
\]
For \(E_g=\ell n-m^2-K\),
\[
 \boxed{\displaystyle Z_t=2vp\langle E_g\rangle+
       \frac{\mathcal E_c-1}{p^2}
       \sum_{k>0}\frac{\operatorname{Re}(\overline H_k B_k)}{k^2-1}.} \tag{1}
\]
In fact the cited identities give
\(I_t=2vp\langle E_g\rangle+p^{-2}\sum\operatorname{Re}(\overline H_k B_k)\) and
\((H_k)_t=(k^2-\mathcal E_c)B_k/p^2\). Subtraction gives (1). Its denominators remain positive even when the physical variable \(pp_{tt}-v^2\) passes through a resonant value. Reversing the meridian direction changes both \(v,m\) to their negatives, hence preserves \(Z\). If \(v,m\) are archived in the southward orientation while the coordinate increases northward, the right side of (1) acquires a minus sign for that coordinate derivative.

A regular constant-positive-curvature disk with the same radius, slope, and radial second derivative can meet this latitude only if \(|v|<1\), \(\mathcal E_c=1\), and \(Z=1\). Indeed its meridian must have curvature \((1-v^2)/p^2\) at its rim. Throughout that entire disk \(\mathcal E_c=1\); Gauss makes (1) vanish, and a bounded second form at the regular pole gives \(Z\to1\). This applies to acute and obtuse disks. For the northern disk with recorded southward \(v\), its polar angular radius is \(\arccos v\). At any actual true annular station with \(\mathcal E_c=1\), (1) also gives \(Z_t=0\). Changing only the location of the cut has zero first-order effect on this discrepancy at that station. The mode contributions in (1) can be integrated on an already attained annulus to select an interval for an actual change of the interior meridian profile. They differentiate along a fixed profile. The dependence of the fields \(H_k,B_k\) on the changed profile must also be accounted for when computing its first variation.

## Selecting an exact scalar matching point by a short change of profile

Suppose a true periodic Cauchy annulus has been obtained on a neighborhood of a compact interval of cut positions \([a,b]\), with \(p>0,\ |v|<1\), and has \(Z(a)-1\) and \(Z(b)-1\) of strictly opposite signs. Assume its data extend in \(u\) to a common complex strip with bounded analytic norms and that \(|\ell|\) stays uniformly positive on the real circle. For each starting position insert a new short radial interval of width \(\delta\). Use a smooth cutoff equal to zero near the initial end and one near the terminal end to interpolate the **curvature** between the continued original curvature and \((1-v^2)/p^2\), where the latter uses the **new** \(p,v\). Solve \(p_t=v,\ v_t=-pK\) with the original initial conditions. The radial profile and its derivatives match at the initial end. On a neighborhood of the terminal end,
\[
 ( (1-v^2)/p^2)_t=0,\qquad \mathcal E_c=1 .
\]
All cut positions use the same cutoff rescaled to width \(\delta\). For sufficiently small positive \(\delta\), the entire new intervals have \(p\) bounded away from zero, \(|v|<1\) and bounded curvature, uniformly in the cutting parameter.

The analytic-in-angle Cauchy continuation applies uniformly on a narrower strip. In particular the equations for \(A=1/\ell,\ B=m/\ell\) involve \(p,v,K\), one angular derivative, and no time derivative of \(K\). The Fourier–Galerkin estimate on a shrinking strip in the [equatorial band construction](R938-the-real-quarter-turned-equatorial-band-continues-along-two-whole-developable-annuli-to-explicit-registered-rims.md) gives a common positive existence interval from the bounded input norms and curvature. Equivalently the analytic-scale Cauchy theorem and uniqueness on a narrower strip give continuous dependence on the compact parameter. Shrink the original strip first to ensure the reciprocal used in \(A\) stays bounded. For the shrinking cutoff width, the loss in strip width is uniform and the change of \(A,B,p,v\), measured on a further smaller strip, tends uniformly to zero with \(\delta\). This last estimate uses the uniform bound on the time derivatives on the smaller strip. The curvatures at the new terminal end need not tend to their original values. Importantly \(Z\) uses only \(\ell,m,p,v\). Thus the new terminal \(Z-1\) still has opposite signs at the two parameters. Continuity supplies a cut parameter for which its exact terminal values satisfy **both** scalar receiving identities. This selects a new fixed reference after the search. The full angular tangential trace still has to agree with the intrinsic positive-disk boundary map for the actual shear, and the joined position and family still need their spatial and material bounds. Without a true sign bracket this conditional construction supplies no such parameter.

## Verifying the scalar test on full finite traces

For an equatorial field with the vertical mirror symmetries, write
\(\ell=l_0+\sum l_k\cos ku,\ m=\sum m_k\sin ku\).
At any given \(P,v\),
\[
 Z=v^2+P^2\left(\|\ell\|_2^2-
       \tfrac12\sum_{k>0}\frac{(k l_k+v m_k)^2}{k^2-1}\right),
\]
where the norm uses normalized angular measure. Suppose \(q,r\) are finite cosine and sine approximants for \(\ell,m\). For finite registered trigonometric fields \(A,B\) specifying \(\ell=1/A,\ m=B/A\), let \(a_*>0\) be a validated lower bound for \(|A|\). Absolute sums of the Laurent coefficients of \(Aq-1\) and \(Ar-B\), divided by \(a_*\), bound the two uniform errors \(e_l,e_m\). This pays for all frequencies of the quotients. Let \(d_q\) denote the square root of the displayed modal sum with the factor \(1/2\) for \(q,r\). The norm of its change is at most
\(d=(2 e_l+|v| e_m)/\sqrt3\), since \(k/\sqrt{k^2-1}\le 2/\sqrt3\) for the nonconstant even frequencies. The resulting absolute error in \(Z\) is at most
\[
 P^2\{e_l(2\|q\|_2+e_l)+d(2d_q+d)\}.
\]
This gives an interval for an entire finite input and, by adding any independent error radii for \(\ell,m\), a test for nearby continuous inputs at the same \(P,v\). Comparisons across resolutions alone do not certify such error radii for a true Cauchy solution.
