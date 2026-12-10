# Stability of the two material characteristic maps with the actual radial metric held fixed

The same physical incoming angle can be used to compare R607 to the continuous R497 scalar without replacing either true normalized turning map by a Fourier sample. The following bounds concern real material characteristics of the type-fixed wave on the negative band. The radial metric, its two true roots, and the three physical controls defining that base point are held fixed. Write \(M=1.21687,\ m=.73697,\ X=3\theta\). Let \(u_\sigma^A,u_\sigma^b\) denote the reduced label transports of the true scalar and the continuously reconstructed R497 scalar, with the same true oriented terminal label \(f_{\sigma,e}(X)\) at the northern material root. The two terminal translations are retained. Define \(c_\sigma=d\mp z/Q,\ d=-M_g/C,\ Q=-wC/\sqrt W\), and write \(\Phi^i_\sigma(t,a,X)\) for the corresponding flow of \(3c^i_\sigma\) in \(X\), \(i=A,b\). All time estimates below are unchanged when the orientation is reversed.

## Variation of a real ray

Throughout a genuine characteristic \(D_\sigma u_\sigma^A=0,\ r_\sigma^A=\partial_Xu_\sigma^A/Q_A\in[m,M]\). For any two physical times \(a,t\),
\[
  Q_A(t,\Phi_\sigma^A(t,a,Y))\,\partial_Y\Phi_\sigma^A(t,a,Y)
     =Q_A(a,Y)\frac{r_\sigma^A(a,Y)}
                      {r_\sigma^A(t,\Phi_\sigma^A(t,a,Y))}.
\]
Use the lifted arc distance \(d_{Q_A(t)}(x_1,x_2)=|\int_{x_1}^{x_2}Q_A(t,X)\,dX|\) with the continuous launch lifts. Follow the comparison curve \(Y(a)=\Phi_\sigma^A(t,a,\Phi_\sigma^b(a,t_0,X_0))\). Its derivative is the spatial derivative of the true flow times \(3(c_\sigma^b-c_\sigma^A)\) at the comparison ray. Integrating the absolute derivative in the metric \(Q_A(t,X)dX\) gives, simultaneously for both actual rays and every subinterval,
\[
 d_{Q_A(t)}(\Phi_\sigma^A(t,t_0,X_0),\Phi_\sigma^b(t,t_0,X_0))
 \le D_*:=\frac{3M}{m}\int\sup_X\max_\sigma
               Q_A|c_\sigma^b-c_\sigma^A|\,dt .
\]
This is a same-launch estimate in the original material angle. At fixed \((t,X)\) transport backward or forward to the northern root with both flows. Since \(f'_{\sigma,e}/Q_A(e)=r_\sigma^A(e)\le M\), it implies
\[
 \|u_\sigma^A-u_\sigma^b\|_\infty\le MD_*,
 \qquad \|s_A-s_b\|_\infty\le MD_*/3 .
\]
The same material-flow comparison can start at any intermediate point. No angular seminorm of the displacement is being inferred from its sup norm.

## The density of the transported labels

The relation \(\partial_\theta(Qc_\sigma)=\partial_\theta(Qd)\), since \(z\) is radial, gives \(D_\sigma\log r_\sigma=-H\) for the reduced characteristic transport on each scalar. Equivalently differentiate \(\partial_X u\) and use \((Q_t+\partial_\theta(Qd))/Q=H=uS/C+pF/(CW)\). Here \(S=(v_{\tau\tau}-uv_\tau)/w^2-1,\ F=SC-M_g^2+qW/w^2\); the material \(u\) in these coefficients denotes the metric logarithmic derivative \(w'/w\). This identity is algebraic for the substitute transport. It requires no zero Gauss residual on either scalar.

Put \(E_H=\int\sup_X|H_b-H_A|\,dt,\ L_H=\int\sup_X|\partial_X H_b|/Q_A\,dt\), and \(\epsilon_Q=\sup|\log(Q_A/Q_b)|\). On paired rays from a common physical launch the discrepancy of the two integrated values of \(H\) is bounded by \(E_H+D_*L_H\). At the true northern face \(r_{\sigma,e}=f'_{\sigma,e}/Q_A(e)\) has \(\|\partial_X\log r_{\sigma,e}/Q_A(e)\|\le86.1/m\) by the complete true-foot derivative bound. Thus at the **same interior point** the two derivative multipliers satisfy
\[
 \left|\log\frac{\partial_Xu_\sigma^b}{\partial_Xu_\sigma^A}\right|
 \le 2\epsilon_Q+E_H+D_*(L_H+86.1/m).
\]
Indeed one endpoint \(Q_A/Q_b\) is evaluated at the comparison northern foot and one at the common readout point; the remaining shifted terminal factor is the single true \(r_{\sigma,e}\). For trajectories that already share their physical northern launch, the stronger comparison of the transported \(r\)'s drops the terminal shift and the same-point factor \(Q\): its right member is \(\epsilon_Q+E_H+D_*L_H\). These finite-distortion statements preserve the exact nonconstant terminal normalization. Unweighted composition on every Fourier frequency is not norm-continuous under an arbitrarily small angular shift.

## Direct positive prices on all true physical subrows

Use \(v_\lambda=v_b+\lambda(v_A-v_b)\), the actual R607 radial data and the full R607 jets including its held pulse. A dot here denotes \(\partial_\lambda\) at fixed material point. The pointwise determinant and metric give
\[
 \big|Q_\lambda\dot d\big|
 \le \frac{w}{\sqrt{W_\lambda}}\big(|\dot M_g|+
                   |M_g|\,|\dot C/C|\big),\qquad
 |\partial_\lambda\log Q_\lambda|
 \le |\dot C/C|+\tfrac12|\dot W/W|.
\]
Also \(Q_A/Q_\lambda\le1+\sup|\dot Q|/\inf Q_\lambda\). Multiplying the sum of the first term and \(z|\partial_\lambda\log Q_\lambda|\) by this last bound gives an integrable majorant for the integrand in \(D_*\), including both feet. The integral of \(\sup|\dot H|\) bounds \(E_H\). The maximum of the logarithmic estimate, over all real times and angles, bounds \(\epsilon_Q\). Differentiate the continuous R497 expression for \(H_b\) in its *physical* angle and divide by \(3Q_{A,\min}\) to bound \(|\partial_XH_b|/Q_A\).

The reader uses the original signed radial clock and bivariate response file and the SHA-checked R497 scalar basis. It splits every clock cell at its true P6, low-polynomial and sleeve faces, and integrates the complete closed subrows. Only analytic variation of the first two material derivatives of the scalar occurs in the speed and density laws. The original pulse appears once in every pertinent field slot. The third pure term in the wave generator is independent of this computation. The worst upper \(q\) on each closed root cell bounds the actual nonnegative \(z\) on its physical intersection. Enclosing any extra time in the certified root window by positive integrals can only enlarge these bounds. The output prices are suited to actual ray-weighted moments and nominal-coordinate crossing kernels. A lossless projection onto the remaining 61386-dimensional even Schur system, its complete inverse and a uniform nonlinear solution still need certification.

## Bounds on the original material partitions

The twelve full material partitions cover 3483 consecutive metric intervals. They bound \(\int\sup Q_A|\delta c|<1.220193\,10^{-9}\), \(E_H<9.188646\,10^{-9}\), \(L_H<69.626020\) and \(\epsilon_Q<8.457484\,10^{-9}\). Applying the preceding formulas to the unrounded positive values gives
\[
 D_*<6.044272\,10^{-9},\qquad MD_*<7.355093\,10^{-9},\qquad
 \delta_v=2MD_*<1.471019\,10^{-8}.
\]
The optical difference is below \(2.451698\,10^{-9}\). At the same northern launch the log ratio of transported \(r_\sigma\)'s is at most
\(\delta_0=\epsilon_Q+E_H+D_*L_H<4.384848\,10^{-7}\).
The same-point log Jacobian is below \(1.153094\,10^{-6}\). At the paired positions \(X_A(t),X_b(t)\) on a common \(\sigma\)-label, the *other* density ratio satisfies
\[
 \left|\log\frac{r^b_{\bar\sigma}(t,X_b(t))}
                       {r^A_{\bar\sigma}(t,X_A(t))}\right|
 \le \xi=\delta_0+2(86.1/m)D_*<1.850787\,10^{-6}.
\]
To see this, compare the \(\bar\sigma\) characteristics backward from the common readout \(X_b(t)\), paying the shift in their terminal \(r_{\bar\sigma,e}^A\), and then compare the two true \(r_{\bar\sigma}^A\) values along the single arc between \(X_b(t)\) and \(X_A(t)\). Each of those two shifts costs at most \(86.1D_*/m\). The terminal \(Q_A/Q_b\) is charged once.

There are 2399 closed metric intervals that can meet the central optical region \(I=[1/16,5/8]\). The support test uses the metric clock from both true endpoints with the complete bounds \(m,M\). Enlarging \(I\) by \(3\delta_v/6\) on either side selects exactly the same 2399 intervals. For the regular body of the continuous baseline put
\[
 P_b=-\frac{q''}{4q^2}+\frac{5(q')^2}{16q^3}
                  -\frac{H_bq'}{4q^2}+\frac{B_b}{q}.
\]
Here \(B_b\) includes the full original weak volume and the type-fixed angular term. The nominal top derivative uses the reconstructed \(v_{b,\tau\tau\tau}\); the genuine separated \(a_0h_{\tau\tau\tau}\) remains in the physical system. The directional reader differentiates this expression along each true foot, including \(q'''\) and the fourth material derivative of the baseline. Each original acceleration interval is a quintic interpolant matching its first two derivatives at both ends; integrating the acceleration twice makes \(v_b\) and its four derivatives continuous at the original junctions. The radial transition interpolants are smooth on both sides of their flat end cutoffs. The true \(r_\sigma\)'s are absolutely continuous on physical rays, including across the third-derivative discontinuities in the actual scalar. Consequently the body below has no interior jump terms at those junctions.

Put \(G(t,X)=P_b(t,X)/(r_+^A r_-^A)\). Direct differentiation gives
\[
 \max_\sigma |D_\sigma G|
 \le m^{-2}\max_\sigma\bigl\{|D_\sigma P_b|+
 |P_b|(2|H_A|+6z\,86.1/m)\bigr\}.
\]
The contribution of the other foot is obtained from
\(D_\sigma-D_{\bar\sigma}=\pm6z\partial_X/Q_A\); both signs are included. Using the original positive quadratures on these 2399 cells gives
\[
 \|G\|_\infty<U_*=176626.396,\quad
 \int\max_\sigma\sup|D_\sigma G|\,dt<44862221.33,\quad
 A_z=\int\sup z|P_b|\,dt<707.802751.
\]
Subtracting the two directional derivatives of \(P_b\), without assuming their maxima have like signs, gives \(X_z=\int\sup z|\partial_XP_b|/Q_A\,dt<7956198.82\). The full derivative bounds can instead be combined with the separately read signed pure angular derivative, cell by cell. On the same enlarged support, the real separated pure mass obeys
\[
 \int\sup|\ell U_3|\,dt
 \le (2.82/m)\sum_{\rm pieces}|I_i|\,\sup_{I_i} |h_{\tau^3}|/\inf_{I_i}\sqrt{q}
 <3.628726.
\]
The sum splits at all original P6 and quintic faces and sleeve boundaries. Thus the entire actual central numerator mass of the unsheared two-temporal system is below \(4(1.433928)^2(781.605+3.628726)<6460\). The continuous coefficient comparison with the true angular maps keeps exactly this pure channel in both evolutions, between every pair of regular insertions. Its full high-Galerkin Duhamel error is bounded by \(E\exp[(6460+E)/(6L)]\), with \(E<.000189904\) for the true \(Q_A\) measure. At \(L=355\) this is below .00395. If the scalar density itself is changed from \(Q_AzP_A\) to \(Q_bzP_b\) in those same true coordinates, its unnormalized error is at most
\(.00001701639+707.802751\,\mathrm{expm1}(8.457484\,10^{-9})<.00002300263\);
here \(Q_b\) occurs only once. [The two actual Jost reads and weighted Duhamel estimate](2026-12-10-e68bc6c3-R634-continuous-central-material-generator.md)

## Two opposite reads and both first derivatives

Use normalized physical angle measure \(dX/(2\pi)\) and normalized label measure \(du/(2\pi)\). Integrating \(Q_AzP_b\) against two lifted plane reads at common material time, fixing the output label \(u=u_\sigma^A\) and setting \(v=u_{\bar\sigma}^A\) gives
\[
 (K_H f)(u)=\int \frac{G(t,X)}6 f(v)\,|dv|,
 \qquad v'=\pm6zr_{\bar\sigma}^A .
\]
Equivalently the kernel against \(dv/(2\pi)\) is \(\pi G/3\). The common material interval may stop at either of two arbitrary physical times, in either order. Restrict \(s=(u-v)/6\), with its oriented choice of lift, to any subinterval of \(I\); the support length \(6S<2\pi\) excludes a second pass. In a fixed row the total variation of \(G/6\) extended by zero is at most
\((2U_*+\int\sup |D_\sigma G|)/6<7535912.51\).
The variation includes both terminal values.

This gives the full row bound for \(K_H\partial\). In the column of the same differentiated kernel, integration on the other foot substitutes \(|du|=6zr_\sigma^A dt\) for \(|dv|=6zr_{\bar\sigma}^A dt\). Its absolutely continuous variation is at most \(M/m\) times the same bound. A fixed-material endpoint is a graph \(v(u)\) of derivative \(r_{\bar\sigma}/r_\sigma\in[m/M,M/m]\); an optical endpoint is a translation. Each max or min of the two increasing lifts has the same two-sided Lipschitz bounds. The two endpoint masses, including any exchange of which endpoint is active, therefore have the same column bound. Schur's test on the measures, or first its bounded smooth approximants and then their weak limits, yields
\[
 \max\{\|K_H\partial\|,\|\partial K_H\|\}
 \le \sqrt{M/m}\,(2U_*+\int\max_\sigma\sup|D_\sigma G|)/6
 <9683516 .
\]
For \(\partial K_H\) reverse the two foot roles and take the adjoint. The same \(K_H\) and the same physical stops occur in both estimates. The Fourier derivative annihilates the constant; the kernel acts on the complete circle. In particular its compression to \(|j|\ge J,|k|\ge L\) has norm at most \(9683516/\max(J,L)\). These are estimates for the nominal body on the true charts. General bounded errors cannot be differentiated without a separate derivative price.

## Replacing the two material maps in an integrated body

Let \(X_i(t)\) be the position of the common fixed northern \(\sigma\)-label under flow \(i=A,b\) and let \(v_i(t)=u_{\bar\sigma}^i(t,X_i(t))\). The two northern labels include their actual common translations. Then \(|v_A-v_b|\le\delta_v\), because both the same-point label error and the true label variation on the intervening arc are bounded by \(MD_*\). Their monotone change of variables \(h:v_b(t)\mapsto v_A(t)\) has \(e^{-\xi}\le h'\le e^\xi\) since \(v_i'=\pm6zr_{\bar\sigma}^i\). Extend it monotonically by slope one beyond its endpoint interval if needed. It and its inverse have displacement at most \(\delta_v\).

Use true hybrid density \(g(v_A)=G(t,X_A)/6\), extended by zero after the selected physical stops. In comparing a prescribed optical interval in \(v\), allow an enlargement of \(\delta_v\) on each side for this intermediate \(g\). Thus \(g(v)\) and \(g(h(v))\) both include the whole interval actually needed. The enlarged intersection is still an interval and has at most two endpoints. For a bounded-variation density,
\[
 \int |g(h(v))h'(v)-g(v)|\,dv
 \le (e^\xi-1)e^\xi\|g\|_1+
              \delta_v\,\mathrm{Var}(g).
\]
Indeed the Jacobian term follows by substitution. For the translation term integrate the measure \(|dg|(x)\) over all \(v\) with \(x\) between \(v\) and \(h(v)\). By monotonicity their interval has length \(|x-h^{-1}(x)|\). This proves the factor one, including the terminal atoms, for a complex signed density. Moreover \(\|g\|_1\le A_z/m\).

At matched physical time the row coefficients in the two systems are \(zP_b(t,X_i)/r_\sigma^i(t,X_i)\). Integrating their difference, before allowing the coordinate change above, costs at most
\[
 m^{-1}\{D_*X_z+(e^{\delta_0}-1)A_z\}
\]
if the reciprocal-density error multiplies the nominal numerator: use \(1/r_\sigma^A\le1/m\), and split the angular difference first against that reciprocal. The terms here use the full sup over the intervening physical arc. The native collected upper bounds for matched coefficients, Jacobian discrepancy and translation are respectively .065674027, .001777542 and .110854677. The sum is below .178307 for either orientation. Interchanging the fixed and integrated labels proves the same column bound; Schur's inequality therefore gives it in unweighted operator norm. Separately the true \(P_A\) versus \(P_b\) in the true chart costs at most \(.00001701639/m\) per pair of plane reads.

The exact radial flat potential \(V_*(s)\) contributes a known kernel \(V_*(s)/6\) in the crossing coordinates. A change of the two material stopping positions shifts at most two endpoints by \(\delta_v\) each, so on \(I\) its additional cost is at most \(2\delta_v \sup_I |V_*|/6\), with \(\sup_I|V_*|<96\). For equal-foot plane reads the fixed output and input labels coincide. There is no interior translation cost; comparing the two radial densities in physical time uses the matched-coefficient bound above, and moving the two optical cutoff positions costs at most \(2\delta_v U_*/6\) for the nominal body times \(e^{2\delta_0+2\xi}\) if measured in the nominal reciprocal densities. To verify this directly, the sets where the two indicators differ are contained in the two one-sided actual optical-label strips with widths at most \(2\delta_v\) per boundary if the displacement changes sign. Along each fixed row both optical maps are monotone, so the actual-label interval between their two preimages of a given boundary has length at most \(\delta_v\); use two such intervals. For the flat potential read along an equal foot the measure is again \(V_*(s)|dv|/6\), restricted by the two material endpoints.

The temporal beta amplitude can be reinserted before either terminal angular derivative. Write each amplitude at the left optical endpoint plus the integral of its derivative with the indicator \(s\ge r\). For every pair of integration parameters the new operator is the same plane kernel with one new optical lower cutoff. Spectral diagonals at both ends commute with the Fourier derivative and with the original spectral projections. The plane bounds therefore acquire the factor \(b_J b_L\), where \(b_J=\sup_{|j|\ge J}|a_j(s_l)|+\int_I\sup_{|j|\ge J}|\partial_s a_j|\,ds\) with both temporal signs allowed. The compact interval is separated from the true turning points. The same argument applies to equal-foot multiplication and following a material stop. No analytic similarity is asserted for an opposite temporal sign on different material feet. Recovering a signed full matrix and paying its other propagation and cap terms remain separate requirements.

The native no-angular-refinement collection has SHA256 `3cb9792daf94eb22f01a3d734d6e1d0a6e515c1d6a3c1eb022a4cc17766e5634`. It uses every one of the 3483 rows and every one of the 2399 central intervals. The comparison changes only the considered central regular body in a time-ordered problem whose true free diagonal, endpoints, mean, pure channel and three original control columns retain their definitions. It supplies neither a replacement return angle nor an inverse of the remaining even Schur matrix.

## Direct angular derivative and four certified radial subdivisions

For every interval form exactly the same signed \(P_b\) with formal derivative \(\partial_X\) in place of \(D_\sigma\). Its scalar slots use \(\partial_X v_{b,\tau^i\theta^j}=v_{b,\tau^i\theta^{j+1}}/3\); all radial slots, including \(q''\), have zero angular derivative. Divide \(z|\partial_XP_b|\) by the greater of the actual lower \(Q_A\) on the same angular box and .0805. The 2399 angle prices cover the same clocks as the directional ones. The 3483 actual flow prices already cover both roots and do not depend on this derivative.

Four original radial intervals, numbered 2165, 2175, 2538, 2547 in the increasing archived clock, had especially large \(q'''\) widths. The original directed metric applied on 64 subintervals of each gives \(\sup|q'''|\), respectively, below 2.800912, 2.537970, 3.139903, 3.255536. Each small interval uses the original radius \(8.449\,10^{-13}\) for the metric control and lies strictly outside the held radial pulse. The fine reader intersects each of \(q,q',q'',q''',w'/w\) with the original interval, keeps the original \(w\), and evaluates **both** directional derivatives and the signed angular derivative of the same physical curvature. Each child is further split at every original true response face. The four integrated \(D_\sigma G\) majorants are now below 6.272709, 7.412159, 5.921964 and 5.880934. A group used as a pointwise supremum retains the maximum of all its children. An integrated group uses the sum of positive child lengths times their respective prices, taking the smaller of the old and new valid prices on that child.

The directed metric JSON has SHA256 `c5273ee674988d4fa22fe04a6099c348659f0e8359ffbc573f64a72277d30a78`, and the native 256 by 9 array of signed derivative prices has SHA256 `c3bf08a7a0ad7c270c371c8ba2f23961b3fecb76cc30d67b44bc37f43051077a`. On the complete support this gives
\[
 \int\max_\sigma\sup |D_\sigma G|\,dt<15292428.89,\quad
 A_z<692.550425,\quad X_z<248943.650,\quad
 \max(\|K_H\partial\|,\|\partial K_H\|)<3350737.74 .
\]

For a same northern launch place the actual distance bound **on that physical suffix**
\[
 d(t)=3(M/m)\int_t^{t_N}\sup Q_A|\delta c|,\quad
 l(t)=\epsilon_Q+\int_t^{t_N}(\sup|\delta H|+d(\tau)\sup |H_{b,X}|/Q_A)\,d\tau,\quad
 k(t)=l(t)+2(86.1/m)d(t).
\]
For every fixed row, at \(v_A(t)\) the local separation from \(h^{-1}(v_A(t))\) is at most \(2M d(t)\). The variation-measure argument above therefore integrates \(2Md(t)|D_\sigma G|/6\), plus at most two endpoint masses bounded by \(\sup 2Md(t)|G|/6\). Likewise substitution along the same ray bounds the Jacobian contribution by \(\int (\exp k(t)-1)z\sup|P_b|\,dt/m\) and the matched-coefficient contribution by \(\int[d(t)z\sup|\partial_XP_b|/Q_A+(\exp l(t)-1)z\sup|P_b|]\,dt/m\). These formulas hold with either physical orientation and after any two material stops; \(t_N\) remains the shared northern launch. The numerical suffix majorants include the whole closed starting cell. The endpoint comparison of \(Q_A/Q_b\) uses its global supremum, so an uncertain exact northern root inside the last clock interval needs no evaluation at an artificial center.

| Complete row or column charge | Certified upper bound |
|---|---:|
| Paired physical coefficient | .001221655 |
| Jacobian | .000545453 |
| Translation against the full variation, including the two endpoints | .013614749 |
| Complete opposite-foot plane body, hybrid to nominal | .015381856 |

The final native JSON with all old and new shard digests is `b70100b0522a735020a91adde392257a61bf515869a99513be9cd904bb4910ad`. The original true regular difference divided by \(m\) is below .000023090. For an equal foot take the global cutoff movement \(2\delta_v U_*/6\) (times the harmless nominal reciprocal comparison if used) and the paired physical coefficient. Adding the flat endpoint displacement to each gives the following bounds on the entire signed regular plane primitive with any physical stops:
\[
 E_{\rm opposite}<.015406,\qquad E_{\rm equal}<.002115 .
\]
Both the row and the column calculations compare the same two distinct model kernels, in the same directions. The multiplier on an equal foot has the same uniform bound as its row value.

## Complete ordered central comparison on each high Galerkin space

For clarity the second comparison model uses synthesized nominal transported labels with the **actual two normalized northern terminal functions**, the same two temporal free dictionaries, the same \(W_j\), the \(Q_b zP_b\) bare density, and its own \(V_*(s_b)\) with the same optical and material cutoffs. In both models the whole pure generator is the original true one, in the original unsheared coordinates. At order zero the dictionary keeps its genuine two heights and original positive \(W_0\). The following ordered bounds use the common \(|j|\ge L>0\) Galerkin system.

The exact temporal convention is $U′=i\Sigma W^{-1/2}M W^{-1/2}U$, with the original temporal-sign involution $\Sigma$. It commutes with $W$ and the common angular cuts; the factor $i$ and the placement of $\Sigma$ are retained in the variation-of-constants identity and have unit operator norm.


The Euler density in the true dictionary is \(v\sim \mathrm{Beta}(\kappa+\nu,1-\nu)\), \(\nu=1/6,\ \kappa=3|j|/\Omega\). Its carrier-stripped factor is \([(1+v)/2+i\rho(1-v)\cot(\Omega s)/2]^{-\nu}\). Differentiation in \(\theta_0=\Omega s\) gives absolute derivative at most \(\nu2^\nu(1-v)\csc^2\theta_0\), since the real denominator is at least \((1+v)/2\). Its expectation uses \(E(1-v)=(1-\nu)/(1+\kappa)\). The complete variation on \(I\), together with \(|a_j(s_l)|\le1+5/[36(1+\kappa)]\), is bounded by
\[
 b_L=1+\frac{1.270}{1+3L/4.59}.
\]
Indeed \(\int\csc^2\theta_0\,d\theta_0\le1/\theta_l+1/(\pi-\theta_h)<7.25\) from the original \(S\)-bracket. Every output branch has two input branches on the same foot and two on its opposite foot. The Abel expansion with additional optical cuts described above and the four-by-four row/column norm bound give a cumulative true-minus-model numerator bound
\(C_L=2b_L^2(.015406+.002115)\), including both signs and their original carriers. This is a bound on the operator primitive up to **every** intermediate true physical time, not an absolute pointwise majorant for the generator difference.

For a common nonnegative mass majorant of the two generators use \(m_b=m\exp(-.000000439)\), \(M_b=M\exp(.000000439)\), valid on either nominal foot at every point by its common true northern launch. For each branch the Abel bound \(b_L/\sqrt{m_b}\) reads from label measure to \(Q_i dX\); after an optical truncation the triangle inequality is unchanged because each extra indicator has norm at most one. The four-group synthesis has norm at most \(2 b_L/\sqrt{m_b}\). In the same material measure the flat term has density \(z r_+^i r_-^i V_*(s_i)\), bounded above by \(z M_b^2\sup_I |V_*|\). The two true clocks imply \(\int z\,dt\le .700/m\) on the whole physical band. For \(i=A\), add the measured pointwise lambda-variation majorant on its actual support. At each time the true and nominal bare \(P_b\) terms use a common maximum on the same enlarged support established above. Keep the full pure generator in both evolutions with its earlier leaf bound. Thus the two numerator norms admit a common pointwise majorant whose integral is below
\[
 g_L=\frac{4 b_L^2}{m_b}
      \left[692.550425+96 M_b^2(.700/m)+.000017017\right]
       +4(1.433928)^2\,3.628726 .
\]
This is the physical-time integral of a shared majorant, so the complementary left and right time segments cost \(\exp(g_L/(6L))\). In the variation-of-constants integral between \(a,b\), integrate the primitive \(F(t)=\int_a^t(M_A-M_b)\,dt\) by parts. Its terminal contribution costs \(C_L\) times that exponential. Differentiating the two weighted propagators, respectively \(W^{1/2}U_A(b,t)W^{-1/2}\) and \(W^{-1/2}U_b(t,a)W^{1/2}\), inserts the corresponding \(W^{-1}\) and the numerator with its actual sign \(\Sigma\). Each derivative costs at most \(g_L/(6L)\) times the same exponential and primitive price. On finite masks the integration is ordinary matrix integration. Uniform bounds on the bounded generators and strong Galerkin limits extend the weighted estimate to any common high mask. We obtain
\[
 \|W^{1/2}(U_A-U_b)W^{1/2}\|
       \le C_L[1+2g_L/(6L)]\exp[g_L/(6L)] .
\]
At \(L=355,1024,4096,16384,75000\) this gives respectively \(1.604,\ .183,\ .058,\ .041,\ .037\) as outward bounds. The smaller .00395 at \(L=355\) from the preceding coefficient-only comparison keeps the two actual material maps. The present comparison additionally replaces both material flows on the regular term. Propagation through the omitted low orders, the true exterior pieces and full cap graphs, all three controls, and the boundary rows remain required for the physical Schur inverse.
