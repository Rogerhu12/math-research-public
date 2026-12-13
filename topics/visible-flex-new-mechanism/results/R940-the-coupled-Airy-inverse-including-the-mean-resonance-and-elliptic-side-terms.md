# The coupled Airy inverse including the mean, resonance and elliptic-side terms

**Proved.** On the [sphere with two arithmetic gaps](R940-a-thick-Airy-sphere-with-two-simultaneous-arithmetic-gaps-and-a-bounded-geometric-Green-operator.md) there is a perturbation estimate for the **pair** of geometric unknowns in the [fixed principal operator](R940-a-fixed-principal-operator-for-the-moving-belt-and-a-separate-inverse-for-the-material-angles.md). It allows a change in the principal coefficients on the positive side which vanishes to third order at the parabolic edge. One scalar forcing and one prescribed waist amplitude handle the second-frequency resonance. The mean and the other terminal equations are included. The loss of derivatives in the estimate below is fixed independently of the highest norm used. This will permit a positive side with an angular parametrization independent of the asymptotic registration at the waist.

## Equations and norms

Keep $t\in[l,T]=[-a,T]$ as in the Airy proof. Let the angle be $z$, with $\pi$-periodic fields. The prescribed sources $F,H$ are even and odd respectively. Use cosines for $p$ and sines for $q$, with real amplitudes indexed by the positive even integers and a mean $p_0$. Fix a smooth function $S$ supported in $(0,T)$ with $\int_l^T Y_2 S\ne0$, using the normalized waist solution of (1) of that proof. In the equations below we use $a,b$ for coefficient functions, independently of the fixed left endpoint. Solve for $p,q$ and one scalar $\lambda$:
$$
 \begin{aligned}
 p_t &= q_z+a p+b q+F,\\
 q_t &=-t p_z+t b p-a q+H+\lambda S(t)\sin(2z)+J,\\
 J&=\partial_z(E p+I q)+c p+d q .                                      \tag{1}
 \end{aligned}
$$
Here $a,d,E$ are even, $b,c,I$ odd. Each of $E,I,c,d$ is zero on $t\le0$ and on $t>0$ has the form $t^3$ times a smooth function with bounded derivatives to the required order. Denote these four quotients collectively by $V$. We take all coefficient functions smooth; only a finite number of norms is used in any one estimate.

For sequences $v$ write $|v|_r=\sum_j(1+j)^r|v_j|$, including $j=0$ where present. For a field on the strip the same notation uses the supremum of each absolute coefficient over the strip before summing. Let $\mathcal B$ be a real linear map of the pair of angular traces at $T$ into one sequence (mean and all positive even frequencies). With prescribed number $\mu$ and sequence $g$, take
$$
 \begin{aligned}
     q(l)&=0,\qquad p_2(l)=\mu,\\
     p_0(T)&=g_0+\mathcal B_0(p(T),q(T)),\\
     q_j(T)+\sqrt T p_j(T)&=g_j+\mathcal B_j(p(T),q(T))\quad (j>0).        \tag{2}
 \end{aligned}
$$
Assume for some fixed positive integer $m$ and $0\le r\le m+1$
$$
    |\mathcal B(v)|_0\le\delta |v|_0,\qquad
    |\mathcal B(v)|_r\le\delta |v|_r+M_r|v|_0\quad(r\ge1),                \tag{3}
$$
where $M_r$ may be taken nondecreasing. Assume also
$\|(a,b,V)\|_{C^5}\le\delta$. Use sums for norms of tuples. Then for $\delta$ sufficiently small depending on $m$ the solution exists uniquely in the regularity class below, and for $0\le r\le m$ satisfies
$$
 \begin{aligned}
  \|(p,q)\|_{C^r}+|\lambda| &\le C_m\big(D_{r+5}
                 +(1+M_{r+1}+\|(a,b,V)\|_{C^{r+5}})D_5\big),\\
 D_i&=\|(F,H)\|_{C^i}+|g|_i+|\mu|.                                      \tag{4}
 \end{aligned}
$$
Here $C^r$ includes ordinary mixed derivatives through total order $r$. We construct the solution with the weighted angular norm below through $m+1$ and satisfying the equations classically, for smooth data. The same estimates at lower orders apply to smooth solutions whenever the right sides are finite and the smallness holds at the chosen finite order. In particular $m$ can be chosen as large as needed before decreasing the neighborhood. No assertion of a single radius independent of $m$ is needed.

## A weighted bound for the positive-side change of principal coefficients

For $j\ge2$ use $w_j(t)=(|t|+j^{-2/3})^{-1/4}$ and set $w_0=1$. Put
$$
      [p]_r=\sum_j(1+j)^r\sup_t |p_j(t)|/w_j(t)
$$
and likewise for other fields. These norms control $|\cdot|_r$ of the traces at $l,T$ up to a constant. The following elementary multiplication estimate will be used:
$$
     [A p]_r\le C_m\big(|A|_1[p]_r+|A|_{r+1}[p]_0\big),                   \tag{5}
$$
and at $r=0$ just the first term is needed. Indeed use signed indices $j=i+k$ in the convolution with absolute indices in the weights. Then $w_{|k|}/w_{|j|}\le C(1+|i|)^{1/6}$ and $(1+|j|)^r\le C_m((1+|i|)^r+(1+|k|)^r)$. Ordinary product estimates for $|\cdot|_r$ use the same proof without the ratio. The sum for a cosine or sine coefficient accounts for the absolute values of both signed indices. The elementary bound $|A|_r\le C_m\|A\|_{C^{r+2}}$ follows by integration by parts.

Let $G_j$ denote the scalar Green kernel from (8) of the Airy proof. For $j\ge4$, for either $G_j$ or $j^{-1}\partial_tG_j$ in place of $K_j$, we have
$$
 \begin{aligned}
 \sup_t\int_l^T |K_j(t,s)|\,\frac{w_j(s)}{w_j(t)}\,ds &\le C,\\
 \sup_t\int_0^T j^2 |K_j(t,s)|s^3\,\frac{w_j(s)}{w_j(t)}\,ds &\le C,      \tag{6}\\
 |K_j(t,l)|+j|K_j(t,T)| &\le C w_j(t).
 \end{aligned}
$$
Use one-sided derivatives at an endpoint in the last estimate. The first bound follows from integrability of $w_j^2$ with a uniform constant and the last from the endpoint values of $\Phi$. For the second estimate, the reflected term costs at most
$$
          C j^2\int_0^T s^{5/2}e^{-2j s^{3/2}/3}\,ds\le C j^{-1/3}.
$$
For the direct term the bound is $C j\int_0^T s^{5/2}e^{-j|\Phi(t)-\Phi(s)|}\,ds$. Substitute $y=\Phi(s)$, so $dy=\sqrt s\,ds$. The remaining $s^2$ is bounded and $\int_{\mathbb R} j e^{-j|\Phi(t)-y|}\,dy=2$. This proves (6).

As a consequence, for the scalar equation
$$
    P_j''-j^2 t P_j=D_j+\sum_{i=0}^2 j^i t_+^3 L_{ij},\quad
    P_j'(l)=u_j,\quad P_j'(T)+j\sqrt T P_j(T)=v_j+j w_j^*
$$
the bound on $\sup_t (|P_j|+|P_j'|/j)/w_j$ is a constant times
$$
 \sup |D_j|/w_j+\sum_{i=0}^2\sup |L_{ij}|/w_j+|u_j|+|v_j|+|w_j^*| .        \tag{7}
$$
Here $t_+=\max(t,0)$. For the endpoint data the homogeneous additions are $-G_j(t,l)u_j$ and $G_j(t,T)(v_j+jw_j^*)$ up to the common sign convention of the kernel, by integrating the scalar equation against it. Thus (7) follows directly even though the forcing on the positive side can have two angular derivatives.

## A contraction on the two fields and the added scalar

Write
$$
       A=a p+b q+F,\qquad H_* = H+\lambda S\sin(2z)+J .
$$
For a solution, the scalar equation and its conditions on the nonzero modes are
$$
 \begin{aligned}
   p_{tt}+t p_{zz}&=(a_t+a^2+t b_z+t b^2)p+(b_t-a_z)q
                        +F_t+aF+(\partial_z+b)H_* ,\\
   p_j'(l)&=A_j(l),\\
   p_j'(T)+j\sqrt T p_j(T)&=A_j(T)+j\big(g_j+\mathcal B_j(p(T),q(T))\big).
                                                                            \tag{8}
 \end{aligned}
$$
Use (8) only for the positive frequencies. The equation is obtained by the cancellation in (6) of the fixed principal operator proof. We give an iteration in which a trial consists of continuous fields $p,q$ of finite $[\cdot]_r$ norm and a number $\lambda$. Form the following new quantities.

1. For the mean set $p_0^{\rm new}(T)=g_0+\mathcal B_0(p(T),q(T))$ and integrate $(p_0^{\rm new})'=A_0$ backwards.
2. For $j\ge4$ use (8) with all right sides computed from the trial except that the term $\partial_z(\lambda S\sin(2z))$ has no such frequencies. At $j=2$ use the new value of $\lambda$ only in that term, keeping the trial value in $b\lambda S\sin(2z)$. Impose $p_2^{\rm new}(l)=\mu$. Integrate from the left with the given derivative and choose $\lambda^{\rm new}$ to give the prescribed terminal condition. The slope of this terminal row is
$$
                         \frac{2\int_l^T Y_2 S\,dt}{Y_2(T)}\ne0 .
$$
This follows from the Wronskian with $Y_2$ and the resonance. The integrations and division for this one mode are bounded on continuous sources by fixed constants.
3. For each $j>0$ take
$$
                   q_j^{\rm new}=((p_j^{\rm new})'-A_j)/j .              \tag{9}
$$
Thus (9) uses the just calculated derivative and the trial expression for $A$. The new $q$ has zero left trace. Its right trace satisfies (2) with $p^{\rm new}$ on the left and the trial data in $\mathcal B$.

To verify convergence, use the norm $X_r=[p]_r+[q]_r+|\lambda|$. The iteration is affine. The contribution from prescribed data to $X_r^{\rm new}$ is at most $C_m D_{r+3}$ for $0\le r\le m+1$, where the constant term also includes the products with $a,b$. More precisely if high coefficient norms are large those products cost in addition $C_m\|(a,b)\|_{C^{r+3}}D_3$ by (5). For the linear part let
$$
         K_r=\|(a,b,V)\|_{C^{r+4}}+M_r,\qquad M_0=0 .
$$
Its bound is
$$
     C_m\delta X_0\quad(r=0),\qquad
     C_m\delta X_r+C_m(1+K_r) X_0\quad(1\le r\le m+1).                   \tag{10}
$$

Here are details for (10). The two undifferentiated potentials in (8) are bounded by $C_m\delta$ in $|\cdot|_1$ and by $C_m\|(a,b)\|_{C^{r+4}}$ in $|\cdot|_{r+1}$, using (5) and its unweighted version. The endpoint terms in $A$ use the same estimates with no coefficient derivatives, and the ones in $\mathcal B$ use (3). The residual term $b\lambda S\sin(2z)$ is small in the low norm and bounded as in (10) in every higher norm. The only potentially large derivatives of the trial fields occur in $(\partial_z+b)J$. Write $U=E p+I q$, $W=c p+d q$. Then
$$
             (\partial_z+b)J=U_{zz}+(W+bU)_z+bW-b_z U .
$$
All three coefficient groups after removing $t_+^3$ are products of the trial fields with $V$, or $V$ times $b$ or $b_z$. Thus (5) and (7) apply directly. The mean step and (9) use the same bounds, including the $j^{-1}$ derivative estimate in (7). This proves (10). All these estimates are valid on the trial space by forming each Fourier coefficient of the grouped products before applying its angular multipliers.

Take $\delta$ small enough that the low contraction and the coefficient of $X_r$ in (10) are below $1/4$. The sums of successive differences are finite in every norm through $m+1$: first sum the low geometric series, then sum (10) for the higher norms. This gives uniqueness in the low trial space for the iteration, and
$$
                X_r\le C_m\big(D_{r+3}+(1+K_r)D_3\big)
                    \quad (0\le r\le m+1).                              \tag{11}
$$
The solution is continuous in data and coefficients for these bounds, by the same estimates for differences or the uniformly summable iterations on bounded sets.

## Verification of the equations and regularity

At a fixed point the first of (1) holds at every frequency by the mean integration and (9), and both boundaries hold by the construction. Differentiating that equation and using the nonzero modes of (8) gives
$$
      \Pi_{>0}(\partial_z+b)\mathcal E=0,\qquad
      \mathcal E=q_t+t p_z-t b p+a q-H_* .                               \tag{12}
$$
This calculation can first be made in distributions. Products here have smooth coefficients. To justify recovery of the missing mean of $(\partial_z+b)\mathcal E$, multiply the resulting equation $(\partial_z+b)\mathcal E=m(t)$ by
$\exp(\int_0^z b(t,\zeta)d\zeta)$. This factor is periodic since $b$ is odd. Integration in angle gives $m(t)=0$ because the integral of the positive factor is nonzero. The homogeneous equation now implies $\mathcal E=0$ by oddness. Thus the second of (1) also holds. Conversely every sufficiently regular solution of (1), (2) is a fixed point by (8), (9) and the nonzero scalar slope.

For the regularity estimate, the supremum of $w_j$ is at most $(1+j)^{1/6}$. Hence (11) with index $r+1$ controls all pure angular derivatives through order $r$ by the right side of (4) (the coefficient norm needed is $C^{r+5}$). The two first-order equations give one $t$ derivative from the angular derivatives, now including $J$ in the displayed divergence form. Recursively, mixed derivatives of total order at most $r$ use pure angular derivatives of the solution through order $r$, with products of derivatives of coefficients and data. More explicitly, after each substitution of a $t$ derivative of a field by (1), each product contains one field with only angular derivatives or one differentiated datum, and coefficient factors. The sum of the orders on all these factors is at most $r$; the fixed function $S$ and its derivatives cost just constants. Replacing $E,I,c,d$ by their coefficients on either side costs no increase in that order. Apply the product estimate by interpolation between order zero and $r$ for the coefficients and between the pure angular bounds of orders zero and $r$ for the solution. One can use ordinary one-dimensional interpolation on lines for the latter, and on the fixed strip for the former. To recall the estimate, a derivative of order $i$ of a function of norm $A$ at order zero and norm $B$ at order $r$ is bounded by $C_r A^{1-i/r} B^{i/r}$. It follows by Taylor interpolation at $r$ equally spaced points at scale $(A/B)^{1/r}$ times a fixed small constant, using inward directions at the endpoints and polarization for mixed derivatives. Products thus cost at most one high factor times low bounds, by the weighted arithmetic-geometric mean inequality. For the solution factor use the pure angular interpolation for each fixed $t$. This proves (4) and classical regularity by induction, starting with (12) and the continuity of the right sides with the required angular derivatives.

The result allows the positive principal change only with the stated order of vanishing at the parabolic level. It separates the geometry of (1) from recovery of the material map. A realization of the coefficients and terminal operator by the nonlinear sphere and control of the remaining nonlinear residuals are separate steps.
