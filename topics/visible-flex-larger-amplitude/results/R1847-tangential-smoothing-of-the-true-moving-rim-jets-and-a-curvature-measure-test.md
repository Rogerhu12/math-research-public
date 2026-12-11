# Tangential smoothing of the true moving rim jets and a curvature-measure test

**Status.** The local jet extension below is proved. The four finite common-metric fits all returned. The selected curvature-measure moments agreed much better in their constant mode than the spatially varying modes. Every final word failed both the registered Gram and quantitative tube tests.

## Transporting a narrow angular second derivative across a wide shoulder

The moving belt turns from a flat plate to a curved cylinder over material width $.0002$. The second hard jet changes on this scale. Propagating its angular values unchanged far across a free shoulder can introduce large angular derivatives. Work locally with signed transverse coordinate $x$, angular coordinate $\theta$ and a smooth reference graph. Let $r_0,r_1,r_2$ be the differences of the true value, first transverse jet and second transverse jet from those of this reference on $x=0$. For a nonnegative symmetric unit-mass kernel $K$ of compact support, a fixed $\sigma>0$, and a transverse cutoff equal to one to second order at zero, add to the reference the cutoff times
$$
 r_0(\theta)+x\int K(z)r_1(\theta+\sigma xz)\,dz+
 \frac{x^2}{2}\int K(z)r_2(\theta+\sigma xz)\,dz.             \tag{1}
$$
The sign of $x$ inside the averages is immaterial by symmetry. Formula (1) preserves both transverse jets, including at a flat hard point. On a fixed collar its spatial $C^2$ norm is bounded by a constant depending on the collar, kernel and $\sigma$ times
$$
 \|r_0\|_{C^2}+\|r_1\|_{C^1}+\|r_2\|_\infty .
$$
For the terms of second derivative involving $r_1''$, integrate once by parts in $z$, using $\partial_\theta=(\sigma x)^{-1}\partial_z$ inside the integral; the factor $x$ cancels. For $r_2'$ and $r_2''$ integrate once and twice, respectively. A transverse differentiation produces only bounded factors $\sigma z$ in addition to derivatives of the explicit powers of $x$. The kernels $K,zK,z^2K$ and their first two derivatives are integrable, with vanishing boundary terms. This proves the stated bounds off the boundary, including pure tangential and mixed second derivatives. To identify their traces subtract from $r_1$ its first-order Taylor polynomial and from $r_2$ its value at the point; the integrated-by-parts terms of the remainders tend to zero by uniform continuity of $r_1'$ and $r_2$. Symmetry gives zero first moment. The polynomial and constant contributions now give precisely the three prescribed jets. Multiplication by the cutoff affects only the displayed constant. This proof applies to the differences of the true and reference jets, with the reference position retained.

## Actual low saddle quarter

The source uses the belt and saddle of R1839, the support variable $\arcsin(.997/\rho)$ and the two true vertical reflections. For (1) it uses $K(z)=35(1-z^2)^3/32$ on $[-1,1]$. Periodic cubic splines include the true turn transitions along with 769 uniform angular nodes. Each knot interval is integrated with five Gauss points: the product of the polynomial kernel and the cubic has degree at most nine there. A correction multiplied by $\exp[-(x/.000035)^2]$ restores the true hard data left by the angular interpolant. The generic estimate above is for (1) with the continuous boundary fields. It is not a uniform analytic bound for that additional finite interpolant correction. The actual shapes and curvatures were evaluated independently.

The fit solved the two discrete harmonic coordinate problems from R1839, differentiated those solves, and used the oriented solid angles of the three actual normals of each physical triangle. The discrete measure was tested against the cosine products in the harmonic rectangle. The boundary term of R1843 used the actual saddle arclength, and the inner circumference fixed the constant of the truncated conformal-factor series. The fit also used area moments, capacity, real port clocks, curvature, support, initial radius and harmonic orientation. The four original words retained their prescribed two levels. Each final audit had 13 times, a $45\times57$ physical grid, and nonconstant mode indices through 16. Additional checks followed the transition angles at nine transverse depths and two independent position-difference steps.

| Word | Relative capacity spread | Largest nonconstant log-scale discrepancy | Three inverse-chart Gram discrepancies | Nonpositive triangles | Principal-curvature range | Minimum support |
| --- | ---: | ---: | --- | ---: | --- | ---: |
| narrow | .1355 | .1998 | 50.54, 14.79, 19.57 | 3 | $[-325.12,170.62]$ | .0986 |
| broad | .0768 | .1831 | 36.77, 13.37, 16.88 | 32 | $[-227.28,197.71]$ | .0428 |
| curvature | .0761 | .1358 | 64.12, 59.17, 65.61 | 24 | $[-391.07,326.70]$ | .1276 |
| tube | .0934 | .2586 | 15.84, 6.98, 23.71 | 37 | $[-444.64,381.31]$ | .1180 |

The constant curvature mass across these final returns lay between 1.60318336 and 1.60318532, compared with $\pi/(2\sqrt{.96})=1.60318729$ to eight decimal places. This checks a total mass; it leaves the observed angular and radial variation. The best of the final transition checks for the positive-curvature maximum was the broad word at about 29.42 using the smaller step. The physical triangular inverse used selected preimages where the finite harmonic determinant changed sign. Its reported errors do not certify a global coordinate inverse. None of the four finite words supplies a whole common metric or the tube. Their failure does not exclude (1) with other free data.

The immutable workflow literals, complete word parameters, job identities, artifact byte counts and SHA-256 digests are specified in [the reproduction record](../notes/2026-12-11-r1847-whitney-curvature-shoulder.json). For that record use the exact [source restorer](../scripts/r1839/restore_workflow_sources.py). All four runs belong to run 48731705928.