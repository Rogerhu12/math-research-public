# R924. A periodic Cartesian Hermite field on the actual Cauchy rectangles and both matching interfaces

## Physical input and the finite representation

Use the two R910 material circles, the R895 finite core, and the R922 positive central primitive. On each side and physical phase the existing public Cauchy integration evolves the Cartesian residual position and radial velocity, and evaluates the radial acceleration on the same stations. This result concerns a new readout of those same stations. It leaves the DOP853 tolerances, maximum step, number of angular stations, target radial stations and all three physical families intact. Integration failure remains a possible outcome.

Write the actual radial knots as \(k_0=0<\cdots<k_M=w\). The angular knots are \(q_0=0<\cdots<q_N=P\), with \(P\) the stored period. Treat a stored scalar as the real number represented by its bits when describing a cell polynomial. At a periodic node retain the nine Cartesian vectors
\[
       D_{ij}^{ab},\qquad 0\leq a,b\leq2 ,
\]
where \(a\) is radial order and \(b\) angular order. The highest order \((2,2)\) is used to glue derivatives along an entire edge. There is only one entry at \(j=0=N\).

Here is the exact prescription for obtaining these data from the prior finite solver. Its six radial monomial amplitudes for each native panel are angular cubic splines. For an angular interval starting at \(q_j\), the last three entries of its descending-power array furnish the value, first derivative and half the second derivative. Extract these for all six amplitudes. At each native radial *left* node take radial traces \(c_0,c_1/H,2c_2/H^2\), with \(H=k_1-k_0\) the original scale in those amplitudes. At the last node only, evaluate the last panel at \(u=(k_M-k_{M-1})/H\), differentiating its radial polynomial zero, one and two times and dividing by the corresponding power of \(H\). Apply this rule also to each angular derivative of the amplitudes. Store the resulting common nodal table once. This includes the actual prior terminal evaluation abscissa. The new patch never uses the nominal \(H\) as its local mesh width.

The former native evaluation used \(u=(l-k_i)/H\) for every cell. Even when the intended knots are evenly spaced, the represented span \(k_{i+1}-k_i\) need not coincide with \(H\). Also, two independently rounded neighbouring power-coefficient lists need not satisfy the exact endpoint equations when treated as real coefficients. These observations identify a missing structural guarantee; they give no lower bound for the old error on any particular run.

## One position and its derivatives

For \(t\in[0,1]\) set
\[
 b_0=(1-t)^3(1+3t+6t^2),\qquad
 b_1=t(1-t)^3(1+3t),\qquad b_2=\tfrac12 t^2(1-t)^3 .
\]
Write \(b_{0a}(t)=b_a(t)\) and \(b_{1a}(t)=(-1)^a b_a(1-t)\). At its designated endpoint \(e\), the derivative of order \(j=0,1,2\) of \(b_{ea}\) equals \(\delta_{ja}\); at the opposite endpoint these three derivatives vanish. On a particular rectangle use its actual two spans \(h=k_{i+1}-k_i,\ c=q_{j+1}-q_j\), and \(t=(l-k_i)/h,\ v=(q-q_j)/c\). Its vector residual position is
\[
 Y(l,q)=\sum_{e,f=0}^{1}\sum_{a,b=0}^{2}
 h^a c^b\,b_{ea}(t)b_{fb}(v)\,
 D_{i+e,(j+f)\bmod N}^{ab}.
\]
The code differentiates these basis functions and uses \(h^{a-r}c^{b-s}\) for derivative \((r,s)\). Thus \(Y,Y_l,Y_q,Y_{ll},Y_{lq},Y_{qq}\) are six evaluations of one position. For a radial face, the trace of each \(\partial_l^rY\), \(r\leq2\), is the same angular quintic from both adjacent cells, because its coefficients come from the same six boundary groups \(D^{rb}\). Angular derivatives through order two of these traces also agree. The angular face proof interchanges the variables; it includes the last-to-first face by periodic node indexing. Hence the residual is \(C^2\) on the whole periodic native annulus. This statement applies to the real interpolating functions defined by the common finite data. The published finite-arithmetic defects measure evaluation roundoff and the working physical assembly.

## Mouth, exterior shoulder and prescribed circle

Let \(B(l,q)=B(0,q)+lU(q)\) denote the actual affine radial continuation of the given core at this phase, including its side sign and fixed vertical shift. The native position is \(B+Y\). At \(l=0\) the original residual initial position and velocity are zero, and its specified radial acceleration is zero. All angular traces of these three constant zero data are zero. The tensor face is therefore identically zero through radial order two at the mouth, for every angle. The physical native six-jet there is the core's affine continuation six-jet, including the mixed derivative \(U_q\).

At \(l=w\) let \(Z_j(q)=\partial_l^jY(w,q)\), \(j=0,1,2\). These are exactly the terminal face quintics of the tensor, with their first and second angular derivatives. Use the actual stored interface locations to set \(p=\mathrm{edge}-w\), and use the R910 developed width \(d>0\). For \(x=(l-w)/p\) and \(H_5=10x^3-15x^4+6x^5\) define
\[
 t=x+\frac{d-p}{d}(H_5-x),\quad s=w+dt,\qquad
 F=B(w,q)+dt\,U(q)+\sum_{j=0}^2d^j b_j(t)\,Z_j(q).
\]
At both ends \(ds/dl=1,\ d^2s/dl^2=0\). In the interior \(ds/dl=1+(d/p-1)30x^2(1-x)^2>0\) for all three registered widths. Indeed \(0\leq30x^2(1-x)^2\leq15/8\), the smallest registered developed width is .004, and every represented \(p\) is between .00399 and .00401. At the entrance \(F,F_l,F_{ll}\) agree with the native face; the equalities hold as functions of \(q\), yielding the other three traces. At the exit the three corrections vanish with their first two transverse derivatives. The position, velocity and acceleration are \(B(w,q)+dU(q),U(q),0\); these exact circle data and their angular derivatives are also passed to the central primitive. The opposite face uses the established reflected lip assembly. The contact audit returns six physical defects separately at the mouth, at the native/matching seam, and at the matching/prescribed seam. The central endpoint moment and the full assembled-field measures remain separate numerical observations.

## Scope of the public calculation

Both optimization and independent geometry use this actual finite field at the evaluated physical phase and its own phase-zero field on the same material labels. They include every original stage, fixed-field measurement, donor/CK rediscretization and requested terminal evaluation. A changed donor or CK station set defines its own reference metric. The common-node result does not transfer metric accuracy between those different initial fields.

On each successfully built collar the original node table and all incident panel evaluations are compared in all nine derivative orders. The periodic seam and interior radial faces are tested in all six physical orders at midpoints. The three physical interface tests include all angular stations and their midpoints. The proof of face agreement uses whole polynomial traces; successes or failures of sampled floating-point tests have their own recorded scope.

The matching-width Bernstein calculation compares curvature to the reciprocal of its explicit **fixed comparison radius .146**. Its transverse bounds condition on supplied floating-point angular endpoint data at the evaluated phase and angle. They do not bound endpoint evaluation errors, unevaluated angles or phases. Identifying .146 with a sufficient radius for the diameter-normalized requirement additionally needs \(0.03D_0\leq.146\) on this precise changed input. A curvature bound alone supplies no global two-point normal-ball bound. The central primitive, the two complete native-plus-matching collars, and the whole closed torus retain their distinct metric, immersion, curvature, reach and image obligations.
