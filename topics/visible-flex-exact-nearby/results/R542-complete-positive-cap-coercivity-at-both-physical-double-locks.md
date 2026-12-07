# Complete positive-cap coercivity at both physical double locks

For either actual candidate of [R540](R540-two-moderate-physical-shells-lock-the-rotation-and-signed-phase-of-the-full-traces.md), the two complete fixed-type, self-adjoint positive cap forms have the original R495 radial supersolutions. These caps include the **genuine regular polar extensions at the current Dirichlet traces**. In the original material boundary measure, their turning-boundary Dirichlet-to-Neumann forms satisfy
$$
 \Lambda_S\succeq-1.720I,\qquad \Lambda_N\succeq-1.399I.
$$
The transformed far-cap forms, after division by the respective positive supersolution and removal of its boundary conormal, are nonnegative on every angular order. Zero-trace coercivity holds in the natural weighted energy space. This statement holds uniformly on both full R540 parameter rectangles, since the two new physical controls vanish identically on the entire positive regions.

This proves the current complete **natural** comparison forms. It does not identify the raw slope-matching graph with a natural conormal graph, and does not transfer an effective high-frequency cutoff or a finite full Schur inverse.

## The current field and the retained comparison

On either positive region the R540 metric equals the original R494 metric, including its original physical controls, and the scalar is exactly \(v_b+q_m\), \(m=3,7\). The compact added shell and all of its derivatives vanish here. The finite \(q_m\) is globally \(C^2\), piecewise quintic in material time and of physical angular degree at most 21. Its established uniform bounds, weakened to common outward numbers, are
$$
 |q_m|<2.849424\,10^{-12},\quad
 |(q_m)_\tau|/w<2.047814\,10^{-11},\quad
 |(q_m)_\theta|/w<2.436718\,10^{-12},\quad
 |(\nabla_g^2q_m)_{ij}|<1.006\,10^{-9}.
$$
These are the original specific Newton field bounds, not a newly fitted trial; see the [specific receipt](../notes/2026-12-07-e68bc6c3-R487-specific-material-newton-receipt.json) and [R536 coefficient transfer](../notes/2026-12-07-e68bc6c3-R536-recentered-radial-inverses.py).

Write
$$
 S=B_{ss},\quad C=B_{\theta\theta},\quad M=B_{s\theta},\quad
 b=-C,\quad p=(v_b)_\tau,\quad W=2v_b-|dv_b|_g^2,
 \qquad F_b=SC-M^2-KW.
$$
The following common base bounds are already certified on the annulus:
$$
\begin{gathered}
 W>.631575,\quad W<4.4243,\quad b>.38823,\quad
 |S|<8.152,\quad |C|<7.525,\quad |M|<1.141,\\
 |K|<2.477,\quad |p|/w<1.512,\quad |(v_b)_\theta|/w<.513,\quad
 |F_b|<1.885\,10^{-9}.
\end{gathered}
$$
On a positive region \(u'=-w^2K\le0\), the actual endpoint slopes give \(|u|\le1\), and concavity of \(\log w\) gives \(w>.009\). For the latter, the southern cut is \(e^{-4}\), the northern scale is greater than \(1.4\), its cut is greater than \(1.4e^{-5}>.009\), and both turning radii exceed this lower bound. The previously certified whole-cap logarithmic slopes satisfy \(0\le z<3.043\).

A useful signed improvement is available before perturbing any denominator. Since \(K\ge0\) and \(C<0\),
$$
 S=\frac{M^2+KW+F_b}{C}\le \frac{|F_b|}{b}.
$$
Consequently
$$
 |S-C|<
 \max\left\{8.152-.38823,\;7.525+\frac{1.885\,10^{-9}}{.38823}\right\}
 =7.76377.
$$
Using \(|S|+|C|\) at this point would discard the sign that is needed near the small polar radii.

Let \(\sigma=1\) south and \(-1\) north, with time increasing toward the turn. The R495 conditional checker saved separate bounds for
$$
 A=\frac{w^2V}{b},\qquad
 -C_{\rm Ric}\,z=\frac{\sigma z\{u(S-C)+pV\}}{b},
 \qquad V\in2K+[-.005,.005]/W.
$$
At each true point and the same nonnegative value \(z\) of its piecewise affine path, its upper Riccati right side exceeds the value at \(V=2K\) by at least
$$
 .005\,\frac{e}{Wb},\qquad e=w^2+|p|z.
$$
This is the signed buffer justified in the [positive parameter transfer](../notes/2026-12-06-e68bc6c3-amplitude-positive-cap-parameter-transfer.md). It uses the separate extremization of \(A\) and \(C_{\rm Ric}\), so it does not assume that one endpoint of the potential interval maximizes both terms at the same time.

## Paying the entire new two-jet

Put \(\epsilon=1.006\,10^{-9}\), \(a=2.047814\,10^{-11}\), \(r=2.436718\,10^{-12}\), and \(q=2.849424\,10^{-12}\). With a tilde denoting the actual new field, direct determinant expansion gives
$$
\begin{split}
 E_W&=2q+2(1.512a+.513r)+a^2+r^2
       <7.012482\,10^{-11},\\
 E_{\det}&=(8.152+7.525+2(1.141))\epsilon+2\epsilon^2
       <1.806676\,10^{-8},\\
 E_F&=E_{\det}+2.477E_W<1.824046\,10^{-8},\\
 |\widetilde F|&<2.012546\,10^{-8}.
\end{split}
$$
The current potential is \(\widetilde V=2K+3\widetilde F/\widetilde W\). In particular
$$
 \frac W{\widetilde W}\le1+\frac{E_W}{.631575-E_W},
 \qquad |\widetilde V|<
 4.954+\frac{3(2.012546\,10^{-8})}{.631575-E_W}.
$$
For the same old Riccati path define
$$
 N_0=2K(w^2+\sigma pz)+\sigma u(S-C)z,\quad
 \widetilde N=\widetilde V(w^2+\sigma\widetilde pz)
                  +\sigma u(\widetilde S-\widetilde C)z.
$$
The comparison to be paid is exactly
\[
 \frac{\widetilde N}{\widetilde b}-\frac{N_0}{b}.
\]
There is no propagation of a guessed new Riccati solution. Divide this difference by \(e/(Wb)\), use \(e\ge w^2\), and set
$$
 R_z=\frac{3.043}{.009^2},\quad R_p=\frac{a(3.043)}{.009},
 \quad b_*=.38823,\quad W^*=4.4243.
$$
An upper bound for its absolute value is
$$
\begin{split}
 T_1={}&\frac{b_*}{b_*-\epsilon}
 \left[
 3|\widetilde F|\left(1+\frac{E_W}{.631575-E_W}\right)
 +W^*\left(R_p|\widetilde V|+2\epsilon R_z\right)
 \right],\\
 T_2={}&\frac{W^*\epsilon}{b_*-\epsilon}
       \left[4.954+7.76377 R_z\right].
\end{split}
$$
The [directed Q160 calculation](../notes/2026-12-07-e68bc6c3-R542-positive-cap-transfer.mjs) gives
$$
 T_1<.000334631,\quad T_2<.003343879,\quad
 T_1+T_2<.003678509<.005.
$$
Thus at least \(.001321491\,e/(Wb)\) of the original buffer remains. Every original affine Riccati segment is still a supersolution at the actual \(v_b+q_m\). Neither third derivatives nor angular truncation enter this estimate.

## Principal positivity and the true polar interfaces

Where the type-fixing cutoff differs from one, the old closed-box determinant bounds are
$$
 \det B>3.94422168017\quad(S),\qquad
 \det B>1.71908719073\quad(N).
$$
They are read from the [original continuous receipt](../notes/2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json), which identifies the state \(27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203\).
Subtracting \(E_{\det}\) keeps these determinants positive. The other endpoint of the corrected principal determinant is \(K\widetilde W>0\) in the open cap. Hence its whole cutoff interpolation is positive. At the true turn it has the original simple metric degeneracy.

The full true polar inputs are precisely \(v_b+q_m\) at the two cuts. The R536 complex trace disk of radius \(250000\) proves that their real nonconstant increments cost less than \(5.304\,10^{-9}\) in the normalized R484 norm, with the mean increment bounded above by \(q\). Their physical means remain in \((2.21187,2.21188)\). The same strict mean brackets at \(|d_0|=2.09,2.12\) and the full regular R484 construction therefore apply. In particular, on each entire genuine cap,
$$
 2.087<|d|<2.123,\quad
 .9803H_0<\kappa_i<1.02H_0,\quad H_0<1,\quad w_c<.01832.
$$
These are uniform chart estimates, and include every polar angular output. The radial polar function \(f_0=1-1.2s^2\), normalized at the cut, remains a strict supersolution. Its normalized interface flux is bounded by \(2.41(.235)w_c^2\), as in R495.

For the annular normal coefficient \(d_a=bW^{-3/2}\), the two-jet bounds give
$$
 .999999997242204
 <\frac{\widetilde d_a}{d_a}
 <1.000000002757796.
$$
The original starting decay is at least \(16w_c^2\), and its coefficient is greater than \(.06\). Thus the current interface comparison retains the strict inequality
$$
 16(.06)(.999999997242204)>.9599999973>
 2.41(.235)=.56635.
$$
It joins the genuine polar supersolution with the retained annular supersolution with the correct conormal sign.

## Complete forms and numerical Robin bounds

The supersolutions on the annular pieces have exactly their original values, so
$$
 f_S>.40214326728,\quad z_S<1.27551544394,\qquad
 f_N>.23261053485,\quad z_N<3.04280989653.
$$
Their current boundary conormal magnitudes satisfy
$$
 |\widetilde d_{a,S}z_S|<1.718871862<1.720,\qquad
 |\widetilde d_{a,N}z_N|<1.398098124<1.399.
$$
The distributional ground-state identity on the annulus and genuine cap proves the claimed complete-form bounds. The input \(q_m\) is \(C^2\), so the principal coefficients are continuous at its material nodes; integration by parts on its finitely many smooth pieces introduces no artificial interface measure. The nonnegative measure at the real polar cut is the one explicitly paid above. Passing to the turning boundary uses the existing simple-degeneracy energy space with weights comparable to \(|Z_t|^2+t|Z_\theta|^2\) and trace \(H^{1/3}\).

The genuine inner polar Dirichlet-to-Neumann estimate also remains valid at its **current** center:
$$
 \left\|\langle D\rangle^{-1/2}
   (\Lambda_{\rm polar}/a_*-|D|)\langle D\rangle^{-1/2}\right\|<.024,
 \qquad a_*=H_0/d_0(q_m)^2.
$$
This follows from the uniform full-chart [polar energy argument](../notes/2026-12-06-e68bc6c3-R487-low-port-energy.md), rather than promoting the R536 low-input tangent estimate to all frequencies. The complete raw interface and the new turning principal normalization must still be paid before using any effective full-cap reflection estimate.

[Short outward receipt](../notes/2026-12-07-e68bc6c3-R542-positive-cap-transfer-receipt.json).
