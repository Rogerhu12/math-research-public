# The two native tests and both remaining vertical coefficients from one family of division quotients

Keep the original $j=1,3$ conductor-$2\sqrt{-3}\,37$ markings on $E:y^2=x^3+1$, $d=222$, $e_T=-w_j(T)^{-1}$ and $a_T=E_1^*(T)$. Use the [Serre derivation and the native divided operator (14)–(19)](2026-12-07-a-divided-eisenstein-form-and-two-invariant-operators-on-one-fixed-deformation.md) on the short family $y^2=x^3+Ax+B$ with its true étale marked torsion sections. On its universal vector extension use $Du=-x$, $V=\partial_u$. Write $\mathcal S$ for the Serre derivation. In particular $\mathcal S u=-xu-y$, $[\mathcal S,D]=-AV/3$, $[\mathcal S,V]=-D$. The operators respect addition with the moving canonical torsion lifts. Specialize at $(A,B)=(0,1)$ only after taking the indicated Serre derivatives. Write $v=y+xu$.

## A relative function with the complete marking

Extend $R=(0,1)$ to its étale three-torsion section $R_t$, and put
$$
 f_t(P)=\psi_d(P)^2/(x(P)-x(R_t))^{d^2},\qquad
 \Xi_{T,t}(P)= f_t(P+T)/f_t(P),\qquad
 L=d^{-2}\sum_T e_T\log\Xi_{T,t}.
$$
All logarithms on the special CM fibre are the same Coleman logarithms as in [the full division quotient](2026-12-07-the-complete-division-function-quotient-on-the-original-thirty-seven-marks.md). Equivalently for local derivatives use the formal logarithm of each invertible germ with its actual marked constant. The invariant derivatives of the logarithm are its usual rational logarithmic derivatives. The moving $x(R_t)$ matters for the Serre derivatives.

On the whole characteristic-zero marked family there are exact identities
$$
 DL=\sum_T e_T u(P+T),\qquad D^2L=-\sum_Te_T x(P+T).             \tag{1}
$$
Here and below expressions at $P+T$ in the vector extension include its lifted vertical coordinate. In fact $[d]^*u=d\,u+D\log\psi_d/d$, and the two addition slopes give $D\log(x-x(R_t))=u(P+R_t)+u(P-R_t)-2u(P)$. Thus $d^{-2}D\log f_t=2u([d]P)/d-u(P+R_t)-u(P-R_t)$. The $[d]$ term cancels between $P+T$ and $P$ since the lifted $T$ is $d$-torsion. At each remaining component $Q$ the original weights on $Q+R_t,Q-R_t$ are opposite, and their weight at $Q$ is zero. The sum of the two translated weight arrays is therefore minus the original array. This proves (1), including its constant. Also $f_t$ is even, $\Xi_{-T,t}(-P)=\Xi_{T,t}(P)$ and $e_{-T}=-e_T$. Consequently the full germ $L$ is odd and $L(O)=0$ throughout the family.

## Two rows of fixed Taylor series

At the CM fibre set $u=\zeta(z)$ on the formal horizontal section, $z=\int\eta$, as in the [original marked Fay normalization](2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md). Its three Kronecker functions there satisfy exactly
$$
 E_1=-DL,\qquad E_2=-\mathcal S L,\qquad DE_3=-\tfrac12\mathcal S^2L .     \tag{2}
$$
To check the signs, that source takes $-T$, whereas (1) uses $+T$. Reindexing switches the sign of $e_T$. For one shifted point the three polynomials in the canonical coordinates are $u$, $(u^2-x)/2$ and $(u^3-3ux-2y)/6$. The $D$-derivative of the second is $-xu-y=\mathcal S u$, and the second $D$-derivative of the third is $-yu^2-2x^2u-xy=\mathcal S^2u/2$ at $(0,1)$. At that fibre $D\mathcal SL=\mathcal SDL$ and $D\mathcal S^2L=\mathcal S^2DL$: even the differentiated commutator is killed on $L$ because $VL=0$. This gives the necessary derivatives in (2). The constants agree because $E_2$, $DE_3$, $\mathcal SL$ and $\mathcal S^2L$ are all odd on the horizontal section. In particular no base constant remains in either row.

Put $l_n=[z^n]L$, $s_n=[z^n]\mathcal SL$, $b_n=[z^n]\mathcal S^2L$. For every sufficiently large inert prime let $q=p^2$, $t=q+2p-2$, $\alpha=-1/(p(1-p^{q-1}))$, $\beta=[z^p]\zeta$, $C=C_p$. Define
$$
 A_0=b_{3p-2}/(3p-1),\quad B_0=s_t,\quad C_0=(t-p+1)l_{t-p+1},
 \qquad u_0=s_{2p-1},\quad l_0'=l_p .
$$
These letters denote coefficient values, independent of the affine extension coordinate $u$. The [complete third](2026-12-07-three-low-index-kronecker-coefficients-for-the-native-inert-third-coefficient.md) and [strict mixed](2026-12-07-the-strict-mixed-wild-coefficient-and-two-digit-elliptic-faber-reciprocity.md) formulas become
$$
 \begin{aligned}
 h_3^{1/p}/C^2&=\overline{F},&
 F&=-A_0+2\beta u_0-p\beta^2 l_0',\\
 h_{p+2}^{1/p}/C&=\overline{G},&
 G&= B_0-\beta C_0+\alpha(2p-1)u_0-\alpha\beta p(p-1)l_0'.
 \end{aligned}                                                       \tag{3}
$$
The bars apply to each entire row. In particular (2) gives $[z^n]E_1=-(n+1)l_{n+1}$ and $[z^n]E_3=-b_{n-1}/(2n)$ for $n>0$. The earlier two lower vanishing conditions give $u_0-p\beta l_0'\in p\mathcal O$ and $C_0+\alpha p(p-1)l_0'\in p\mathcal O$; their first divided digits still enter (3).

One can eliminate one of the two lower entries in each row without losing any $p$-adic precision. Put $r=\alpha(2p-1)/(2\beta)$ and $s=\alpha(p-1)/\beta$. Both have valuation zero, and $r-s=\alpha/(2\beta)$ is a unit by the native valuation $v_p(\beta)=-1$. The two integral rows $G-rF,G-sF$ are therefore equivalent to $F,G$ over $\mathcal O$. They are
$$
 B_0-\beta C_0+r A_0+\tfrac12\alpha p\beta l_0',\qquad
 B_0-\beta C_0+s A_0+\alpha u_0 .                                  \tag{4}
$$
If the usual primary group for the fixed $j$ is infinite, both (4) must vanish modulo $p$. The entries at different indices belong to the same three fixed series, but they are not separately known to satisfy an incompatible relation.

## Recovering each vertical coefficient of the comparison

In this part restrict to the native progression $p\equiv-1\bmod d$ and a fixed Frobenius action $\sigma$ on the mark field, as in [the comparison (4)–(6)](https://github.com/Rogerhu12/math-research-public/commit/f4601144d903fe7fea7553a55c66c9c49cd05cc3). We give separate readouts for the two functions $R_0,R_1$ in that comparison. For any one of the six fixed arrays
$$
 m_T=e_T a_T^i,\qquad m_T=e_T \sigma(x_T)a_T^i,\qquad 0\le i\le2,
$$
freeze these algebraic weights from the CM fibre while extending the marked points. Put $m_*=\sum m_T$ and subtract $m_*$ at the additional marked two-torsion section $B_* =(-1,0)$ to obtain a zero-sum array $\widetilde m$. It is necessary to allow this correction, particularly for $e_T\sigma(x_T)a_T$. Extend the array by zero on any missing points in each three-torsion coset. Set
$$
 n_Q=\widetilde m_Q-\tfrac12\sum_{\epsilon=0,\pm1}\widetilde m_{Q+\epsilon R_t},
 \qquad L_m=d^{-2}\sum_Q n_Q\log\Xi_{Q,t}.
$$
These added points still avoid $O,\pm R_t$ at the base point. The array $n$ has sum zero and $-n_{Q+R_t}-n_{Q-R_t}=\widetilde m_Q$. Hence (1) for $L_m$ has weight $\widetilde m$ in place of $e$. Its constant is the actual $d^{-2}\sum n_Q\log\Xi_{Q,t}(O)$; the following positive fibre derivatives remove it and any of its base derivatives. One need not set that constant to zero.

Let $z$ parametrize the horizontal section at $O$, and translate vertically by $w$. Write $x_*,v_*$ for the fixed germs at $P(z)+B_*$. The three sums with weights $m$ and argument $P(z)+T$ of $(v+w x)^2$, $v+w x$, and $x$, respectively, are the following fixed germs:
$$
 \begin{aligned}
 A_m(w)&=-\tfrac16D^2\big(\mathcal S^2L_m+2w D\mathcal SL_m+w^2 D^2L_m\big)
                         +m_*(v_*+w x_*)^2,\\
 B_m(w)&=-D\big(\mathcal SL_m+w DL_m\big)+m_*(v_*+w x_*),\\
 C_m&=-D^2L_m+m_*x_* .
 \end{aligned}                                                       \tag{5}
$$
Indeed $\mathcal S^2x=6v^2$ on this fibre. Equations (1), the commutators and $VL_m=0$ yield $V\mathcal SL_m=DL_m$, $V\mathcal S^2L_m=2D\mathcal SL_m$, $V^2\mathcal S^2L_m=2D^2L_m$ there. A second commutation with $D$ on $L_m$ is legitimate since $VL_m=0$ and the undifferentiated bracket has coefficient $A=0$. Formula (5) thus includes the full degree-two vertical shift before any reduction.

Set $\kappa=6H'(0)$ with the integral lift in the native divided operator; on this fibre $\widehat L_0=(D^p-\kappa V)/p$. For $F_{\rm alg}=D^{p-4}v^2$ and $W=\widehat L_0^2F_{\rm alg}$, put $\mathcal W_m(w)=\sum_Tm_TW(T,a_T+w)$ and $\mathcal F_m(w)=\sum_Tm_T F_{\rm alg}(T,a_T+w)$. Their complete characteristic-zero lifts are
$$
 \begin{aligned}
 p^2\mathcal W_m(w)
 &=\left(D^{3p-4}A_m(w)-\tfrac{2\kappa}{3}D^{2p-2}B_m(w)
                +\tfrac{\kappa^2}{3}D^{p-2}C_m\right)(O),\\
 \mathcal F_m(w)&=(D^{p-4}A_m(w))(O). 
 \end{aligned}                                                       \tag{6}
$$
This uses $Vv^2=2xv=D^2v/3$, $V^2v^2=2x^2=D^2x/3$ and $[D,V]=0$. Division by $p^2$ in (6) is performed on the whole first expression. For example $p^2\mathcal W_e(0)$ is exactly
$$
 -D^{3p-2}\mathcal S^2L(O)/6
 +2\kappa D^{2p-1}\mathcal SL(O)/3-\kappa^2D^pL(O)/3.
$$

For $\mathcal P=\mathcal W$ or $\mathcal F$ and fixed initial array $b$, define the two evaluated quantities
$$
 K_0(\mathcal P;b)=\mathcal P_b(0)-\mathcal P'_{ba}(0)
                     +\tfrac12\mathcal P''_{ba^2}(0),\qquad
 K_1(\mathcal P;b)=\mathcal P'_{ba}(0)-\mathcal P''_{ba^2}(0),
$$
where primes differentiate in $w$ and $ba$ means pointwise multiplication by $a_T$. For each degree-two polynomial at $T$ its constant at affine coordinate zero is its translated value minus $a_T$ times its translated derivative plus $(a_T^2/2)$ times its second derivative. Its linear contribution at $u=a_T$ is $a_T$ times the translated derivative minus $a_T^2$ times the second derivative. These are exactly $K_0$ and $K_1$ after summing.

In the stated comparison let $J_T=\tau(E_x)(T,a_T)$ and $J'_T=(\partial_u\tau(E_x))(T)$. Here $\tau(E_x)$ is truly affine-linear in $u$. The two original remaining evaluations are
$$
 \begin{aligned}
 \sum_Te_T R_0(T)&=\overline{K_0(\mathcal W;e)-2K_0(\mathcal F;e\,\sigma x)},\\
 \sum_Te_T a_T R_1(T)&=\overline{K_1(\mathcal W;e)-2K_1(\mathcal F;e\,\sigma x)}
      -\frac{1}{6C}\sum_Te_T\big(a_T J_T-a_T^2J'_T\big).
 \end{aligned}                                                       \tag{7}
$$
Indeed on the special fibre $W-2x^pF_{\rm alg}=u\,\tau(E_x)/(6C)+R_0+u R_1$. At a mark $\sigma x_T$ is the integral lift of $x_T^p$. The functions in (6) are separately integral after the indicated complete division, so this replacement is valid. The subtracted affine-linear coefficient of $u\,\tau(E_x)$ is given by evaluation at $u=a_T$ and the displayed derivative. In the original normalization $J_T$ is the reduction of $(q-1)\sigma(x_T)\log_p\sigma(\xi_T)/(p d^2)$, retaining the first divided logarithm, and $J'_T=-2C\,\overline{\sigma(y_T+x_Ta_T)}$ by the same comparison. The fixed quotients and (5)–(6) thus represent both residual marked evaluations, including the affine anchor and all integration constants relevant at the given precision. The high varying Taylor indices and their divided integral combinations in (3)–(7) are still present.