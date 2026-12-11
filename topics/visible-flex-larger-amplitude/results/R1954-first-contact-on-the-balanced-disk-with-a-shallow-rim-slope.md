# R1954. A first contact on the complete balanced cap needs a rim slope at most .56

**Proved for the actual intrinsic metric.** Keep the positive shape convention on the closed northern disk of [R1878](R1878-true-complete-graph-caps-from-the-balanced-latitude-through-the-pole.md). Let $\lambda\ge\mu>0$ be its principal curvatures. Set
$$
            L_a(x)=3.014-\frac a2(3.25-x)_+^2 .
$$
For $a=11.2$ this has rim value $3.000$ and derivative $.56$ in $x$ at the rim $x=3.2$. For a continuous family of such shape forms starting strictly below $L_a$, a first equality anywhere on the closed cap must occur at the rim. There
$$
 \lambda=3,\qquad \partial_T\lambda=0,\qquad
                   \frac{D\lambda}{Dx}\le .56,                     \tag{1}
$$
where $T$ is the rim unit tangent and $D$ the inward unit conormal. Here $Dx$ is the scalar differential of $x$ on $D$ and is strictly positive. No derivative with respect to time is assumed. The result holds with the corresponding values for all five completed rows below. In contrast to [R1898](R1898-a-variable-interior-curvature-bound-for-the-whole-balanced-disk.md), this is a first-contact result. It uses the off-diagonal Hessian terms of the eigenvalue before relaxing the inequality.

## Pointwise calculation at a possible equality

All metric operations below are intrinsic. Write $L=L_a$, $\Omega=-\nabla^2L$, $K=\lambda\mu$, $\Delta=L^2-K$. At an interior spatial maximum of $\lambda-L$ of value zero, $\Delta>0$ ensures a simple eigenvalue. Choose an orthonormal principal frame with first direction the maximum direction, extended normally at the point. The shape form $A$ is $C^2$ in the interior, including at the pole by R1878. The eigenvalue Hessian and Codazzi commutation formulas from R1898 give
$$
\begin{aligned}
0&\ge\mu(\lambda-L)_{;11}+L(\lambda-L)_{;22}\\
 &=K_{;11}+K\Delta-2L_1K_1/L+2\mu L_1^2/L+2L_2^2\\
 &\quad +\frac{2(\mu A_{12;1}^2+L A_{12;2}^2)}{L-\mu}
       +\mu\Omega_{11}+L\Omega_{22}.
\end{aligned}
$$
Indeed $A_{12;1}=L_2$ and $A_{12;2}=(K_1-\mu L_1)/L$. Thus the **sum** of all displayed gradient and off-diagonal terms is exactly
$$
 \frac2\Delta\big[(K_1-\mu L_1)(K_1-L L_1)+L^2L_2^2\big].
$$
The other shape direction has been eliminated. For $\Omega\ge0$ it now suffices to check positive definiteness of the following tensor, for the prescribed $L$ only:
$$
 \mathcal B=\nabla^2K+(K\Delta+\mu\operatorname{tr}_g\Omega)g+
 \frac2\Delta\big[(dK-\mu\,dL)\odot(dK-L\,dL)
       +L^2(|dL|_g^2g-dL\otimes dL)\big],\qquad \mu=K/L .             \tag{2}
$$
The symmetric product is half the sum in the two orders. A positive first principal evaluation contradicts the maximum inequality. This check uses no guessed principal frame.

On $x\ge3.25$ the constant test in R1898 gives strict positivity even before adding $2dK\otimes dK/\Delta$. At $x=3.25$ itself the smooth constant function is an upper test for $L$, so the maximum argument there uses that same strict test. On the collar, $\Omega$ is a nonnegative multiple of the R1898 tensor and is positive semidefinite including the one-sided limit. With $g$ entries $E,f,G$ and $w=a(3.25-x)$, the last difference in parentheses is
$$
 |dL|_g^2g-dL\otimes dL=
 \frac{w^2}{EG-f^2}\begin{pmatrix} f^2&Gf\\Gf&G^2\end{pmatrix}.
$$
This expression avoids the subtraction of two large nearly equal entries.

These arguments exclude the entire interior. A first equality on the boundary is a tangential maximum with inward derivative of $\lambda-L$ nonpositive. This proves (1). For an initial boundary maximum less than $2.914$, R1898 also supplies the strict starting condition here. Its original barrier has coefficient 80, hence is strictly smaller on $3.2\le x<3.25$. On the remaining constant part even an equality to 3.014 is excluded by the strict spatial maximum calculation at equality. Compactness gives a strict initial gap.

## Directed computation

Run 48770163910 uses the complete shear bracket of R1808, WORD=0, PART=waist, SECTION 0–5. Generate polar_barrier.py by `python scripts/r1954/source.py > polar_barrier.py` in the topic using [the change](../scripts/r1954/source.py) from [the R1898 meridian program](../scripts/r1898/meridian.py), with the same three dependencies and software versions. Each section covers the new tensor (2) only on $[2048,2080]/640$ in $x$ and the entire angular half-period by reflection. Arb uses the same 128-bit jet computation and the same radial initial-value enclosure. It bisects the angular intervals to at most depth 10 and the radial slabs to at most depth 11. A box passes if the interval lower bounds for $K,\Delta,\mathcal B_{xx},\mathcal B_{qq},\det\mathcal B$ are all strictly positive.

| Section | $a$ | Rim value | Rim slope | Boxes | $K$ lower | $\Delta$ lower | $\mathcal B_{xx}$ lower | Determinant lower |
|---|---|---|---|---|---|---|---|---|
| 1 | .4 | 3.0135 | .02 | 11337 | 1.444 | 7.475 | .0172 | .000288 |
| 2 | 1.6 | 3.012 | .08 | 4798 | 1.421 | 7.444 | .2078 | .00897 |
| 3 | 4.8 | 3.008 | .24 | 2594 | 1.376 | 7.373 | .7474 | .01197 |
| 4 | 11.2 | 3.000 | .56 | 1472 | 1.351 | 7.271 | 2.370 | 11.817 |
| 5 | 27.2 | 2.980 | 1.36 | 896 | 1.276 | 7.078 | 6.677 | 239.65 |

Section 0 with $a=0$ was unresolved on a subbox of the first slab. It contributes no certificate. The positive rows are independent tests, not a claim for every intervening parameter. In particular section 4 leaves only a boundary first-contact test with derivative ratio $.56$. Neither this calculation alone nor any shoulder position sample supplies the necessary lower bound for that boundary derivative.

Uncommitted output archives by section with SHA256

- 16514232162  d766d8e909d21088676714f96e5df2c814a49e326a77679cb21491987dd0074f
- 16513999425  db836dffc48dba687f0a29c5e6b0f6932dd7286f5d2543a1a283f407c6e22374
- 16514696641  b5c2b0ada3969c580a56d81fcff801964f7d7d56980268dcda865056b07f8451
- 16515446685  f54a16384d6b6cc0c862ba41c2e1428c9d63e14e5c13cc7c28e58ec0f277bf41
- 16514603191  d843adc2ed9395c34ce481d8c7b56b926863209441e67906e4633ca520280507
- 16515881349  33ab54328b092171914b97df54aee87e2cc3e200e6e9ae41303c9d93f2a09940
