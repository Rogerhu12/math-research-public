# R2378. Express the two characteristic transports by the fourth root of negative curvature

**Intrinsic transport of the prescribed null energies.** On any smooth asymptotic rectangle of a carrier with $K<0$ and second form $2b\,du\,dv$, put $\omega=(-K)^{1/4}$. After the profile adjustment of R2374, the first wave of RMS slope $A$ depending on the fast $u$ angle has zero cubic obstruction exactly when
$$
 \partial_v(\omega A)=0 .
$$
For the second wave of RMS slope $D$ exchange $u,v$. In particular within the profile class of R2374 the full set of leading nonnegative energy tensors for which cubic cancellation holds locally, with sufficiently small smooth amplitudes, is
$$
 \frac{a(u)^2\,du^2+d(v)^2\,dv^2}{\sqrt{-K}} .
$$
Here the free scalar functions may be signed. The statement uses smooth square roots and the no-fold margins on the chosen rectangle. It imposes no assumption that one height is a global characteristic coordinate.

Indeed Codazzi gives
$$
 b_v/b=\Gamma^2_{22}-\Gamma^1_{12}.
$$
On the other hand $b^2=(-K)\det G$ gives
$$
 b_v/b=\tfrac12\partial_v\log(-K)+\Gamma^1_{12}+\Gamma^2_{22}.
$$
Thus $\Gamma^1_{12}=-\partial_v\log\omega$. The first surviving function in R2374, after subtracting its mean, is precisely
$$
 \frac{4b}{\omega}\,\partial_v(\omega A)\,F_* .
$$
The primitive $F_*$ is nonconstant since its derivative has RMS one. This proves both directions, including zeros of $A$. For small amplitudes choose zero initial profile shear on one end of each transverse segment as in R2374. The construction then gives the claimed sufficiency by the uniform odd inversion in R2350. For reparametrizations of the two asymptotic coordinates the first transported covector $a(u)du$ and the second $d(v)dv$ transform separately. Equivalently each of the two rescaled slope one-forms is closed. A closed return requires its own matching conditions for the phases and the profile shears.

**A sharp transverse budget.** Write $s$ for the second coordinate on a segment and $w(s)>0$ for a continuous weight. At a fixed $u$ prescribe endpoint amplitudes $A_-,A_+$. The infimum of the largest absolute value of
$$
 \frac{\partial_s(bA)-\Gamma^2_{22}bA}{w}
$$
is exactly
$$
 \frac{|(\omega A)_+-(\omega A)_-|}{\int_{s_-}^{s_+} w\omega/|b|\,ds}.
$$
Necessity is integration of the preceding identity. For equality interpolate $\omega A$ affinely in the cumulative integral of $w\omega/|b|$. Nonnegative data stay nonnegative. To join to constant transported states at both ends, multiply this density by smooth flat cutoffs exhausting the interior, smooth a continuous density if necessary, and divide by its new integral. The endpoint data remain exact and the peaks tend to the stated infimum. With $w=G_{22}$ this is the constant-dual-weight model behind the first line test in R2413. It does not replace the actual finite-amplitude stress norm by $G_{22}$.

The single-wave cost cannot be made zero across a compact support on a transverse open line meeting the zero region unless the wave vanishes on that line. A nonzero transported wave also has amplitude proportional to $(-K)^{-1/4}$ along such a line. It cannot approach a parabolic endpoint with bounded amplitude in a fixed nonsingular phase normalization. These restrictions concern removing the whole cubic term by periodic corrections at a given leading energy. They do not exclude a lower but nonzero error at finite frequency.
