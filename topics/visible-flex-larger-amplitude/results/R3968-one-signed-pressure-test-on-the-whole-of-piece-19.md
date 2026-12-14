# R3968. One signed pressure test on the whole of piece 19

For $X$ of R3732 at $s=1$ piece 19 costs below $.39$ ppb. Use [49269231136](https://github.com/Rogerhu12/math-research-public/actions/runs/49269231136) on the 892 strips in four residue classes. The pressure on this piece is affine in time. Use the degree-16 test frame $W$ of the run, held fixed in radius on each strip. All price matrices below are conjugated by $W$. The mesh has $104,720,105$ intervals in radial cosine, quadrant angle and time cosine respectively, the last equal to $7d_{14}$.

**Grid and frame.** From MIXED_PLAN and MIXED_RESULT, R3459's extension permits
$(a,b_0,b,c_0,m)=(1.9,.02,.008,.001,4.67)$, hence $\delta'<1.4\cdot10^{-13}$. The correcting rows have only 83 active modes as in R3972. Use $.001$ ppb arithmetic on the signed B residual, including the short kernel. The raw initial defect is below .01343. Applied with radial degree 37 as in R3459 and angular degree 362, R3438 gives
$$
 \|Wg_BW^t-I\|\le (.01343+2\cdot10^{-7})\sec(37\pi/208)\sec(362\pi/2880)+2\cdot10^{-15}<.022 .
$$
Thus the two transformed maps in the B arithmetic are within the length limit used there. The frame checks give R3964's $v_l\le12,128,2048,32768$ in order, using the asserted $\ell>.2$ and the entrywise masses before the Frobenius norm. The measured frame coefficients define the test, irrespective of accuracy of fitting them.

Write $B$ for the signed original Gram difference in ppb and $P$ for the added transfer including the two pressure squares. R3972 and R3768 give $\|B\|\le1.022(.303)$ and $\|P\|\le1.022(.44)$. Replace $P$ by $Z=WVW^t$ of R3964, allowing $.000362(4.67)^2<.0079$ uniformly. At the mesh nodes the direct pressure measurement differs from $Z$ by less than
$$
 (4.67)^2(.000362+.000116+2200(1.744\cdot10^{-12})+.000010)+.000001<.0107
$$
by R3740, using its Bernstein evaluation bound and the same derivative controls. Here the tangent is evaluated directly by R3459 and the pressure time row uses just the two endpoint fields. At a shared angular vertex each adjoining polynomial compares with the same true transfer. The final allowance includes binary64 operations on the small matrices after frame multiplication, even 100 roundings on entries of size $10^6$.

**Joint interpolation.** In each axis take R3227's four-point rule, mixing $I$ with $H=I-\Delta^2/6$ and reflecting in cosine coordinates. Use the true parity extension on the background at the angular ends. For pressure at each angular sector endpoint extrapolate the single ghost value by $4Z_0-6Z_1+4Z_2-Z_3$, numbering inward. This gives $HZ_0=(4Z_0+5Z_1-4Z_2+Z_3)/6$ and the one-sided cubic on nodes 0 through 3 in the first interval. For fraction $s$ there its absolute row sum is $1+s(1-s)(3-s)<1.65$, and the offset product in absolute value is $1-(s^2-3s+1)^2\le1$. Use the same rule from the other end. The convex filter weights in R3227 still agree for both summands. The run checks both sides and all filter subsets on the **sum**. Over the 16 columns following the three raw readings the maximum is below .315893.

Fix target time and angle. Call the two-axis interpolant of the exact $B,Z$ nodes $F(r)$, with radius still free. The measured counterpart at radial nodes has error below $a=1.25^2(.001)+1.25(1.65)(.0107)$. By R3459 and the degree 12 of $V$ in radius, $F$ is within $e=1.25^2(.000002)$ of a degree-37 polynomial in the radial cosine. The radial cubic on measured values is a convex combination of the tested arrays, since the radial filter commutes with both interpolations. On errors its original row sum is at most $1.25$. Applying R3227 to the approximating polynomial and solving for its supremum gives
$$
 \|F\|\le\frac{.315893+1.25(a+e)}{1-L(37\pi/104)}+e,\qquad L(v)=3v^4/128.
$$

It remains to restore time then angle at continuous radius. For $B$ use R2618 and R3459 in time, then the angular degree at each sampled time. Add
$$
 1.022\{.303[L(2\pi/7)+1.25 L(362\pi/1440)]+.000021[2.25+L(2\pi/7)]\}.
$$
For $Z$ use time degree 11 and R3964's fourth angular derivative within each closed sector. Add
$$
 [1.022(.44)+.0079]L(11\pi/105)+1.25(.000445)1.022/1.01.
$$
These are interpolation errors with no radial amplification. Add $.0079$ for returning to $P$ and divide the total by $.978(1-2.2\cdot10^{-9})$ by R3580. R3972 covers the exterior of the support. This tightens the same physical motion.

SHA-256

    11e5bb338544b177bed646f86697dfdc343adcb991b0aa2ab31660f26123a9a6
    f9216b613d97b38f39c79b8fbb4c7650abc562a76376936e5cab6df73cb52a6c
    44c41ddbbf670c37b54053094fb94a94eed09e107715e2898e51c30a868f0abe
    ee4de58ce9e99312bc7beeb333e25bbe7367388e3a4a6c3e20ee26f377c0b099
