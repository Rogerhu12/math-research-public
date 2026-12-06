# Adjacent angular modes have an explicit quadratic relative tilt and no missing first-harmonic flux obstruction

**Proved.** This is a second-order identity on a single exact radial metric. It does not assert convergence of a formal series or a finite macroscopic bending.

Use $X(r,\theta)=r e_r(\theta)+h_0(r)e_z$, $w=h_0'>0$, and $E=1+w^2$. For $n=2,3$, let

$$
(wH_n')'-n^2w'H_n/r=0,\qquad
U_n=\frac{w(rH_n'-n^2H_n)}{n^2-1}.
$$

Then $U_n'=-wH_n'$ and the genuine infinitesimal displacement is

$$
V_n=U_n\cos(n\theta)e_r-\frac{U_n}{n}\sin(n\theta)e_\theta
+H_n\cos(n\theta)e_z.
$$

Take $V=V_2+V_3$ and expand $F_\epsilon=X+\epsilon V+\epsilon^2 Z+\cdots$. Denote the first cosine/sine harmonic of $Z$ by
$A(r)\cos\theta\,e_r+B(r)\sin\theta\,e_\theta+H(r)\cos\theta\,e_z$.
There is no factor $1/2$ in this definition of the second-order coefficient.

## 1. Direct use of all three metric equations

The equations for this harmonic are

$$
A'+wH'=a,\qquad r(A+B)=b,\qquad -A-B-wH+rB'=c, \tag{1}
$$

where $a$ is the first cosine coefficient of $-|V_r|^2/2$, $b$ that of $-|V_\theta|^2/2$, and $c$ the first sine coefficient of $-V_r\cdot V_\theta$. The genuine cylindrical derivatives, including the derivatives of $e_r,e_\theta$, give

$$
\begin{aligned}
a&=-\frac12\left(1+\frac76w^2\right)H_2'H_3',\\
b&=-2U_2U_3-3H_2H_3,\\
c&=\frac43U_2'U_3-\frac34U_3'U_2
+\frac32H_2'H_3-H_3'H_2.
\end{aligned} \tag{2}
$$

For example $V_{n,\theta}=-(n-1/n)U_n\sin(n\theta)e_r-nH_n\sin(n\theta)e_z$; its azimuthal component vanishes. Thus the first coefficient in $|V_\theta|^2$ is $4U_2U_3+6H_2H_3$. These formulas keep the radial, mixed and azimuthal material equations together.

Eliminate $B=b/r-A$ in (1), then use the first equation. One obtains

$$
\left(\frac Hr\right)'=\frac{N}{r^2w},\qquad
N=c-b'+2b/r+ra. \tag{3}
$$

Define $P=H_2'H_3'$ and $D=9H_2'H_3+4H_3'H_2$. Substitution of the actual $U_n$ gives the closed expression

$$
\boxed{\;
N=\frac{6+7w^2}{12}D
-\frac{6(1+w^2)}r H_2H_3
-\frac{r(6+19w^2)}{12}P .
\;} \tag{4}
$$

No separate normalization or registration of the two modes is hidden here. Rescaling $V_2,V_3$ multiplies $N$ by the product of their two scalars.

If the outer planar opening is fixed, take $H/r=0$ there and integrate (3) on the same oriented radial interval. Provided the integral converges, the difference of $H/r$ between the two flat openings is precisely $\int N/(r^2w)\,dr$. On a flat opening, $H=r$ times a constant cosine coefficient is an infinitesimal tilt of its plane. Once $H$ is known, $A$ follows from $A'=a-wH'$ with the fixed outer value, and $B=b/r-A$. Near either flat end all source terms vanish; hence the resulting displacement there is the appropriate rigid tilt and horizontal translation. This is a forced relative pose at second order, not a finite rigid rotation.

## 2. The apparent extra first-mode solvability condition is identically satisfied

One may alternatively linearize the graph-height Darboux equation at the same reference metric. Its first-mode operator is

$$
L_1H=(wH')'-w'H/r.
$$

For a first-order height $v=H_2\cos2\theta+H_3\cos3\theta$, the exact quadratic source in $L v=f$ is

$$
f=-\frac Er v_{rr}v_{\theta\theta}-v_{rr}v_r
+\frac{ww'}r v_rv_{\theta\theta}
+\frac Er\left(v_{r\theta}-v_\theta/r\right)^2
-\frac{ww'}{r^2}v_\theta^2. \tag{5}
$$

Its first cosine coefficient $f_1$ satisfies

$$
\begin{aligned}
rf_1={}&\frac E2(9H_2''H_3+4H_3''H_2)
-\frac r2(H_2'H_3''+H_3'H_2'')\\
&-\frac{ww'}2D
+6E(H_2'-H_2/r)(H_3'-H_3/r)
-\frac{6ww'}rH_2H_3 .
\end{aligned} \tag{6}
$$

The two genuine homogeneous mode equations imply the exact identity

$$
\boxed{\quad rf_1=N'.\quad} \tag{7}
$$

Here is an explicit algebraic verification. Write

$$
N_0=\frac E2D-\frac{6E}rH_2H_3-\frac r2P.
$$

Expansion of (6) and one differentiation give

$$
rf_1-N_0'
=-\frac12w^2P-\frac32ww'D+\frac{6ww'}rH_2H_3.
$$

Meanwhile the homogeneous equations give
$D'=-(w'/w)D+72(w'/wr)H_2H_3+13P$ and
$P'=-2(w'/w)P+(w'/wr)D$. Therefore

$$
\left[\frac{w^2}{12}(D-19rP)\right]'
=-\frac12w^2P-\frac32ww'D+\frac{6ww'}rH_2H_3.
$$

Since $N=N_0+w^2(D-19rP)/12$, formula (7) follows exactly. It is not a numerical cancellation.

For flat modes and slopes with $N$ tending to zero at both ends, (7) implies

$$
\int r f_1\,dr=0. \tag{8}
$$

Thus the flux condition obtained by integrating
$(r^2w(H/r)')'=rf_1$ is already paid. It is distinct from the generally nonzero pose integral in (3). Confusing these two integrals would either invent a missing obstruction or discard the actual relative tilt.

This proof covers only the mixed $2\times3$ second-order forcing. Higher-order compatibility, all-frequency estimates, convergence, physical curvature and normal reach require their own arguments.

## 3. The large central coefficient still has to obey a true length budget

The term in (4) with no factor $w^2$ and two height derivatives gives the contribution $-P/(2rw)$ to the tilt integrand. This agrees with the independently derived leading term of the [short two-mode central construction](R940-two-prescribed-angular-Dirichlet-modes-fit-on-a-short-physical-annulus-with-a-uniform-gap-to-every-other-mode.md). Formula (4) specifies every remaining cross term as well, so it can be evaluated directly from the actual radial modal fields without differentiating noisy finite differences.

A large value of this second-order coefficient does not justify inserting an amplitude that makes the predicted tilt order one. The omitted terms then need uniform control, and a finite template must also satisfy the [actual radius and intrinsic length budget](R940-two-angular-resonances-force-a-physical-radius-cost-and-the-sharp-monotone-tail-length-budget.md). In particular a thin, nearly horizontal region cannot carry an order-one change of a height Fourier coefficient while every material radial path there remains short. These identities are an input to the remaining nonlinear construction.

## 4. The identical mechanism for every adjacent pair

The calculation is not restricted to frequencies two and three. Let $p\ge2$, $q=p+1$, $J=pq$, and let $H_p,H_q$ solve their exact radial homogeneous equations. Put

$$
P=H_p'H_q',\qquad D=q^2H_p'H_q+p^2H_q'H_p.
$$

The complete first-harmonic numerator is

$$
\boxed{\;
N_{p,q}=\frac{J+(J+1)w^2}{2J}D
-\frac{J(1+w^2)}rH_pH_q
-\frac{r[J+(3J+1)w^2]}{2J}P.
\;} \tag{9}
$$

To verify it, the three metric sources are
$a=-[1+(J+1)w^2/J]P/2$,
$b=-[(J-2)U_pU_q+JH_pH_q]/2$, and

$$
c=\tfrac12[(q-1/q)U_p'U_q-(p-1/p)U_q'U_p
+qH_p'H_q-pH_q'H_p].
$$

Use $(p^2-1)(q^2-1)=J(J-2)$ and $N=c-b'+2b/r+ra$ exactly as before. The required derivative identities now read

$$
D'=-(w'/w)D+\frac{2J^2w'}{wr}H_pH_q+(2J+1)P,\qquad
P'=-2(w'/w)P+(w'/wr)D.
$$

They prove the same zero-flux identity because

$$
\left[\frac{w^2}{2J}\bigl(D-r(3J+1)P\bigr)\right]'
=-\frac12w^2P-\frac32ww'D+\frac{Jww'}rH_pH_q.
$$

The leading low-slope tilt term is still $-P/(2rw)$. Higher adjacent modes therefore retain this first-harmonic mechanism while changing their spectral radius budget. Their actual modal normalization, curvature response and higher-order inverse estimates still need to be paid for the newly chosen input.
