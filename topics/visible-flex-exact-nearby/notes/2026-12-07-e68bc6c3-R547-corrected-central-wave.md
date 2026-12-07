# Complete propagation of the four polar-corrected material waves

Take the precise incoming heights and momenta in the [opposite-wave pairing](2026-12-07-e68bc6c3-R547-opposite-wave-pairs.md), on either actual R540 medium. The matrix $-\mathcal W(L_i,R_j)$ of the **exact central equations** on these prescribed data, in the order $10,13$, lies entrywise in
$$
\begin{pmatrix}
[.273531561,.280898372]&[-.000080092,.009821154]\\
[-.002976851,.012728018]&[.025040077,.042953741]
\end{pmatrix}.
$$
Its determinant belongs to $[.006724247,.012094873]$. The input momenta are the R547 compact conormal centers. The actual southern and northern positive graphs enter the next matrix, where they are tested against the respective opposite **trial** heights. On combining both full raw pairings with the central result, one obtains
$$
\begin{pmatrix}
[.272846161,.281647668]&[-.000930768,.010671465]\\
[-.003743764,.013498303]&[.024190801,.043857713]
\end{pmatrix},
\qquad \det\in[.006456320,.012392375].
$$
The full polar-to-polar determinant still requires the two cap errors paired with the opposite body errors and the product of the two cap errors propagated across the band. The exact decomposition is in the [pairing identity](2026-12-07-e68bc6c3-R547-opposite-wave-pairs.md).

## Full waves and physical source bounds

In run 47758098975 the four [corrected wave designs](r508_physical_material_integral/cap_corrected_material_traces.py) traversed all 18,113 radial intervals. Each [continuous residual calculation](r508_physical_material_integral/whole_material_wronskian.py) split at all scalar and metric seams and included the full analytic angular quadrature tail. The angular grid size was 2048 and each displacement and momentum numerator contained all its 269 coefficients. Each wave received its own [full geometry bound](r508_physical_material_integral/matched_wave_full_geometry.py), including the trial norm tested against the opposite residual. The input acquired by the southern order-thirteen job after its rule check had commit 521453fd014343cb57a86e6bbcd589a12679789f. The signed polar pair computation had different runner instances. The two northern and southern order-thirteen wave files respectively have identical hashes across the two runs. Each order-ten file has a different full hash, with the following directed comparison and correction.

Let A denote a wave used for both positive-cap tests and B the corresponding wave verified throughout the central band. For each endpoint, compute $g=h_A-h_B$ and $G=P_A-P_B$ at the **true** turning time, where $P$ is the material momentum numerator and physical momentum is $P/(J_b W_b^{3/2})$. The [exact binary-rational comparison](r508_physical_material_integral/turning_wave_trace_differences.py) evaluates the difference of the two Hermite cubics using the common design time and the R497 true turning boxes. The two order-ten ends in either orientation satisfy
$$
 (\|g\|_\infty,\|g_\theta\|_\infty,\|g_{\theta\theta}\|_\infty,
 \|G\|_\infty,\|G_\theta\|_\infty)
 <(1.75\,10^{-14},1.56\,10^{-11},2.18\,10^{-8},2.14\,10^{-12},2.66\,10^{-9}).
$$
These are in physical $\theta$. For example $|dy/d\theta|<7.53$ and $|d^2y/d\theta^2|<24$ convert derivatives of each known finite Möbius cosine polynomial.

Apply the following correction to B at **both** endpoints. In inward distance $t$ from a true turn add $(\chi g,\chi G)$ to the displacement and numerator, where $\chi=(1-t/(2\,10^{-5}))_+$. All four endpoint rows of the corrected trial in the signed tests now agree with A in value. This lift is continuous and piecewise Lipschitz. The first-order Hamilton residual has no point mass at its interior corner.

The R543 actual-field bounds and its full material geometry on the pulse complement give, on either end of the base wave,
$$
 \begin{gathered}
 a_0=A^{-1}<50,\quad |(a_0)_\theta|<25000,\quad
 |c_0|<3,\quad |(c_0)_\theta|<1300,\quad D<3.4,\quad |D_\theta|<1600,\\
 p_0=(J_bW_b^{3/2})^{-1}<2.1,\quad
 |(\log p_0)_\theta|<60,\quad |(\log p_0)_\tau|<151,\quad |V|<130 .
 \end{gathered}
$$
For example $(\log D)_\theta=-b_\theta/b-W_\theta/(2W)$ and $W_\tau=-2(v_\tau S+v_\theta M)$. Use $b>.387$, $w>.995$, $W>.63$, $W<4.425$, $|b_\theta|<149$, $|M_\theta|<20.3$, $|M|<1.143$, $|S|<8.153$, $|u|<1.01$, $|v_\tau|<3.63$ and $|v_\theta|<.884$. The same directed root model used by the whole-band verifier gives $1<\kappa/t<21$ on these two protected pieces. Its actual bounds for the southern and northern factors are contained respectively in $(20.528,20.542)$ and $(2.271,2.274)$. The shell perturbations are supported away from these pieces.

For $\delta h=\chi g$, $\delta p=p_0\chi G$, the added sources in the base equation are
$$
 s=(\delta h)_\tau+c_0(\delta h)_\theta-a_0\delta p,\qquad
 r=(\delta p)_\tau+(c_0\delta p)_\theta
       -(\kappa D(\delta h)_\theta)_\theta+V\delta h .
$$
Substitution with $|\chi'|=50000$ and $\kappa<.00042$ gives
$\sqrt{.65\|s\|_2^2+D_{\max}\|s_\theta\|_2^2+(a_0)_{\max}\|r\|_2^2}<4\,10^{-6}$. Thus $10^{-9}$ covers the change of each plain or square-root integral, including the two ends together in the plain integral. Each inverse-square-root integral increases by less than $10^{-7}$ since $\int_0^\ell(1+\kappa^{-1/2})dt\le\ell+2\sqrt\ell$. The wave geometry bounds on the complement increase by at most $10^{-7}$ and the opposite dual test by at most $10^{-8}$. None of these fees is necessary on the two identical order-thirteen files.

Apply the [R543 signed first variation and two-wave energy estimate](../results/R543-a-certified-order-ten-material-wronskian-on-both-moderate-shell-candidates.md) to the patched wave geometry and integrals. The resulting full body error per directed entry is bounded by $.003683405,.004950623,.007852435,.008956832$, respectively. This use includes all intermediate negative-band angles, the two physical parameter rectangles and the complete source pairing. Neither a same-mode prediction nor an old trial norm is used for a new wave.

[Price](2026-12-07-e68bc6c3-R547-corrected-central-wave.mjs) · [Four-wave receipts](2026-12-07-e68bc6c3-R547-corrected-central-wave-receipt.json)
