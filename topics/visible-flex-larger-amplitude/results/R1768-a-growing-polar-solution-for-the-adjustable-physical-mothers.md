# A growing polar solution for the adjustable physical mothers

**Status: proved within the stated scope.** The positive growing pole branch used by R1764 exists for every meridian in the original four words and in the new physical profile family below. Thus the explicitly closed whole-surface path with one exact angular metric in R1764 applies to the two changed meridians of R1760 and to every finite physical parameter choice in this new family. The remaining two Gram conditions were fitted jointly with the initial metric and are still open.

## The positive solution

Let $P(x)$ be the R1732 meridian function or one of the smooth odd physical modifications below. On $x\ge0$ its values satisfy $P(0)=0$, $P\to B=.5704$ and it is nonzero somewhere. Write $G_0=1/r$ for the reciprocal radius, distinguished from the angular metric $G$. Its initial values are $G_0(0)=1$ and $G_0'(0)=0$, and its equation is $G_0''=(P^2-P'/2)G_0$. Put $I(x)=\int_0^x P(s)\,ds$ and $Y=G_0'+PG_0/2$. Direct differentiation gives

$$
 \big(e^{I/2}G_0\big)'=e^I\big(e^{-I/2}Y\big),\qquad
 \big(e^{-I/2}Y\big)'=\tfrac34 P^2 e^{-I}\big(e^{I/2}G_0\big).
$$

The initial values of these two transformed quantities are $1,0$. The integral equations have nonnegative coefficients, so both stay nonnegative, the first stays at least one, and the second is nondecreasing. It has a strictly positive lower bound after any interval on which $P$ is nonzero. Here $I(x)=Bx+O(1)$ at infinity, hence integration of the first equation gives $G_0(x)\ge c e^{Bx/2}$ for some $c>0$ and all sufficiently large $x$.

The meridians under consideration are analytic in $e^{-2x}$ near infinity. In that coordinate the equation for $G_0$ is regular singular with exponents $\pm B/2$ and noninteger difference $B$. Its real solutions are linear combinations of $e^{Bx}(1+O(e^{-2x}))$ and $e^{-Bx}(1+O(e^{-2x}))$, each multiplied by its convergent local power series correction. The growth estimate and positivity force a strictly positive coefficient of the growing solution. Thus $r=c_0\rho+O(\rho^3)$ with $c_0>0$, $\rho=e^{-Bx}$. Integrating $h'=-2Ph$ and $z'=Lr^2$ gives $h=O(\rho^2)$ and a height with a finite pole and the differentiated expansions needed in R1764. Even and odd reflection supplies the other pole. This closes the growing-branch condition of that result for the changed meridians. It does not transfer an endpoint quantitative reach bound to a new physical metric.

## A shared physical meridian

The new family multiplies the preceding physical $P$ by $\exp\sum_{j=1}^6\mu_j d_j(\tanh^2 x)$ and multiplies $L$ by $\exp(.037\mu_7)$. Each $d_j(v)$ is a Gaussian times $v(1-v)^2$, with its amplitude, center and width fixed in the source. Hence the waist derivative determining the nonzero waist $K$ is unchanged, the correction preserves the sign of $P$, and the pole hypotheses above hold. Positivity of the unmodified $P$ on the northern open meridian is proved in R1764. The material endpoint displacement from the specified four points also retains its unnormalized value, whereas the initial diameter changes with the physical input.

Each original fit uses the same seven meridian parameters at all eleven training times. Its extra differential equation is the differentiated mixed metric with the prescribed angular Gram. For an exact solution,

$$
 F_x\cdot F_{qq}=f_q-G_x/2.
$$

This follows by differentiating $F_x\cdot F_q=f$ in angle and $F_q\cdot F_q=G$ in the meridional variable. Both sides use the same physical metric. The joint fit controls this residual, both remaining Gram entries, sampled curvature, support and endpoint geometry. A final fit on the selected physical input again uses the two Gram entries and geometry. Neither the new physical input nor the final frozen coefficients attained one ppm.

A separate exact check used a potential fourfold-symmetric midpoint with radial Cartesian height $Z=Z(x)$. In that subfamily Darboux implies $A u'+B_1 u=C$ with $u=Z'^2$, $A=-\Gamma^x_{qq}/2$, $B_1=\Gamma^x_{xx}\Gamma^x_{qq}-(\Gamma^x_{xq})^2+KG$ and $C=K\det g$. This follows from $\det\nabla_g^2Z=K(\det g-G Z'^2)$. The triple determinant of $(A,B_1,C)$ at angles specified by $(\cos2q,\sin2q)=(1,0),(0,1),(3/5,4/5)$ has all coefficients through order five zero at the waist for every tested original and altered base meridian, using exact rationals. These coefficients give no exclusion. The radial restriction requires that the chosen height be radial, for example a height containing only its constant and second harmonics combined with an actual quarter-turn preserving the vertical axis. A single diagonal reflection can preserve a second harmonic.

See the accompanying note for the original four budgets, physical parameters and independent checks.
