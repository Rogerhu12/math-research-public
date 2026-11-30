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

## From the actual waist through the entire turn to the folded cap

The prescribed turn ends at planar radius $R=0.90>D_0=0.825$. If all its radii satisfy $D\ge D_0$, the support heat formula is available throughout, including intervals where $D$ decreases. At each section its time is $\log(D/D_0)\ge0$. This observation uses the original waist coefficients to evaluate the forward heat solution. For the stored shared quintic meridian, a lower bound for every $D$ on every turn cell is the least of the six Bernstein controls of its radial component. These controls follow by exact rational arithmetic on the recorded shared nodal jets and knot lengths. The central law gives $D\ge D_0$ directly. The shoulder extension here is conditional on the actual lower control bound. The numerical entry records that rational bound from the selected frozen meridian before using the extension.

Write $s$ for oriented meridian arclength, $d=D_s$, and $b=Z_s$ for the signed vertical component of the circular comparison. Use the central positive square root followed by the actual turning meridian, so $d^2+b^2=1$ and $b=0$ at the horizontal end. Let $v_j(s)$ denote the complex nonconstant Fourier coefficient of the uncut support $h/D$ in the angular variable $\theta$. Its evolution is $(v_j)_s=-j^2(d/D)v_j$. Take a scalar cutoff $0\le w\le1$, equal to one near the waist and zero on a neighborhood of the returning end, and let $a(s)$ be the original angular anchor near the waist and zero near that end. Define
$$
 h=D\left(1+\sum_{j\ne0}w v_j e^{ij\theta}\right),\qquad
 p=\theta+\sum_{j\ne0}\frac{1-j^2}{ij}\,w v_j e^{ij\theta}-a(s).
$$
The sums pair conjugate modes. The derivative $p_\theta=(h+h_{\theta\theta})/D$ is the convex combination, with weights $w$ and $1-w$, of the positive uncut normalized curvature radius and one. Consequently this is a degree-one increasing material coordinate. Set $\lambda=p_\theta$ and $\gamma=h n+h_\theta t$ at the inverse angle. Then $\gamma_p=Dt$, and the two components of $\gamma_s=U n+Vt$ are
$$
 U=d\lambda+D w_s\sum_{j\ne0}v_j e^{ij\theta},\qquad
 V=-D w_s\sum_{j\ne0}\frac{v_j}{ij}e^{ij\theta}+D a_s .
$$
Indeed the tangential component at fixed $p$ is $h_{s\theta}-D p_s|_\theta$. The uncut terms cancel by the heat equation. This gives the signed effect of taper and anchor on both metric rows, while the circumference stays exactly $2\pi D$.

Let $C_0$ be the center of the actual hard waist. To reach the physical cap axis take $u$ to be the horizontal unit vector pointing from that center to the axis. For a smooth $0\le q\le1$ vanishing near both ends let $J=\int bq\,ds>0$, $l=|C_{0,xy}|/J$. On choosing $\sigma\in[0,1]$ with $|\sigma l q|<1$, set $\sin\alpha=\sigma l q$ with $\cos\alpha>0$. Rotate about $e_z\times u$ through $\alpha$ and take
$$
 C_s= b\,lq\,u + b\cos\alpha\,e_z,\qquad Y=C+R_\alpha\gamma .
$$
The final horizontal center is the prescribed axis. For $\sigma=1$, $C_s=b R_\alpha e_z$. For other values the added drift is $(1-\sigma)blq\,u$ in the world frame. For every such choice write $H=R_\alpha^{-1}C_s$. In the unrotated frame the two actual tangents are $D t$ and
$$
 U n+Vt+H-\alpha'(\gamma\cdot u)e_z.
$$
Their inner products give $G=D^2$, the signed $F=D(V+H\cdot t)$, and $E$ from the full squared norm. An axial height adjustment $f(s)e_z$ contributes $R_\alpha^{-1}f'(s)e_z$ to $H$. A terminal stationary axial degree of freedom can take the actual accumulated height. If its finite pose interval is reached, a smooth axial adjustment with the required total value and constant ends closes the same spatial map. The resulting metric is measured on its actual tangents.

On the terminal open segment $\alpha=w=a=0$, the center is on the fixed axis, and the section is the horizontal circle of radius $D$. Its height derivative is the signed derivative of the original turning meridian once the axial adjustment is constant. Apply the actual prescribed folded-sheet map $(x,y,z)\mapsto(C_f(x),y,z+B_f(x))$ there and fade its displacement smoothly to zero toward the waist. The folded plane has both of the required endpoint jets because the turning meridian tends to the same horizontal radial tangent and zero second normal derivative at the contact. The near-waist map has the original support, its registered longitude, and the same cylindrical two-jet. Existing stationary cap rotation and translation profiles can be applied to this entire map. Their terminal values act on the closed cap itself. With separate upper and lower meridians this produces two spatial wings sharing one physical waist and matching their own true caps. These constructions supply candidates on the whole return. A folded or moving-center segment retains its own three metric rows and reach tests.

One finite realization integrates the common horizontal and vertical center velocities by their piecewise cubic Hermite primitives, with the horizontal ratio calculated from that same primitive. Its derivatives and the periodic angular inverse produce a single shared Hermite-Fourier spatial table. The actual full hard-boundary six-jet discrepancy is recorded before the endpoint rounding adjustment. A candidate with a boundary discrepancy above the declared tolerance is rejected. The full family then uses the table's own derivatives for physical comparisons.

### Preserving the angular row through the fold

The moving center and the fold can be scheduled on disjoint intervals. Finish the section tilt before beginning the fold, so every latitude with nonzero fold amplitude is horizontal. Its tangent has zero vertical component even while the center moves. For the ideal cap let $\alpha(x)$ be its signed slope, including the two different real amplitudes on the two sides of $x=0$ and the constant tangent on each outer straight ray. For $0\le h\le1$ put
$$
 C_h(x)=\int_0^x\cos(h\alpha(v))\,dv,\qquad
 B_h(x)=\int_0^x\sin(h\alpha(v))\,dv,\qquad
 \Phi_h(x,y,z)=(C_h(x),y,z+B_h(x)).
$$
The restriction of $D\Phi_h$ to horizontal vectors is exactly isometric for every $h$. Taking $h$ as a function of the material radius keeps the entire angular row equal to $D^2$ on the resulting ideal full wing, before and after the rigid rotations of each section. In the other two rows the radial vector is $D\Phi_h Y_s+h_s\partial_h\Phi_h$. Both contributions enter the physical measurements. Smooth constant ends of $h$ fix the actual prescribed cap at full amplitude and keep the waist unchanged.

For the existing hard evaluator let $P_j(x)$ be the real primitive of the $j$th power of its fold mask, with the same straight tangent on the tails. Starting with $h$ times the actual full-amplitude displacement, add $(h^j-h)P_j$ times its original signed Taylor coefficient for each retained power. This evaluates the partial-amplitude Taylor primitive and reproduces the inherited endpoint evaluator at $h=0$ and $h=1$ directly. At fixed $h$, the ideal unit tangent differs from the degree-ten cosine and degree-nine sine tangent in norm by at most
$$
 \epsilon=a^{12}/12!+a^{11}/11!,\qquad a=\sup_x|\alpha(x)|.
$$
The resulting horizontal squared-length error is at most $2\epsilon+\epsilon^2$ for the exact-coefficient polynomial. Separate floating evaluation and the subsequent shared jet interpolation have their own residuals in the full spatial trial. Near the cap the endpoint discrepancy of all six derivatives is measured against the retained evaluator itself.

## A clamped response across the full shoulder and its horizontal rim

On the central section use the preceding circular comparison. On the shoulder use the actual meridian of the fixed tensor in increasing material order. Write $d=D_s$ and $b=Z_s$, so $d^2+b^2=1$. At the horizontal rim $d=-1$ and $b=0$. The signed $b$ comes from the derivative of the shared positional meridian, including the orientation of its parameter on the return. A fixed rotation of the comparison can be applied on the entire interval.

At longitudinal mode $j$ put $U_j=C_j-ijV_j$. Direct substitution in the two remaining first variations gives a boundary system with regular coefficients even at the horizontal rim,
$$
 -ij d\,(V_j)_s+b(W_j)_s=A_j-d(C_j)_s,
 \qquad D(V_j)_s+d(j^2-1)V_j+ij b W_j=B_j-ij d C_j.
$$
The first equation is half the radial Gram row. The second is the full mixed row in arclength and the original radian. No division by $b$ is involved. On the horizontal section the equations constrain an in-plane field while the transverse height is absent at first order. Away from the flat section these same equations couple the two fields. Solving them as a boundary least-squares problem allows both hard circles to contribute data. A nonzero residual of this finite system quantifies the selected linear comparison, including lost directions at the horizontal end.

For a frozen input $X$ of class $C^2$, use the original material $y$ with $ds=m\,dy$. Three clamped end controls of an open cubic spline on either side give $V_j,W_j$ with zero value and zero first and second derivatives at that end. The forcing $C_j$ and its two radial traces come from the preceding two-jet identity, equivalently using $y$ throughout the integration by parts. If those three traces fail to vanish, their replacement by zero in the shared endpoint interpolant leaves a separately measured hard-boundary error. Every retained field gives one periodic Cartesian map with a single shared Fourier-Hermite two-jet. The actual Gram matrix then changes quadratically in a finite spatial step. True principal curvatures, both directed orders of contact, stationary cap poses, initial diameter and maximum separation over the measured family must be evaluated on that new map.

### The higher harmonics during a planar-latitude motion

[R937 on the nonplanar latitudes of its frozen collar](R937-first-nonplanar-latitudes-of-the-actual-frozen-collar.md) treats a different fixed material near its boundary. Here the entire evolution of the planar section harmonics is determined by the angular and mixed rows.

Suppose the physical sections of a $C^2$ subannulus are strictly convex planar curves in a $C^1$ moving rigid frame, and the angular metric is $D^2dp^2$. Choose the positive tangent angle and write $v_j=(h/D)_j$. This paragraph uses the actual normalized support of the section, without assuming a heat law or a cutoff. At fixed material longitude the tangential component from its changing planar profile has Fourier coefficient
$$
 ij D_s v_j-\frac{D}{ij}(v_j)_s,\qquad |j|\ge2 .
$$
Indeed $p_\theta=(h+h_{\theta\theta})/D$ and the tangential component is $h_{s\theta}-D p_s$ up to the arbitrary longitude anchor, which affects only the mean. Translation of the moving frame contributes only first harmonics to the tangential component. Of its angular velocity only the component $\omega_3$ about the section normal contributes, by $\omega_3h$. Consequently exact vanishing of the mixed metric yields
$$
 (v_j)_s=-j^2\frac{D_s}{D}v_j+ij\omega_3 v_j,\qquad
 D^{j^2}|v_j|=\text{constant}.
$$
In particular an actual nonzero higher harmonic survives throughout such a planar subannulus as long as $D$ stays finite and positive. A waist that carries this harmonic cannot become circular at the far end under the planar-latitude and exact-metric hypotheses. The assertion has no force on a subannulus whose physical sections cease to be planar. In a spatial calculation the vertical higher harmonics on the entire shoulder directly supply this missing freedom. One can first place a whole closed support body, read its own three Gram rows again, form the clamped modes across the turning meridian, and add their Cartesian table to the physical prototype. A true response at a fixed intermediate fraction includes its cap displacement in the reference positions before fitting the modes.

There is also a numerical-scale inequality within the same exactly arclength-registered planar class. Denote the tangential velocity by $f=F/D$ in $(s,p)$ and take its Fourier coefficient in the support angle $\theta$. In the last differential equation its contribution is $-ij f_j/D$. If the relative Gram error is at most $\eta$, then $|f|\le\eta$ pointwise. Since $f$ is real, choosing the phase of the cosine gives $|f_j|\le 2\eta/\pi$. Set $\Omega(s)=\int_{s_0}^s\omega_3\,ds$. Integration gives the necessary bound
$$
 \eta\ \ge\
 \frac{\pi\left|D(s_1)^{j^2}e^{-ij\Omega(s_1)}v_j(s_1)
                    -D(s_0)^{j^2}v_j(s_0)\right|}
      {2|j|\int_{s_0}^{s_1}D^{j^2-1}\,ds}.
$$
For a circular terminal section the numerator is independent of its rigid frame. This inequality concerns planar sections with the exact angular length density $D$ and the specified endpoints. A nonplanar physical section requires its own mixed and angular rows.
