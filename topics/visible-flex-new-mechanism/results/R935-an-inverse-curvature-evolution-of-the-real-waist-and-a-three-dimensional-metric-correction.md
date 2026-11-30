# R935 — A registered inverse-curvature evolution of the physical waist and a three-dimensional correction

## The complete central annulus

Use the fixed six-fifths material on $0\leq s\leq L=6/5$, with $g=ds^2+D(s)^2dp^2$ and original arclength longitude $p$ in radians. Here $D=D_0+(D_1-D_0)S_5(s/L)$, $D_0=.825$, $D_1>D_0$, and $S_5(x)=10x^3-15x^4+6x^5$. The already evaluated central-material bounds give $\max |D_s|<1$. At both radii $D_s=D_{ss}=0$. No estimate below requires an inverse heat flow.

Let the selected convex waist have actual support $h_0(\theta)$ relative to its physical center, with curvature radius $\rho_0=h_0+h_0''>0$ and mean $D_0$. The finite source has the retained even and odd harmonics and a material arclength anchor. Put $t=\log(D/D_0)$ and
$$
h(t,\theta)=\sum_j e^{(1-j^2)t}\widehat h_{0,j}e^{ij\theta},
\qquad \rho=h+h_{\theta\theta}.
$$
Then $h_t=\rho$, and $\rho/D$ evolves by the ordinary forward heat equation on the circle from $\rho_0/D_0$. Its minimum stays positive. This last assertion follows, for example, by convolution with the positive periodization of the Gaussian of mass one. Equivalently each Fourier mode of $\rho/D$ is multiplied by $e^{-j^2t}$.

Use the zero-mean periodic primitive for $\partial_\theta^{-1}$ and fix one constant $c$ by the recorded waist arclength anchor. At every radius take the unique degree-one inverse
$$
p+c=\theta+\partial_\theta^{-1}(\rho/D-1).
$$
Its derivative before inversion is $\rho/D$. Differentiation at fixed $p$ gives $\theta_t=-\rho_\theta/\rho$ because the zero-mean primitive of $(\rho/D)_{\theta\theta}$ is $\rho_\theta/D$. The constant $c$ stays fixed throughout the construction. For the repository's waist convention, write $\rho_0=D_0+\sum_j(u_j\cos j\theta+v_j\sin j\theta)$. Then $c=q_0-\sum_j v_j/(jD_0)$, where $q_0$ is the first stored waist parameter.

With $n=(\cos\theta,\sin\theta)$ and $e=(-\sin\theta,\cos\theta)$ let $\gamma=hn+h_\theta e$. At fixed material longitude,
$$
\gamma_p=D e,\qquad
\gamma_t=\rho n+(\rho_\theta+\rho\theta_t)e=\rho n.
$$
Write $d=D_s$, $b=\sqrt{1-d^2}>0$, $a=d/D$. Add the actual initial horizontal center and let the vertical coordinate start at the waist and increase with derivative $b$. The resulting spatial annulus $X$ has tangents
$$
X_p=D e,\qquad X_s=a\rho n+b e_z .
$$
Its mixed component vanishes and its angular component is precisely $D^2$. Its complete relative metric error at each point is
$$
R_{ss}=d^2\big[(\rho/D)^2-1\big].
$$
In particular its absolute value is bounded by $d^2(2\epsilon_t+\epsilon_t^2)$ with $\epsilon_t=\sum_{j\ne0}e^{-j^2t}|\widehat{(\rho_0/D_0)}_j|$. The actual origin, angular harmonics and fixed-material anchor matter here. A radially varying angular anchor introduces a new tangential radial velocity.

For the remaining physical second derivatives,
$$
\theta_s=-a\rho_\theta/\rho,\quad
X_{pp}=-D^2 n/\rho,\quad
X_{sp}=d e-D\theta_s n,\quad
X_{ss}=\big[a_s\rho+a^2(\rho+\rho_{\theta\theta}-\rho_\theta^2/\rho)\big]n
       +a\rho\theta_s e+b_s e_z .
$$
Both ends have vertical unit radial tangent, zero pure radial second derivative and zero mixed derivative. At the initial waist these expressions join the straight extrusion of the same convex section. The terminal horizontal curve has the evolved support, position and angular second derivative. Its compatibility with an existing outer shoulder is an additional spatial requirement.

## An integrable correction to all three metric components

Use the circular comparison $Y=(D n(p+c),\int b\,ds)$ with the same center and height anchor and write $\Delta=X-Y$. The moving vectors $n(p+c),e(p+c)$ in this paragraph use the circular comparison angle. A Cartesian displacement $V_{\rm sp}=U n+V e+W e_z$ has linearized radial, mixed and angular metric variations at $Y$
$$
2(dU_s+bW_s),\qquad D V_s+d(U_p-V)+b W_p,\qquad 2D(U+V_p).
$$
To correct the actual radial defect of $X$, set $A=-R_{ss}/2$, retain angular modes $|j|\le J$ with projection $\Pi_J$, and impose
$$
 U=-V_p,\qquad W_p=\frac{-D V_s+d(V_{pp}+V)}{b},
 \qquad W_s=\frac{\Pi_J A+d V_{sp}}{b}.
$$
Mixed derivatives of the last two equations agree if for each nonzero retained Fourier mode one solves
$$
 V_j''-\frac{b'}b V_j'+\frac{(j^2-1)d'}{D b^2}V_j=-\frac{ij A_j}{D},
 \qquad V_j(0)=V_j'(0)=0.
$$
Indeed $(d/b)'=d'/b^3$. Set $V_0=0$, $W_0(0)=0$, and $W_0'=A_0/b$. Recover each $W_j$, $j\ne0$, from $W_p$. The coefficients of this finite family of linear equations are smooth and bounded on the whole closed central annulus. Conjugate input modes give real spatial displacements. The common azimuth of the moving basis does not change the periodicity of any component.

At the waist $d=d'=0$ and the quintic gives $d=O(s^2)$. Thus $A=O(s^4)$ with all retained angular derivatives, and the correction preserves the complete two-jet there. Its two tangents are derivatives of one spatial map. There is no independent choice of the two mixed derivative traces. With $R=(DX)^TDX-g$, the full finite metric after this correction satisfies the exact tensor identity
$$
 D(X+V_{\rm sp})^T D(X+V_{\rm sp})-g
 =(I-\Pi_J)R+2\operatorname{sym}\!\left((D\Delta)^TDV_{\rm sp}\right)
 +(DV_{\rm sp})^TDV_{\rm sp}.
$$
Only the radial component of $R$ was nonzero. Consequently, for a fixed degree $J$, fixed smooth material with $b$ bounded away from zero, and waist Fourier amplitudes of size $\epsilon$ in a fixed finite family, the last two terms are $O_J(\epsilon^2)$ uniformly. This follows from the uniform inverse-function bound on $\rho/D$, which controls $D\Delta=O(\epsilon)$ after the common center and phase have been taken out, and ordinary variation of constants in each retained scalar equation, which gives $DV_{\rm sp}=O_J(\epsilon)$. The omitted Fourier tail remains visible. If $J$ covers all original waist frequencies, the first-order term of $\rho/D-1$ in the $p$ coordinate uses those same frequencies, so this tail too is $O_J(\epsilon^2)$ as $\epsilon\to0$. Finite evaluation of coefficients, radial propagation, angle inversion and derivative interpolation each has its own error. The identity concerns the mathematical central construction.

## Rejoining a closed physical shell

One way to apply the construction to an existing shell is to choose a full material circle inside the central part. Compare the proposed and original spatial positions and their first two radial derivatives all around that circle. Continue this vector-valued discrepancy by the Hermite polynomial with those three starting traces and vanishing value, first derivative and second derivative at a later complete circle. A single polynomial in the radial variable with the three angular coefficient functions also joins its angular and mixed derivatives. Smooth finite angular data suffice. This operation retains the original physical exterior, or an independently chosen new static-cap placement if both comparisons use that placement. The chosen transition length and the full signed trace discrepancy enter its physical curvature. A change to a cap yaw is measured on the finite rotated shell.

The heat formula supplies a noncircular spatial input over the entire central interval. It does not force its center or its terminal curvature onto the later shoulder. Completion still requires one common fixed metric on both bridges, both stationary cap interfaces, the initial diameter, the two directed normal-ball bounds and the full image displacement over the family.

## Moving the centers while retaining the angular component

Fix a horizontal unit vector $u$ and let $R(s)$ rotate about $k=e_z\times u$ through angle $\alpha(s)$. A true bent comparison is
$$
Y=C(s)+R(s)\gamma,\qquad C_s=bR(s)e_z.
$$
Here $\gamma$ is the horizontal heat section relative to its own center. Since $k\times\gamma=-(\gamma\cdot u)e_z$, both $Y_p=RD e$ and $Y_s=R[a\rho n+(b-\alpha' \gamma\cdot u)e_z]$ are known. Thus $G=D^2$ and $F=0$ still hold. The full remaining radial component is
$$
 E=(a\rho)^2+(b-\alpha'\gamma\cdot u)^2 .
$$
In particular transporting the center horizontally by $\int b\sin\alpha\,ds$ carries an explicit cost in the radial metric. Choosing $\alpha=\alpha'=\alpha''=0$ at the waist preserves its entire two-jet. A candidate can also use the Cartesian correction in the moving frame; then it recomputes all three Gram entries rather than using the horizontal-section formulas for the corrected surface.

For an arbitrary corrected prototype $Z$ with unbent centerline $C_0'=b e_z$, put $P=Z-C_0$. The bent map $C+RP$ has
$$
 Y_{ss}=R\big[Z_{ss}+\alpha' k\times(2Z_s-b e_z)
      +\alpha''k\times P+(\alpha')^2 k\times(k\times P)\big],\qquad
 Y_{sp}=R[Z_{sp}+\alpha' k\times Z_p].
$$
These are the two-jet traces used in the spatial splice. A permitted axial movement of the stationary cap can take up the mean end-height discrepancy. Subtracting its same prescribed lift field before the splice and adding it back in the full physical cap map retains the selected central prototype and joins the actual displaced exterior.

## A response to the measured radial, mixed and angular errors of a general input

For any actual $C^2$ central map $\mathcal X$, put
$$
 A=(1-|\mathcal X_s|^2)/2,\qquad B=-\mathcal X_s\cdot\mathcal X_p,\qquad
 C=(D^2-|\mathcal X_p|^2)/(2D).
$$
In the circular frame, the simultaneous first-variation equations have $U=C-V_p$,
$$
 bW_p=B-DV_s-d C_p+d(V_{pp}+V),\qquad
 bW_s=A-d C_s+d V_{sp}.
$$
At every nonzero fixed material Fourier mode $j$, subtracting the two mixed derivatives gives the scalar operator of the second section with right-hand side
$$
 \frac{ B_j'-(b'/b)B_j-ij\big[d'C_j/b^2+A_j\big]}{D}.
$$
The missing zero-mode condition is $V_0'=(B_0+dV_0)/D$, imposed by periodicity of $W$. Its other mean satisfies $bW_0'=A_0-d C'_0$. Together these equations eliminate the retained modes of all three linearized rows. A constant orthogonal rotation of the circular comparison and of the correction preserves the same coefficients and equations. The source map $\mathcal X$ itself stays in its actual spatial frame. The finite Gram remainder again includes its cross term with the difference between the true tangents and the comparison tangents.

Only the physical two-jet is needed even for the radial second derivative of $C_j$. With $Q=|\mathcal X_p|^2/2$, periodic integration by parts gives
$$
 Q_j''=\widehat{|\mathcal X_{sp}|^2-\mathcal X_{pp}\cdot\mathcal X_{ss}}_j
            +ij\,\widehat{\mathcal X_p\cdot\mathcal X_{ss}}_j .
$$
For a $C^2$ map this follows by smoothing in both variables on the open annulus, performing the periodic integration there and passing to the continuous right-hand side. One-sided endpoint values follow by continuity. Now $C=D/2-Q/D$. The radial derivatives needed for $A$ and $B$ use only $\mathcal X_{ss}$ and $\mathcal X_{sp}$. If the input and waist extrusion have matching two-jets at $s=0$ on this material, all three corrected positional two-jets can start there with zero displacement. In a finite calculation Fourier quadrature and radial interpolation are checked on the resulting joint spatial table. A physical trial measures the entire transition to both fixed grip patches.
