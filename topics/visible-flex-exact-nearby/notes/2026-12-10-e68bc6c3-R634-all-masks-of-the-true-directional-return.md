# The true paired directional return on every angular mask above 354

At the R607 rotation lock, let $B$ be the true two-foot plane directional row in the original R518 halfweight units, including the actual directional densities and both true face corrections. On every subset $Q\subset\{355,356,\ldots\}$ the dephased and signed relative row on $Q$ has real part greater than $0.145933439 I$. Its raw inverse has norm less than 12.978105. These estimates include arbitrary directional returns through further angular projections on that half-line. The complete waveforms, oppositely travelling waves, subsequent insertions, full polar matching, traces at smaller orders and three original controls have additional terms in the physical shooting problem.

## One signed norm for ordinary and near-resonant indices

Use the [original paired directional row and its measured polynomial](2026-12-09-e68bc6c3-R617-signed-directional-preconditioning-of-the-complete-finite-lists.md). On positive angular orders in the reflection-even threefold physical sector write $R_j=e^{2\pi i j\alpha}$, $U_j=e^{-\pi i j\alpha}$, $D_j=j$, $\alpha=(-1114+3\sqrt3)/1693$. The two-foot row is $B=D(I+R)+i[-T_q+T_p R]/3$. Its signed polynomial template in dephased units has diagonal $\Delta_j=2j\cos(\pi j\alpha)-(2c_0/3)\sin(\pi j\alpha)$, $c_0=6.598974152000002$ to the displayed accuracy. Put $p_j=|\Delta_j|$, $H_j=p_j^{-1/2}$, $J_j=\operatorname{sgn}\Delta_j$, $\xi_j=|1+R_j|$. The original certificate proves $p_j>d=.528$ for every positive $j$.

On any angular projection $Q$ set $T_Q=QHJUBHQ$. For a unit vector $x$ in this subspace the actual paired-density error in $\langle x,T_Qx\rangle$ is bounded by
$$
 \frac{2b}{3}\|Hx\|^2+\gamma\,\|Hx\|\|(I+R)Hx\|,\qquad
 b=.348909128983,\quad
 \gamma=\frac{b+(15.547262+8.161577)/2+15.547262}{3}.
$$
Indeed, in the original complex units the template error is $-iT_t(I+R)/3+iT_{(t+t^r)/3}R$. The first multiplier has $\|t\|\le b+(15.547262+8.161577)/2$. In the second term the two true north faces cancel. The paired density difference costs $2b/3$ and the remaining south face is the commutator $[R,T_{C_S}]/6$ up to the unimodular scalar. Write that commutator as $(I+R)T_{C_S}-T_{C_S}(I+R)$. On either side of the inner product $J,U,Q,H,R$ commute, and $\|(I+R)^* Hx\|=\|(I+R)Hx\|$. This bounds its quadratic pairing by $\|C_S\|\,\|Hx\|\|(I+R)Hx\|/3$ with the actual $\|C_S\|\le15.547262$. The inequality holds in the complexified Hilbert space on every mask. Both sides use the same $x$.

The off-diagonal part of the signed degree-64 template has two-sided absolute convolution mass $e<.370341$. A pointwise product of the two endpoint weights bounds every nonzero matrix entry of this band. The absolute convolution estimate against unit left and right vectors therefore gives its normalized operator norm bounded by
$$
 E_L=e\sup_{\substack{i,j\ge L\\0<|i-j|\le64}}(p_i p_j)^{-1/2}.
$$
For any $\lambda>0$, the two terms of the preceding quadratic bound cost at most
$$
 M_L(\lambda)=\sup_{j\ge L}\frac{2b/3+(\gamma/2)(\lambda+\xi_j^2/\lambda)}{p_j}.
$$
Thus $|\langle x,(T_Q-I)x\rangle|\le E_L+M_L(\lambda)$. This is a bound on the numerical radius and the adjoint has the same bound. Strict real part on this entire Hilbert space gives a bounded inverse by coercivity. Undoing both halfweights bounds the raw inverse by $1/[d(1-E_L-M_L)]$. The original lower-order operators are bounded in unweighted coordinates. The recovered weak solution belongs to the maximal graph domain of the unbounded diagonal because its diagonal applied to it is the original right-hand side minus those bounded terms. Eliminating a further subspace $P\subset Q$ preserves the signed real-part lower bound of the relative Schur row on $Q\setminus P$. Extend each input by the unique solution of the zero-output equations on $P$ and pair the full row with the resulting vector. Orthogonal coordinate projections commute with the two diagonal weights and row phase, so the same computation gives the weighted Schur row of the original directional operator.

## Finite-angle and infinite-tail certificate

For $j\ge K=8192$,
$\xi_j\le\min(2,(p_j+4.40)/K)$. With $u=2b/3+\gamma\lambda/2$ and $h=\gamma/(2\lambda)$, the maximum of $[u+h\min(4,(p+4.40)^2/K^2)]/p$ for $p\ge d$ lies at $p=d$ or $p=2K-4.40$. The first branch is a positive linear function plus a positive reciprocal and has positive second derivative. The constant numerator on the other branch gives a decreasing quotient. The original 64-neighbour spacing $|1-e^{2\pi i k\alpha}|>.0433755$ implies $\max(\xi_i,\xi_j)>.0433755/2$ for any such pair. Consequently if both $i,j\ge K$, their $p$-product exceeds $d(K\cdot.0433755/2-4.40)$.

[The directed finite-angle checker](r508_physical_material_integral/r634_common_signed_directional.py) uses Q192 enclosures of $\pi,\sqrt3,\alpha,c_0$, reduces each actual angle to its nearest quadrant and evaluates 25 Taylor terms with a one-unit remainder. It checks every single order through 8191 and all its upper neighbours through 8255. The scan therefore includes every pair with just one end in the infinite tail. The table bounds are rounded outwards.

| Minimum order $L$ | $\lambda$ | $M_L$ | $E_L$ | $M_L+E_L$ | Raw inverse upper bound |
|---:|---:|---:|---:|---:|---:|
|256|.0435|.822706696|.129051528|.951758224|39.259321|
|355|.0342|.740214758|.113851804|.854066561|12.978105|
|512|.0267|.674694808|.038719354|.713414161|6.608629|
|1024|.0156|.577395666|.038719354|.616115019|4.933612|
|2048|.0087|.517115197|.038719354|.555834551|4.264041|

## An explicit gate for the complete row

On the same true positive-order matching space let $A$ denote the original physical raw cap-to-cap shooting row, with both full angular halfweights and the identical fixed port normalization used to define $B$. The residual on the whole high space for the cut at 355 has one sufficient test:
$$
 \sup_{\|x\|=1} -\Re\langle x,QHJU(A-B)HQ x\rangle
       <.145933439,\qquad Q={\bf1}_{j\ge355}.
$$
An operator norm or numerical-radius bound by this threshold also suffices. This is a quadratic one-sided test, so signed correlations between the two cap reactions, the actual waveforms, both temporal signs and every later history can be retained. In a conserved-normalization convention with a different left or right factor, the residual must first be converted to the original R518 units. On passing this test the remaining Schur row has 355 smaller optical magnitudes (including the mean) and three controls, with both exact mixed arms. Its coordinates are optical slow traces. The independent material $P_{355}$ meridian inverse acts on different radial and angular data. A matching map and a full feedback estimate are needed to use that inverse here.

For an alternative finite test that keeps the already certified physical exterior $P$ of the actual finite list, put $C=A_{PP}$, $L=A_{QP}$, $K=A_{PQ}$, $S=A_{QQ}-LC^{-1}K$, now with $Q$ the full retained complement including the controls. Choose any square approximate inverse $X$ on $Q$, a primal lift $Y:Q\to P$, and a left lift $V:P\to Q$, on their graph domains. Set $R_P=CY+KX,\ R_Q=LY+A_{QQ}X-I$. Exact block multiplication gives
$$
 SX-I=R_Q-VR_P-(L-VC)C^{-1}R_P .
$$
In a compatible weak norm with $\|C^{-1}\|\le50$, one sufficient combined threshold is $\|R_Q-VR_P\|+50\|L-VC\|\|R_P\|<1$. Every factor uses the same true $C$, both mixed arms and the whole response to the signed source. The shared product $VR_P$ is subtracted before bounding its matrix norm. Recovering $S^{-1}$ from this test only uses finite-dimensional surjectivity and gives $\|S^{-1}\|\le\|X\|/(1-\|SX-I\|)$. Both tests in this section require new full physical data. No finite dimensions are deducted by the directional estimate alone.


Local calculation: Python, no arguments. The numerical entries use upper integer endpoints at scale $10^9$, with the raw inverse entries rounded further outwards. The directional operator alone is being inverted.
