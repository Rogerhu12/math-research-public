# Exact interpolation of the two right Hamilton moments and finite order on every study branch

Let $p=\pi\bar\pi$ be a sufficiently large split study prime on the ray of R176–R189, with $\pi$ the uniformizer at the selected ordinary place. Take the primary Gaussian generator at that place. Put $H$ equal to the old finite integral projective Gaussian torus of R176. Use its original Hurwitz row on old units, extended by zero on old nonunits. For $d=137,219$ use respectively the characters
$$
 (m_d,\eta_d)=(\chi_{137}\circ N,1),\quad
                (\chi_{-219}\circ N,\chi_{-3}\circ N).
$$
Write $B_{d,t}=|H|^{-1}\sum_s\eta_d(s)Z_{d,t,s}$ for the rational number of R189, where $Z_{d,t,s}=a_1(P_tX_{d,t,s})$. The projector and the two old toric tests are exactly those of R189. On the right Fourier component of the unit measure put
$$
 \widehat N_{d,p}(z)=|H|^{-1}\sum_{s\in H}\eta_d(s)N_{d,s}(z),\qquad
 k_d(p)=\operatorname{ord}_{z=0}\widehat N_{d,p}(z).
$$
Here $N_{d,s}$ is R182 (10), in the improved simultaneous finite-component realization of R185. That change of realization preserves the entire original $N_{d,s}$. Fix once the common dilation $H_0$ in the theta coordinates, written $H$ in R182. Let $\Omega_{E,p}$ be the unit differential period of those coordinates, $g_t$ the actual common elliptic denominator of R179 and $[\kappa_d]$ the Teichmüller lift of the residue of the algebraic $\kappa_d$ specified below. All valuations at the study place have $v_\pi(p)=1$.

There is a polynomial $P_{d,\pi}(X)$ of degree at most four with constant coefficient one and coefficients integral at the study place such that for every positive multiple $t$ of $p-1$,
$$
 [\kappa_d]^t\Omega_{E,p}^{-4t}\widehat N_{d,p}(t)
        =g_t B_{d,t}\,P_{d,\pi}\big((\pi/\bar\pi)^t\big).                 \tag{1}
$$
Its coefficients are specified in (5) below. In particular the Euler correction is $1$ modulo $\pi^t$ even when $B_{d,t}$ is divisible by a high power of $p$. The equality gives the valuation of the entire unit moment with no truncation. For every sufficiently large study prime both orders are finite, and for each $d$ one has
$$
 2\le k_d(p)\le v_p(B_{d,p-1})
       \le 2(p-1)+O\big(p/\log p\big).                                   \tag{2}
$$
The constants are uniform. The coefficient of degree two at the origin is a nonzero multiple of the original R176 test $\mathcal M_d$. Thus $k_d(p)=2$ is exactly its nonvanishing at this $p$.

**The full finite action on the diagonal jets.** Realize all the original $s$ in the same complete equivariant theta expansion, as in R185. That result separates the coherent lines before taking any derivatives. For $d=137$ only $d'=1$ remains, and for $d=219$ only $d'=3$ remains. The constants $A=B=2d'$ of R182 and the common dilation give a single
$$
             \kappa_d=i(2d')^2 k_0^2/H_0^4
$$
throughout each row. Put $w_+=1,w_-=2,w_w=1$ for the three derivative orders; here the subscripts denote the active elliptic coordinates $s_+,s_-,w_+$, respectively. Write $D^{\mathbf wt}=D_+^tD_-^{2t}D_w^t$. For every subset $I$ of these three axes, set $M_{\pi,I}$ equal to $M_\pi=\bar\pi Q_\pi$ in its chosen tensor factors and the identity in the others. Use the actual $c_j,T_j$ of R182 (3) for the simultaneous lift. Define
$$
 {\cal H}_{I,d,p,s}(t)=
      \sum_{j\in I_{d,s}}c_j\kappa_d^t
                    D^{\mathbf wt}(M_{\pi,I}T_j)(O).                     \tag{3}
$$
We show that for some $r_I$ in the old group and a nonzero scalar $a_{I,d,p}$,
$$
 {\cal H}_{I,d,p,s}(t)=a_{I,d,p}\,g_t Z_{d,t,r_I s}
          \qquad (s\in H,\ t>0,\ 4\mid t).                               \tag{4}
$$
The scalar and the shift are independent of $s,t$; for $I=\varnothing$ they are $1,1$.

For clarity, the finite translation that proves (4) is applied before taking a jet. At fixed norm $d'$ a refinement of the four rational progressions gives the entire $e_0^4$-dimensional finite Schrödinger space in R185. The map on four elliptic variables is
$$
 (s_+,s_-,w_+,w_-)\longmapsto
 (s_++s_-,\,i(s_+-s_-),\,w_++w_-,\,i(w_+-w_-)).
$$
Its degree is sixteen. In the common product line of degree $2e_0$ on each slot the image of its pullback is the invariant space for the specified two diagonal $E[2]$ descent actions. By R185 (4), $M_\pi$ conjugates every old signed Weyl lift with label $\bar\pi v$ to the lift with label $\pi v$. The finite oscillator acting by $\rho=\pi/\bar\pi$ on the selected slots has exactly the same conjugations on all old labels. Schur's lemma gives one scalar on the complete space. At 2, $\rho\equiv1\bmod 4$ fixes each half-integral deck lift with its sign. Thus one can descend, using just the specified invariant subspace, to the raw four coordinates. The raw operator intertwines the entire old Weyl action there as well, so its comparison to the finite Weil action is scalar on that entire raw space. The operator on $w_-$ is the identity. Specializing $w_-=0$ therefore gives (3) with the same scalar. These statements concern sections in all the variables, prior to evaluation or differentiation. Grouping the four divided theta constants back into $c_jT_j$ preserves the scalar across progressions, including those with nontrivial characteristic.

Use the full large-unitary theta matching of R185 on all finite components, with its common determinant character. This is the step that permits translation of the finite input while leaving the archimedean theta kernel and its coordinates fixed. In particular it is stronger than comparison of a positive Fourier coefficient at a single component. Each selected-slot oscillator is represented by an old compact unitary element diagonal in the Hodge basis of R185. Under its similitude lift the three Hamilton Plücker coordinates $z,X,\bar Y$ are multiplied by local units $u_z,u_X,u_{\bar Y}$ at the old places, equal to one outside the places of the translation. Their relation $u_X/\bar u_{\bar Y}=\rho^b$ gives $r=\pi^b,\ l=u_X/r$ locally, with $r,l=1$ away from those places. Thus the argument in the quaternion test changes by $x=X+Yj\mapsto lxr$. This preserves its support and gives on the whole old lattice
$$
 w_d(lxrs)\overline{\varepsilon_1(u_z z)}
  =m_d(l)\overline{\varepsilon_1(u_z)}\,
                w_d(xrs)\overline{\varepsilon_1(z)} .
$$
The character factors, the similitude homogeneity factor, the common determinant twist and the two Schur comparisons do not depend on $s$ or on the archimedean variable. The image of $r$ in $H$ supplies $r_I$. The equality therefore holds as an identity of the resulting scalar ball forms on the same chart for every $s$, with the original zero extensions. This argument uses the all-component realization of R185; a match established only at the identity component would not suffice here.

Apply R182 (2) to this identity. Indeed its heat calculation holds individually for each raw progression with an arbitrary finite Schwartz coefficient. The translated raw section is a linear combination of the same complete raw basis for which the identical heat calculation holds. On the elliptic side it gives $D^{\mathbf wt}$ of its transformed Jacobi section after the fixed pullback, while on the ball side it gives the undivided mixed derivative $\partial_u^t\partial_v^t$ of the translated form. The factor $(AB/(4\pi_{\rm c}^2i))^t$, the Néron conversion on all $4t$ derivatives, the fixed frame $k_0$ and the common elliptic denominator are unchanged by this finite translation. R182 (3) for the translated old weight now gives (4). In particular extending the center equality of R185 uses a global finite-component equality of forms and a heat identity for the whole raw basis; equality of central values alone would give no equality of jets.

Put $u_{I,d,p}=a_{I,d,p}\eta_d(r_I)^{-1}$. Its value can also be fixed without assigning the two possible Fourier conventions separately. Choose once a sufficiently large integer $t_*>0$, divisible by four, on which both $B_{d,t_*}$ are nonzero by R189; take $g_{t_*}\ne0$ as justified below. Then
$$
 u_{I,d,p}=\frac{|H|^{-1}\sum_s\eta_d(s){\cal H}_{I,d,p,s}(t_*)}
                     {g_{t_*}B_{d,t_*}},
 \qquad
 P_{d,\pi}(X)=\sum_{I}(-1)^{|I|}\bar\pi^{-|I|}
                       u_{I,d,p}\,X^{\sum_{\nu\in I} w_\nu}.              \tag{5}
$$
In particular $u_{\varnothing,d,p}=1$. The choice of $t_*$ with a nonzero denominator costs no assumption on study primes. One can choose a single sufficiently large split prime $p_0$ on the study ray, and a fixed large multiple $t_*$ of $p_0-1$; R179 makes $g_{t_*}$ a $p_0$-unit, while R189 applies to both rows.  

The phase values in (5) belong to a finite set of nonzero algebraic numbers independent of the study prime. To see this, use R182 (6) on the three fixed line spaces: $M_\pi$ takes only finitely many values, as actual endomorphisms, since the finite Heisenberg tables are finite and their remaining scalar ambiguity is a Gaussian unit. All old indices in the numerator of (5) belong to a fixed finite list. At the fixed derivative order the normalized reduced theta jets used here are algebraic. More explicitly, for each even symmetric line use a rational section nonvanishing at the origin and write each section as a rational multiple of that local frame. For the frame choose a normalized reduced theta section whose divisor is supported on algebraic torsion, as in the construction of R182. The Taylor coefficients in the algebraic invariant differential are algebraic by the algebraic reduced-theta expansion at torsion (Bannai–Kobayashi, Proposition 2.14 and Corollary 2.16), as are jets after fixed algebraic linear combinations and endomorphisms. Equivalently one can compare directly with the full-component finite actions of R185, whose old characters and finite oscillator operators in the fixed Schrödinger bases are algebraic. The denominator of the quotient in (5) is fixed and nonzero. Thus all these $u_{I,d,p}$ are units at every place above every sufficiently large study prime. Only integrality and the empty phase value one are needed below. No choice of a square root, or of a separate toric-period sign at different weights, enters (5).

**Removing the three nonunit sets exactly.** Use the bounded Amice measures of R182 for the three fixed spaces in the same reduced frames, with $D_\times=\Omega_{E,p}D$. For one section $s'$ and $k\ge0$ the exact identity R182 (8) is
$$
 \Omega_{E,p}^{-k}\int_{\mathbf Z_p^\times}x^k\,d\mu_{s'}
   =D^k s'(O)-(\pi/\bar\pi)^k\bar\pi^{-1}D^k(M_\pi s')(O).
$$
Apply this to each simple tensor and extend linearly. For $p-1\mid t$, the Teichmüller factors of the rational units $x_1,x_2,x_3$ are killed by $t$. The coefficient $\kappa_d$ can have residue outside $\mathbf F_p$; comparing its principal-part power with its full power contributes exactly the displayed factor $[\kappa_d]^t$ in (1). Expanding the three differences gives
$$
 [\kappa_d]^t\Omega_{E,p}^{-4t}N_{d,s}(t)
 =\sum_{I}(-1)^{|I|}\bar\pi^{-|I|}
       (\pi/\bar\pi)^{t\sum_{\nu\in I}w_\nu}{\cal H}_{I,d,p,s}(t).
$$
The right Fourier average replaces $Z_{d,t,r_Is}$ in (4) by $\eta_d(r_I)^{-1}B_{d,t}$. This proves (1) and (5). Since $\bar\pi$ is a unit and every nonempty $I$ has weight at least one, the correction at $t$ is a unit congruent to $1$ modulo $\pi^t$. This is why the possible large valuation of the undepleted moment entails no loss of relative precision. For every such $t$, R179 shows $v_\pi(g_t)=0$. In particular
$$
                     v_\pi(\widehat N_{d,p}(t))=v_p(B_{d,t}),             \tag{6}
$$
with the convention $v(0)=+\infty$. The proof also gives the underlying equality for all old columns before the Fourier average. Without this average the terms involve their separate translated labels.

**Order in the study weight.** R189 supplies $B_{d,t}\ne0$ for every sufficiently large multiple of four. In particular $t=p-1$ is allowed at every sufficiently large study prime, and (6) proves that both $\widehat N_{d,p}$ are nonzero analytic functions there. R185 and R187 give vanishing through the linear term. Averaging R187 (6) uses $\sum_s\eta_d(s)\lambda_{Cs}=\eta_d(c)\sum_s\eta_d(s)\lambda_s$, since $\eta_d$ is real quadratic or trivial. Consequently
$$
 \widehat N_{d,p}''(0)=
  \frac{\widehat\lambda_d(\eta_d)}{\alpha+\eta_d(c)}
           (F_d^{[p]})''(0),
 \qquad F_d^{[p]}=\alpha N_{d,1}+N_{d,\bar c}.
$$
Here $\widehat\lambda_d(\eta_d)>0$ by R187, $\alpha=\bar\pi$, and R182 (11) supplies the nonzero absolute conversion between $(F_d^{[p]})''(0)$ and $\mathcal M_d$. This gives the asserted equivalence at order two.

For the upper bound remove the common factor $\langle\kappa_d\rangle^z$ from $\widehat N_{d,p}(z)$. The remaining function is the genuine integral one-variable Amice series $A_{d,p}(U)$ at $U=(1+p)^z-1$. Indeed on the unit locus push the finite sum of the tensor measures forward by
$$
 (x_1,x_2,x_3)\longmapsto
 \frac{\log\langle x_1\rangle+2\log\langle x_2\rangle+
                       \log\langle x_3\rangle}{\log(1+p)}\in\mathbf Z_p .
$$
The fixed old basis measures are integral at all sufficiently large good ordinary primes by R182. Every $c_j$, every character value and $|H|^{-1}$ is integral there. No pushforward by a possibly nonrational $\log\langle\kappa_d\rangle/\log(1+p)$ is required. The analytic unit removed at the start of the paragraph does not change the order at zero or the valuation at positive integral weights. Write $A_{d,p}(U)=\sum_{n\ge k}a_nU^n$, $a_k\ne0$. Every coefficient is integral and $k=k_d(p)$, since $U$ has a simple zero at $z=0$. At $t=p-1$ we have $v_p(U)=1$, so $k\le v_\pi(\widehat N_{d,p}(p-1))$. In the reduced expression $B_{d,p-1}=b/a$ with nonzero integers and $a>0$, one has $v_p(B_{d,p-1})\le\log|b|/\log p$. Applying the per-row height estimate R189 (1) at $t=p-1$ gives (2). More generally for each fixed $p,d$ and all sufficiently large $j$ one has
$$
 v_p(B_{d,(p-1)p^j})=k_d(p)(j+1)+v_\pi(a_{k_d(p)}).                       \tag{7}
$$
Here $v_p((1+p)^{(p-1)p^j}-1)=j+1$. Once $j+1>v_\pi(a_k)$, every higher term in the integral series has strictly larger valuation than its leading term. Equation (6) then gives (7), with the order and leading coefficient of the specified right Fourier moment.

To obtain the original nonvanishing from this result would require order exactly two at one of the indicated right moments for unbounded study primes. Equations (1), (6) and (7) determine its positive-weight valuations and finite slope at each fixed large $p$. The identification with the original test is the second-derivative identity above; higher derivatives of the two different analytic combinations have not been identified.


## Independent review and scope

Root and literature read the complete proof and compared the actual heat operator and all eight finite transforms with R182 and R185. The argument uses matching on all finite components and the whole raw progression basis before taking a jet. It does not infer a higher-jet identity from the center equalities alone, and does not require an injective map from raw tensors to ball forms. The true signed degree-sixteen descent, common finite phase and every old zero-support stratum remain in the comparison. The right Fourier averages here are the rational numbers of R189, so the reduced numerator height bound applies without treating a general shifted column as rational. The integral Amice coordinate is formed only after removing the common principal-part power of kappa. Finite order and the stated linear upper bound are proved for each sufficiently large study prime; an upper bound of two at infinitely many primes is not supplied.
