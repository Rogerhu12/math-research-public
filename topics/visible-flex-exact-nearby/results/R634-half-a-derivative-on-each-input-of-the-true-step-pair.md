# A half derivative on each true input of the opposite plane step operator

**R634.** On the complete real material first insertion the [385 estimate](R634-integrating-the-opposite-planes-on-every-material-slab.md) admits the following nine separate diagonal charges in a joint form estimate. This keeps all rectangles, including interactions of the first and last bands. The [eight-coordinate argument](R634-eight-and-nine-physical-directions-with-both-complete-optical-arms.md) then leaves **31918** unknowns.

Write $T$ for either of the two opposite plane bilinear matrices for the step potential in the 385 proof, before the outside contractions and scalar normalization, and $D=\operatorname{diag}(j)$ on the positive magnitudes in a finite mask. Write
$$
 V=689199+14612553,\qquad C=1.286 V/6.
$$
The primitive on the input label gives $\|TD\|\le C$: multiplying each input by $j$ before taking the label primitive leaves an isometry, since all constant phases are allowed and the two signs per magnitude are kept. The same argument with the other label fixed gives $\|DT\|\le C$ on the very same matrix, with the same potential jumps. Neither argument differentiates the other read or a change of labels. The conclusion applies equally to the complexified real matrices and rows with arbitrary fixed unit phase factors.

For complex $z$ in the strip $0\le\Re z\le1$ pair $D^{1-z}TD^z$ with any two unit vectors. On the vertical sides the imaginary powers are unitary; the scalar function is bounded and analytic on the strip with both boundary moduli at most $C$. Applying the maximum principle after multiplication by $\exp(\epsilon z^2)$ on growing rectangles and then sending $\epsilon$ to zero gives
$$
 \|D^{1/2}TD^{1/2}\|\le C .
$$
Thus for any pair of input and test vectors whose respective group norms are at most $z_i$, the step part costs at most $C\sum_i z_i^2/L_i$, where $L_i$ are the nine group lower frequencies.
 This includes any nonunitary diagonal contractions and both signs of the diagonal comparison. The uniform bounds pass by density to the full masks.

For the remaining terms use the joint unweighted bounds of the 385 proof. The cost on the $i$-th diagonal is bounded by
$$
 4.46+\frac{1.000003}3\left[
 40+1.032(263.679616+632.250616+.56288)+C/L_i
 +(1.032+1.327)2.0073(1.189471+6.605717+2.0073(.56288))
 \right].
$$
With $L_i=24576,27500,32000,38000,45000,64000,68500,75000,524288$ this is less than the following entries in order:

    384.759 380.030 374.439 369.045 364.570 357.358 356.235 354.852 342.361

Use the new eleven cuts

    3619.89526 2232.79569 1649.51350 1445.52938 804.91799 962.79502 597.51869 429.07115 142.39246 53.20484 18.37138

As before, the decrease from the 385 proof on each of the first nine entries is nonnegative and at most $1/(2\cdot3.141592)$ times the corresponding charge saving. The last two cuts are unchanged. This preserves the same positive test vectors with the full $147hh^t$ return. Thus the weak and fourth-order bounds remain 45.79 and 359/390.

For [reproduction](../notes/r508_physical_material_integral/r634_three_wave_first_return.py) the original 37380-input roster of run 48539611437 with those cuts and expected length 31923 gives removal counts $350,231,174,140,242,42,67,876,3021,265,49$.
The retained and removed increasing LF lists have SHA-256 2097133566fe9977d91c4bee011f8a5f8c98655323a150ff3264b22762ef5196 and d92456499ca31c9f6aa524fe502870c4457e7d50416fe98f8af74b13c89e5148. The actual dimension is $31923+3-8=31918$, a reduction of 97, with all three controls, both gauges, the physical phase and the original mean convention. Its inverse and the global nonlinear correction remain separate problems.
