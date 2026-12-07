# Testing a complete polar flux discrepancy against an interior wave error

Let $m=5.45176731631273$ and use physical material angle and inward time on each half. Take the two R540 media or the genuine R556 $P_3,\alpha_{1693}$ solution. Suppose $Z_e$ has height zero and arbitrary raw conormal $\Delta\in L^2$ at root $e$, and $u$ is the error of the opposite trial with zero Cauchy data at the other root and sources $b=(s,r)$. Define $E_4$ as the R558 strong norm with height weight $\omega=4$, and define $B^2=\langle a r^2+D s_\theta^2+.65s^2\rangle$. Then the complete mixed error satisfies
$$
 |\langle\Delta,u_h(e)\rangle|
 \le \|\Delta\|_2\left[
 .3951 C_e E_4(u(m))+
 \int_e^m \left(1.20 C_e B(b)+J_e\|s\|_2\right)|d\tau|
 \right].
$$
Both operators retain the constant mode and all physical angular frequencies. The four pairs $(C_e,J_e)$ may be taken as follows.

| Physical medium | South | North |
|---|---:|---:|
| R540 | $(8.91449,8.24)$ | $(7.04914,5.49)$ |
| R556 | $(9.31717,5.66)$ | $(7.18630,4.80)$ |

If the raw conormal has only physical material indices $j\ge8$ in frequencies $3j$, one may replace $C_e$ by $1.330,1.270$ in the R540 row and by $1.429,1.393$ in the R556 row. The bare term $J_e\|s\|_2$ remains. There is also a homogeneous bound $E_4(t)\le G E_4(t_0)$ for $e\le t_0\le t\le m$ in inward order. The sharp enclosing $G$ from the same data are $6.05310,1.93250$ and $6.08886,1.92399$ respectively.

Write the physical primitive $\phi=\partial_\theta^{-1}(p-\bar p)$ and use $E_0^2=\langle h^2/a+\phi^2/(\kappa D)\rangle+\bar p^2/\kappa$. In each of the published critical impulse estimates, select the optimizing cutoff $t_n$ for weak weight $\mu=1$ at every dyadic band. For times before $t_n$ subtract the explicit zero-height transported density $X_{e,t*}\Delta_n$. For later times subtract zero. The error energy on any partial interval is bounded by exactly the previously priced cost to $m$: the integrated logarithmic majorants are nonnegative, the height source runs only before the cutoff, and the impulse at the cutoff is counted when it occurs. At $m$ no bare term remains (use the interior cutoff from the verifier). Cauchy–Schwarz in the orthogonal *input* bands gives $C_e^2=\sum_n C_{e,n}^2$; no orthogonality after transport is assumed. The code uses the infinite geometric tail of the genuine critical certificate. Inward time up to any chosen $t$ leaves a bare part equal to the push-forward of one orthogonal projection of $\Delta$; every band uses the same physical drift, even though the cutoff times differ.

If $J_X=\partial_\theta X_{e,t}$, conservation gives $Q(t,X)J_X=Q(e)\exp(\int_e^t\mathcal H)$ on the material drift. Indeed $Qc_\pm=Qc_0\pm\sqrt\kappa$, so the three fluxes have exactly the same physical angular divergence. Consequently $\|X_{e,t*}P\|_2\le J_e\|P\|_2$. Use $Q<1.724(7.62)/\sqrt{.629}<16.565$. For R540 the inward negative part of $\mathcal H$ integrates to less than $1.061,.296$ by the signed diagonal estimate $-2\mathcal H=g_D-g_A$ in the physical energy. For R556 use R561's complete forward bounds on the negative and positive parts, $.256965,.006055$, with the positive part on the reversed northern half. Combine these with the actual turning density lower bounds $.7053,.7416$ and $.67116,.72563$.

At the middle, integration by parts in $\theta$ gives $|\Omega(Z_e,u)|\le\sqrt{\kappa_m}\max(1,\sqrt{\langle a_m\rangle/4})\,E_0(Z_e)E_4(u)$. Both complete critical runs give $\kappa_m<.156074$, $a_m<3.100$. At other sections, pairing the error part of $Z_e$ with $(s,r)$ in the same way gives at most $\max(1,\sqrt\kappa,\sqrt{\kappa/.65})E_0 B$; $\kappa<.92$ suffices. Its bare part pairs only with the height source. Integrate the exact Wronskian identity from the root to $m$. This proves the assertion first on finite inputs, hence on the full trace space by density. At the R556 point the source here is the raw source; under the exact momentum shear it is $(\tilde s,\tilde r-\beta\tilde s)$.

The [calculator](r508_physical_material_integral/distributed_impulse_price.py) reads the already checked full signed critical outputs. R540 uses run 47772187701, jobs 146471003202 and 146471003466. R556 uses run 47777342691, jobs 146487662319 and 146487662701. The [R547 signed diagonal receipt](2026-12-07-e68bc6c3-R547-critical-l2-propagation-receipt.json) and [R556 critical-momentum receipt](2026-12-07-e68bc6c3-R556-critical-momentum-receipt.json) fix the root and common section. Actual block entries still require the source integrals for their own waves.
