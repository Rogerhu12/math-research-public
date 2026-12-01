# Volterra enclosure used by the R464 bearing-controlled annuli

The consumer in R464 uses a signed enclosure of the original reference on the entire path from the initial Volterra data to the final station. Its exact source is 3f95_strong_waist_outer_metric_panel_taylor.cjs, SHA-256 835666db57666ffb8ca9e05a747a1c332737297eb1646159e6c7735e4247a806. The 400-bit jets and Taylor recurrence come from Git blob ed3f65b24e791b4410bccd2d290a9a162b35333f, checked before any computation.

Write $B=S/F$, $P'=A B$, $S'=F'P$. In the initial polynomial regime $F'=d x^4(5-6x+2x^2)\ge0$ for $0\le x\le1$. In the second regime $F'=2v-d>0$. On any step beginning at positive $l$, the formula
\[
 B(v)=F(l)B(l)/F(v)+F(v)^{-1}\int_l^v F'(s)P(s)\,ds
\]
is a weighted average involving $B(l)$ and the current values of $P$. For $a=(r-l)\sup|A|<1$ it gives an absolute bound for both $B$ and $P$ by $C=\max(|P(l)|,|B(l)|)/(1-a)$, using interval absolute upper bounds at $l$. Thus $M=[P(l)_{\rm lo}-aC,P(l)_{\rm hi}+aC]$ encloses $P$ throughout the step. The required whole-step enclosure of $B$ is
\[
 [\min(B(l)_{\rm lo},M_{\rm lo}),\max(B(l)_{\rm hi},M_{\rm hi})].
\]
The implemented variables are weight, cap, gap, M, Bwhole and Sm. The last variable encloses $F B$. This calculation permits either sign of $A$, including a change of sign inside the step. The consumer invokes it from $2^{-45}$ through $d$, then to $16/25$ and along all 65 radial proof cells. The initial segment is bounded by the analogous Volterra estimate about $P(0)=B(0)=1$.

The separate 112-bit dependency of 3f95_strong_waist_equator_bearing_continuous_gram.cjs, SHA-256 a2b0233c6f9576a00e1af0633e9db4e793f89e5531b2e2167798bd9b86b2aa75, provides rational arithmetic and directed square roots for trigonometric nodes. Its ordered-pair hull and boundP routines never enter R464. In particular, the R464 reference consumer does not import the complete_meridian_reference table whose weighted-average enclosure is under separate review. This observation concerns the stated R464 source and the recorded run 46745799320.

The locked 400-bit division rejects a denominator with lower endpoint at most zero. In particular, each successful division defining cap already verifies the sign of the denominator. Reading the weight upper endpoints from the same 2,815 propagation steps and 65 complete Taylor cells gives a maximum numerator 254146512034636215480767000708096196153251514686285786123928289097871516836090700828276711234591176378899602590514331559 at denominator $2^{400}$. The largest weight was on the last full cell and is at most 0.098420572769249. Every denominator in this bound therefore exceeds 0.901579427230750. This diagnostic used the original polynomial tables and did not repeat the angular FFT certificate.
