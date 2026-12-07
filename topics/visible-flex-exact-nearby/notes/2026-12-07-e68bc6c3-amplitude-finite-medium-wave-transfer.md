# A change of the physical central medium at fixed finite trace data

Use material time $\tau$ and measure $d\theta/(2\pi)$, with the R523 physical Hamilton variables $(y,p)$. Let two anchored central operators have the same true turning circles and let $L_1$ solve the first with given southern data, and $R_0$ solve the second with given northern data. Denote their coefficients by $(a_i,c_i,d_i,V_i)=(A_i^{-1},c_{0,i},\kappa_iD_i,V_i)$. Keep the four prescribed material traces fixed. If $W_i$ is the complete central Wronskian for medium $i$ and $\Delta$ means medium 1 minus medium 0, the exact identity is
$$
 W_1-W_0=\int\langle
    \Delta a\,p_1p_0-\Delta c\{(y_1)_\theta p_0+p_1(y_0)_\theta\}
        +\Delta d\,(y_1)_\theta (y_0)_\theta+\Delta V\,y_1y_0\rangle\,d\tau.
$$
Indeed this is the derivative of the mixed symplectic pairing $W(L_1,R_0)$ after one physical angular integration by parts. At the north it equals $W_1$ and at the south it equals $W_0$. The identity includes all intermediate material orders. A simultaneous change of prescribed end clocks or of polar graphs has its own boundary pairing. In particular equality of the metric germs does not assert equality of the shooting labels.

Here is a useful scale consequence. On a northern shell $h\le t=\tau_N-\tau\le2h$ with $\kappa\asymp t$, let $\log(w_1/w_0)=\gamma=\sigma h^2\psi(t/h)$, with $\psi$ smooth and compactly supported in $(1,2)$. Keep $v$ fixed, $\kappa_1/\kappa_0$ bounded above and below, and assume $|\sigma|/h$ bounded. Neither physical boundary data nor coframe at a root is changed. The two noncurvature coefficients differ by $O(|\gamma|+|\gamma'|)$. Also
$$
 \Delta d=D_0\gamma''+\kappa_1(D_1-D_0),\quad
 V_i=\{\kappa_i+3w_i^2\det B_i/W_i\}/W_i^{3/2}.
$$
All coefficient charts besides the displayed $\kappa_i$ terms are smooth in $\gamma,\gamma'$ on the compact regular physical chart. Consequently $\Delta d,\Delta V=O(|\sigma|)$ there. Constants in the next estimates may depend on a fixed finite-dimensional space of smooth physical end data.

The logarithmic variation added by the thin shell has the direct bound
$$
 {\rm TV}\log(\kappa_1/\kappa_0)\le
 {\sup(\kappa_0/\kappa_1)}\int\left({|\gamma'''|\over\kappa_0}
           +{|\gamma''||\kappa_0'|\over\kappa_0^2}\right)\,dt
 =O(|\sigma|/h).
$$
It is uniformly bounded under the preceding assumption. The forward R500 energy up to the shell gives bounded $y_1,p_1$ in $L^2$ and $\|(y_1)_\theta\|_2=O(t^{-1/2})$ since the final half uses the transverse energy multiplied by $\kappa_1$. The smooth right solution is the fixed old solution on its incoming end. Its first-order material traces are bounded at the turn. The perturbed energy estimate through the shell uses the same finite smooth coefficient bounds on $A,c_0,D,V$ and their first required derivatives, since $\gamma''$ is bounded and the adverse logarithmic variation has the displayed price. Integration of the mixed formula gives $|W_1-W_0|=O_J(|\sigma|\sqrt h)$. For the two-pulse compensation scale $|\sigma|\le B h^{5/2}$ this is $O_J(Bh^3)$. It does not assert norm-smallness of a one-loss inverse simultaneously at every frequency.

There is a stronger moment cancellation if the mixed near-root waves have bounded physical angular and radial traces on that shell. To state the needed constants without assuming a uniform high-frequency theorem, let $Z=D_0(y_1)_\theta(y_0)_\theta+W_0^{-3/2}y_1y_0$. If $\|\partial_\tau^2\langle Z\rangle\|_\infty\le M_J$, the two leading $\gamma''$ contributions are bounded by $M_J|\sigma|h^3\int|\psi|$. This follows exactly from two integrations by parts. Linear $\gamma'$ terms in the other coefficients are integrated once provided the corresponding first derivative of their tested product is bounded; Taylor's remainder there is $O_J((|\gamma|+|\gamma'|)^2+\lvert\gamma''\rvert(|\gamma|+|\gamma'|))$. These estimates separate the physical finite-wave response from the singular normalized next-order optical coefficient. No numerical value for $M_J$ on a changed medium follows from the original narrow-shell certificate.

## Using time-local residuals in the original medium

For matched trial data in the [material dual estimate](2026-12-07-e68bc6c3-amplitude-material-dual-wronskian.md), let $b_i(t)$ be the two-component physical norm of its Hamilton defect at time $t$. If $\bar e_S,\bar e_N$ are majorants for the two norm energies of the zero-data $L-\widetilde L$, one can take
$$
 \bar e_S=e^{8.129/2}\int_{I_S}(1+\kappa^{-1/2})b_L,\qquad
 \bar e_N=e^{9.865/2}\left(.395\,\bar e_S+\int_{I_N}(1+\sqrt\kappa)b_L\right).
$$
The exact product term is at most
$$
 3.89\left[
 \bar e_S\int_{I_S}(.65^{-1/2}+.65^{-1/2}\sqrt\kappa)b_R+
 \bar e_N\int_{I_N}(27.334+.65^{-1/2})b_R\right].
$$
Add $3.89\, .65^{-1/2}(\int_{I_N}b_L)(\int_{I_N}b_R)$ to the displayed product for the direct northern source $s_L$ in $y_\tau=p/A-c_0y_\theta+s_L$. The bound follows from the two R500 energy definitions with $\sqrt A<3.89$. For independent scalar residuals the unnecessary position-equation terms drop out. Thus a localized high residual can be charged on its actual interval. A uniform bound remains available when a single product suffices.
