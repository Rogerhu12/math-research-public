# The negative belt has a nonzero quadratic phase drift and a separate control for the rotation number

**Proved.** For the [finite exact waist matches](R940-the-full-half-sphere-exactly-matches-any-first-N-waist-modes-and-closes-with-an-exponential-tail.md) let $\mathscr R$ be the material return map obtained by following one asymptotic direction from the equator to the parabolic edge and the other direction back. Measure angles modulo $\pi$, taking the lift near translation by $\pi/4$. For every $N\ge4$, with the [original negative profile](R940-a-thick-sphere-with-one-transverse-waist-resonance-and-a-uniform-gap-for-every-higher-even-mode.md), there is an odd change of angle giving
$$
   \phi\mathscr R\phi^{-1}(\theta)
        =\theta+\pi/4+2d e^2+O(e^4),\qquad .0261<d<.0267.                \tag{1}
$$
Here $e=a_2$ is the input at the cone. The coefficient is the same for all $N$ and the remainder is uniform on $|e|\le cN^{-11/10}$ for a sufficiently small $c$. In particular the rotation number differs from $1/4$ at every nonzero such input even though the low waist equations have been solved. This also applies to the second jet of any smoothly continued exact branch with fixed negative profile, the stated normalization and the same reference linearization.

Vary the negative optical length $\beta=\int\sqrt{-B}\,dx$ by changing just the length of the first constant segment. For these same $N,e$ the first $N$ waist equations can still be solved **together** with
$$
  \mathscr R^4(0)=\pi,\qquad
  \beta=\pi/8-d e^2+O(e^4),\qquad
  \mathscr R^4(\theta)=\theta+\pi+O(e^4).                                \tag{2}
$$
The rotation number is then exactly $1/4$, and $(\mathscr R^4)'(0)=1$. Neither finite order of the whole return nor convergence of the waist solution at fixed nonzero amplitude is inferred from (2).

## The characteristic maps and uniform finite jets

Set $T=x_b$, $b_0=1.65$, $w=10^{-5}$. Use $x_a=\beta/b_0-4w/5$, $x_b=x_a+w$ in (4) of the original profile. Put $b(x)=\sqrt{-B(x)}$, $\tau(x)=\int_0^x b$, and $g=1+p^2$ here, where $f=1/R$, $p=f'$. The slope of either asymptotic line in the original material angle is
$$
                 \frac{d\theta}{dx}=\frac{-g v\pm b}{1+g u}.              \tag{3}
$$
This follows by completing the square in the second form, with $u,v$ as in (1) of the [disk equations](R940-an-exact-nonlinear-boundary-map-on-the-entire-ellipsoidal-cap-with-all-even-frequencies.md). Equivalently these are the two characteristic speeds for those equations. Start both flows at $x=0$, and denote their terminal lifts by $C_\pm$. These are increasing diffeomorphisms by the scalar flow equation and angular regularity. Then
$$
           C_-(\theta)=-C_+(-\theta),\qquad
           \mathscr R=C_-^{-1} C_+,\qquad
           \mathscr R^{-1}(\theta)=-\mathscr R(-\theta).
$$
All lifts commute with translation by $\pi$. We work with the exact half solution throughout, before the small repair of the equatorial collar.

We justify the uniformity needed when $N$ varies. For a sufficiently small fixed $\kappa>0$ allow real
$$
                 |\beta-\beta_0|\le \kappa/N,\qquad \beta_0=\pi/8.          \tag{4}
$$
The mode-two tuning $X_*(\beta)$ and the waist-to-edge factor $A_*(\beta)$ are analytic functions of this length by (6) of the profile proof. The estimates for the first $N$ multipliers persist with uniform constants. Indeed the higher-mode angle in (9) there changes by $j(\beta-\beta_0)$ at fixed $X$ and the lag on the ramp is unchanged. The change is at most $2\kappa$ for the modes used, so one can take $\kappa< 5\cdot10^{-7}$. All the other transfer bounds persist by the strict inequalities on the coefficients and lengths. In the [whole half solution](R940-a-whole-nonlinear-isometric-half-sphere-and-the-single-waist-equation-with-sharp-linear-order.md) the constant negative interval simply changes duration, and the formulas on the ramps and positive part use the new initial profile data. Its estimates use strict bounds uniform on a neighborhood of $\beta_0$. The proof for complex $X$ of the finite matching result uses the same real negative propagation and uniform bounds on the other parts. Thus its contraction and analytic bounds hold on the same types of disks with constants independent of (4). For fixed $N$ its solution depends continuously on the real length, as follows also by iterating on intervals rescaled to fixed lengths and using the angular estimates with a smaller remaining width. In fact for individual Fourier coefficients all the integrals pass to the limit by the uniform tails of products in the smaller width.

We record a consequence for any fixed Taylor order $m\le N$. The jets of the input $a_N$ through order $m$ agree with those for the first $m$ equations at the same $\beta$, and those of $X_N$ through order $m-1$ do also, by the frequency argument in the finite matching proof. For $m=1$ use $N=2$ as the smaller system. In particular the coefficient of degree $n\le N$ for $a_N$, and that of degree $n<N$ for $X_N$, are bounded by $C^{n+1}(n!)^{11/10}$ in the norms of that proof. These bounds use the smaller system at $n$ or $n+1$ which is still in (4). After reducing $c$, successive terms of the corresponding majorant times $|e|^n$ decrease at least geometrically through $N$. Beyond these coefficients Cauchy's estimate on radius $2cN^{-11/10}$ bounds the remaining sum by a constant times $(|e|N^{11/10}/(2c))^N$. For each fixed $m$ and all $N\ge m$ this is at most $C_m|e|^m$, since $N^{11m/10}2^{-N}$ is bounded. We obtain uniform expansions through degree $m-1$ with remainder $O_m(e^m)$, including for $X_N$.

The half-sphere map on fixed small balls has bounded input derivatives through any fixed order with a fixed angular width left over. Returning to material angle, integrating (3) and taking inverse maps preserves these uniform expansions in each fixed angular $C^k$ norm, by differentiating the angular identities and ordinary differential equations, using bounds for extra angular derivatives as needed. The individual Taylor coefficients at each fixed order are smooth in $\beta$, since only finitely many mode equations are involved and durations change smoothly. The fields in the material angle have harmonics at most $2n$ at order $n$. The same bound holds for the angular displacements in (3), since products and composition at the reference translation retain the bound. Shifting the angle by $\pi/2$ carries $e$ to $-e$, preserving the symmetric class and the equations, including the angular registration at the ellipsoid. By uniqueness of the finite iteration the harmonics at order $n$ have index $2l$ with $l\equiv n\bmod 2$, and $X_N$ is even. In particular no odd order contributes a mean.

## A scalar phase left after two angle changes

Normalize by $\epsilon=e/A_*(\beta)$, and use $Y''=4B Y$, $Y(0)=1$, $Y'(0)=0$. The linear fields and the second-order mean of $u$ are
$$
 \begin{aligned}
 u&=-\epsilon Y\cos(2\theta)+\epsilon^2\big[U(x)+u_4(x)\cos(4\theta)\big]+O(\epsilon^3),\\
 v&=-\epsilon Y'\sin(2\theta)/2+O(\epsilon^2),\\
 U'&=-pf\,(B Y^2+Y'^2/4)/2,\qquad U(0)=0 .                              \tag{5}
 \end{aligned}
$$
The first-order normalization follows from $P_2(T)=e$ in the transported angle, $u=-P/(1+gP)$, and the mode-two match. The differential equation for $U$ follows by averaging (1) of the disk equations. For its initial value, the waist mixed entry is zero through second order by the matching and frequency bound. The meridian tangent is thus constant there up to $O(e^3)$, and the unit angular tangent and normal turn in the orthogonal plane at rate $1+u$ up to that error. This last assertion follows by projecting the frame equation onto the plane normal to the initial meridian tangent. Periodicity and closeness to the circular turn give $\int_0^{2\pi} (1+u)\,d\theta=2\pi+O(e^3)$. This proves $U(0)=0$.

Put
$$
 Z(x)=g(bY-iY'/2)e^{2i\tau},\qquad K(x)=\int_0^x Z,\qquad K(T)=r+i s .
$$
Write the terminal positive displacement as
$$
 C_+(\theta)=\theta+\beta+\epsilon\operatorname{Re}(K(T)e^{2i\theta})
                  +\epsilon^2 h(\theta)+O(\epsilon^3).
$$
Then its second-order mean is
$$
           h_0=\int_0^T
           \left[b g\big(gY^2/2-U\big)-\operatorname{Im}(Z\overline K)\right]dx.
                                                                          \tag{6}
$$
Indeed the explicit second-order terms from (3) have the first indicated mean, since $v$ is odd and $uv$ has zero mean. Following the first-order displacement adds the mean of $\operatorname{Re}(2iZ e^{2i\theta})\operatorname{Re}(K e^{2i\theta})$, which is the other summand.

Seek odd changes at the waist and edge, respectively $\phi,\psi$, each the identity plus sine polynomials at orders one through three. Impose
$$
         \psi(C_+(\theta))=\phi(\theta)+\beta+\delta\epsilon^2+O(\epsilon^4).
                                                                          \tag{7}
$$
At a nonzero harmonic $j$ of a given order the two new unknowns multiply $\sin(j\theta)$ and $\sin(j(\theta+\beta))$. Thus the determinant up to sign is $\sin(j\beta)$, bounded away from zero for $j=2,4,6$ in (4). The only mean up to degree three is at degree two. At order one the coefficient of $\sin(2\theta)$ in $\psi$ is $-r/\sin(2\beta)$. Expanding that correction at order two now gives
$$
                   \delta=h_0-r\big(r\cot(2\beta)+s\big).                \tag{8}
$$
All new polynomials have the same frequency and parity bounds as the terms they cancel by induction. The changes are diffeomorphisms for small inputs. Applying the odd reflections to (7) and composing the two equations gives the conjugated return as translation by $2\beta+2\delta\epsilon^2$ up to $O(e^4)$.

## A strict sign on the actual square-root ramp

First evaluate at $\beta_0$ replacing the last ramp by constant $b_0$ and ending at $\beta_0/b_0$. Use $z=2b_0x$, $H=b_0^2/2$, $E_j=(e^{ijz}-1)/(ij)$. Directly from (5) and the preceding integrations,
$$
 \begin{gathered}
   Y=\cos z,\qquad g=1+H-H\cos z,\qquad
   U=-\frac H4\left(\frac{1-\cos(3z)}6-\frac{1-\cos z}2\right),\\
   K=\tfrac12\big[(1+H)E_2-H(E_1+E_3)/2\big],\\
   r=1/4+H(1/4-\sqrt2/6),\qquad s=1/4+H(\sqrt2-1)/12 .
 \end{gathered}
$$
Substituting $K$ into (6) gives
$$
       h_0=\frac12\int_0^{\pi/4}g
       \left[\frac{\cos(2z)}2+
             H\frac{-1+\cos z+2\cos(2z)-2\cos(3z)}{12}\right] dz .
$$
Integrating cosines and their products in (8) yields
$$
         \delta_{\rm const}=
            (\sqrt2/36-\pi/96)H+
            ((14\sqrt2-5)/288-\pi/64)H^2
                       \ \in\ (.013186,.013187).                          \tag{9}
$$

Both paths agree to $x_a$. The combined remaining lengths are $1.8\cdot 10^{-5}$. On each of these last pieces
$$
  .706<Y<.708,\quad |Y'|<2.334,\quad |U|<.05,\quad
  g<1.4,\quad |Z|<2.32,\quad |K|<.5 .
$$
For instance use the profile bounds (7) and the estimates leading to them, the explicit constant formulas up to $x_a$, and $|U'|<1$ from (5) on the remaining pieces. These give $|Z|\le1.4\sqrt{(1.65\cdot .708)^2+1.167^2}$ and then the bound on $K$ by integration from $x_a$. The integrand in (6) has magnitude below $2.1$ there. Consequently $|\Delta K|<4.2\cdot10^{-5}$ and $|\Delta h_0|<3.8\cdot10^{-5}$. For the change of $r(r+s)$ use the gradient $(2r+s,r)$ of norm below one on the segment connecting the terminal values, by the explicit values above and the bound on $|\Delta K|$. This gives $|\delta-\delta_{\rm const}|<.00009$ for the actual profile. With $.7070<A_*<.7072$ this proves (1) for $d=\delta/A_*^2$. The calculation of $d$ uses only the first-order kernel and the mean condition at degree two. In particular it is independent of the higher-mode choices on any normalized smooth exact continuation satisfying the same matching equations.

## Fixing a return orbit

At fixed $\beta_0$ the lift in (1) has displacement everywhere strictly greater than $\pi/4$ at small nonzero $e$. Its normalized rotation number is strictly greater than $1/4$ by iteration. The number here is the limiting displacement per iterate divided by $\pi$, invariant under bounded changes of lift coordinates. For completeness, the supremum and infimum of the displacement of the $n$-th iterate differ by at most $\pi$ by monotonicity and periodicity. They are subadditive and superadditive, respectively, so after division by $n$ they have a common limit.

In (4) the corresponding shift is $2\beta+2d(\beta)e^2$, with a smooth coefficient. Both $\phi$ and $\phi^{-1}$ fix $0$ and $\pi$. Test $\beta=\beta_0-d(\beta_0)e^2\pm L e^4$, within (4) after decreasing $c$. The value $\phi(\mathscr R^4(0))-\pi$ has opposite signs for the two tests if the constant $L$ is large enough, by (7), the uniform remainder and smoothness of $d$. Continuity gives a zero between them. This fixes the stated orbit exactly and gives the uniform remainder of (2) by conjugation. The orbit forces the rotation number. Finally reversibility gives equality of the derivative at zero of $\mathscr R^4$ and of its inverse there, while the orbit and periodicity make those two positive numbers reciprocal. This proves the derivative assertion.

These calculations give a separate geometric parameter that fixes the rotation number. They leave the first possible nonconstant resonance at angular frequency eight, where $\sin(8\beta_0)=0$, and do not supply an inverse for an arbitrary changed return.
