# A 2.478-wide inner wall with the entire closed initial chord test

**Proved.** On the [long-bar inward U](./R940-all-hard-labels-of-the-long-bar-U-with-inward-turn-1-95-pass-the-initial-closed-distance-test.md) increase the inner material wall on both arms to **all $|v|\le1.239$**, keeping the outer wall $|v|\le.10$, the two full caps, the complete central thin collar and the [saddle portions](./R940-the-whole-inward-arm-boundary-distance-test-extends-to-the-moving-saddle-on-both-roofs.md) through $|v|\le1.326$ at initial angles $[1.84,1.90]$. The positions in this entire set have a common exact metric. The actual initial intrinsic distance on the closed surface dominates every later chord of any two of those labels up to a factor $1+\epsilon$ for arbitrarily small prescribed $\epsilon>0$. The piecewise smooth limit allows $\epsilon=0$. This keeps the [joint geometric bounds](./R940-a-rotating-rigid-saddle-on-both-roofs-of-an-inward-turning-U.md) $D_0<9.97$, reach $>1$, material displacement $>3.014$ and unmarked displacement $>1.75$, and the integral identities. Only the chord tests on the newly specified part are proved here. Interior metric agreement remains open.

Use $B=2.24$, $b=1.01$, $r=B-b$, $R=B+b$, $\delta=1.95$, $P=1.29$, $L=2.2$, $E=1.24$, $H=1.30$. The inner and outer half widths are denoted by $h=1.239$ and $g=.10$. For the limiting arms keep the conventions and labels of the long-bar proof. The larger inner wall is produced by the same scaled negative-curvature solution, since $h<H$. Reserve equality neighborhoods of both walls for the smooth transition. The common circular region in the wall proof and its Cauchy agreement are unchanged, since the consumed longitudinal width tends to zero even over this larger height. For the independent arm clocks cut paths at the rigid sections as before. It suffices to pay each portion inside one arm with that arm's clock.

Inner-to-inner chords use the flat product lower bound with inner longitudinal label and profile arclength. The prescribed saddle to inner comparison in the preceding proof used fixed inner label, constant height and radius $r$ on the inner wall, with no need for a height cutoff smaller than $H$. The other comparisons between old labels are unchanged. It remains to handle the inner wall against the transverse ends and the outer wall. We consider paths in the arm. Crossings of its end sections then give the full closed result by the triangle inequality.

## Inner wall and either full transverse section

Use the decomposition of the long-bar proof from a transverse section. A travel toward the inner mark has straight length $d$, a turn $\gamma\le\delta$, and possibly another straight $e$ only at $\gamma=\delta$. If $\gamma>0$ we have $d\ge1.239$, allowing small trims of both straight germs. Write $u$ for the folded profile angle of the transverse mark measured from the inner side, $x=1-\cos\gamma$, $z=1-\cos u$. The difference of the squared transverse circle distance and the squared transverse chord is at least
$$
         2b(H-h)(u-\sin u)+b^2(u^2-2z).
$$
Indeed a transverse path reaching the round part must traverse at least $H-h$ of straight wall and a circular subarc of angle at least $u$. For the opposite flat wall it includes the full semicircle and this straight. The same holds for opposite height signs since it must use one of the two shoulders. Extending a subarc cannot decrease this difference. In particular no large opposite-sign subtraction is required.

Subtracting the squared chord from the squared flat-product bound as in the long-bar proof gives at least
$$
  2rd(\gamma-\sin\gamma)+r^2(\gamma^2-2x)
      +2b(H-h)(u-\sin u)+b^2(u^2-2z)-2rbxz .                     \tag{1}
$$
The possible extra straight adds $2e[d(1-\cos\delta)+r(\delta-\sin\delta)-bz\sin\delta]\ge0$. For zero turn the inequality is immediate.

For $0<t\le\pi$, $w=1-\cos t$, we have
$$
 t-\sin t\ge\max(1/2,2/(3t))w^2,\qquad t^2-2w\ge w^2/3.
$$
For the first coefficient $1/2$ differentiate. For the second use $\int_0^t(1-\cos s)\,ds\ge tw/3$ by concavity of $\sin(s/2)$, then $t^2\ge2w$. The last inequality follows by substituting $t=2\arcsin\sqrt{w/2}$ and using $\arcsin a\ge a+a^3/6$. Hence (1) is nonnegative if $\gamma\le.44$ or $u\le.15$: the two quadratic coefficients
$$
       2r(1.239)\max(1/2,2/(3\gamma))+r^2/3,\quad
       2b(.061)\max(1/2,2/(3u))+b^2/3
$$
have product greater than $(rb)^2$ in either range. In the remaining rectangle the [calculation](../scripts/r940_full_inner_wall_slope_and_rim_test.js) uses lower endpoints in all positive terms of (1) and upper endpoints in the negative product. This gives 75655 nodes and 37828 positive leaves, depth at most 24, every computed lower bound above $10^{-5}$.

## The two walls

Write $W=2H+\pi b$, $V=W-g-h$. Take a path from the outer mark of longitudinal arclength $m$ to the inner mark of longitudinal arclength $n$ measured from the central section. Fold the height by reflection. Clamp transverse arclength from the outer wall to $[g,W-h]$, subtract $g$ and denote the result by $v$. This gives $0\le v\le V$, with endpoints $0,V$. The clamped parts were vertical with the same longitudinal coefficients as their replacements. On the initial bend write
$$
 \rho(v)=B+b\cos(\operatorname{clip}((v+g-H)/b,0,\pi)),\qquad
 G(v)=\int_0^v\sqrt{1-(r/\rho(w))^2}\,dw .
$$
Define $\alpha_S(l)=\operatorname{clip}((l-P)/S,0,\delta)$ and $F_S(l)=\max(0,P-l,l-P-S\delta)$, where $S=R,r$ according to wall. The flat lower bound is
$$
       \sqrt{(m-2b\alpha_R(m)-n)^2+V^2}.
$$
We improve it wherever $a=|\alpha_R(m)-\alpha_r(n)|>0$.

In addition to the intervening bend the path must pay initial straight lengths $f=F_R(m)$ and $e=F_r(n)$ at its ends. Clamp to the axial station interval of the endpoints, then take the bend portion from last entry before first reaching the other end of this angular interval. Excursions on either side can be projected onto that side's straight by clamping station: beyond the straight this keeps just transverse speed. This includes zero-length straights. On the bend use the covector
$$
                \pm r\,d\alpha+G'(v)\,dv ,
$$
of norm one, taking the sign giving positive longitudinal integral. For initial and final bend values $z,w$ this pays $ra+G(w)-G(z)$. No monotonicity in $v$ is required. Thus a second lower bound is
$$
 ra+\min_{0\le z\le V}\{\sqrt{f^2+z^2}-G(z)\}
   +\min_{0\le w\le V}\{\sqrt{e^2+(V-w)^2}+G(w)\}.              \tag{2}
$$
This argument treats either order of the two axial endpoints.

For $K=1024$ the script uses right sums for $G$ on equal steps $d=V/K$. The integrand decreases between 1 and 0, so their deficit at every grid point is at most $d$. In the two minima only the negative sign requires subtracting that allowance. Each continuous minimum is approximated from above on the grid within $d$ since the objectives are 2-Lipschitz. The script subtracts $3d+.001$ in (2).

Take the larger lower bound against the target chord given by formula (1) of the long-bar proof with height difference bounded by $h+g$. Use 128 intervals on each of the ranges $0\le m\le P+L+E+R\delta$, $0\le n\le P+L+E+r\delta$, $0\le c-P\le L$ where $c$ is the current length of the first straight. The script checks 2146689 triples. The minimum computed surplus exceeds $.2307$. For continuum transfer use the actual initial distance within the arm, which is 1-Lipschitz per label at fixed height; the target chord is as well. The chord is 2-Lipschitz in $c$ by subtracting the common translation velocity from both point velocities. Thus nearest-grid error is at most
$$
            (2(P+L+E)+(R+r)\delta+L)/128<.160 .
$$
This transfer uses neither regularity of the selected bound nor any continuity of a choice of best bend entry. At a near equality of angular coordinates one may also use (2) with $a=0$ whenever the straight decomposition remains valid. In the program two exactly common straight coordinates give the same clipped angle $0$ or $\delta$ and use the flat bound. The rational grid has no other points at the transitions (substitute the endpoint formulas), so floating-point classification at a clipping end costs no ambiguity. If two interior angles coincide, both $f,e$ vanish and (2) remains a lower bound since its two minima sum to at most $V$ by taking $z=w$.

## Arithmetic and actual surfaces

The program runs without inputs under Node. Sine and cosine are evaluated by degree-32 Taylor recurrence on absolute arguments below $3.142$. The omitted tail is less than $3.142^{33}/33!$. Products of subsequent recurrence ratios are bounded by $\exp(3.142)$, and the sum of absolute terms is bounded by the same number. With binary64 unit roundoff $2^{-53}$, even allowing $200$ elementary errors per term and the rounding of the arguments, the function error is below $10^{-11}$. The subdivision in the rim test has depth 24, so endpoint error there is below $10^{-12}$, and substitution in (1) costs below $10^{-8}$. For the wall test the uniform lower radius $1.23$ gives error below $10^{-9}$ in the squared slope, hence below $.000032$ in its clipped square root. Either integral then costs below $.00015$ including summation, so $.001$ covers both, including square roots of the straight sums and the elementary operations in the target comparison. In particular a conservative remaining gap exceeds $.06$.

Finally take the smoothings, positive density, collar trims, integral adjustments and scaled stretch in the order of the cited constructions. The uniform inner wall estimate is available for the fixed residual width $H-h=.061$. The compactness argument for separated pairs and the material charts for coalescing wall pairs in the long-bar proof remain valid: $a'$ tends to zero on the whole reserved plateau, with room on both sides of its cut, and the exact rotating arc agrees in an open neighborhood of the smaller tongue. The cut-at-sections argument proves the asserted simultaneous all-time comparison on the actual closed carriers.
