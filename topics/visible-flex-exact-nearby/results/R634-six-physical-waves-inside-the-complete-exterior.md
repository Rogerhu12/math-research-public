# Six complete physical directions in the smaller exterior

At R607 eliminate **six** true normalized material waves together with the complete [33299-trace exterior](R634-two-direct-transmissions-and-the-smaller-finite-equation.md). In physical Wronskian units the joint inverse has norm below **72.2**, with shifted fourth derivative bounds **363** and **581**. This leaves **33296** coordinates. The small coordinate choices replace the earlier three at each end; they are not appended to them.

* Southern input orders: $2,4,5,6,7,9$.
* Northern output orders: $2,3,6,9,8,5$.

These are physical cosines of $X=3\theta$. The exterior is optical. Its full positive domains on both sides, the regular disks, negative wave, mean and all intervening histories keep their original meanings.

## Measurements in the original paired form

Use the original positive cap trial families with 355 available incident modes in [the additional physical columns](../notes/r508_physical_material_integral/r634_additional_physical_cap_columns.py) for each of the selected new pairs of inputs. The pressure is always the actual Poisson pressure. The 66 existing midpoint actions served to choose the inputs only. The [new inward waves](../notes/r508_physical_material_integral/r634_additional_inward_physical_trials.py) use the first 129 angular coefficients for the trial, on exactly the same 3933 cells. Keep the old 3 by 3 interval box of [the preceding joint calculation](R634-three-physical-cosines-and-their-complete-exterior-feedback.md). For the other three rectangles use the same signed pair integral with the two subtractions of the free pressure applied to the opposite literal height. The saved old residuals are used only on the old columns. The high modes of each new free pressure beyond 128 enter its mass dual price in Euclidean norm before taking either of the ordered interactions.

The [cell calculation](../notes/r508_physical_material_integral/r634_additional_crossed_actions.py) evaluates the same weak and strong residual densities on each new column with the complete physical coefficient errors, including angular differentiation of the remainder on the original .005 strip. For the two-volume term at a cell it pairs the opposite far forcing against the accumulated nearby forcing up to **and including** this cell; it takes the better weak/strong orientation there. The middle term uses $.3951$ times the better crossed pairing of the two accumulated near forcings. This is the original ordered residual identity. For the [pressure terms](../notes/r508_physical_material_integral/r634_additional_crossed_pressure_prices.py), the first five physical **pressure frequencies** retain their joint quadratic estimate even for higher incident orders. The rest use the positive tents. The far and middle pressure/volume terms use the previous group support calculation with the same switches. For the pressure/pressure term choose one admissible set of supports per end, forming the nonnegative matrix $M$ of priced pairings. For any strictly positive vector $w$ use
$$
 \|M\|^2\le\max_i (M^tM w)_i/w_i.
$$
Seven positive iterations only choose $w$. Beyond $2^{23}$ the former translated tail $1.394\,10^{-18}$ increases by at most $4\exp(.000096\cdot3.391\cdot15)<4.1$ since the height factor is exponential and the incident tent factor grows at most linearly compared to order four. Use $10^{-15}$ on either side. This argument retains all intermediate angular modes in both positive reaction operators.

The [two complete exterior arms](../notes/r508_physical_material_integral/r634_additional_complete_exterior_arms.mjs) use the [same strong launch bounds](../notes/2026-12-10-e68bc6c3-R634-the-ten-complete-physical-pressure-waves.md). The middle energy is bounded by the sum of the literal middle energy, the same-side volume residual times the strong propagator, and the switched pressure estimate through 65535 plus the unrestricted tail. The real returning density then costs $.396$ times that energy and the opposite universal weak price. For $j\le15$ both nonpressure launch norms remain below 64:
$$
 2e^{.009j}\max(1.3,.024495\cdot3\cdot2.011 j)/\sqrt{.995\cdot.612}<64.
$$
The pressure price uses the actual $j$. The complex part of the arm and the interpolation to the label circle are unchanged. In particular each arm price at 24576 has exactly the same dependence $(1+J)^{1/6}\exp(-.00141J)$ as before, giving the same vector $h$ of twelve relative prices and the same negligible fourth derivative tail. The earlier signed polynomial arithmetic margins are retained: cancellation in the signed center is charged against the sum of absolute cell contributions and both absolute matrix products with factor $10^{-10}$. In the finite low form a further $10^{-10}$ times the squared absolute coefficient sum covers evaluation of the signed quadratic. For the positive sums of at most 3933 cells, switches, 129-mode norms and positive matrix-vector products, the $1.00002$ multiplier and additive $10^{-70}$ cover rounding (even $10^7$ successive binary64 rounding units are below $2\,10^{-9}$). The signed endpoint rounding adds $10^{-12}(1+|\text{center}|+\text{price})$ before the final interval enlargement. This uses the new direct costs for the new columns, not an assumed uniform bound from the first five inputs.

## A real right hand side at a time

Write the real interval for the bare block as $C+[-D,D]$, $D$ nonnegative entrywise, after outward rounding at $10^{-5}$. For every member $B$, every real vector $x$, and $z=\operatorname{sgn}x$ (arbitrary signs at zero),
$$
 Bx=(C-\operatorname{diag}(t)D\operatorname{diag}(z))x,\qquad
 |t_i|\le1 .
$$
Indeed each discrepancy is bounded by $(D|x|)_i$, with zero permitted for $t_i$ when the denominator vanishes. At the $2^{11}$ distinct pairs of sign vectors $t,z$ the determinants all lie strictly between $-2958873$ and $-154455$. Simultaneously reversing the two sign vectors gives the same matrix. At fixed $z$ the determinant and each cofactor are separately affine in every $t_i$. They interpolate from these vertices; in particular no member has a kernel. At fixed real right hand side $b=Bx$, the solution $x$ is a convex combination of the vertex solutions for $b$, with weights proportional to the interpolation weights times the absolute determinants. This statement is for each vector separately. It does not require a common convex combination representing the inverse matrix. The transpose box admits the same argument with transposed vertices.

Use $N,S$ for the measured northern and southern prices at 24576 in the stated orders. The integer inequalities give
$$
 \|B^{-1}\|<1.184,\quad
 \|B^{-1}u\|<224.446,\quad \|B^{-t}v\|<4.943,\qquad
 |v^t B^{-1}u|<895.21
$$
for real $|u|\le N, |v|\le S$ entrywise. For the first claim the checker takes the maximum of the Frobenius norms of the vertex inverses, bounding the operator norm on each real input. For the next two it takes all box vertices of the load as well; simultaneous reversal of its signs is immaterial. For the last take the sum of the resulting absolute solution coordinates weighted by $S$. Convexity in each real input suffices. The coefficientwise inverse rounding at $10^{-9}$ costs at most $6\sum N_i/10^9$ in the first cube norm, and the analogous expression in $S$ in the other; for the bilinear form it costs $(\sum N_i)(\sum S_i)/10^9$. Integer adjugates are taken before this rounding.

## Remove the six physical columns before solving the exterior

The material Wronskian is real on the real reflection-even coefficients, including its two rectangular arms: the physical equation, pressure graphs and heights $m^{-1}d(D)^{-1}x$ preserve this real space. The [left normalization](../notes/2026-12-09-e68bc6c3-R634-complete-distant-arms-of-the-physical-meridian.md) on the exterior is a factor $-e^{-3ijS_{\rm time}}/\sqrt3$ up to overall orientation. The dephasing $e^{-i\pi j\alpha}$ cancels that phase because $3S_{\rm time}=-\pi\alpha$. The subsequent sign is real. Thus the actual signed comparison may be made on real data and real unknowns, also for the transpose. Complexification of the resulting real Hilbert inverse has the same norm by taking the sum of the squares on the real and imaginary inputs.

Keep every threshold of the 33299-trace proof. In its lower matrix replace $217hh^t$ by $517hh^t$ since $895.21/\sqrt3<517$. For the resulting $A$ use these two new vectors in the same order:

| Group | $u$ | $v$ |
|---:|---:|---:|
| 0 | 17685055 | 372260193 |
| 1 | 22131115 | 460063056 |
| 2 | 23645682 | 490958946 |
| 3 | 22675387 | 470444859 |
| 4 | 33882709 | 702270762 |
| 5 | 15049306 | 312298010 |
| 6 | 19169883 | 397699215 |
| 7 | 72261657 | 1472517584 |
| 8 | 115168063 | 2234357474 |
| 9 | 141994323 | 2701016378 |
| 10 | 110675387 | 1779626973 |
| E | 3203026836 | 38825856277 |

Componentwise $(A-.014 I)u>996000\,\mathbf1$ and $Av-10^{11}h>96000\,\mathbf1$. For reproduction evaluate the rational matrix in [the three-wave reader](../notes/r508_physical_material_integral/r634_three_wave_first_return.py) with the [smaller cutoffs](../notes/r508_physical_material_integral/r634_direct_seven_return.py) and separated prices, then subtract $300hh^t$. The same positive-vector argument gives $\lambda=.014$, $\eta<.003799$ and $\|A^{-1}h\|<.391$. Hence $r<.26326$ in the [two-row reconstruction](R634-the-three-wave-return-inside-the-twelve-group-estimate.md). With $X=224.446,\ Y=4.943$ and bare constant 1.184 this gives the stated weak and graph costs. The graph estimate before substitution is $7.727839\|x\|+(67.710/\sqrt3)(\|(w-I)f\|+10^{-199}\|a\|)$: its regularity step only needs a finite weak inverse, and the displayed bound retains the actual weak solution norm. Finally the two six-element orthonormal sets are both inside the original low physical subspaces. Complete each separately to a basis, retaining all three controls, both gauges, phase and the mean. This gives $33299+3-6=33296$. Its own Schur inverse and the uniform nonlinear problem remain open.

## Numerical inputs and commands

Use the [crossed physical reader](../../../.github/workflows/exact-nearby-e68-r634-additional-crossed-cap-actions.yml), run 48565494592, artifact 16415676725, ZIP SHA-256 119fef2c987ed7b774723d799848591f3358ddfae5c96d61b98ef00f3e345492. The full-additional-physical-entries.json member has SHA-256 f130d31e3590851d604afb1680c4c2c6b29e73374ad89e568daadedc058002e8. The new literal inputs are the four columns on each side of run 48563516825 (artifacts 16413677630 and 16414535324); the previous three columns use run 48549509251. For the complete arm reader use [run 48569222805](../../../.github/workflows/exact-nearby-e68-r634-four-physical-directions.yml), artifact 16415807832, ZIP SHA-256 7f0037ca66f35c30f8f5eb5690506f6532949c54b239153e3c08914883ed6a02. Run `node r634_six_physical_cap_polydisks.mjs full-additional-physical-entries.json all-exterior-arms.json` with [the integer checker](../notes/r508_physical_material_integral/r634_six_physical_cap_polydisks.mjs). It needs just the two order lists with the lower and upper action matrices, and the two arrays of arm bounds. The real-cube checks use the same two inputs as the complex estimates.
