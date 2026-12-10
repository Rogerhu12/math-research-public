# Spatial integration with shared affine variables

Reconstruct the original programs by [restore_original_modules.py](../scripts/r1646/restore_original_modules.py) with a fresh destination. Use Python 3.12, NumPy 2.2.6, SciPy 1.15.3, python-flint 0.8.0, OPENBLAS_NUM_THREADS=2 and OMP_NUM_THREADS=4. Each program generates and compiles its own integrate.cpp in a fresh directory. Use g++ in C++17 mode, x86-64, optimization level 3, no fast math, no floating contraction. The geometric data including decimal literals of the R1607 family are the original binary64 constants. New speed walls in the proof are decimal rationals.

## Tests, cells and results

In both programs use THIN_WALL as zero-based selector. In first.py words 0 through 4 test pairs of indices $(-1,0),(8,26),(40,64),(87,110),(119,127)$ at $(Q,N)=(256,240),(512,480)$. Index $-1$ uses the actual initial surface with zero speed increment, at the initial center of the table plus or minus $.0000200001$, by the bracket in R1640. The remaining indices use $.1h-.009,.105h+.006$ as exploratory endpoints. The only estimate needed from first.py is the initial one at the finer order. Its raw angular and meridian upper bounds are $.273256087$ and $3.661031128$ rounded up and the lower area bound exceeds $24.8679826$.

In bounds.py words 0 through 15 use the two new endpoints of (1). Word $w$ covers $i=8w,\ldots,8w+7$ with $h$ throughout $[i/128,(i+1)/128]$. On each use the R1628 piecewise linear table at $16h$ plus an independent error of radius $.0025000001$, thus enclosing the $1/400$ variation. Each of the 128 closed intervals passed at $(288,288)$ without invoking any finer subdivision. In each case the three upper outputs in order were strictly below $.27311,3.658,24.967$. The proof relaxes these slightly to allow decimal conversion.

At the midpoint of each interval form sample trial functions from a $100$ by $144$ grid with 22 frame substeps, speed increment $.1h$, and the trigonometric basis of [R1632](2026-12-10-r1632-whole-surface-energy-bounds-from-closed-forms.md) through orders four in both indices. For the initial anchor use $h=0$. The solve only selects inputs. Freeze the rounded dyadic coefficients with denominator $2^{30}$ before any integral evaluation. The two lists in the params field have rows $k,o,2j,p,$ signed integer coefficient. Their respective gradients correct $dx$ and $dy$. The parity choices ensure quarter invariance of both energies.

Use $Q$ angular panels on a quarter times four and segment counts $6,N/12,N,N/12,6$ in the normalized segment coordinates of R1640. Both velocity and its angular derivative are integrated from the start in the first half and from the end in the second half. For current position use the analytic partial-panel enclosure below. Reverse the meridian velocity, and add one to the pre-density label $r$, in the second half. Use $V,W$ as in R1640 at the indicated speed, $E=|V|^2,F=V\cdot W,G=|W|^2$. A trial form with components $x,y$ after changing to the normalized segment coordinates has energy density $(Gx^2-2Fxy+Ey^2)/\sqrt{EG-F^2}$. Integrate that density, and on the right integrate the area density $\sqrt{EG-F^2}$ too.

## Enclosure operations

Use four normalized centered variables of magnitude at most one for the angular panel, the current segment panel, the time interval and the independent center error. Store $a+\sum l_i X_i$ with residual bounded by $r$, abbreviated by $w=\sum|l_i|+r$ and $L=|a|+w$. Addition adds the residuals. For products take the constant and linear terms with residual
$$
 |a_1|r_2+|a_2|r_1+w_1w_2 .
$$
For a unary function use value and first derivative at the constant term, adding to $|f'(a)|r$ the Taylor remainder. For reciprocal on a positive interval this is at most $(w/a)^2/\inf x$. For square root use $w^2/(8(\inf x)^{3/2})$. Sines and cosines cost at most $w^2/2$ before rounding.

A full panel average removes the corresponding centered coefficient exactly. All other coefficients and the residual remain valid. For a panel primitive terminating at a variable point $t$ in $[-1,1]$ use the fraction $(1\pm t)/2$ times the expression with the $t$ coefficient removed, with plus for the prefix and minus for the suffix. The omitted linear integral has magnitude at most $|l_t|/4$ since its signed factor is $\pm(t^2-1)/4$. Multiply by the physical panel width in segment coordinates. This works also when the residual depends on the point in the panel. Shared time and center coefficients remain in the accumulated integrals until after the angular average.

## Rounding details

Use IEEE binary64 round-to-nearest with correctly rounded basic operations including square root. All geometric input constants are the specified doubles. The $\pi$ constant has absolute allowance $3\cdot10^{-16}$. Integer times dyadic frequency factors are exact by the coefficient size check. The margins use $p=2\cdot10^{-14}$ and an absolute $10^{-290}$ at the end of the enclosure operations.

Write $\epsilon=2^{-53}$. For sums of up to five nonnegative terms the error is bounded by $5\epsilon$ times their sum, excluding subnormals. Thus the outward endpoint formulas, even with subtraction, have ample room with $pL$. In addition the joint constant and linear rounding error is bounded by $2\epsilon(L_1+L_2)$. In multiplication each product contributing to the constant or a linear coefficient has at most two roundings on its path. Sum absolute contributions to get a bound $3\epsilon L_1L_2$. The additive cushions $p(L_1+L_2)$ and $pL_1L_2$ cover them. Nonnegative residual calculations including $w,L$ have fewer than 32 roundings on any path, hence relative loss below $33\epsilon$. The factor $1+p$ restores that loss. For reciprocal and square root the central value and derivative errors including multiplication by each linear coefficient are bounded in total by $8\epsilon(|f(a)|+L|f'(a)|)$. Their positive remainder formulas use the protected lower endpoint and also have fewer than 32 roundings per path. The unary cushion and factor cover both.

For a trigonometric center $|a|<150$, subtract $k\pi/2$ with a nearest integer computed in binary64. The actual choice need only give a reduced argument of magnitude below $.8$, which the code checks. Here $|k|\le96$. The absolute reduction error including the $\pi$ approximation is below $6\cdot10^{-14}$. Use the cosine series through 22 and the sine series through 23 with the displayed term recurrence, exchanging and negating components by $k\bmod 4$. The exact tails at these arguments are below $10^{-22}$. There are fewer than 64 roundings per term including its path through the additions, and the sum of absolute terms is below $3$. Thus $5\cdot10^{-13}(1+w)$ covers both center and derivative evaluation errors. The series center uses ordinary arithmetic with no library trigonometry. Possible subnormal rounding costs at most $2^{-1074}$ per basic operation and is absorbed by the absolute cushions. In these formulas no division by a quantity near the subnormal range is used. Reciprocal denominators include positive constants and physical quantities such as $R,1+e$, half lengths and segment area densities. The latter are bounded below by $p_{\rm geom}|V|$ with $p_{\rm geom}>.85999$ from R1640 and $|V|>.011$ within the original turning segments. All printed bounds use 17 significant digits and the final relaxed inequalities allow far more than one last-place conversion error.

## Original outputs

Run 48632563192. Selectors in increasing order.

narrow.json SHA-256

- 0 f79841ebc18aa30e38ed8169d4f2e8081984edcb3d50364e0196bdbd2caa577d
- 1 ee40758219256c9b10418b8e9b42a40a62f400c727f6f180f08330aa6b77383d
- 2 50077b1f8f8d5e2014d3adb2a3e09687a96622aa3d3bf1a541f2db4974c3ebef
- 3 a791baf831f7fa8f6b68f3b2b6370a499f4c8906d405794afcc7267a3193f0de
- 4 82dcb69c49cf9f1e7eeb624f821cf55606cf01540d8b624d78cc63709aa57178

Run 48632796455. Selectors in increasing order.

thin.json SHA-256

- 0 daacc1e2707a37b16551248dd23c4be3c2655a739d841662b2447b9ab4b6c8ad
- 1 a3bece16e45fd0d16d00652a2dcb8373a3db170a898ab7bc85604b752d4dcdcd
- 2 32d985c929b46aa2d0acefa9d27f93e9d263a5243aec68a549bea4eac36f8b42
- 3 fe346ce3d356c2b97ae07233bcab8a775d02e406e51fd077d474f463c5316b7b
- 4 55fd820fb5069832a283ee6ba501be429d372f3438c6106b78768c7a70346853
- 5 49b8c808dfce63354c3fde649f0c5997c3b0285df541628a49cce53dbabe2bc6
- 6 5411f96d69263cca0901195f36d613e70e479233279990c288fd6d93dc9d1ef1
- 7 8c2648775fa69863c379448cce734ffc55df6603bf805d6a3d18ed865b9f41f5
- 8 4fadff794c4df93bdedd1385d30f3a6ec11af01da8270a015ad480d75843e871
- 9 4c7cf0cf4f6c584dc886cc1dfc058710491fdde54b844b55032a31ad840dda72
- 10 5ace609fcf6770e2ce00eeb07d0036a0b48fdd7ddfa29ea8afdc03fad1ffcd6a
- 11 91bb8486fe20f63a0bc3d00b7d207465a7058c88967bf50758f0049feeb6c1c8
- 12 ccffb2373d2d2c8e1abefca57b8fca17176d440027314c2a058f0458fa47d3e5
- 13 3e0b592b1b5a00da38f0fd148910c863dc414bab75024ca0e3c98c37608faebc
- 14 e3a988c01da0507678234e44734a29de8a86b09a4a2c6f2675c613b1d0325e49
- 15 07069b972a810eb97e84cf2b39570296fa61adba0e9d4daf7d2a8ed713d25b6f
