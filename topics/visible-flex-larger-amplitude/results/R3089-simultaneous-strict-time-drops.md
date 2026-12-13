# R3089. Two simultaneous strict drops on the extended arc and on the entire thick motion

**Proved.** Fix the R2698 initial map, its true metric $g'$, the original time interval, and all ten positive maps of R3022. Use the **same three motions** for both rows below. Write $E$ for the maximum relative Gram error in ppb over the entire material sphere, all directions and the indicated closed interval. With stored $a=.697,b=.703125$ put
$$
 I=\left[a-(b-a)\frac{46197777}{2^{35}},\
 b+(b-a)\frac{46217147}{2^{35}}\right].
$$
Then
$$
 \begin{aligned}
 E_I(X_1)&>182.4>26.2>E_I(X_2)>2>.01>E_I(X_4),\\
 E_{[0,1]}(X_1)&>182.4>182.2>E_{[0,1]}(X_2)>31.83>30.48>E_{[0,1]}(X_4).
 \end{aligned}
$$
Every motion is continuous into spatial $C^2$, embedded and of reach $>.3307>.1D'_0$ **at all times**. The endpoint maps are identical across levels, with the R2798 displacement bounds. The full-interval drops exceed .2 and 1.35 ppb respectively. This is a time refinement on fixed spatial spaces. The last motion attains the requested tolerance throughout $I$, with the two exterior connections and all intervening times retained. Tolerance on the remaining time domain stays open.

## Actual motions

Use the R3085 chords unchanged before the R3074 transport and scale. Keep both R2641 exterior strips and replace just $[a,b]$ by $Q_1,Q_2,Q_4$ of R2994 in succession. Their end maps agree exactly with the two strips. The projection is the identity and the scale is one on $I$. R2994 gives all three tubes on $[a,b]$, R3085 the remaining strips and connections. The two-sided estimates there give the first row except for the sharper first lower bound.

Use the R2994 minus-sign test on $Q_1$ at the stored $.7000624999999999$, shoulder cell zero, normalized radius $-.5$, angle $.9694758579437253$. The ordinary least eigenvalue of $g'-10^7(G_{Q_1}-g')$ there is below $-1.9995$ after the reserve. For a Euclidean unit eigenvector the denominator is below $(1.554+.003+.000001)^2<2.425$ by R2159, R2506 and the initial change in R2798. The relative error in ppb thus exceeds $100(1+1.9995/2.425)>182.4$.

Outside the arc use the R3074 rational choice with one further change on the B piece $J=[1/3,5/12]$ of R2726. This piece misses every active marked support of R3022. Put
$$
 \theta(t)=\min(1,10^4\,\operatorname{dist}(t,\partial J))\quad(t\in J),\qquad
 u=\lambda\theta(t),
 \qquad \lambda=1,\quad 9/20,\quad 0
$$
in succession. Before transport and the R3074 dilation use on $J$ the positions
$$
 Z_\lambda(t)=
 \frac{(1-u)Y_R(t)+uY_{16}(t)}
 {\sqrt{1-6.05\cdot10^{-9}u(1-u)}}.
$$
At both ends this agrees with the unchanged pre-transport rational map. R3006 and R3022 apply to the mixture. The dilation only enlarges reach. On $J$ the material projection is $\psi_0$ independent of $\lambda$. The R3074 dilation is also independent of $\lambda$ there. The R3085 and R3074 proofs apply everywhere else, including at zero and one where the projection is the identity and the scales are one.

## Both sides of the middle price

For a unit vector in the initial B metric write $m=10^9|(dY_{16}-dY_R)v|^2$. The R3022 column comparison gives $0\le m<12.1$. Indeed $.00002464/(.22777-.003)<.000110$ on the shoulder and $(17/16)(.000000296)/(.86250-.0082)$ is smaller on the disk. Thus if $A,B$ denote the signed ppb errors of $Y_R,Y_{16}$ on this direction then the signed price of $Z_\lambda$ is
$$
 \frac{(1-u)A+uB+(6.05-m)u(1-u)}{D(u)},\qquad D(u)=1-6.05\cdot10^{-9}u(1-u).
$$
Use $|A|<16.2,\ |B|<350$ from R2874. After transport multiply the metric ratio by $1+10^{-9}\tau$ with $|\tau|<14.271$ by R3074. When $\lambda=.45$, monotonicity of the upper bound up to $u=.45$ gives
$$
 14.271+(1+14.271\cdot10^{-9})
 \frac{.55(16.2)+.45(350)+6.05(.45)(.55)}{D(.45)}
 <182.2 .
$$
The rest costs below $30.48$ by the unchanged bounds and the first row.

For the opposite inequality use the R2726 shoulder witness at time $.37080092592592595$, radius $.0017543344419602787+2^{-40}$ and angle $.7238987367818442$, where $|B|>125.586$. Pull back the label and direction through $\psi_0$. Here $\theta=1$, so for $.45\le\lambda\le1$ the whole peak is above
$$
 L(\lambda)=125.586\lambda-16.2(1-\lambda)-6.05\lambda(1-\lambda)-14.272.
$$
The extra $.001$ covers multiplying the comparison factors. In particular $L(.45)>31.83$. At $\lambda=0$ the R3074 bound applies directly.

## A strict decrease between intermediate levels

Keep $Q_2$ fixed for this last assertion. If $.45\le x<y\le1$, the full peak at $y$ exceeds that at $x$ by at least $.1(y-x)$ ppb. In particular one can insert additional distinct thick levels with strict whole-peak decreases.

Indeed the true maximum $M(x)$ is attained on $J$ since $L(x)>31.83$. At a maximizing time, label and direction choose a sign so that the signed error $q(x)$ equals $M(x)$. The material projection and its differential here are fixed across the family. By the formula above
$$
 H(z)=D(z\theta)\big(q(z)-M(x)\big)
$$
is a quadratic of leading coefficient of magnitude below $6.06$, since $M(x)<365$ and $|\tau|<14.271$. It has $H(x)=0$ and $H(0)<30.48-M(x)$. Therefore
$$
 \frac{H(y)}{y-x}>\frac{L(x)-30.48}{x}-6.06y .
$$
For $y-x\le .001$ the right side exceeds $.1$. Indeed after multiplying by $x$ the lower bound is $135.736x-60.952-.01x^2-.00606x$, which exceeds $.1x$ on the stated interval. Divide by $D(y\theta)\le1$ and use $M(y)\ge q(y)$. Subdivision proves the general case.
