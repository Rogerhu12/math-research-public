# R3514. Fourteen strict whole-motion decreases on B

For the same B sphere, induced metric and time interval, the fifteenth motion satisfies
$$
 .483713841<M<.486563<.48930764
$$
in ppb. Thus the fourteenth strict decrease exceeds $.002744$ ppb. The old geometry, endpoints and specified neighborhoods persist. The solver tolerance $.01$ is still below this interval.

## The field and a point lower bound

Use R3498 including the new exit. In R3494's entrance convention replace the velocity by $.985$ times `V[1,:,:,:161,:]` of run 49165906877, artifact 16698137512. This comes from the second saved trial in 49162990820, part zero. Multiply the two exact binary64 dyadics. The grid evaluation rounds each product once within the field allowance. There are 206 equal cells between the saved limits, 203 radial controls, harmonics $2m$ through $m=160$ and 17 time differences $(T_k-T_{k+2})/2$ starting at $k=0$. The reflection, zero extension and time endpoints work as in R3494. The new support is contained in the open shoulder.

At $(u,r,q)=(.6500423175001703,1.761566788766789,1.0979134018316468)$ with $2^{-40}$ subtracted from the stored radius, run 49166857372 gives the true price in $(.4837138410033351,.4837138410033354)$ by direct evaluation of the rational motion and the pullback of $g_B$. As in R3494, choose the entrance short enough to miss these interior times.

## Componentwise roundoff

Run 49166857381 gives the R3494 initial derivative masses with the same upper roundings on 1441 strips. The widths used there remain valid. Bounds for the velocity components and their radial and angular derivatives by absolute sums are $(.04301,.01009)$, $(5.605,1.315)$ and $(1.742,.400)$. Thus $l=.045,j=6.1$ suffice, in particular $T$ remains diffeomorphic. The R3494 Lie allowance $.00005$ still suffices. The contraction lengths $4,161,17$ fit the same relative charge and
$$
 (12.2\cdot5.1\cdot10^{-8}+.045\cdot1.7\cdot10^{-7})4.81^2<.000015.
$$
The nonlinear charge with these $l,j$ is below $.0000054$. Add this to the linear price, then divide by $1-1.101\epsilon$ as before.

In 49166746399 keep R3498's arithmetic, bounding the six native masses separately. Let $A$ be the $2\times3$ array of sums of absolute native coefficients over modes and powers, maximized per entry over the input clocks. Let $B$ contain the absolute sums of the three frame entries plus $10^{-10}$, counting both off-diagonals. With the individual and combined spectral masses $b_*,b$ and combined correcting mass $c$ of R3494 form
$$
 D=56A+(8b_*+165b+204c+10^{-6})\mathbf1 .
$$
Use $2^{-53}(4+1.000001\|BD\|_F)$ for the tangent bound. Indeed the nonnegative native weights sum to one. The per-entry bounds precede multiplication by the computed frame, which is dominated entrywise by $B$. This directly applies the triangle inequality before taking the Euclidean norm of the six errors. No common maximum over components is necessary. Use the remaining raw allowance of R3498.

## Whole interval

Test $F_\pm=\pm R-.486K$ on the same proxy with degrees $43,682,32$ and steps $\pi/160,\pi/2752,\pi/162$. The field time degree is only 18, and its angular contribution brings the degree to $330+32+320$. In R3498's tensor estimate the product error is now below $.00064$, and the factor $1.36$ still covers $K$. Use the explicit R3498 upper bound with $.486$ replacing $.4978$, $.00064$ replacing $.00174$ and $.99936$ replacing $.99826$.  Parts $0,1,2,3$ of [49166746399](https://github.com/Rogerhu12/math-research-public/actions/runs/49166746399), counted modulo four, give upper bounds $.48655748,.48522921,.48551817,.48655482$. Hence the nonlinear price is below $.486563$. The disk costs below $.479666$, piece 37 and the exit below $.412$, and the remaining pieces outside this arc below $.467$ by R3494 and R3498.

SHA-256 in order of state, jets, lower test and four strip reports

    024ddb3d4f2cdccbb36fcba409718c81f1f0674cbf7095cf91799dbe2eae51a4
    8320f2215f23dd1d928cec6eedb608f36b14ea2d0da90df8c879b96bc64df02e
    f92fee159eafb5c481ba49a0ebb7296681b21b958d838b58b7a220d0b4fec84b
    58e50269a84681dae5549fb30da4bd7f0fc7d3437f1e8f1292a1f3acc862fae6
    b61ec5bf296b82e958cab4a66ca6d14d1b093b57fc17855963a7e012ed582ac3
    b356cc39bdb8f6b61859b5121abf71e0ddbf1f01fed21896b9c8d88f31c3812a
    97a5fd568e2a8949501f5c9e8c63b5268ab687ea2bb285f439578a9eb27cc0e9
