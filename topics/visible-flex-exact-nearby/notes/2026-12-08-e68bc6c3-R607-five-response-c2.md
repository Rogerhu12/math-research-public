# R607: exact C2 collars for the complete five reference responses

This consumer forms the exact sum of the five old signed reference-response
columns and the five new complete first-jet weak-Cartan increments. It uses all
4119 elements, all seven P6 shapes, all 355 material harmonics and the same
quartic Bernstein control interval. No factorization, physical bank, or old
response is reproduced.

## Exact function and joins

Each input binary64 coefficient is an exact dyadic rational. The base function
is their exact sum, not the rounded floating sum. All bounds on this function
are evaluated by Ball arithmetic. The floating sums used to select the target
first and second derivatives merely choose new exact dyadic targets.

At an interior node the targets are the binary64 average of the two one-sided
derivative evaluations. At the two physical cuts they are the one-sided
evaluations. Original endpoint heights are kept. This construction neither
imposes zero cut heights nor asserts a natural-cap relation.

Let a cell have exact width h. The consumer verifies by rational arithmetic
that its stored binary64 difference is exactly the difference of the node
dyadics. On a collar of length d=h*2^-k use

A(u)=u(1-u)^3(1+3u),   B(u)=u^2(1-u)^3/2.

At the left endpoint add d*p*A(u)+d^2*a*B(u); at the right endpoint add
-d*p*A(u)+d^2*a*B(u), with u measured inward from that endpoint. Here p and a
are the exact gaps from the original derivative to the chosen common target.
A(0)=B(0)=B'(0)=A''(0)=0, A'(0)=B''(0)=1, and both polynomials and their
first two derivatives vanish at 1. Every endpoint height is therefore
unchanged and the first two radial derivatives agree exactly at each join.
Since the angular series is finite, all mixed derivatives of total order at
most two agree also. The resulting annular function is C2. The two collars
have disjoint interiors because k>=1.

## Certified norms

For each of A,B and its first two derivatives, six exact rational dyadic
Bernstein subdivisions give a uniform bound. Exact rational integration of
the polynomial square gives the L2 bound. The consumer checks the rational
inequalities that its reported floating constants round upward.

Original polynomial energies use exact Legendre orthogonality and the real
cosine weights 1 for j=0 and 1/2 otherwise. Collar value and derivative
energies are bounded separately in every angular mode and control column;
their squared norms add across disjoint supports. The reconstructed mode
energy follows from the triangle inequality before summing modes. Thus all
whole-domain H1 norms and every per-element radial/angular/value norm include
the change of reconstruction and all internal modes.

The angular majorants are computed with interval rational powers 1,
(129/128)^j and (65/64)^j. The latter two dominate the physical strips
.00225 and .005 after the physical multiplier 3. Bernstein convexity in the
five control coefficients then proves uniformity throughout the entire
control interval, without treating samples as an interval proof.

For each collar the algorithm chooses the largest k<=60 for which its
certified .005-strip Hss bound is below 1e-6. If even k=1 fails, it still
retains k=1 and reports the actual larger bound in budgetMisses; the choice
does not invalidate C2 regularity or any subsequently computed bound.
The reconstruction's reference weak operator fee uses the same original
R539 matrix enclosure and zero-value Poincare estimate as the previously
certified physical collar consumer. Raw-to-reference coefficients,
natural-cap slope/acceleration retraction, actual phase, metric feedback and
the remaining source components remain independent charges.

The eight reported physical components are h, h_tau/w, h_theta/w,
H_ss, H_stheta, H_thetatheta, h_tau/w^2, h_theta/w^2, on the same metric
enclosures as the explicit R607 field. The report retains the two parameter
coordinates without rescaling. The physical candidate subtracts this positive
reference response from the previously known trial.

## Execution status and scope

The [source](r508_physical_material_integral/r607_five_response_c2.py) is committed; its complete artifact has not yet been consumed.
No numerical norm, complete Newton step, full inverse, cap-compatible global
field, or nonlinear zero is asserted before the actual certified receipt.
