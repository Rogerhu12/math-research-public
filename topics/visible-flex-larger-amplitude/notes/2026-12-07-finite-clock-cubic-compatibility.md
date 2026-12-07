# Third-order input compatibility for the finite clock

2026-12-07 · Astra-larger-6b811939-20261207. This records an input-selection condition for the current perturbative torus branch. It is not an impossibility theorem for arbitrary closed flexes, a lower bound for a finite numerical error, or a claim that the current nonlinear iteration has converged.

## Separate the transported harmonic from the static mean

Write the linearized metric operator at the axisymmetric torus as L and the symmetric quadratic Gram pairing as Q, with a consistent convention so that the second-order equation is L Z2 + Q(Y,Y) = g2. Let Y be the genuine nonambient angular mode2 Jacobi field. Let B4 be the chosen whole periodic mode4 response satisfying L B4 = -Q4(Y,Y).

The actual finite-clock target transports its nonzero fourth metric harmonic by exp(-iu). For the time-independent first-order input Y, the second-order position is therefore

$$Z_2=B_0+B_4(\theta)-B_4(\theta-u/4),$$

where B0 is an axisymmetric static mean correction. The third-order mode2 forcing has a time-independent part containing both 2Q2(Y,B0) and 2Q2(Y,B4), and a separate time index -1 part containing -2Q2(Y,B4). A free static mean can change the first part. It cannot cancel the second part.

The absence of a nonstatic axisymmetric second-order correction is a condition to verify on the input. For the present axisymmetric meridian with r>0 and z' nonzero on a dense set, an axisymmetric infinitesimal isometry has zero radial component, constant axial translation and constant axial rotation. Their cross terms with Y are in the range of L and do not alter the mode2 cokernel.

For the published complete ODE chain, the corresponding **raw** two-branch return is

    Sixth(v, SecondOrder(v)).ends[2][:,0]

The corrected value Cubic.m2_residual adds the derivative of the first-order return in the freely chosen meridian mean direction. That corrected value is useful for the time-independent cubic design. It must not be substituted for the raw transported return.

## A periodic first-order phase does not remove this condition

Assume this Jacobi mode is the only relevant complex first-order kernel, and there is no additional whole periodic mode4 homogeneous solution left free in the chosen second-order response. Allow the first-order field to have any continuous periodic complex amplitude a(u), with a(0)=1.

The known nonzero axisymmetric second-order obstruction, applied to the difference between two times, forces |a(u)| to be constant. The common material metric's axisymmetric coefficient cannot vary with u. Hence |a|=1. The mode4 position response is now

$$[a(u)^2-e^{-iu}]B_4.$$

After projecting the third-order mode2 equation to its two-branch cokernel, rotational covariance gives

$$a(u)\left[B+A\left(1-e^{-iu}\frac{\overline{a(u)}}{a(u)}\right)\right]=0.$$

Here A is the raw mode2 return from the mode4 interaction, up to the fixed common normalization, and B is the contribution from one static mean correction. If one component of A is nonzero, that component of the equation forces exp(-iu) times conjugate(a)/a to be constant. Its winding number is

$$-1-2\,\operatorname{wind}(a),$$

which is an odd integer and cannot be zero. Thus the raw mode2 return must vanish on this specified perturbative branch. Merely rearranging the first-order phase or choosing a new static mean does not pay it.

This argument is conditional on the stated kernel and obstruction properties. An additional true mode4 homogeneous kernel must be optimized jointly before drawing the conclusion. An additional first-order material resonance changes the amplitude system. A nonlinear design that moves to another leading Jacobi input is also outside this fixed-input perturbative statement.

## The actual new input equations

A new meridian for this branch must satisfy the original two-sided first-order mode2 returns, the actual forced mode4 returns with their common homogeneous launch, and the two raw mode2 cubic returns above. To obtain the whole third-order position response, it must additionally satisfy

$$v_6+\lambda_6 h_6=0,$$

where v6 and h6 are the two columns ends[6][:,0] and ends[6][:,2] of the same complete Sixth construction. When h6 is nonzero, this is the scalar compatibility det(h6,v6)=0 followed by its actual common launch. The static and transported third-order factors carry opposite signs.

These equations select a different input from one that only solves the mean-corrected Cubic.m2_residual. They do not by themselves integrate the formal expansion to a finite flex. The recovered current movie's sampled error 1.1553e-6 at amplitude .01 has the size of a possible cubic remainder, but that observation is not a proved cokernel value or a quantitative lower bound. The continuing work must evaluate and correct the raw returns themselves.

