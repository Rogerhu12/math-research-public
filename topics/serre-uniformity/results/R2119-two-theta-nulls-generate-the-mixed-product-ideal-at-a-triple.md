# Two theta-nulls at a triple elliptic product

Work at a geometric product $E_1\times E_2\times E_3$ with its product principal polarization, in residue characteristic other than two. Take a fine marking of level a power of two, adapted to the three factors, and the completed local ring $R$ over the Witt ring of the algebraically closed residue field in positive characteristic. In characteristic zero use the residue field as base. Use local generators for the actual theta sections of the symmetric principal line bundles, evaluated at the origin, **before** raising to powers. The choices of local trivializations only multiply these evaluations by units. For the mixed Kodaira–Spencer and heat equation normalization see [the ordinary free-orbit theorem, §3](R2119-unequal-swapped-theta-valuations-on-ordinary-products.md).

**Theorem (proved).** Let $s_{ij}=s_{ji}$, $1\le i<j\le3$, be off-diagonal coordinates such that the chart retaining factor $i$ separately has ideal $(s_{ij},s_{ik})$ for $\{i,j,k\}=\{1,2,3\}$, with the corresponding mixed cotangent lines at the point. Ordinary Serre–Tate coordinates minus one are one example. For two distinct even marks both odd on the first and second elliptic factors and even on the third, write the evaluations as $T,T'$. Then
$$
                    (T,T')=(s_{12},s_{13}s_{23}).                 \tag{1}
$$
In particular on any trait through the point,
$$
          \min(v(T),v(T'))=\min(v(s_{12}),v(s_{13})+v(s_{23})).
$$

Such simultaneous coordinates exist in general. The three individual sign changes on the factors act on the deformation ring by transport of marking. Choose lifts of a diagonal and mixed basis of the relative cotangent space, projecting the lifts to the appropriate characters by averaging over this group of order eight. The diagonal lifts are invariant, and the $i,j$ lift transforms by the product of signs $i,j$. On the chart retaining factor $i$ separately the change of sign of $i$ is induced by an actual automorphism throughout the chart. Hence $s_{ij}$ and $s_{ik}$ restrict to zero. They generate the ideal because the chart is smooth, of codimension two, and these differentials span the conormal space by Kodaira–Spencer. The formal immersion and generation argument is detailed in [the supersingular bound, §3](R2119-a-half-level-bound-at-every-supersingular-product-with-unequal-swapped-valuations.md).

## The two gradients on a surface

On the marked surface chart deforming $E_2\times E_3$, take the odd theta gradients at zero for the two induced odd marks. The marks have the same odd elliptic restriction on $E_2$ and distinct even restrictions on $E_3$. The determinant of the gradients vanishes to **exactly first order transversally** to the product chart. More precisely its derivative in the normal direction is a unit, in local bases, at every such product.

Here is a verification including the residue characteristic assertion. The gradients are sections of the Hodge bundle with their evaluation-line factors. Along the product they are parallel to the first cotangent line. Their determinant therefore has an intrinsic conormal class. Divide it by the product of the two nonzero coefficients in that first cotangent line. If $\omega_i$ denotes the line of elliptic invariant differentials, the resulting class has values in
$$
                (\omega_2\omega_3)\otimes
                  (\omega_2\omega_3)\otimes\omega_2^{-2}
                        =\omega_3^2 .
$$
Here the first factor comes from the conormal bundle by Kodaira–Spencer. Up to sign this tensor is the difference of the Weierstrass $x$-coordinates of the two nonzero two-torsion points of $E_3$ specified by the two even theta divisors, multiplied by the square of the invariant differential of the equation. This last description is intrinsic under a change of Weierstrass coordinates. It is a generator at every odd-characteristic geometric point since the three two-division roots are distinct.

To verify the tensor identity first work over the complex numbers in period coordinates. At the product, if $\theta$ is the odd theta function on the first elliptic factor of the surface and $\vartheta_P$ the even one on the second vanishing at $P$, the gradient has coordinates $(\theta'(0)\vartheta_P(0),0)$. Differentiating the second coordinate with respect to the off-diagonal period gives
$$
                 (2\pi i)^{-1}\theta'(0)\vartheta_P''(0).
$$
Changes of frame make no contribution to the determinant derivative at a zero determinant. After dividing as above and using the mixed Kodaira–Spencer identity the resulting coefficient is up to sign
$$
       \frac{\vartheta_P''(0)}{\vartheta_P(0)}
        -\frac{\vartheta_{P'}''(0)}{\vartheta_{P'}(0)}
                         =-\wp(P)+\wp(P').
$$
Indeed the second logarithmic derivative of the odd theta function is $-\wp$ plus a constant by periodicity and the principal parts. Translation to a half-period adds at most a linear term to its logarithm, and the even first derivatives vanish at zero. For the equation with coordinate $x=\wp$ and differential $dz$, this proves the identity. Both sides are regular algebraic tensors on the product of the marked elliptic moduli over the level base with two inverted. The nonzero coefficients divided out are units by elliptic smoothness at the odd zero and nonvanishing at the even labels. Flatness and smoothness of this product therefore give the equality on all odd-characteristic fibres, exactly as for the first mixed derivative.

## The ideal in dimension three

By product vanishing both $T,T'$ belong to
$$
           (s_{12},s_{13})\cap(s_{12},s_{23})
                                =(s_{12},s_{13}s_{23}).
$$
Write their column as a matrix $U$ over $R$ times $(s_{12},s_{13}s_{23})^t$. On the chart isolating the first factor, the conormal coefficient matrix in the generators $s_{12},s_{13}$ is then $U|_{\rm chart}\operatorname{diag}(1,s_{23})$. By the first mixed derivative formula it is, in invertible local frames, the matrix of the two surface gradients multiplied by the nonvanishing odd elliptic derivative. On this chart $s_{23}$ is a local equation of the product of the last two elliptic curves, since the simultaneous triple chart is obtained by also setting $s_{23}=0$. The determinant just computed is $s_{23}$ times a unit. Cancelling this parameter gives $\det U$ a unit at the point. This proves (1) and its valuation consequence.
