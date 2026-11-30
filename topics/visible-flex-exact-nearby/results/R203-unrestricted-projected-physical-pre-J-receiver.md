# R203. An unrestricted physical pre-$J$ receiver below 4.394308 for the actual projected WPL

For the selected negative propagation and any genuine scalar insertion in $[r_+-1/200,r_*]$, the map from $H^{-5/3}$ of the original nonmean physical scalar to the selected target-angle WPL after its actual $P_{97}$ projection has norm $<4.394308$. This includes the complete true $J$, all angular coupling, the full negative propagation and actual final density push. The bound integrates in ordinary radial $L^1$ by Duhamel. The full WPL without this left projection retains the unrestricted bound $8.553825$ of [R187](R187-unrestricted-pre-J-negative-physical-receiver.md). Independently prescribed even means and other source components keep their own normalization and equations.

Write $Tg=P_{97}F(\mathcal U^-(0,r)(Jg,0))$, where $F$ is the physical WPL half-read and $\mathcal U^-$ includes the true coupled root-to-waist and strict transports. Explicitly on the reflected physical state, $F(H)=U_p[n_g(0)Iu/\sqrt{2q(0)}]$ in the selected target angle. This is the left $P_{97}E$ read of [ASQ16](R149-supplement-actual-all-frequency-primitive-and-single-physical-gate.md) and [ASQ28](R149-supplement-natural-frequency-reception-before-the-waist-readout.md) for this additive scalar-source contribution. [R150](R150-finite-actual-negative-root-signed-damping-and-physical-waist.md) gives $\|Tg\|\le.0262\|g\|_{H^{-2/3}}$ for all original scalar modes; the coefficient already includes the true strong propagation, primitive, density differentiation and *final* target projection. [R199](R199-lower-physical-cutoffs-in-the-negative-scalar-receiver.md) gives $\|TP_{\ge m}^{\rm old}g\|\le C_m\|P_{\ge m}^{\rm old}g\|_{H^{-5/3}}$ for any physical $m\ge12$ before $J$, by contraction of *the same final* projection. $C_m^2$ is the square of the explicit R199 first displayed formula. Neither original-input projection is moved to a different circle. The common normalized read acts on all the original reflected outputs. For the auxiliary full signed domain first apply its original orthogonal parity projection on each frequency pair.

For example split the physical input at $m=16$. The strong summand on $1{:}15$ costs at most $.0262\sqrt{3601}$ in $H^{-5/3}$ units; the complementary R199 summand costs $4.261881$. Triangle inequality in the common target followed by Cauchy--Schwarz on the orthogonal *inputs* gives an unrestricted projected norm $<4.542632$. We improve this estimate using all the restrictions of one adjoint.

Let the domain Hilbert norm be $H^{-5/3}$ and put $\Lambda_n=(1+16n^2)^{1/2}$ at physical quarter-index $|j|=n$. For any unit vector $y$ in the actual projected target put $s_n=\|P_{|j|=n}^{\rm old}T^*y\|_{H^{-5/3}}^2$, including both actual signs. The strong inequality on the complete domain gives $\|T\Lambda^{-1}\|\le.0262$ as a map out of $H^{-5/3}$, since $\|\Lambda^{-1}g\|_{H^{-2/3}}=\|g\|_{H^{-5/3}}$. Adjoint duality and Parseval therefore give the simultaneous constraints
\[
 \sum_{n\ge1}s_n/\Lambda_n^2\le.0262^2,\qquad
 \sum_{n\ge m}s_n\le C_m^2\quad(m\ge12).
\]
They use one test $y$ and the same coupled operator $T$. No orthogonality of distinct propagated waist images is assumed.

Use $\lambda=\Lambda_{13}^2=2705$ with the sorted set of 54 cutoffs $m_i=14,15,\ldots,64,96,128,896$. Let $b_0=0$. For each successive interval $[m_i,m_{i+1})$ set $b_i=1-\lambda/\Lambda_{m_{i+1}-1}^2$, and on the last interval put $b_{54}=1$. The multiplier $(1-\lambda/\Lambda_n^2)_+$ vanishes below 14 and on every interval is bounded by its declared $b_i$. Summation by parts of these nonnegative step weights gives
\[
 \sum_{n\ge1}s_n
 \le \lambda(.0262)^2+
       \sum_{i=1}^{54}(b_i-b_{i-1})C_{m_i}^2
 \le \frac{48274856501}{2500000000}<4.394308^2 .
\]
All sums are nonnegative and hold on the original nonmean domain by monotone convergence. Taking the supremum over unit target tests proves the claim.

The [exact rational comparison](../scripts/fourfold_codazzi_projected_scalar_tail_square.py) rounds each squared R199 bound upward at $10^{-10}$, using the least multiple of $10^{-6}$ strictly above $\Lambda_m^{5/3}/(4m)$ by an integer sixth-power comparison, and $e^{-m/8}\le1/\sum_{k=0}^{40}(m/8)^k/k!$. The last positive square comparison is exact. The certificate supplies a source receiver only. The original right-hand normalization, natural-to-physical source matrix and independent additive columns enter the coupled ASQ gate separately.
