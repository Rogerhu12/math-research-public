# Adding the signed mean after the actual three- and seven-mode radial solves

All derivatives in this note are at the original R516/R517 material field and physical lock. Take either one of the two finite-angular, full-radial systems in [R528](../results/R528-two-full-radial-borders-with-the-actual-physical-rotation-row.md). The two choices give separate conclusions. Keep its actual wide phase profile $d_B$, including the center and amplitude rows used there. Add the signed material mean $b$ of R515 as a scalar first-variation row. A second regular metric column can enforce this row with an arbitrarily small change to the *effective* physical rotation column, including the nonzero low field response. The assertion concerns the linearized finite-angular systems and leaves the positive caps and the two root germs unaltered.

Let $t=\tau_N-\tau$, $\psi\in C^\infty_c((1,2))$ with $\psi\ge0$ and $\psi\not\equiv0$, and set
\[
 e_\delta=\delta^{9/2}\psi(t/\delta),\qquad
 0<2\delta<2^{-16}.
\]
The wide profile starts at distance $2^{-16}$ from the northern turn. For sufficiently small $\delta$, the new profile belongs to a single smooth reference panel and is disjoint from the wide one. All constants below may depend on the **fixed** finite angular system, the two fixed root collars and the specified $\psi$. They are independent of $\delta$. In the estimates on a whole function, each fixed finite number of angular derivatives is permitted with its own constant.

## The mean differential evaluated on a radial field response

For this step keep the material metric fixed. At either turn, write $s_e$ for positive inward *material* distance and $q=-k=s_e\kappa_e(s_e)$ with $\kappa_e>0$. The complete density in R529 is a sum of $s_e^{-5/2}$, $s_e^{-3/2}$, $s_e^{-1/2}$ and $s_e^{1/2}$ terms with smooth angular coefficients. The first term depends on $v,v_\tau,v_\theta,v_{\theta\theta}$ through $Q$. Its coefficient in the field differential can be differentiated twice in $s_e$ using at most the third time derivative and four angular derivatives of the test field $z$. The second term contains $g$ and thus the two-jet of $v$; one time derivative of its coefficient uses at most three time derivatives of $z$. In the integrable last terms only the two-jet, and $\partial_\theta W$, are required. Denominators are positive or bounded away from zero on a sufficiently small fixed collar. Subtracting the constant and linear Taylor terms of the first coefficient and the constant of the second proves
\[
 |D_v b[z]| \ \le\ C_m\big(\|z\|_{H^1}
        +\|z\|_{C_\tau^3 C_\theta^4(I_S)}
        +\|z\|_{C_\tau^3 C_\theta^4(I_N)}\big) .                 \tag{1}
\]
Here $I_S,I_N$ are fixed root neighborhoods. The elementary finite parts of the subtracted Taylor monomials are finite fixed multiples of the endpoint jets. On the compact middle interval, first use a partition of unity. Its only second *time* derivative term has the form $\int A z_{\tau\tau}$; move one derivative to the smooth coefficient. Angular derivatives are bounded on the fixed Galerkin sector. This explains the $H^1$ interior norm in (1), and defines the unique continuous weak extension if a weak field has an interior jump in its first derivative. The estimate does not presume global $C^3$ across a gauge or a seam. Fixed smooth baseline material knots cause no boundary terms in this weak integration. The smooth finite reference metric column $\eta$ has an additional finite direct mean derivative. If it moves a simple root, translate the material integration variable to the smooth true moving root before differentiating the two Taylor subtractions.

## The extra column through the full finite radial inverse

Write $B_m$ for the relevant full radial field block including its two original auxiliary parameters. Its inverse in $H^1_{\rm material}\oplus\mathbb R^2$, with $16\dot\eta$ as parameter, has the established bounds $4690.576$ and $3091.614$ in the respective $m=3,7$ systems. For a pure logarithmic-radius column $e$ supported on the new northern shell the actual R527 weak load consists of smooth bounded coefficients times $e'',e',e$. The coefficient of $e''$ and its first material derivative are uniformly bounded on the fixed northern collar. Integrating its leading term once yields
\[
 \|\text{Gauss load of }e_\delta\|_{(H^1)^*}
       \le C(\|e_\delta'\|_2+\|e_\delta\|_2)
       \le C_\psi\delta^4.
\]
The two old constraint rows have zero direct variation since the shell is away from their supports and the scalar is fixed. The raw polar seams also have zero direct variation. Hence the full compensating response $(z_\delta,16\eta_\delta,\kappa_\delta)=-B_m^{-1}(\text{load})$ has norm $O_m(\delta^4)$; this uses the actual coupled inverse and makes no decoupling assumption for the polar cap. Its contribution to the physical phase row, which is bounded on this space by R528, is also $O_m(\delta^4)$.

For clarity, on a fixed root collar the projected radial equation has the ordinary form
\[
 A_m z_{\tau\tau}=C_m^{(1)}z_\tau+C_m^{(0)}z+
    a_m e_\delta''+b_m e_\delta'+c_m e_\delta+
    b_{\eta,m}\eta_\delta+b_{\kappa,m}\kappa_\delta .
\]
The mass matrix $A_m$ has a uniformly bounded inverse: it is the finite angular projection of the coefficient of the second time derivative, a fixed-sign multiple of $-B_{\theta\theta}/W^{3/2}$. The simple zero in $k$ affects the angular second derivative, not this matrix. Coefficients and their first time derivatives are bounded on these smooth collars. Constraints create no delta load there. The one-dimensional $H^1$ embedding controls $z$ in the supremum norm. On each collar, another elementary estimate gives
\[
 \|z_\tau\|_\infty
 \ \le\ |I|^{-1/2}\|z_\tau\|_2+\|z_{\tau\tau}\|_{L^1(I)}
 \ = O_m(\delta^{7/2}).
\]
Indeed the source $e_\delta''$ has $L^1$ size $O(\delta^{7/2})$, while the other terms are smaller. Substitution in the equation and one differentiation give $\|z_{\tau\tau}\|_\infty=O_m(\delta^{5/2})$ and $\|z_{\tau\tau\tau}\|_\infty=O_m(\delta^{3/2})$. The southern collar has no shell source and satisfies the same estimates. The finite Fourier inequalities handle the angular derivatives. Applying (1) now proves
\[
              |D_v b[z_\delta]|=O_m(\delta^{3/2}).
\]
Parameter feedback in the mean is $O_m(\delta^4)$. In particular a large field-to-mean row has not been discarded on the grounds that a weak field norm is small.

## Both effective scalar rows

The fixed-field calculation in R529 gives $D b[e_\delta]=B_0+O(\delta)$, where
\[
 B_0=\frac{105\,\langle Q_N\rangle}
              {256\pi \kappa_1^{3/2}}
                 \int_1^2\psi(y)y^{-11/2}\,dy>0 .
\]
Its uneliminated physical rotation derivative is $O(\delta^3)$. Let $P_m$ be the signed effective rotation column of the wide R528 shell and $B_m^{\rm wide}$ its full effective mean derivative including its own field and parameter responses. This latter number is finite by (1) and the fixed smooth profile; it may be large. The exact two-by-two Schur matrix has the form
\[
 \begin{pmatrix}
   P_m & O_m(\delta^3)\\
   B_m^{\rm wide} & B_0+O_m(\delta)
 \end{pmatrix}.
\]
Therefore the effective rotation pivot on the **exact differential level set** of $b$ converges to $P_m$. Because R528 proves $|P_3|>.0098299358$ and $|P_7|>.0102072440$, one can keep respectively $>.00982$ and $>.01020$ while adjoining the mean row. This statement preserves an explicit strict lower bound and uses an existential choice of the new shell width. The ordinary-field, slope and curvature costs of its normalized metric column tend to zero; in particular $\|e_\delta''\|_\infty=O(\delta^{5/2})$. For a fixed finite correction of the two scalar rows the solved coefficient of $e_\delta$ remains bounded as $\delta\to0$, even though the bound depends on $B_m^{\rm wide}$ and the chosen target.

These two real pivots do not supply a validated finite nonlinear Newton ball. In particular the narrow shell can have a finite effect on the full optical potential while small in material $C^4$. The high return cannot be transferred using its uniform-metric size alone. For an explicit physical step at a chosen width one still has to price the constants in (1), the direct shell derivative and both effective nonlinear rows.