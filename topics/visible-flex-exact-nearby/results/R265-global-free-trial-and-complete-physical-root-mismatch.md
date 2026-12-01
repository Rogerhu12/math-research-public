# R265. A free profile on the entire negative side with matched physical root rows

Let $n=4|j|\ge388$, $c=DT|_*$, $a=n^{-4/3}$, $d=n^{-1}$. In this note $d$ is the scalar input frequency weight, and $D$ is the physical material derivative. Write $w=w_{1b}(0)$, $v=Dw_{1a}(0)$, $u=Da_0(0)$, $z=Dw_{1b}(0)$, $V=V_n(0)$ and $V'=\partial_T V_n(0)$. Use the positive signed branch and its actual conjugate partner. Let $m,u_0,v_0,z_0$ be the constant terms of the signed Laurent representations of $w,u,v,z$ used below. The identity works with arbitrary such chosen constants. All analytic remainder components of $w-m,u-u_0,v-v_0,z-z_0$, including their actual constant, stay in the formulas. The true potential inputs in the source have $V$ about $243.6149$, $V'$ about $21786.4$. In particular the small constant field in R258 is $m+V$, which does not bound $V$ separately.

For the actual genuine dimensionless initial data $y=(Y,Y')^t$ at $T=0$, use $Y={\rm Ai}(0)+\beta_n{\rm Bi}(0)$, $Y'={\rm Ai}'(0)+\beta_n{\rm Bi}'(0)$ for the stable root. Choose the following full two-dimensional map $y^\sharp=H_n y$ before propagation by the *free* Airy fundamental throughout $0\le r\le r_*$. Set $A=u_0+dv_0$ and
$$
 H_n=F_n^{-1}G_n,\quad
 F_n=\begin{pmatrix}1&am\\ A& cn^{2/3}+az_0\end{pmatrix},\qquad
 G_n=\begin{pmatrix}1&a(m+V)\\A-cn^{-2}V(m+V)&cn^{2/3}+a(z_0+Vu_0+cV'/3)\end{pmatrix}. \tag{1}
$$
The second rows are physical material-height coefficients in WUA normalization. For $D_*=c+n^{-2}(z_0-mA)$ let
$$
 b_y=-cn^{-2/3}V(m+V)/D_*,\qquad b_t=(cV'/3-dVv_0)/D_*,\qquad e=b_yY+b_tY'.
$$
Solving (1) gives $Y'^\sharp=Y'+n^{-2}e$ and $Y^\sharp=Y+aVY'-am n^{-2}e$. The two determinants multiplied by $n^{-2/3}$ are bounded away from zero by $4.32846$ and $4.55443$, respectively, from the complete actual root coefficients, uniformly for the whole natural input including its limit at infinity. The Frobenius upper on $n^{4/3}(H_n-1)$ is $293.636$ and $|e|<2101.553$ for the original sheared stable input. Thus $\|H_n\|<1.105$ and $\|H_n^{-1}\|<1.117$ on the original two-dimensional initial-data space. To use free coefficient coordinates, conjugate $H_n$ by the invertible matrix $F_0=({\rm Ai}(0),{\rm Bi}(0);{\rm Ai}'(0),{\rm Bi}'(0))$. The Wronskian is $1/\pi$. Retain the original genuine input matrix to the right where applicable. The stable-input numeric fees below use its actual $\beta_n$, bounded as in R258.

## The complete root difference

Use the free transported amplitudes $w_0+n^{-1}w_1$ with the fundamental taking initial vector $y^\sharp$. Set the independent trial mean zero and reconstruct its first state by the same $J(D_0-B_{\rm op})f$ as before. In both genuine and free trials the roots satisfy $X=\phi,DX=0$, $a_0=1$, $b_0^{\rm amp}=Db_0^{\rm amp}=w_{1a}=0$ as in R258. For a field $s$ denote subtraction of its chosen constant by $\widetilde s$. In the genuine-minus-free difference the unprojected even height and its unprojected material derivative are exactly
$$
 n^{-13/6} E e^{in\phi},\quad E=-e\widetilde w,\qquad
 n^{-5/6} U e^{in\phi},\quad
 U=-cVY\widetilde w-n^{-1/3}VY'\widetilde v
       +a e\{m(\widetilde u+d\widetilde v)-\widetilde z\}.       \tag{2}
$$
Indeed the genuine height divided by $n^{7/6}$ is $Y+a(w+V)Y'$, and the free one is $Y^\sharp+awY'^\sharp$. Their corresponding material derivatives are $(u+dv-cn^{-2}V(w+V))Y+[cn^{2/3}+a(z+Vu+cV'/3)]Y'$ and $(u+dv)Y^\sharp+(cn^{2/3}+az)Y'^\sharp$. Subtraction using (1) gives (2), including cancellation of $V u$. The sign $-V$ follows from the genuine equation $v_{TT}=(n^2T-V_n)v$.

At the root $B_{\rm op}=P M_bP$ with $b=\beta(1-u_{\rm phys}^2)$; no physical primitive is removed from $J$. The difference's full second state is $P n^{-13/6} E e^{in\phi}$ and its independent mean is zero. The full pre-$J$ first state is
$$
 n^{-5/6}P[(U+a e b\widetilde w)e^{in\phi}]
       -n^{-13/6}e(Pb)\Pi(\widetilde w e^{in\phi}).               \tag{3}
$$
In particular the last term is a scalar mean with its true physical output field. The original Cauchy evolution can generate mean from both components.

## Directed physical reception

For each of the two signed fields in (2)--(3) retain the complete Laurent coefficients at $|h|\le128$ and the strip error at width $1/512$, using the entire band $0\le n^{-1}\le1/388$. For width-zero target regularity $H^{-s}$ and input prefactor $n^{-t}$, the weight of a lag on the natural input is $\Lambda_j^{4/3}n^{-t}\Lambda_{j\pm h}^{-s}$, $\Lambda_j=\sqrt{1+16j^2}$. On the primitive input replace $\Lambda_j^{4/3}$ by $n$. Indices with true zero output are removed. Relative lag $h$ of the positive branch has opposite lag on the conjugate branch. The branches have disjoint output signs when $|h|$ is below the input lower; otherwise at most two inputs can coincide and a factor $\sqrt2$ suffices. The source majorizes the two output weights by their maximum on both orientations. For a natural band extending to infinity it suffices to check $j$ up to $\max(m,2|h|+4)$: after that both weights decrease for the pairs $(t,s)=(5/6,5/3),(13/6,1)$. For example the numerator's positive logarithmic derivative is at most $(4/3-t)/j$, while the output denominator has logarithmic derivative $s(j\pm h)/((j\pm h)^2+1/16)$. The complete strip error contributes at most its radius times $\sqrt2(1+2\sum_{h\ge1}(1+4h)^2e^{-h/128})(1+(4m)^{-2})^{2/3}(4m)^{4/3-t-s}$, by the full shift inequality and $s\le2$.

On $97\le j\le1023$ apply the same genuine original density-lift reception as R258, with both Dirichlet thresholds 32 and 64. For each relative lag keep its diagonal row identification before the full square sum of selected original columns. Specifically, if $w_{jh}$ is the primitive-input lag weight, $A_h$ its whole coefficient upper and $K_{jk}$ the original lift coefficient including the complete 4096-node alias, the danger term is $\sum_h A_h(\sum_{j,k\in D} w_{jh}^2g_k^2 |K_{jk}|^2)^{1/2}$ with the same possible collision factor. Here $j$ ranges over the full natural interval and $k$ over the original selected subset $D$. The complement costs $1.013/d$ times the full primitive-input norm. Combine the disjoint original subsets in quadrature and pay both ASQ28/R209 defects, the complete original factor $10.611$, the GSW natural high tail and the separate whole strip error. For the rank in (3) use the actual coefficient $\widetilde w_{-j}$ through $j=128$, its exponential remainder for all $j$, the original whole $Pb$ upper and Cauchy--Schwarz on all reflected natural inputs including their factor $\sqrt2$.

The odd direct component costs $<.574172332$ on the original normalized input and $<1.035171572$ naturally. The complete independent rank inside (3) costs $<2.09\,10^{-20}$ naturally and $<2.14\,10^{-20}$ after GSW. The even component costs $<.069770780$ normalized and $<.159568384$ naturally. This gives the **full projected propagated root difference $<.643943112$ already on the normalized original input**. Both (3) and its independent rank use R230’s $.571(4.394308)$ after the full $H^{-5/3}$ input. The even row uses $.571(7.83)$ on its entire $H^{-1}$ norm.

## Remaining terms for this trial

The free trial has neither an internal cut nor a supported potential on the negative side. By the original free first transport, the complete local scalar ordinary term is $P n^{1/6}\mathcal U_{\rm free}(\mu\mathcal L_0w_1)$ on its new constant root coefficient input, with the ordinary true means/projections in their original order. The nonlocal first source and independent mean for $z=0$ are still the original GNJ ordered words on this *free* height, including the true two $J$'s. Genuine polynomial seams retain their one-sided free first-amplitude jumps, now with this constant input matrix. The 521 auxiliary zero seams remain zero. The proven R245 bound is for the previous genuine collar trial and does not by itself give the new free collar source. At the waist, comparison is to the actual retained WPL density with both stored means. It includes the free first-symbol comparison of WUA.53/IN.8 and the complete $H_n$ plus genuine shear on the original input. If the original positive carrier is $e^+_{PC}$, the root is $e^+_{PC}-P_F h^G+(h^G-h^\sharp)$, with R258 only on its displayed term. The actual independent positive feedback remains in the original coupled graph.

The complete source `astra-fa7bea82-physical-free-root.py` is SHA256 `3d1482d2ffc523c6ec647d8eb6edd532e8f5b51652f86e8ffda6cce19134e7ce`. The 455-byte complete stdout is SHA256 `afba287e92382fdc39a78cbc6736e103cefcdba400eac885f8a0aec4470d914c`. The numerical core uses the genuine 112-file root admission, the two original IL native lift inputs in the SHA-pinned IL manifest, Python 3.12.14, python-flint 0.9.0 and Arb 256 bits. The 15 and 37 original signed divisor exceptions for the two thresholds agree with R209.
