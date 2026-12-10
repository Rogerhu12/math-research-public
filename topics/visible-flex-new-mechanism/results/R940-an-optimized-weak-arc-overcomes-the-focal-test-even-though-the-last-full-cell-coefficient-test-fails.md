# A corrected angular clock passes until arrival, not just at sampled longitudes

Start from the [unrestricted 62 steps](../notes/2026-12-10-the-signed-shoulder-escapes-the-tiny-saddle-but-its-actual-center-also-forces-focal-failure.md) with the [new system](../scripts/r940_control_the_forced_meridian_radius_and_the_arrival_of_the_end_waves_in_a_new_physical_disk.py) and [its parameters](../computations/20261210-the-real-circular-wave-travel-and-first-three-curvature-cells.json). Charge the convex hull of the first three derivative-pair polynomials, and separately price insufficient characteristic travel. After 27+42 steps the independent spectral maximum .04837673, scaled Gauss maximum .399243 and physical focal ratio .982079 are numerical only; the radius was 1.462680 and mark .884996. The full three-cell coefficient test still gave 1.017627. It over-tests the radial continuation: the exact arc signal has already arrived before the end.

In the notation of the [forced circular formula](R940-the-actual-tied-positive-waist-forces-a-focal-failure-inside-its-first-spline-cell-before-either-end-wave-arrives.md), use the retained $L=2.2468401090199634$, $C=.9684859817356399$, $k=.2870497237001815$. On $t=17(1-y)$ the clamped cubic coefficients of $J_{yy}$ through $t=2.5$ are
$$
 0,\ .0494117647,\ 5.5226842464,\ 3.3883402968,\ .0195958645,\ 15.8129695996.
$$
These are the actual first cubic coefficient and full shoulder entries of the trace, not the control points of $J$. They also follow by two spline differences of the full quintic after adding the endpoint polynomial by its blossom. The first coefficient is identically zero. Thus $p=j''>0$ off zero and increases initially, $j(0)=1$, $j'(0)=0$. The following integer check encloses each printed nonzero coefficient to within three millionths and the other inputs by the printed bounds.

For $0\le t\le5/2$ the [reproducible BigInt enclosure](../scripts/r940_check_the_rotational_clock_up_to_true_arrival_on_the_repaired_three_cell_disk.js) returns:


```
889389648412 3223211666985 950847441761 187047623034 1026300336855
```

In order (units $10^{-12}$), these are a lower bound on the clock, upper bounds on curvature, its focal ratio at .295, $j'$ and $j$. Every step uses the lower and upper weights of the clamped cubic de Boor recursion on the entire interval. The denominator $L^2 C$ converts $J_{yy}$ to $p$. Upper $p$ advances upper $j'$ and the right derivative advances upper $j$. Lower $p$ advances lower $j'$. The travel increment uses the left lower $j'$, right upper $j$, and lower $p$ in $\sqrt{p/[j(k^2-(j')^2)]}$. The curvature bound uses upper $p$ and right upper $j'$; square roots and divisions round outward.

Thus the travel exceeds .88938, more than $C(\pi/2-.758)<.78719$, with $j'<.18705$, and the required meridian focal ratio stays below .951. The other focal ratio is bounded by $.295k$. This proves the circular test on the initial sector where comparison applies. It is not a construction across any other inflection, and does not certify an actual common metric on the full disk. The updated array whole-seat-profile-1.npz is in artifact 16423508864, SHA256 dfec675711c46d2d8550cecb683ea57a3e7cad5ee6402d30752e5ad440d4eebf.
