# R150 finite. A signed half-angular energy estimate for the actual infinite positive root collar

Let $a=r_*$, $h=9/10^6$, and use either original right cut $r_b$ or $a+h$ from [R133 D.1--D.19](R133-supplement-full-real-delta96-positive-root-collar.md). Consider the entire actual reflexion high space $j\ge97$, with $M_j=4j$, for every real $\lvert\delta\rvert\le10^{-8}$ in that theorem. Use normalized raw sine/cosine coordinates $(u_j,v_j)$, original ordinary $dr$ and the exact moving root. The full degree96 family, its band192 products and its independent finite mean are retained. In this note $t=r-a$ and $\eta$ is the physical optical speed; $s$ in R133 D.2 is optical distance.

For the solution supplied by the complete original two-end collar inverse, set $F=\|f\|_{L^2_rH_\phi^{1/3}}$ and $G=\|(g_L,g_H)\|$ in D.19, including the complete root low Cauchy data and both high incoming ports. Then
$$
\left[\int_a^{r_b}\sum_{j\ge97}
 \left({249\over200} M_j |u_j|^2+
 \left({118\over25}+91 M_j(r-a)\right)|v_j|^2\right)dr\right]^{1/2}
 \le .03064 F+4.501 G .
\tag{1}
$$
The same inequality holds with $a+h$ as the right cut. The angular half derivative on $u$ has no radial weight. The half derivative on $v$ carries the true turning distance. The pointwise quadratic-form lower proved below also holds independently of any chosen two-end boundary data.

## The signed form on all unbounded modes

Write $b(t)=t/[8(1/64+t)]$, $Q=\bigoplus_{j\ge97}\left(\begin{smallmatrix}0&1\\1&b\end{smallmatrix}\right)$ and $q=1+8h=1.000072$. On this collar $0\le b\le8t$, $\|Q\|\le q$, and $b'=1/[512(1/64+t)^2]$. The principal matrix on the raw pair is $\eta M_j\left(\begin{smallmatrix}0&K\\1&0\end{smallmatrix}\right)$. Its contribution to $A_{HH}^*Q+QA_{HH}$ is
$$
 \eta M_j\begin{pmatrix}2&b\\ b&2K\end{pmatrix}.
$$
This sign follows from the physical derivative of the sine/cosine pair, or from the sign rotation in R133 D.6. The two copies for the conjugate frequencies obey the same real-space estimate. The inequality $2b\operatorname{Re}(\bar u v)\ge-|u|^2-b^2|v|^2$ leaves one whole $\eta M_j|u|^2$ and $\eta(2K-b^2)M_j|v|^2$.

For the complete scalar drift $d\partial_\phi$, no sum of two order-one norms is needed. Identify a high sine or cosine vector with its coefficients on the positive frequencies. The drift has the same matrix in both copies: the reflected coefficient at $j+k$ vanishes for $j,k\ge97$ since $j+k\ge194>192$. Equivalently the phase rotation from sine to cosine commutes with the high-to-high drift compression, since the coefficient cannot cross between two retained opposite frequencies. Thus the compressed drift commutes with $Q$, and integration on the original angular circle gives $Q(T+T^*)=-Q P_H d_\phi P_H$ for $T=P_H d\partial_\phi P_H$ in this common representation. Its norm is at most $q\|d_\phi\|_\infty$. This uses the signed angular derivative rather than a frequency-independent bound on $T$.

The actual uniform raw bounds on the remaining reaction, the ordered primitive, and $d_\phi$ are respectively $1.232276$, $.359852$, and $.083969$ by the [complete collar execution](R133-supplement-actual-full-real-delta96-root-collar-certificate.md), run 43606747196/1. The primitive uses its genuine nonzero angular intermediate indices, including index 1 when reached. The mean rank has no high-to-high term: its input is the independent low mean and its derivative outputs have indices at most 96. That mean is still present in the complete head state and in the equation for the full solution. The symmetric-part loss is consequently bounded by
$$
 D=q[2(1.232276+.359852)+.083969]=3.2684603122.
$$
All these absolute estimates are applied after the signed scalar drift cancellation. No high Fourier cutoff appears.

By D.2 and the actual speed bound, $\eta\ge1.2536$, $K(a)=0$ and $dK/dr=\eta K_s\ge29(1.2536)$. For $0\le t\le h$, $b^2\le64ht$, so
$$
 \eta(2K-b^2)\ge 1.2536\,[58(1.2536)-64h]\,t>91t \quad(t>0).
$$
At $t=0$ the non-strict bound with $91t$ is exact. The two remaining directed rational inequalities are
$$
 1.2536-D/388>1.245,\qquad
 {1\over512(1/64+h)^2}-D>4.72.
$$
Combining these bounds proves, on the full high trigonometric core,
$$
 Q'+A_{HH}^*Q+QA_{HH}
 \ \ge\ \bigoplus_{j\ge97}\operatorname{diag}
 \left(1.245M_j,\ 4.72+91M_jt\right).
\tag{2}
$$
The family parameters were uniform at every step.

## The two original endpoints and the complete forced solution

Let $y=P_H x$ for the actual full collar solution and retain $x_L=P_Lx$. Its high equation has effective source $f_H+A_{HL}x_L$. The complete original raw crossing has norm $<23/2$ by D.14. Put
$$
 X=F/12000+G/100,\qquad T=F/36+9G/2 .
$$
D.19 bounds the entire state by $X$ and both raw endpoint traces together in the Hilbert direct sum by $T$. Integrate the exact identity $(y^*Qy)'=y^*(Q'+A_{HH}^*Q+QA_{HH})y+2\operatorname{Re}(y^*Q[f_H+A_{HL}x_L])$. Keeping both endpoint contributions and bounding the difference with their squared direct-sum norm yields
$$
 \text{left side of (1) squared}\ \le qT^2+2qX(F+23X/2).
\tag{3}
$$
Here $\|f_H\|_{L^2_rL^2_\phi}\le F$. Neither high endpoint has been set to zero. This argument applies first to smooth angular data with the same original endpoints, using D.20--21. Approximation in the input Hilbert spaces, D.19 for the differences, and the uniform bound (3) give (1) for the full original data by completeness (equivalently by lower semicontinuity of the Fourier partial sums).

For direct arithmetic verification, the coefficients of $F^2,FG,G^2$ on the right of (3) are below $.000938499$, $.270058$ and $20.253759$. They are bounded respectively by $.03064^2$, $2(.03064)(4.501)$, and $4.501^2$. This proves (1). The new result is a collar estimate on solutions of the actual degree96-family operator. The original high stable, exterior, jump and body matching data still enter the global problem through their original maps. A global whole-interval low inverse, the far-body high and finite coupling, and the closed family require additional estimates.
