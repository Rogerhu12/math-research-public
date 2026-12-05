# The actual maximizing angle of the spindle polar donor and the two radial stopping collars

The size-bounded initial spindle uses the normalized support of two donors. At heights immediately below the upper polar disk the donor station first moves and then stops, the live analytic support mixes with a saved periodic quintic, and the prescribed physical mirror radii have their own short resealing collars. The derivatives below retain all three operations.

Write $b=Sh$, $a=(z-H+b)/b$, $g=(1-a^2)^{1/2}$. In a physical horizontal plane the upper donor oval is
$$
 C(z,u)=(F(g\cos u),bg\sin u),\qquad
 F(t)=S\int_0^t\sqrt{(1-h^2v^2)/(1-v^2)}\,dv.
$$
For a radial stopping clock $s(z)$ and prescribed mirror radii $A(z),B(z)$, let
$$
 v(z,\phi)=\left(\frac{A(z)\cos\phi}{F(g(s(z)))},\frac{B(z)\sin\phi}{b g(s(z))}\right),
 \qquad L(z,\phi,u)=v(z,\phi)\cdot C(s(z),u).
$$
The physical support $h(z,\phi)$ is the maximum of $L$ over $u$. At the unique strict maximum $L_u=0$, one obtains
$$
 h_i=L_i,\qquad h_{ij}=L_{ij}-\frac{L_{iu}L_{ju}}{L_{uu}},\qquad i,j\in\{z,\phi\}.
$$
These derivatives hold at fixed physical normal angle or height as indicated. Each differentiation in $z$ includes both the true radial stop and the two height-dependent normalization denominators. Since $v_{\phi\phi}=-v$, the physical horizontal radius of curvature of this normalized section is $h+h_{\phi\phi}=-L_{\phi u}^2/L_{uu}$.

An outward normal to $C$ is proportional to $(b\cos u,F'(g\cos u)\sin u)$. Thus the unit pair $(\cos u,\sin u)$ is the normalized vector $(v_x/b,v_y/F')$. Interval iteration using this identity encloses the maximizing point, including either coordinate axis. Checking a strict negative upper bound on $L_{uu}$ validates the stationary derivative formula. In this cap $0<h<1$, and for the primitive the nonnegative coefficients $d_n$ of $F'(x)/S$ as a series in $x^2$ satisfy
$$  d_0=1,\qquad 2n d_n=\sum_{j=0}^{n-1}d_j(1-h^{2(n-j)}). $$
The logarithmic derivative gives this recurrence. The coefficients are each at most one because multiplication of the binomial series of $(1-x^2)^{-1/2}$ by $\sqrt{1-h^2x^2}$ only subtracts nonnegative terms at positive orders. After retaining coefficients through $d_{m-1}$, the absolute tail in $F(x)/(Sx)$ is at most $|x|^{2m}/((2m+1)(1-x^2))$. This bound supplies directed values of the full support while the first and second derivatives of $F$ are elementary.

At the final mirror seam the exact signed discrepancy $D=P-C$ between the shared polynomial radius and the true axis radius is evaluated from its endpoint. On an interval to the left of that endpoint $b_*$, enclose $D''$ on the entire intervening set of polynomial spans and use
$$
 D'(z)\in D'(b_*)+(z-b_*)[D''],\qquad
 D(z)\in D(b_*)+(z-b_*)D'(b_*)+\tfrac12(z-b_*)^2[D''] .
$$
The first and second derivatives of the compact resealing switch then act on the same signed difference. The full support retains the separate signed angular area correction and all remaining nonnegative mix components.

## Directed evaluation on the size-bounded initial sphere

Run 47580418730, job 145863354145, enclosed 266,240 angular-height boxes and verified the two signed curvature pencils and the inner-offset flow on 29,756 of them. The test radius is exactly 356055/1000000. The height domain is [191880781896272533/144115188075855872, 3085957409862983/2251799813685248]; the number of unresolved boxes is 236,484. The full-circle passing intervals and every unresolved angular index are in the retained partition. Scientific wall time was 26.798230806000007 seconds. Artifact 15956824928 contains 25384 bytes with SHA-256 `59568e7fa59b49e8e96363364a4eaf3b30235f4da693fb138e056e86fc56349b`.

## Coverage of the upper donor through its final stopped station

Put \(m=g(s(z))^2\), \(c=\cos u\), and write \(F(x)=SxR(x^2)\). In the same normalizing coordinates the horizontal curve has components
\[
 A(z)c\,\frac{R(mc^2)}{R(m)},\qquad B(z)\sin u .
\]
The ratio absorbs the common factor \(g\) before differentiating in \(z\). This matters in the last four millimeters of the stopping clock, where separate numerator and denominator bounds on their second derivatives lose the cancellation. The angular maximizer still uses the stationarity and strict-concavity tests above. The stopped station, its two mirror radii, their literal end collars, the angular correction, and the outer radial gauge remain the physical ones.

The coefficients of \(R\) are \(d_n/(2n+1)\). For its \(k\)-th derivative the positive tail after index \(N-1\) is bounded by replacing \(d_n\) by one. Beyond \(N\), consecutive terms of that upper series have ratio at most \(m(N+1)/(N+1-k)\). The actual argument interval is intersected with its known range \(m\ge0\) before evaluating the series. Strict interval lower bounds on \(R(m)\) justify division. Directed squaring of a real interval that straddles zero is intersected with the nonnegative half-line for the same reason.

Run 47583017282 tested 945,936 children of the previously unresolved boxes. It passed 839,440 and localized the remaining 106,496 to the upper normalized station transition. Run 47583730077, job 145873835286, then passed each of its 212,992 new angular children and accounted for another 1,916,928 equivalent boxes by inheritance. The unresolved count is zero over the full circle and the exact height interval printed in the preceding section. The second run took 29.657586696 scientific seconds. Its source blob is `f8c35931b0e6ea0c0eb4ef1a5ae3b7e3a6367352` and artifact 15959717501 contains 10,303 bytes with SHA-256 `e7cb19a171b8a7a36899d323bb2daaa5d440f48d172deea3f54e41d86e73831a`.

The completed adjacent bands start at height 1.035 and meet this upper transition at exactly the same rational endpoint. Together with the analytic upper hard disk this verifies both signed curvature inequalities at radius 0.356055 and the positive quadratic inner-offset flow all the way from height 1.035 to the upper pole. Reflecting gives the corresponding lower half. These results remain local to the stated parts of the fixed initial sphere. The central free bridge below height 1.035 still enters the global reach test.

On the separate height interval [0.6,1.035], run 47583337401 first passed 72,802 of 543,744 boxes. On its outstanding cells, run 47584112365, job 145875040240, used the cofactor of the ambient differential to enclose the oriented transformed normal. It passed another 848,916 of 1,883,768 children; 291,208 equivalent children pass by inheritance and 1,034,852 remain unresolved. Scientific time was 154.1903077 seconds. Artifact 15959836958, 115,328 bytes, SHA-256 `e308d35bff5760e3f5fe483bbfd8f2cf9e27c273ac6ba4e19bc3822701fca16c`, contains the remaining indices. An unresolved interval is available for a sharper test and gives no curvature counterexample by itself.
