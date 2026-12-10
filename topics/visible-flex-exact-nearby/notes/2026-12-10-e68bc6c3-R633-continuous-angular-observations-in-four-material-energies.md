## From an admissible material energy to six point observations

Let \(b\) be the scalar part of the original continuous meridian response, in the basis \(1,\cos(3j\theta)\), \(1\le j\le354\), on the original 4,119 cells. Write \(p=\Pi_6 b\), where \(p'\) is the cellwise degree-five Legendre projection of \(b'\) and \(p\) agrees with \(b\) at the two endpoints. Set \(z=b-p\). For a specified positive three-slot weight \(W\), a positive \(\beta\), and an established radius \(\Gamma\), assume the simultaneous inequality
\[
 \sum_j m_j\!\int\!\left(W_\tau |p_j'|^2+
 (W_v+9j^2 W_\theta)|p_j|^2+\beta^{-1}|z_j'|^2\right)\,d\tau\le\Gamma^2 .
\]
The mass is \(m_0=1\), \(m_j=1/2\) for positive \(j\). Both original parameter coordinates and the two gauges retain the costs in the source estimate supplying \(\Gamma\). The A/negative-ray instance follows from the simultaneous state inequality in [the original material tests](2026-12-09-e68bc6c3-R633-the-state-of-the-original-meridian-in-two-material-tests.md). An estimate for the flat \(H^1\) norm of the entire field instead uses \(W=(1,1,1)\) directly on \(b\). This includes all radial functions and needs no complementary term.

For one mode on an interval with constant \(W\) set \(v=W_v+9j^2W_\theta\), \(g=\sqrt{W_\tau v}\), \(k=\sqrt{v/W_\tau}\). If the least extension energy on the incoming side divided by the squared trace is \(I\), integration of \(W_\tau f''=vf\) over a length \(s\) gives the outgoing coefficient
\[
 \Phi_s(I)=g\frac{I+g\tanh(ks)}{g+I\tanh(ks)} .
\]
Start at zero on each of the two free ends and propagate independently to the observation point. The left and right coefficients \(I_L,I_R\) price its two independent extensions. Thus \(1/(I_L+I_R)\) is the squared point dual with the mass removed. Allowing arbitrary continuous radial functions enlarges the degree-six class. The two-sided lower energy therefore remains valid for every retained polynomial. On a constant cell \(\Phi_s(I)\) is monotone in \(s\). In each of eight subintervals the smaller of the two directed endpoint lower bounds controls every point. 

The complementary mode vanishes at both ends. At relative location \(x\), its point evaluation pairs its radial derivative with \(1_{[0,x]}\) after removing the degree-five projection. In cell width \(h\) its squared dual is
\[
 hJ_5(x),\qquad J_5(x)=x-\sum_{k=0}^5(2k+1)
       \left(\int_0^x P_k(2t-1)\,dt\right)^2 .
\]
The code converts the degree-twelve polynomial to exact rational Bernstein coefficients on each eighth. Its maximum over all subintervals is below .028055038. At each shared node \(J_5=0\) exactly. For \(d=0,1,2\) and \(|\Im\theta|\le s_0\), where \(s_0=0\) or .0009, a single joint Cauchy inequality gives the coefficient multiplying \(\Gamma\),
\[
 \left[\sum_{j=0}^{354}
 \frac{(3j)^{2d}\cosh^2(3j s_0)}{m_j}
 \left(\frac{1}{I_{L,j}+I_{R,j}}+\beta hJ_5(x)\right)\right]^{1/2}.
\]
Use \(0^0=1\). For the flat row the reader sets β=0 and applies the Robin problem directly to the entire field. Its full value and angular-gradient energies retain all cross terms. For the three weighted rows, orthogonality of the angular modes and the direct-sum inequality at the start of this proof allow the retained and zero-ended dual squares to add under the same radius. The complex strip acts on the original angular variable. The separate continuous correction, compact pulse, gauge, high-mode field and geometrical conversion to the physical Hessian enter wherever the requested response includes them.

The coefficient calculation rounds the weights down and the nonnegative endpoint costs down. \(\Phi\) increases with its positive arguments \(I,g\) at fixed hyperbolic tangent. For that tangent it increases when \(I\le g\), and decreases when \(I\ge g\). With \(x=ks\), six monotone doublings of \((x/64)/(1+x/64)\) give a lower bound because \(32\log(1+2x/64)\le x\); six doublings of \(\min(1,x/64)\) give an upper bound. Each step uses the enclosure in the required direction. All floating-point arithmetic in a step is on positive numbers; the relative pads of \(2\,10^{-12}\) exceed the binary64 operation errors, and the final nonnegative 355-term sum has a relative pad of \(2\,10^{-10}\). The strip uses twelve positive terms after the constant in the even Taylor series of \(\cosh\), followed by twice the next term, valid for \(3j s_0<1\).

The full computation evaluated four coefficient choices on every parent and every node. The physical arrays have member SHA-256 3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231 (original weights and nodes) and 1565cfd18968f640b66f16a3e8f6bfced380b670fb4d16260928bb5f0fa37bd3 (surplus). The original ZIPs are artifacts 16198068494 and 16258440697. The following ceilings use the whole specified domain.

| Norm and domain | Real value | Real first angle derivative | Real second angle derivative | Strip value | Strip first angle derivative | Strip second angle derivative |
|---|---:|---:|---:|---:|---:|---:|
| Flat, all 4119 parents | 2.292823 | 614.009676 | 461740.860 | 2.369183 | 766.979299 | 613451.450 |
| Flat, 1216 through 3159 | 1.621284 | 434.170406 | 326500.094 | 1.675279 | 542.336263 | 433775.681 |
| A/negative, 1216 through 3159 | 29525.704 | 8945746.106 | 6727517358 | 30778.720 | 11174560.349 | 8937927344 |

In particular every original 355-mode scalar field of flat material norm at most \(2.074805\,10^{-9}\) has \(|\partial_\theta^2 b|<.0009\) on the entire negative band including both true roots and throughout the angular strip of width .0009. This implication holds uniformly on that ball. The first and second radial derivatives, and the connection term in the physical angular Hessian, require the source equation or their own validated estimates. For the original R618 meridian field plus its compact held pulse, before extending the polar boundary data to all angular orders, the held norm \(<5.867093\,10^{-10}\) gives real bounds \((9.512191\,10^{-10},2.547319\,10^{-7},.000191561)\) and strip bounds \((9.828984\,10^{-10},3.181938\,10^{-7},.000254501)\) on those 1944 parents. The two further 355-mode forms in the NPZ price the stated conditional joint norms with splits \((.82,.065)\) or \((.724,.148)\) and \(R/16\). Each application must supply its corresponding retained/complementary radius.

On the native replay the 1,249,185-byte all-cell and all-node array has SHA-256 29c7ff6392208dfbc328dda8427926b9c6d25b42a42fd5df7db1e6b2e08fed8a. The 4,649-byte extrema and exact primitive record has SHA-256 fee7bb71753c282b6c6659409b1ec58b3ecb3a41eb6a3dd95ed42c3ec3596b24. All maxima in the table are rounded upward. [Reader](r508_physical_material_integral/r633_continuous_angular_state_prices.py)
