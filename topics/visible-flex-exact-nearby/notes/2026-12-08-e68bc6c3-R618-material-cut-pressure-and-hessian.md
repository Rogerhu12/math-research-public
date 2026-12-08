# Both natural trace boundaries of the phase-bordered meridional response

At the explicit R607 Cauchy-matched rotation lock consider the complete \(0,\ldots,354\) response to the actual unaugmented Gauss source and zero phase datum in [R618](../results/R618-the-complete-original-control-meridional-phase-system-at-the-explicit-rotation-lock.md). All original radial functions, both scalar parameters, both gauges, the original shell control, its mean calibrations and the full exterior polar maps enter the estimate.

| True cut | \(U_{1.01}\) | Normalized mean | Normalized slope | Real normalized angular derivative of slope |
|---|---:|---:|---:|---:|
| South | .001132446 | \(1.027685\,10^{-13}\) | .000599064 | .001754159 |
| North | .005516120 | \(5.640777\,10^{-13}\) | .002918028 | .008544470 |

The corresponding upper bounds for the eight real physical jets are

| Cut | \(|h|\) | \(|h_\tau|/w\) | \(|h_\theta|/w\) | \(|H_{ss}|\) | \(|H_{s\theta}|\) | \(|H_{\theta\theta}|\) | \(|h_\tau|/w^2\) | \(|h_\theta|/w^2\) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| South | \(1.343841\,10^{-7}\) | .0000232880 | .0000220114 | .004938299 | .004909419 | .004861499 | .001267488 | .001198004 |
| North | \(1.176798\,10^{-7}\) | .0000383746 | .0000362709 | .094669228 | .015208516 | .015060068 | .003926455 | .003711205 |

The R600 \(1.01\)-weighted cut test requires .0002. The present bounds exceed it at both ends, and the eight-jet bounds likewise exceed the real .001 threshold. They are upper bounds on the actual response, so they do not establish a lower bound or failure of the underlying Newton correction.

### The two source covariances

The known field consists of the five source trials, the projected polar restoration and the actual control scalar times \(p_0+c_Sp_S+c_Np_N\), up to an overall orientation. The unit auxiliary return has no field. Using the two original physical mean trials, \(|c_S|<3.358096\,10^{-11}\), \(|c_N|<1.002192\,10^{-11}\), \(|\delta\xi|<1.349704\,10^{-8}\), and the R620 physical endpoint heights, the known \(U_e\) contributions are less than \(1.944802\,10^{-17},2.332367\,10^{-18}\), respectively. Each known normalized mean is below \(2.890226\,10^{-15}\). The projected polar lift has zero height at every original node. The same consumer read all five interior shapes of the three calibrated normal meridians and their signed endpoint shapes at the seven dyadic observations of every element. [Known-trial consumer](r508_physical_material_integral/material_terminal_calibrated_trial_observations.py). Run 48182008860, job 147887170166, artifact 16226792050, archive SHA256 07c678d4c123970020b0ba9bd9c60995a4913824bee782effb4f6334f3d58d7b.

Use the genuinely verified signed endpoint graphs: south lower and upper artifacts 16221045540 and 16227384656, north lower and upper 16224638714 and 16227643674. The consumer checks each archive SHA, cut coordinate, both signed six-port inertias and the field and virtual row errors. For each angle strip and derivative order the residual mean-square trace radius is obtained by summing the two positive orientation covariances prior to taking their square root \(K\). At each cut the reserve is \(\mu=4.79154174\,10^{-10}\), with actual remaining margins exceeding \(9.43914\,10^{-12}\) and \(9.43899\,10^{-12}\), respectively. Add \(2.27989\,10^{-13}K+2.241009\,10^{-20}\min\{2.533(4094536292)t,\ K/\sqrt{\sigma}\}\), where \(t\) is the ordinary trace norm for that same physical observation. The true complementary radial functions have zero trace at either original cut. No operator row is removed.

Write \(r_{bd}\) for the resulting upper bounds at \(b=0,.0009,.00225,.005,\ d=0,1,2\). For the common unknown real error coefficients \(e_j\), the twelve bounds give \(\sum_{j=1}^{354}(\tfrac12 n^{2d}\cosh(2nb))|e_j|^2\le r_{bd}^2,\ n=3j\). For a positive convex combination \(\lambda\) set \(W_j=\sum\lambda_{bd}\tfrac12 n^{2d}\cosh(2nb)/r_{bd}^2\). Its squared energy is at most one. The remaining \(U_e\) is therefore bounded by \(D_e^{-1}\sqrt{\sum_j[1.01^j n(n+1.003)]^2/W_j}\). The program tests all pairs with dyadic weights \(k/32,1-k/32\) and then adds the distinct known-trial result. The complete two oriented reserves, twelve mean-square upper bounds, winning convex combination and eight physical outputs are stored in artifact 16231050917, archive SHA256 a30d87239d7b433518fd47ce038466b8d5a1651496066313c6f4e136937051be, run 48188984009, job 147911504234. [Cut and complete-volume consumer](r508_physical_material_integral/material_terminal_calibrated_cut_and_volume.py).

### Free polar slopes of the full meridional response

At the explicit R607 field, write \(P=P_{0:354}\) in the physical cut angle. Let \(H_e\) and \(p_e\) be the trace and the annular outward derivative of the R618 material response to the true Gauss source and zero phase datum. Let \(D_e=w_e\rho_e|d_e|\). Define \(U_e=\sum_{j=1}^{354}1.01^j |n(n-u_e)(H_e)_j|/D_e,\ m_e=|(H_e)_0|/d_e^2\), where \(n=3j\). The normalized Wiener norm of the annular derivative satisfies
\[
 \|p_e\|_{1.01}/D_e \le .529 U_e+1.002 m_e+4.53|\gamma_e|.
\]

Indeed, the compact output and shell both vanish on the two cut germs. The physical R607 data satisfy both full regular Cauchy conditions. Therefore the source has zero cut mismatch. On differentiating the original slope primitive the variation of its multiplier between coincident endpoints is zero. After interior integration by parts the free projected trace at either cut gives
\[
  P[M(p_e-c_e)]=0,\qquad
  c_e=D\mathcal P_w(V)[H_e]+2\gamma_e(\mathcal P_w(V)-D\mathcal P_w(V)[V]).
\]
The northern sign reverses both slope terms. The southern \(\gamma_e\) vanishes. The finite pressure and height traces are well-defined by the continuous projected radial equation, and \(p_e\in\mathrm{ran}(P)\). The exterior derivative \(c_e\) here is the complete regular cap response.

The exact R597 cut formulas give \(M/M_0=(1+a)(1+D)^{-2}\) with scalar \(M_0\ne0\). The R484 bounds at the actual R607 cap input give \(\|a\|_{1.01}\le.003(1+.013)\) and \(\|D\|_{1.01}\le.0000012\). Hence
\[
 \epsilon=\|M/M_0-1\|_{1.01}
 \le(1+.003039)(1-.0000012)^{-2}-1<.003041408.
\]
Set \(Q=I-P\). The Neumann series gives
\[
 p_e=P c_e+[P(M/M_0)P]^{-1}P(M/M_0-1)Qc_e .
\]
The second term costs at most \(\epsilon(1-\epsilon)^{-1}\|Qc_e\|_{1.01}\). Since its multiplier is less than one and the retained and omitted parts of \(c_e\) have disjoint angular support, \(\|p_e\|_{1.01}\le\|c_e\|_{1.01}\). This includes every exterior product before projection. The R484/R597 first variation gives \(\|D\mathcal P_w(V)[H_e]\|_{1.01}/D_e \le .529U_e+1.002m_e\). The original cut bounds \(u_e>.9997,\ \rho_e/w_e>.63428,\ |d_e|>2.09\) give \(P_0<1.7571\), while the actual normalized angular and mean inputs obey \(T_0<.00296745,\ M_0^v<.502\). These bounds follow from the same R484 center and support formula as the R597 homogeneous-scale row. Consequently \(2(P_0+.529 T_0+1.002M_0^v)<4.53\). This proves the displayed bound. In using the two cut radii, the direct annular radial observation and this full natural-cap estimate may be intersected. All other rows of R618 and the genuine north scale are retained.

The angular derivative of the slope has a separate real Wiener estimate,
\[
 \|\partial_\theta p_e\|_{1}/D_e \le1.549\,U_e+.0163\,m_e+.0700\,|\gamma_e| .
\]
To see the gain of one derivative, take the angular derivative of the full R597 output formula (12). In the fixed normalization its oscillatory derivative is \(u V_\theta/(w\rho d_A)+e^\zeta B(1+D)\), with \(\zeta=\log|d/d_A|\). At the given field \(\zeta=0\). For a scalar increment, write \(x=|\dot\zeta|\), \(y=\|\dot A\|_{1.01}\) in the curvature chart. The R597 mean and angular inversions give \(x\le(m+.000426 U)/(1-.00080284)\), \(y\le U/.989153+.003000411x\). The derivative of the physical term costs at most \(U/2\) since the first physical frequency is three. Differentiating the last product adds at most
\[
 [1.0315(1+.0000012)+.0030945(.000343201)]y+
 .0030945(1+.0000012+.0000004128)x.
\]
This gives \(1.542817 U+.006195m\). At the base, the angle derivative of the unvaried slope costs at most \(T_0/2+.0030945(1+.0000012)\). Thus the true joint exterior derivative, including the north homothety, costs at most \(1.542817U+.006195m+.024533|\gamma|\). Finally \(\sup_{j\ge1}3j/1.01^j<112\) (maximize \(3x e^{-x\log(1.01)}\)). Hence the *real* Wiener norm of \(\partial_\theta(M/M_0)\) is at most \(112\epsilon\). Differentiate the original projected pressure equation. For the derivative input the same compression is a contraction in the real Wiener norm (with odd angular parity). In addition there is a commutator \([P(M/M_0)P]^{-1}P[\partial_\theta(M/M_0)(c_e-p_e)]\). The preceding exact equation gives \(\|c_e-p_e\|_{1}\le(1-\epsilon)^{-1}\|Qc_e\|_{1}\le (1-\epsilon)^{-1}1.01^{-355}\|c_e\|_{1.01}\). Hence the commutator costs \(112\epsilon\,1.01^{-355}/(1-\epsilon)^2<.010020\) times the full exterior slope bound. Combining the three coefficients gives the stated result. This proves the stated angle derivative bound. Both inequalities concern the exact finite meridional response and the infinite exterior polar maps.


### Eight real angular and radial slots on the cut

All quantities in this paragraph are evaluated on the actual cut. Put \(q=\rho/w\) and \(M_0=q/|d_A|^2>0\). Equations (6) and (12) of R597 give
\[
 M=(p_{A,\theta}-uV_{A,\theta})/w^2=d_Aq B(1+D),\qquad
 C=d_Aq(1+a)(1+D),\qquad W=d_A^2(1+D)^2 .
\]
The explicit R607 field matches each genuine polar solution in \(C^2\); hence \(F=XC-M^2-KW=0\) pointwise on that cut. It follows exactly that \(X/C=(B^2+K/q^2)/(1+a)^2\). The positive radial coefficient is \(A=-JC=M_0(1+a)/(1+D)^2\). In the real unweighted Wiener norm the three ratios \(\|JM\|/M_0,\|JX\|/M_0,\|J\|/M_0\) are therefore bounded respectively by
\[
 j_M=\frac{.0030945}{(1-.0000012)^2},\qquad
 j_X=\frac{.0030945^2+K_+/q_-^2}{(1-.003039)(1-.0000012)^2},\qquad
 j_0=\frac1{2.09q_-(1-.0000012)^3}.
\]
Here \(K_+=.999001\) or \(2.511\), and \(|K|\le K_+\) follows from the original polar coefficient table and the already enclosed northern constant scale. The projection has Wiener norm one and the inverse of \(PAP\) costs at most \(1/[M_0(1-.003041408)]\) in the same norm.

Take \(q_-,q_+=(.99798,.99801)\) or \((.63428,.63471)\) at the south or north cut. Write \(d_+=2.12,\ b=q_+d_+,\ D_+=.000712,.000128\), respectively. The recorded height, slope, and angular-slope radii \(U,m,p,t\) then give \(\|h\|\le d_+^2m+D_+ U/6\), \(\|h_\theta\|\le D_+ U/2\), \(\|h_{\theta\theta}\|\le1.5D_+ U\), \(\|h_\tau\|\le D_+p\), and \(\|h_{\tau\theta}\|\le D_+t\), since \(n/(n-u)\le1.5\) and \(n-u\ge2\). In particular \(H_{s\theta},H_{\theta\theta}\) cost at most \(b(t+.5U)\) and \(b(1.5U+p)\).

Apply the original Codazzi identity for \(P(AH_{ss})\) on this cut. The compact output vanishes near the cut. The metric is constant there, so its differentiated radial slot vanishes, while its value slot still costs
\[
 2|\gamma|\{j_X+1.003042+2K_+j_0[d_+^2(.502)+D_+(.00296745)/6]\}.
\]
The actual \((p_Ah_\tau+a_Ah_\theta)/w^2\) contribution is bounded by \(bD_+[1.7571p+.00296745U/4]\), before multiplying by \(2|K|j_0\). The original frozen column has real angular \(L^2\) norm at most \(2w_b^2J_b\), \(w_b/w<1.00001,\ J_b<2\) there. Its retained Wiener cost, after dividing by \(M_0w^2\), is at most \(\sqrt{709}\,4.0001d_+^2|\delta\kappa|/q_-\). Add these terms, the \(2j_M\|H_{s\theta}\|+j_X\|H_{\theta\theta}\|+2|K|j_0\|h\|\) terms and the inverse factor \(1/(1-.003041408)\) as in the executable consumer. The resulting number bounds the annular one-sided value of the last second derivative. The separate source estimates on every adjacent cell remain in force there.
