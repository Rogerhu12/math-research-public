# R278. The actual double-high waist term and the finite central input of the signed two-phase correction

Use the original selected chart and notation of R271 (4), R274 (1). Write $N_j=4|j|$, $P=P_{97}$, $\Phi_\sigma$ for the true raw waist branches and $Y=T_F^{-1}P C^{-1}A\bar G P$. On the actual original input $\Lambda_+^{-1}Y$ lies in the natural reflected $P_{97}\operatorname{Fix}(R_*)$. All input restrictions below are on these actual *intermediate natural* indices, before evaluating the physical columns. The two chart crossings, the constraint $\Theta$, the independent physical means and the positive/negative PDE maps retain their original positions.

**The original third summand.** The complete WPL-normalized third summand of R271 (4) has norm $<1.27515\,10^{-7}$, including the external $P U_{\mathcal H^{-1}}/(2\kappa_1)$, $\Lambda_+^{-1}Y$, the full two-phase first coefficients, the true $Z_J$ and both its projections.

Indeed the projected old derivative $I(T_F-1)I^{-1}=P_{1024}I M_{F_*}P_{1024}$ has norm at most $.153033/4096$ by R274's complete root evaluation. ASQ28.1, $\|Z\|<1.11$, $\|I\bar GP\|\le1.28$ and $\|\alpha\|_{A^0}<.839$ give
$$
 r_1:=\|IY\|\le \frac{1.11(1+.839/4)(1.28)}{1-.153033/4096}
 <1.718877020 .
$$
$Y$ has zero mean since $P$ precedes $T_F^{-1}$ with its original double cutoff. On the raw waist, $p_{\min}=.96521$, $p_{\max}=1.03604$. R274's exact $p_\sigma(C_\sigma\circ\Phi_\sigma)=p_\sigma(F_*\circ\Phi_\sigma)+q_\sigma^G+\sigma\nu_iG_{\rm fin}'$ gives $C_*:=\max_\sigma\|C_\sigma\|_\infty<40.081294$, including the common root field and the signed mean. WPL.35--37 and $1.025<\eta q$ give $\|Z_{-\sigma,\sigma}(0)\|_\infty<159.175153/(2\cdot1.025)<77.646417$ on each sole off-diagonal output. For every meanzero $y$, $I U_{\Phi_\sigma}y=P_0[(Iy)\circ\Phi_\sigma]$, while $\|U_{\Phi_\sigma} C_\sigma I y\|_2\le\sqrt{p_{\max}} C_*\|Iy\|_2$. The separate mean of the latter coefficient may be nonzero; the actual $P_{J_s}$ is applied before $I^2$, $J_s=2^{28}$. The two respective $P_{J_s}I^2$ bounds therefore use $(4J_s)^{-1}$ and $(4J_s)^{-2}$. The remaining $\lambda_{\sigma,\epsilon}\Lambda_+^{-1}$ is the unit-modulus sign multiplier of R274 on the input. Its action preserves the bound for $IY$. The two output waves each have the prefactor $1/2$ from the physical normalization. By $\|P U_{\mathcal H^{-1}}P_0\|<1.007859$, their summed cost is at most
$$
 1.007859\ \frac{159.175153}{2\cdot1.025}\,r_1
 \left[\frac{1}{4J_s\sqrt{p_{\min}}}
          +\frac{\sqrt{p_{\max}} C_*}{(4J_s)^2}\right].
$$
This is charged once, separately from the $S_r$ in the R274 first summand.

**Common scalar and exact finite border.** R271's actual $t_A$ is real and even in the input index by the WUA root parity; $t_B$ has the same property. It follows from $|t_A^{-1}|<1.008186$ that the change of the genuine terminal high amplitude from $a$ to $a'=t_A a$ is bounded and invertible on the *same* natural reflected window. At any use of this change, every other physical endpoint, volume, positive, finite coupling and root trace on that column is composed on the right by $t_A^{-1}$. Independent prescribed ports retain their original definitions. In a new comparison using the original SW trial on $a'$, put $\gamma_j=t_{B,j}/t_{A,j}$. Then the two multipliers $D_\sigma$ in the R271 first and second summands become $1-i\epsilon\sigma\gamma_j$. The original SW comparator in the third summand retains exactly the $Z_J U$ estimated above. The R274 proof factors the supremum of $D_\sigma$ at its last ordered multiplication; using $\sqrt{1+.032955845^2}$ instead gives the complete *changed first summand* $<.168238722$. This computes from the displayed full positive R274 receipts; a bound on an unknown operator has not been divided by another bound.

For either version of the second summand let $d_{\sigma,j}=t_{A,j}-1-i\epsilon\sigma t_{B,j}$ originally, or $d_{\sigma,j}=-i\epsilon\sigma\gamma_j$ on the changed column. Its exact expression on natural indices $97\le |j|<K$ is the sum of the signed maps obtained by inserting
$$
 \operatorname{diag}(d_{\sigma,j})\,P_{\{l,-l\}}\Lambda_+^{-1}Y,\qquad
 97\le l<K ,
$$
on the right of $P_0 U_{\Phi_\sigma}(1+M_{C_\sigma}I)\lambda_{\sigma,\epsilon}$ and then applying the actual common $P U_{\mathcal H^{-1}}/2$ and summing the two waves. Each pair is driven by one genuine real natural coordinate $\ell_l(u)$ of $\Lambda_+^{-1}Y u$. Therefore both waves of a pair together are one real rank-one map $v_l\otimes\ell_l$. The sum has rank at most $K-97$. The functionals act on the full original normalized input, including its other Fourier coordinates; no original input or output is removed. A finite border can retain every $v_l,\ell_l$ with its reverse feedback in the original equations. This identifies the finite part without pricing it as zero.

Write $G(K)$ for any upper of $\sup_{|j|\ge K} N_j |\gamma_j|$. R271 gives
$$
 G(K)\le\min(g_6/(4K),g_4/(4K)^{1/3}),
$$
where $g_6=20073.512,15182.993,47.341$ on the successive tails beginning at $97,16384,1048576$, and $g_4=93.262720,48.054387,9.258100,.001820232$ on the tails beginning at $97,1024,16384,1048576$. On this natural tail the two signs of a fixed wave cost a single diagonal multiplier followed by the full density $U_{\Phi_\sigma}$. Also $I$ before $M_{C_\sigma}$ contributes another factor $1/(4K)$ there. Hence the entire changed second summand on that tail costs at most
$$
  1.007859\sqrt{p_{\max}}\,r_1(1+C_* /(4K))G(K).                          \tag{1}
$$
In the original second summand replace $G(K)$ in (1) by $88.799005/(4K)^{1/3}+1.008119002G(K)$, using R271 on the true $t_A-1$ and $t_B$. This is an upper bound from signed multipliers; none of the rather wide small-$K$ numbers are lower bounds.

| First retained natural tail $K$ | Original second summand | Changed second summand |
|---:|---:|---:|
|16384|$4.294543$|$.405161$|
|65536|$2.549938$|$.102145$|
|262144|$1.567054$|$.025534$|
|1048576|$.970959$|$.000019903$|
|16777216|$.385316$|$.000001244$|

All figures already include the genuine right input and selected physical output. The finite signed part, the remaining negative sources/jumps, and the positive graph prevent their addition from furnishing a full inverse at this stage.

The exact rational source **astra-fa7bea82-physical-free-waist-tail.py**, SHA256 **948bbe6fff6cfa126f3b334e5c46996f3c189d533938e4100d6eeb81359a5db2**, uses the original complete R271 and R274 outward scalars and integer upward square/cube roots. Its complete 581-byte Python 3.12.14 output is SHA256 **698e9142334a29eb5a1979a2de43d9622946b57c94ac9f83c74665d7e41be8f8**.

