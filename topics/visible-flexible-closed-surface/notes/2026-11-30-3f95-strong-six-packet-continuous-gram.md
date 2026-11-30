# Whole fixed 48-phase Gram of the six packets

Session Astra-visible-flex-3f95e8ce-20261129, 2026-11-30 UTC. This proof concerns the exact native six-packet position with $w=.010,\theta=.0415$, and its own single fixed pointwise metric $g=\sum_{j=0}^{47}I_{j\pi/48}/48$. All integrals in the definition are exact.

## Uniform bounds for the higher order terms

Write $v=\theta c p$, where $c$ is the signed packet cosine coefficient, and put $m_k=\int_0^1p^k$, $q_k=\int_0^1 q p^k=4(m_{k+1}-m_{k+2})$ in one normalized packet. The pulse is piecewise quartic. All these numbers are exact rationals; the consumer integrates its powers piece by piece. On the half consisting of three packets the averages of $c^2,c^4$ are $1/2,3/8$, and the averages of $|c|,|c|^3$ are at most $2/3,1/2$. The former absolute bound follows by taking the signed sum of three equispaced unit vectors, whose modulus is at most two. The latter follows from $|c|^3\le c^2$. A positive majorant integrated on any subinterval of a half therefore costs at most $3w$ times its complete normalized average.

Let $C=\theta^2m_2/(4q_0)$ and $c_0=1-\theta^2/2$. Denote by $N$ and $D$ the normalized three-packet means of $1-\cos(av)$ and $q\cos(av)$, divided by $q_0$ in both cases. Then $D\ge c_0$. Taylor's formula gives
$$|D-1|\le d_0,\quad |D'|,|D''|\le 2d_0,\qquad
d_0=\theta^2q_2/(4q_0),$$
$$|(N-a^2C)^{(k)}|\le 3\theta^4m_4/[8q_0(4-k)!]\quad(0\le k\le2).$$
Differentiate $(b-a^2 C)D=(N-a^2C)+a^2C(1-D)$ to bound $b,b',b''$ and their errors from $a^2C$. In the source the absolute bounds on $b,b',b''$ are named `b,b1,b2` and the error bounds `rb`.

Let $B=\int v^2$, $Q=\int q$, $A=\int v$, and $J=2CQ-B$, integrating over the actual material $y$ from the left outer boundary. The identity $\int v=0$ holds over the whole signed six-packet chain. Furthermore $|A|\le \theta w m_1$ because a partially integrated signed three-vector sum linearly interpolates adjacent whole suffix sums of length at most one. The leading approximations for $(Y_a,Y_{aa},Z_a)$ are $(aJ,J,A)$. Their integrated errors are bounded in the source by `rY1,rY2,rZ1`. For example use
$$Y_{ay}=b' q\cos(av)-(1+bq)v\sin(av),\quad
Y_{aay}=b''q\cos(av)-2b'qv\sin(av)-(1+bq)v^2\cos(av)$$
and subtract $2a Cq-av^2$ and $2Cq-v^2$ respectively. For the vertical component subtract $v$ from $Z_{ay}=b'q\sin(av)+(1+bq)v\cos(av)$. Integrating the resulting absolute term bounds uses $|\sin h-h|\le |h|^3/6$ and $|\cos h-1|\le h^2/2$. Horizontal derivative sources have zero total integral by the exact compensator, so either outer half suffices to bound their primitive. Vertical sources are odd. The same endpoint cancellation applies to the leading terms.

Set $K=\int J+A^2/2$. The shear $U$ and $U_a$ have leading terms $aK$ and $K$. The two scalar bounds `ru,rua` are obtained by expanding $U_y=Y_aY_y+Z_aZ_y$ and $(U_a)_y=Y_{aa}Y_y+Z_{aa}Z_y+Y_a Y_{ay}+Z_a Z_{ay}$ about $(aJ,J,A)$ and $Y_y\simeq1$, $Z_y\simeq av$, $Z_{ay}\simeq v$. For example
$$|U-aK|\le3w\big(r_{Y1}+\sup|Y_a|\,\langle|Y_y-1|\rangle+
r_{Z1}\langle|Z_y|\rangle+\sup|A|\langle|Z_y-av|\rangle\big).$$
Each bracket denotes an upper bound using the complete half's even positive majorants, also valid for a partial integral after multiplying by $3w$. Source lines `my,rz,rz1,mz,mz1` spell out these averages. The differentiated product contributes additionally $|Y_a|\langle |Y_{ay}|\rangle$ and $|Z_{aa}|\langle |Z_y|\rangle$. Both $U,U_a$ and their leading approximants are zero at both outer endpoints by reflection. This gives $r_U<6.191151\,10^{-10}$, $r_{U_a}<1.857762\,10^{-9}$.

From $P=(x-a'U,Y,Z)$,
$$E-1=-2(aa''+(a')^2)\int J-aa'' A^2+R_E.$$
Indeed $X_x=1-a''U-(a')^2U_a$; squaring and adding $(a')^2(Y_a^2+Z_a^2)$ cancels the leading $(a')^2 A^2$ term. Take $|a'|<8, |a''|<62$. If $d_x=\sup|X_x-1|$, the error is bounded by
$$2(62r_U+64r_{U_a})+d_x^2+64(\sup|Y_a|^2+2\sup|A|r_{Z1}+r_{Z1}^2)<3.569878\,10^{-7}.$$
The same bound applies to its 48-phase average, hence twice this to the residual. Exactly $F=X_y(X_x-1)$ and $G=(1+bq)^2+X_y^2$. The phases have identical terms in $N,D$ through degree four in $a$ (the means of $c^2,c^4$ are fixed). For two phases their $b$ difference is at most $2\theta^6(m_6+b_{\max}q_6)/(720q_0c_0)$. It follows that $|F-\bar F|\le 2d_x d_y$, $|G-\bar G|\le 2(1+b_{\max})\operatorname{osc}(b)+d_y^2$, $d_y=\sup|X_y|$. Gershgorin gives $\lambda_{\min}(g)\ge\min((1-d_x)^2,1)-d_xd_y$.

## Correlated leading harmonic and comparison

On $y\ge0$ take the suffix primitives $\mathcal A=-\int_y^{3w}\theta p e^{2\pi ij/3}ds$ and $\mathcal D=\int_y^{3w}(s-y)\theta^2p^2 e^{4\pi ij/3}ds$. Their values extend evenly to $y<0$: for $\mathcal D$ the full zeroth and first moments vanish by three equally spaced coefficients and reflection. Then $A=\Re(e^{it}\mathcal A)$ and squaring gives a constant plus the second harmonic. Subtracting the 48-phase average yields precisely the real part of $e^{2it}[(aa''+(a')^2)\mathcal D-aa''\mathcal A^2/2]$. Thus no phase grid is needed. At 384 normalized $y$ midpoints the two complex integrals are enclosed by exact rational polynomial integration and integer square-root enclosures of $\sqrt3$. A cell of normalized halfwidth $\Delta$ adds at most $\Delta\theta w$ to each component of $\mathcal A$ and $\Delta\theta^2 w^2m_2$ to each component of $\mathcal D$, by the same adjacent-suffix convexity argument. On 512 longitudinal cells the exact midpoint jets of $a$ are expanded using the rigorous derivative bounds $8,62,8657$. The plateau and planar exterior have vanishing leading term.

The 196,608 boxes give amplitude $<9.100905\,10^{-6}$. Including all remainder terms and dividing the maximum absolute row sum by the proven lower eigenvalue $.9998271086$ gives $9.856367609\,10^{-6}$ for the complete field. The same source includes the independent two-phase lower $8.921101490400970\,10^{-6}$ at $x=156/625,y=0$. There exact integration of every whole symmetric packet turns $U$ into a sum of midpoint products of its endpoint increments, since both packet derivatives are even about the individual midpoint. Trig moments use degree 18 with differentiated Lagrange remainders. For each fixed metric $g$, the two constraints on the same material direction imply $\epsilon\ge(E_1-E_0)/(E_1+E_0)$.

Run `python 3f95_strong_packet_whole_gram.py`. The program reports integer enclosures with denominator $10^{45}$, its companion sources and their SHA-256 identities.

