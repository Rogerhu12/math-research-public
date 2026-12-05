# The ring-class spectrum of the original primitive cyclic sums

Fix $d=137$ or $219$, $K=\mathbf Q(i)$, $O=\mathbf Z[i]$, the individual original period $\Omega_d=\Omega/\sqrt d$ for $\Lambda=\Omega O$, and $s_d=\bar\lambda\sqrt d$, $f_0=d\bar\lambda$ as in R31. Keep the actual generators $P_m,Q_m$ and the table $V_m(s)=\sum_{v\in(\mathbf Z/L)^\times}g([v](sP_m+Q_m))$ of R32 (5), with $L=p^m$, $g=(f_d+f_d\circ[i])/(2s_d)$ and a sufficiently large split study prime $p=\pi\bar\pi$. Use the original finite ray group and the connected and étale projections $b_+,b_-$ of a Gaussian element modulo $L$. Thus $P_m=\Omega (h_{+,m},0)/L$ and $Q_m=\Omega(0,h_{-,m})/L$ in $L^{-1}\Lambda/\Lambda$, with $h_{+,m},h_{-,m}\in(\mathbf Z/L)^\times$. Put
\[
             H_m=\frac{f_{0,+}h_{+,m}}{f_{0,-}h_{-,m}} .
\]
For each even character $\chi$ of $(\mathbf Z/L)^\times$, define the ring class character $\chi_{\rm ac}((b))=\chi(b_+/b_-)$ on ideals coprime to $p$. This is independent of the choice of generator since a Gaussian unit changes $b_+/b_-$ by $\pm1$. Let $\psi_d$ be the original Gaussian Hecke character of $E_d$. The complete finite spectrum is
\[
 \sum_{s\in(\mathbf Z/L)^\times}\overline{\chi}(s)V_m(s)
   =-\frac{4L}{\Omega_d}\chi(H_m)
                    L^{(p)}(1,\bar\psi_d\bar\chi_{\rm ac}) .          \tag{1}
\]
Here $L^{(p)}$ omits exactly the two primes over $p$ and keeps the original primitive conductor at the old primes. For nontrivial even $\chi$ the two $p$-places are already ramified at the conductor of $\chi$. For $\chi=1$ the right side vanishes since the original central value vanishes. Odd characters give zero because the $[i]$ symmetry of $g$ sends slope $s$ to $-s$. For an original primitive principal character modulo $L$, the value of the R32 product-pushed measure is
\[
     -\frac{4r^m}{\Omega_d}\overline\chi(-1)\tau_L(\chi)
                     \chi(H_m)L(1,\bar\psi_d\bar\chi_{\rm ac}),      \tag{2}
\]
where $r=(p/d)/\bar\pi$, $\tau_L(\chi)=\sum_z\chi(z)\zeta_L^z$, and the sum in the Gauss factor runs over units. The character phase in (1) cannot be substituted for this Gauss factor.

## Actual cyclic quotients and their orders

Write $C_s=\langle sP_m+Q_m\rangle$ and $\Lambda_s=\Lambda+\mathbf Z(sP_m+Q_m)$ using lifts to $\mathbf C$. Every endomorphism of $\mathbf C/\Lambda_s$ lies in the maximal order $O$ since this quotient is isogenous to $\mathbf C/\Lambda$ and its endomorphisms are integral. For $\alpha\in O$, preservation of $\Lambda_s$ is equivalent to preservation of its cyclic line modulo $L$. For unit $s$ this requires $\alpha_+=\alpha_-\bmod L$, so the endomorphism ring is $O_L=\mathbf Z+LO$. If $\Lambda_s$ and $\Lambda_t$ are equivalent, the scaling factor $k$ lies in $K^\times$ after canceling the common $\Omega$. At all primes away from $p$ the two lattices coincide locally. Each of the two local projections at $p$ is $p^{-m}\mathbf Z_p$ for both lattices, so both components of $k$ are units. Thus $k\in O^\times=\mu_4$ and $t=\pm s$. The converse follows by $[i]$. These are the full ring-class packet since the conductor exact sequence gives
\[
 \operatorname{Pic}(O_L)
    \simeq (O/L)^\times/((\mathbf Z/L)^\times\operatorname{im}O^\times)
    \simeq(\mathbf Z/L)^\times/\{\pm1\}.
\]
Equivalently, extend an invertible $O_L$-ideal prime to $L$ to the principal $O$-ideal $(b)$ and record $b_+/b_-$; the ratio is trivial modulo $\pm1$ precisely for ideals principal in $O_L$ after changing generator by a Gaussian unit. CRT gives all ratios. The actual CM reciprocity on $E[L]$ acts by a Gaussian generator primary at the old dyadic conductor, whose two components give exactly this slope action. In particular $V_m(s)$ on unit slopes is a ring class orbit of algebraic values. It can have extra stabilizers as an individual number.

Putting $T_m(s)=\sum_{U\in C_s}g(U)$, the primitive trace is $V_m(s)=T_m(s)-T_{m-1}(s\bar\pi^{-2})$ (with $T_0=g(O)$). Indeed $pP_m=[\bar\pi^{-1}]P_{m-1}$ and $pQ_m=[\pi]Q_{m-1}$, and on the étale line the last scalar is $\bar\pi$ in the chosen connected embedding. The ratio $h_{+,m}/h_{-,m}$ therefore changes by $\bar\pi^{-2}$ on passage from layer $m$ to $m+1$, reduced modulo $p^m$. Thus the $\bar\pi^{2m}H_m$ are the reductions of a single $p$-adic unit. The fixed factor $f_{0,+}/f_{0,-}$ belongs to $\mu_4$ and vanishes under a principal character. The original $H_m$ is retained in (1).

## The old residues and the sign

Let $U_\Lambda(Z)=\zeta_\Lambda(Z)-\bar Z/\mathcal A$, $\mathcal A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$. Its continuation from $\sum_{\delta\in\Lambda}\overline{Z+\delta}|Z+\delta|^{-2w}$ at $w=1$ is the standard Eisenstein–Kronecker identity recalled in R11, §The cyclic Fourier transform. The complete old poles $A=a\Omega/f_0$ have residues $r_A=\theta(a)/s_d$, where $\theta(a)=u(a)(Na/d)$ on the units and zero elsewhere, and $u(a)\in\mu_4$ is the specified dyadic residue. These are exactly the original residues of [c9c9 R46, §The old finite transform](../../Astra-ShaPair-c9c9d1e4-20261205/results/R46-one-wild-and-one-tame-direction-in-the-original-quadratic-mazur-tate-element.md). Their sum is zero, so the function $\sum_A r_A U_\Lambda(Z-A)$ is meromorphic and agrees with $g$ up to a constant. Its sum of all translates by $E[f_0]$ vanishes identically, by the same zero sum and reindexing. The corresponding translate sum of $g$ vanishes by that c9c9 R46 calculation after (3). This proves
\[
                         g(Z)=\sum_A r_A U_\Lambda(Z-A)               \tag{3}
\]
with no constant term.

Use (3) at $Z=\Omega v(sh_{+,m},h_{-,m})/L$. First perform the series manipulation with $\Re w>3/2$, then continue to $w=1$. Group the Gaussian integers $b$ by residue
\[
           b\equiv f_0v(sh_{+,m},h_{-,m})-La \pmod {Lf_0}.
\]
For unit $v,s$ the $p$-components of $b$ are units. Conversely, every Gaussian $b$ prime to $Lf_0$ determines unique $a,v,s$ in these residues. Then
\[
        \theta(a)=-\theta(b),\qquad s=(b_+/b_-)/H_m.
\]
The first equality uses $\theta(-1)=-1$ and $\theta(L)=1$: the integer $L$ is primary (as $p\equiv1\bmod4$), with square Gaussian norm $L^2$. The second gives precisely the factor $\chi(H_m)$ after applying $\bar\chi(s)$. The scaling of the continued summand at $w=1$ is $Lf_0/\Omega$ times $\bar b/|b|^2$, as the complex starting argument is $\Omega b/(Lf_0)$. Finally $\bar\psi_d((b))=\theta(b)\bar b$, all four unit associates have equal summand, and $f_0/(\Omega s_d)=1/\Omega_d$. This proves (1). The primitive part in (2) follows from summing R32 (5) against $\chi(z)$. The finite Gauss sum on $z$ vanishes off the unit slopes and equals $\bar\chi(-s)\tau_L(\chi)$ on them.

In the chosen complex embedding, the Fourier eigenvalues of minus the phase-shifted $V_m$ at unit slopes are nonnegative. Indeed the unitary automorphic induction of each nontrivial Hecke twist here is cuspidal (its two archimedean types are different), with trivial central character (the finite angular twist is trivial on rational ideles). Apply [Lapid–Rallis, Theorem 1 and its $n=2$ observation](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n3-p05.pdf) to obtain $L(1,\bar\psi_d\bar\chi_{\rm ac})\ge0$. The principal trivial term is zero. This applies to the dephased primitive cyclic trace in (1). Formula (2) shows the extra factor in the true product-pushed character value.

For a primitive principal character, \(\tau_L(\chi)\) and its complex conjugate belong to the same \(p\)-power cyclotomic field, which has a unique place over \(p\). Their product is \(L\), so \(v_p(\tau_L(\chi))=m/2\). In particular the Gauss factor in (2) is not an integral unit. The positivity just proved is for the exact central spectrum after its stated phase change, and does not assert positivity or nonvanishing of the original quadratic logarithmic moment. Fixed-prime nonvanishing theorems require a separate comparison with (2) and do not themselves supply infinitely many study primes.
