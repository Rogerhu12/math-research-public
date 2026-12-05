# Changing hard-rim separation controls the true annular modulus and leaves one exact area equation

Let $X=(X_h,z)$ be a regular compact annulus in three-dimensional space with first fundamental form $I$. Assume there are two disjoint open material collars and real numbers $z_-<z_+$ such that the lower collar is contained in $z<z_-$ and the upper collar in $z>z_+$. Constant height on a rim is unnecessary. Let $W$ be a smooth nondecreasing height function, identically zero below $z_-$ and identically one above $z_+$. For $\eta\ge0$ make the physical change
$$
 Y_\eta=(X_h,z+\eta W(z)).
$$
The same formula is an orientation-preserving diffeomorphism of ambient space, is the identity on the lower collar and is a rigid vertical translation on the upper collar. Any hard parts attached there retain their spatial derivatives under those rigid motions. In a sphere with reflection about a lower equatorial plane the reflected change can be made on the other half as well. This is an actual change of separation of the hard components.

## Capacitance and a finite bracketing test

Write $w=|dz|_I^2\le1$, $m=1+\eta W'$, $\sigma=m^2-1$ and $d=(1+\sigma w)^{1/2}$. With angular coordinates and registrations held fixed,
$$
 I_\eta=I+\sigma\,dz\otimes dz,\qquad dA_\eta=d\,dA_I.
$$
For any trial scalar $f$,
$$
 E_\eta(f)=\int\left(d |df|_I^2-\frac{\sigma}{d}\langle dz,df\rangle_I^2\right)dA_I. \tag{1}
$$
This is the rank-one inverse formula and the determinant lemma. The elementary identity holds for every $m>0$, including a compressing physical height speed. For any two terminal traces, their old optimized potentials remain admissible at the new height. On a cylinder the same quadratic integral for the stream covector $d\psi+c\,du$ gives the dual energy term. Indeed the admissible closed-flux functional is $2\ell(\psi,c)-E_\eta(d\psi+c\,du)$ and its boundary work $\ell$ does not depend on the metric. Thus old fields can bracket the changed *actual* Dirichlet form without any new potential solve, provided the integrals are evaluated with valid errors.

Let $C_\eta$ be capacitance with lower/upper boundary values 0 and 1. It is invariant under arbitrary separate angular homeomorphisms of both rims. On every compact allowed interval of $\eta$, the physical metrics are uniformly equivalent and depend continuously on $\eta$. Comparing each trial energy before taking infima shows that $C_\eta$ is continuous. Taking $f=W(z)$ in (1) gives, for $\eta>0$,
$$
 0<C_\eta\le \int \frac{W'(z)^2 w}{d}\,dA_I
 \le \frac1\eta\int W'(z)|\nabla_I z|\,dA_I
 =\frac1\eta\int W'(s)\,\mathcal H^1(X\cap\{z=s\})\,ds. \tag{2}
$$
For an immersed chart the last length counts sheets with multiplicity. The first inequality uses the boundary conditions. The second uses $d\ge \eta W'\sqrt w$, with zero integrand where $W' w=0$. The final equality is coarea. Consequently every capacitance strictly between 0 and $C_0$ occurs at some finite physical separation. Monotonicity of the *minimized* energy is unnecessary. If the actual lower trial bound at one permitted height exceeds the target upper bound, and the actual upper trial bound at another height lies below the target lower bound, continuity gives equality within the permitted height interval. The diameter, curvature and displacement at such a height have to be checked for the same world.

## Two height profiles with exactly fixed physical area

More generally set $Y=(X_h,F(z))$ with $F'=m=1+a V_1+b V_2>0$, where the nonnegative smooth $V_j$ are compactly supported between the two collars. Integrate $F'$ from the lower fixed height. It follows that the whole upper cap translates by $a\int V_1+b\int V_2$. Formulas (1) and the area factor $d$ hold pointwise with this $m$. In particular
$$
 \mathcal A(a,b)=\int \sqrt{1-w+m^2 w}\,dA_I,\quad
 \partial_b \mathcal A=\int \frac{m w V_2}{d}\,dA_I,\quad
 \partial_{bb}\mathcal A=\int \frac{w(1-w)V_2^2}{d^3}\,dA_I . \tag{3}
$$
The first derivative in (3) is strictly positive if $w V_2$ is positive on an open set. On a permitted rectangle where the target area lies between the two $b$-side values for every $a$, there is a unique continuous $b(a)$ giving exactly that area. Because both $V_j$ are nonnegative it is enough to bracket these two sides at the opposing corners of the rectangle. Along this curve, two sign-separated capacitance comparisons give a physical annulus with both the selected area and capacitance. If the two hard pieces already have the same areas across a family, this also matches the area of the full assembled surfaces.

For an optimized Dirichlet potential, differentiating (1) at $a=b=0$ gives
$$
 C'_j=\int V_j\left(w|df|_I^2-2\langle dz,df\rangle_I^2\right)dA_I .
$$
For each unit profile the area derivative uses $w V_j$; therefore the two derivatives can be tested for linear independence directly on the physical fields. Fixed functions on the two rims are required for this envelope derivative. For the general original geometry and height profile there is no assertion that the two columns are independent or that a prescribed small height budget contains a common root.

With the convention $II_{ij}=-N\cdot X_{ij}$, put $s=\|\operatorname{diag}(1,1,1/m)N\|$. The physical normal and second form after the vertical change are
$$
 N'=\operatorname{diag}(1,1,1/m)N/s,\qquad
 II'_{ij}=\frac{II_{ij}-N_z F''z_i z_j/m}{s}.
$$
These formulas permit actual bending and both normal-ball orders to be checked at the same parameter values as (1)–(3). Equal capacitance and equal area give two scalar compatibility conditions. All angular metric components, the two open boundary registrations, full thickness and the entire time interval remain separate conditions in the spindle application.
