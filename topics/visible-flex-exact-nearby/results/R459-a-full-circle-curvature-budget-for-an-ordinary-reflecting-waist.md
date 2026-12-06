# R459. A full-circle curvature budget for an ordinary reflecting waist

Let $F$ be an isometric annulus with metric $ds^2+w(s)^2d\theta^2$, material period $2\pi$, and $d\tau=ds/w$. Use the [R448](R448-a-genuine-nonplanar-twisted-waist-and-full-spectrum-terminal-elimination.md) frame $U=F_s,\ V=F_\theta/w,\ N=U\times V$. Write $u=w_s,\ k=w^2K=-u_\tau,\ (S,P,Q)=w(II(U,U),II(U,V),II(V,V))$. Angular averages below use the original material angle. Suppose $Q>0$ on a compact band and choose the normal accordingly. The result holds for a smooth band, for finitely many such pieces with continuous matching data, and for a $C^2$ isometric immersion with smooth metric using the weak Codazzi equations.

**Exact identity.** Set $q=\langle Q\rangle$, $I=q^2+u^2$,
$$
 A=q\langle P^2/Q\rangle,\qquad B=q\langle 1/Q\rangle-1.
$$
Both $A$ and $B$ are nonnegative. The Gauss equation gives $S=(P^2+k)/Q$. The material Codazzi equation $Q_\tau=P_\theta+uS$ and periodicity give $q_\tau=u\langle S\rangle$. Thus
$$
 I(\tau_1)-I(\tau_0)=2\int_{\tau_0}^{\tau_1}u(A+kB)\,d\tau . \tag{1}
$$
Here $B\ge0$ follows from Cauchy–Schwarz for $\sqrt Q$ and $1/\sqrt Q$. For weak Codazzi simply integrate against a test function independent of $\theta$. The resulting derivative of $q$ is continuous, and the same calculation applies. In particular $I$ increases weakly as long as $k,u\ge0$. On a strictly positive interval with $u>0$, equality throughout forces $P=0$ and $Q$ independent of $\theta$ there.

**Ordinary waist.** Suppose that $\tau=l$ is a material circle with $u=P=0$ and its spatial curve $\Gamma=F(l,\cdot)$ is embedded. Its angular equations give $U_\theta=0,\ \Gamma_\theta=wV,\ V_\theta=QN$. Hence $\Gamma$ lies in a plane perpendicular to the constant $U$. The turning number theorem for a simple plane curve and $Q>0$ give $\int_0^{2\pi}Q\,d\theta=2\pi$. Consequently, for every preceding $\tau$ in the band,
$$
 1-I(\tau)=2\int_\tau^l u(A+kB)\,d\tau'. \tag{2}
$$
If $k,u\ge0$ on that band, $I(\tau)\le1$. When $u$ decreases and $k>0$, the cost per unit decrease of $u$ is $2u(B+A/k)$. A subsequent piece with negative $k$ can reverse the sign in (1) if $u>0$ and $kB<-A$. All these assertions concern the actual shape data and are independent of the choice of spatial origin.

**Twisted waist.** At a stationary embedded space curve the total curvature is $\int Q\,d\theta$. Fenchel's inequality gives $q(l)\ge1$. Equation (1) remains valid with upper value $I(l)=q(l)^2$. For the concrete twisted target with $\mu=.1$ in R448 the sharper certified bound is
$$
   1.075554 < I(l)<1.075557 . \tag{3}
$$
Indeed, use the R448 notation $X=\cos^2(4\theta)$, $a=\sqrt{1-\mu^2}$, $d=\mu^2-2a\gamma$; then $Q=4\mu/\sqrt{d-\gamma^2 X}$, and the projected turning rate is $Q(a+\gamma X)/(1-\mu^2(1-X))$. Averaging the latter and setting the mean to one determines $\gamma$. With $D^2=d-\gamma^2 X,\ h=1-\mu^2(1-X)$, the derivative of the projected turning rate is $4\mu[XD^2+(a+\gamma X)^2]/(hD^3)>0$, so the bracket selects the unique R448 root. In both averages expand the inverse square root and, where needed, the geometric factor through degree eight in each index. The exact mixed moments are $\langle X^i(1-X)^j\rangle=(2i)!(2j)!/[4^{i+j}i!j!(i+j)!]$. For $r=\gamma^2/d$, the omitted tail in the normalized average is at most $(r^9+\mu^{18})/[(1-r)(1-\mu^2)]$. The accompanying [rational observer](../notes/2026-12-06-e68bc6c3-r448-waist-mean.py) encloses the R448 root in $(-.07100456,-.07100454)$. Since $Q$ increases pointwise with $\gamma$ there, the same two endpoints enclose $q$ in $(1.037089,1.037091)$ and give (3). This target is independent of its spatial scale $w$. A different nonplanar waist requires its own upper value.

**Floating candidate comparison.** The sampled R454 donor followed by two negative shoulders, ending at $w=1.701165713$, has $I\approx.96781444$. A subsequent candidate with constant $k=.7$ gives $I\approx.99238374$ after $\tau=.0075$, and $I\approx1.00421479$ after $.012$. The ramp $k=.7+26\tau$ gives $I\approx1.01029252$ at $.012$. The latter two numbers exceed the ordinary upper value and remain below (3). The lower-amplitude factors $.86$ and $.80$ evaluated at the two-negative-shoulder endpoint give $I\approx.98799528,.99283376$, respectively. These are angular quadratures of floating candidates. Rigorous exclusion of a selected physical inlet needs rigorous bounds on its complete mean $q$ and on $u$. See the [positive stage and input definitions](../notes/2026-12-06-e68bc6c3-weak-positive-turn-and-circle-budget.md).

