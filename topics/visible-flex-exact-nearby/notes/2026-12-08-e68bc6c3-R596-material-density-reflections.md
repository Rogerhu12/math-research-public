# The material density system and its finite angular history

At the [Cauchy-matched R596 field](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md), set \(p_b=v_\tau,\ a_b=v_\theta,\ u=(\log w)',\ k=w^2K,\ z=\sqrt{-k}\). Use physical curvature \(K\), full defect \(F=SC-M^2-KW\), \(A=-C/W^{3/2}, B=M/W^{3/2}\), \(V=w^2(2K+3F/W)/W^{3/2}\) and \(L Y=\operatorname{div}(G\nabla Y)+VY\). In the negative band let \(Y=sU,\ s=\sqrt{wW}\), \(c_0=-M/C,\ Q=w(-C)/\sqrt W\). The first row of \(s^2G\) is \((Q,Qc_0)\), and its determinant is exactly \(-z^2(\tau)\). Further,
\[
 sG\nabla s={u\over2}(Q,Qc_0)+{wK\over\sqrt W}(p_b,a_b)+Qf(1,c_0)
            =L_0+Qf(1,c_0),\qquad f=-p_b F/(CW).
\]
Indeed \(W_\tau=-2(p_bS+a_bM),\ W_\theta=-2(p_bM+a_bC)\) and \(G^{\theta\theta}=(-S+F/C)/W^{3/2}\).

Choose the reflection-symmetric material angle \(\phi_\theta=Q/q,\ q=\langle Q\rangle_\theta\), with physical period \(2\pi/3\). Set \(b=\phi_\tau+c_0\phi_\theta\) and \(\mathcal H=u S/C+p_bF/(WC)\). The equation \(\partial_\tau Q+\partial_\theta(Qc_0)=Q\mathcal H\) gives \(b_\phi=\mathcal H-\langle Q\mathcal H\rangle/q,\ q'=\langle Q\mathcal H\rangle\). Define
\[
 m_0=[s^2V+\operatorname{div} L_0-(sG\nabla s)\cdot\nabla\log s]/Q,\quad
 P=q(U_\tau+bU_\phi)+q f U.
\]
The divergence defining \(m_0\) is in the original material coordinates. The exact equations at fixed \(\phi\) are
\[
 U_\tau+bU_\phi=P/q-fU,\qquad
 P_\tau+\partial_\phi(bP-z^2U_\phi/q)=fP-q(m_0+f^2)U.             \tag{1}
\]
Multiplying \(L(sU)\) by \(s\) gives divergence coefficient \(s^2G\) and potential \(s^2V+\operatorname{div}(sG\nabla s)-(sG\nabla s)\cdot\nabla\log s\). The \(F\) divergence transforms to \(\partial_\tau(qf)+\partial_\phi(bqf)\), which cancels in (1). The endpoint height is \(Y/s\), and its new forward momentum is \((q/Q)[s p_Y-(A s_\tau+B s_\theta)Y]+q f U\). This specifies the action on the complete incident cap graphs, including their attached Robin terms and the actual northern adjoint.

In the interior set \(R_\pm=(P\pm zU_\phi)/\sqrt z\). Differentiating (1) gives
\[
 \partial_\tau R_\pm+\partial_\phi[(b\mp z/q)R_\pm]
  =(f-z'/(2z))R_\mp-[q(m_0+f^2)\pm z f_\phi]U/\sqrt z.          \tag{2}
\]
Write \(C_0=2\sqrt z\langle U\rangle\) and \(I_\phi\) for the periodic zero-mean primitive. Then \(U/\sqrt z=[C_0+I_\phi(R_+-R_-)]/(2z)\) and
\[
 C_0'=(z'/(2z)-\langle f\rangle)C_0+
 (z/q)\langle R_++R_-\rangle+\langle(b_\phi-f)I_\phi(R_+-R_-)\rangle .
\]
Thus both density transports are actual acoustic characteristics; the principal reflection \( -z'/(2z)\) depends only on material time, and the independent height mean is retained. Use the regular variables in (1) at the turns.

**Physical coefficients.** Put \(a_m=q|m_0+f^2|+z|f_\phi|\). The first three columns are integrated over the complete respective half and the last from distance .00014 to the common middle. Each bound is strict.

| half | \(\int\sup|b_\phi|\) | \(\int\sup|f|\) | \(\int\sup a_m/(2z)\) | \(\int |z'|/(2z)\) |
|---|---:|---:|---:|---:|
| south | .357391 | .0013361 | 54.253214 | 2.811687 |
| north | .137078 | .0017839 | 21.183932 | 2.212582 |

The [coefficient consumer](r508_physical_material_integral/matched_density_halfwaves.py) uses the 2952 R592 closed rows, both linear root germs, and the clipped curvature boxes. The signed density rates and real northern mean give \(.69<q<1.5\). The complete complex bound \(H_{\rm abs}\) separately bounds \(f\) on physical width .0037, and the smaller real price \(f_0\) uses \(|F|<.00061\). Three lines and Cauchy at radius \(.0037/\max(1,\log(H_{\rm abs}/f_0))\) give \(|f_\phi|\le q\sup|1/Q|\,e f_0\max(1,\log(H_{\rm abs}/f_0))/.0037\). Expand
\[
 m_0=-w^2(2K+3F/W)/C+(z^2+u\mathcal H)/2
 -[K'p_b+uKp_b/2+Kw^2(S+C+2)]/C
 +K(p_bW_\tau+a_bW_\theta)/(CW)
 -(u/2+f)[u/2-p_b(KW+F)/(CW)].
\]
The three absolute contributions to \(m_0+f^2\) have weights \(1,z^2,z|z'|\). The integrals of \(1/z\) and the total variation of \(z\) use the [two physical Perron gains and overlapping true root bounds](2026-12-08-e68bc6c3-R596-four-trace-causal-closure.md). The last column uses \(\frac12\log(.3951/\sqrt{\mu(.00014)})+\log G\); the displayed upward rounding includes a \(4\,10^{-12}\) reference root shift. [Run 48040396862, artifact 16158177260](https://github.com/Rogerhu12/math-research-public/actions/runs/48040396862), complete JSON + LF SHA256 `abfa658570eed9f45856e3d0cc5a1042bebdca65909c9501155ec1a762cbe284`.

**A reduced causal equation.** On the indicated middle interval give \(X=(R_+,R_-,C_0)\) norm \(\max(\|R_+\|_2,\|R_-\|_2,3.5|C_0|)\). Take the two free density transports of (2) and identity on the mean, with remaining matrix \(K_0(\tau)\). Along an ordered partition the product of free operator bounds is at most \(\exp(\frac12\int\sup |b_\phi|)<\exp(.248)\), independent of the number of insertions. By the [complete moments](2026-12-08-e68bc6c3-R596-four-independent-characteristic-traces.md), \(\int z/q\le\sqrt{1.560(2.555)}/.69<2.894\). The periodic primitive costs \(1/3\). The table gives
\[
 \int\|K_0\|<5.024269+.003121+(2/3+1/3.5)75.437146+
 3.5[2(2.894)+2(.494469+.003121)/3]<99 .
\]
The entire full middle transfer through 400 ordered insertions therefore has operator tail below \(1.2\,10^{-71}\).

Let \(Q_h=\operatorname{diag}(\Pi_{|j|\ge355},\Pi_{|j|\ge355},0)\) at the **input** of an insertion. Both direct mean inputs disappear and \(I_\phi\) then costs \(1/(3\cdot355)\). Thus \(\int\|K_0 Q_h\|<5.024269+.003121+[2(75.437146)+7(.494469+.003121)]/(3\cdot355)<5.173\). For the evolution \(G_h\) with these insertions, 36 ordered terms give a tail below \(2.77\,10^{-17}\). In either case the estimate is \(\exp(.248)A^{n+1}/[(n+1)!(1-A/(n+2))]\). The exact solution satisfies
\[
 X(t)=G_h(t,s)X(s)+\int_s^t G_h(t,r)K_0(r)(1-Q_h)X(r)\,dr.
\]
Projecting this equation by \(1-Q_h\) leaves two low angular histories \(0,\ldots,354\), both orientations, and one scalar history. Every passage through low orders during the *free* transport is still included in \(G_h\). These histories use the time-dependent \(\phi\) coordinate. The true two end layers, both cap maps, the change to R606's physical \(\theta\) head, the scalar rows and the finite matching gap still require their own composition.
