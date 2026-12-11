# R2095 — The nonzero ordinary first derivative of the oriented elliptic unit of two rank-two curves

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-nonzero-ordinary-first-derivative-of-the-oriented-elliptic-unit-of-two-rank-two-curves.md)。以下保留全部证明正文。

# The nonzero ordinary first derivative of the oriented elliptic unit of two rank-two curves

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\lambda=2+\delta$ and $E_1:y^2=x^3+1$. The [common degree-360 construction](../notes/2026-12-08-both-rank-two-measures-at-the-same-primitive-label-and-the-exact-norm-of-their-elliptic-unit.md) gives the rank-two sections $s_A=-(27/64)s_{225}(2z)$ and $s_B=h_{-200}(\delta z)$. Their mass ratio at every primitive label $c$ on the opposite ordinary $V^k$-axis is $b^A_{k,c}/b^B_{k,c}=U(Q_{k,c})$. Here $U=\rho/\rho_0$, where
$
 I=(4\delta,10,2\lambda,2\bar\lambda),\quad J=(\delta,5\delta,3\lambda,3\bar\lambda),
 \quad \rho(z)={\prod_{a\in I}\sigma(az)\over\prod_{b\in J}\sigma(bz)},
 \quad \rho(O)=\rho_0=-32\delta/27 .
$
Take one of the sufficiently large good split primes on the fixed ray in that construction, including the hypothesis that $[V]$ fixes the old support. Write $p=\pi V$, $V=\bar\pi$ and $\mathfrak p=(\pi)$. The same source proves the exact norm identity $N_V\rho=\rho$ in this normalization, and the parent labels obey $[V]Q_{k+1,c'}=[\pi]Q_{k,c}$. Write $G_k=(\mathcal O_K/(V^k))^\times$. The [primitive conductor calculation](../notes/2026-12-11-the-exact-conductor-of-every-primitive-logarithmic-character-of-the-ratio-of-two-rank-two-ordinary-measures.md) treats the same physical logarithm on the nontrivial ray components.

Unlike a Haar row, the logarithm of the **unnormalized** mass ratio has an integral norm-compatible distribution. Use the embedding $\mathcal O_K\hookrightarrow\mathbf Z_p$ at $V$ to multiply division labels. Put $\ell_V(a)=\log_V(a)/\log_p(1+p)$ on its units. Logarithms of actual values are still taken at the physical place $\mathfrak p$. Write
$$
 P'_{k,c}=Q_{k,\pi^{-k}c},\qquad R_k(c)=\log_{\mathfrak p}\rho(P'_{k,c}),
 \qquad \rho=\rho_0 U,\quad c\in G_k .
$$
In particular $\pi^{-k}$ is a unit at $V$. The actual label relation gives $[V]P'_{k+1,c'}=P'_{k,c}$ for $c'\equiv c\bmod V^k$. Thus the norm identity $N_V\rho=\rho$ proves $\sum_{c'\mapsto c}R_{k+1}(c')=R_k(c)$. The values are uniformly bounded: at the physical place the opposite prime-power torsion extends étale and lies in the maximal unramified local extension, where every unit has its logarithm in $p\mathcal O$. All horizontal supports have fixed old order and the theta ratio is a unit at these points. We obtain a bounded measure $R$ on $\mathbf Z_p^\times$, with values in the ring of integers of the completed unramified field. Its total mass is zero: evaluating $N_V\rho=\rho$ at $O$ gives $\prod_{T\in E[V]\setminus\{O\}}\rho(T)=1$.

For the trivial tame part use $R(X)=\int(1+X)^{\ell_V(c)}\,dR(c)$. Its genuine first derivative is
$$
                 R'(0)=-\ell_V(\rho_0)\log_{\mathfrak p}V\ne0.         \tag{7}
$$
To prove this without dividing by a varying torsion-field degree, take a fixed odd integer $s>1$ with $p\nmid s$ and set
$$
 F_s(z)=\frac{\sigma(sz)}{\sigma(z)^{s^2}},\qquad d=s^2-1 .
$$
This is the ordinary division function on $E_1$, with principal part $s z^{-d}$ at $O$. Pushforward by $[V]$ preserves its divisor because $[V]$ permutes $E[s]$ and fixes $O$. Hence $N_VF_s=C F_s$ for a nonzero constant $C$ in the coefficient field. Evaluate near $O$ using the branch $z/V$. All the other branches are regular units there, so
$$
             C=V^d\prod_{T\in E[V],\,T\ne O} F_s(T).                  \tag{8}
$$
At the physical place these division values and $V$ are units after the fixed exclusions. Put
$$
 H_k(c)=\log_{\mathfrak p}F_s(P'_{k,c})-\frac{\log_{\mathfrak p}C}{p-1}.
$$
The norm formula gives a bounded measure $H$ by the same argument. The mass at level one, computed from (8), is $H(0)=-d\log_{\mathfrak p}V$, using $H(X)$ for its trivial tame Mellin transform.

The two measures are related by a pointwise identity of rational functions, with the original $\rho_0$ normalization:
$$
 \rho([s]P)/\rho(P)^{s^2}
            =\prod_{a\in I}F_s([a]P)\big/\prod_{b\in J}F_s([b]P).
$$
It follows directly from the eight sigma factors. The added constant in $H_k$ cancels because $|I|=|J|$. Multiplying the label by $a$ in the argument acts on its Mellin transform by $(1+X)^{-\ell_V(a)}$. Therefore
$$
 \left((1+X)^{-\ell_V(s)}-s^2\right)R(X)
  =\left(\sum_{a\in I}(1+X)^{-\ell_V(a)}
         -\sum_{b\in J}(1+X)^{-\ell_V(b)}\right)H(X).                 \tag{9}
$$
The second scalar has zero constant and derivative $-\ell_V(\rho_0)$. Differentiating (9) gives (7). Both factors are nonzero because the arguments are algebraic local units that have nonzero divisors globally; additionally $\bar\rho_0=-\rho_0$, so its logarithms under the two split embeddings agree.

Equation (7) concerns the first Mellin derivative at the trivial tame character and the bottom wild character. Its cell values are the physical logarithms of $\rho_0 b^A/b^B$, at the relabeled true points. The usual Selmer tests of the two curves instead pair $\ell$ with the individual masses. To conclude by a finite-family argument one would still need the implication “both individual first Mellin derivatives vanish $\Rightarrow R'(0)=0$.” The norm distribution (9) proves the value on the right side of that implication independently of the two usual groups.


## Two calibrations of the same original curve

One can test a linear comparison on two realisations of $E_{225}$ itself. Take $a=2+\delta$ and $b=2-\delta$, of common norm seven. Further restrict to the fixed split ray acting trivially on the new old torsion labels and the common enlarged polarization. The two sections $s_A(az),s_A(bz)$ have the same degree. In the same ordinary formal coordinate $z(T)=\Omega_*\log(1+T)$, scaling by $a$ replaces $T$ by $(1+T)^{a_{\mathfrak p}}-1$, so it sends the underlying additive measure by multiplication by the physical unit $a_{\mathfrak p}$. This preserves the unit domain. Its trivial-tame Mellin transform is therefore $(1+X)^{\ell_{\mathfrak p}(a)}M_{s_A}(X)$, and similarly for $b$, where $\ell_{\mathfrak p}=\log_{\mathfrak p}/\log_p(1+p)$. Since $M_{s_A}(0)=0$, their two actual first derivatives are equal for every such study prime.

In contrast the rational elliptic function $\rho_{a,b}(z)=s_A(az)/s_A(bz)$ is a balanced sigma ratio. The six sigma factors of $s_A$ are in [the explicit common old frame](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md). Scaling the argument multiplies their six linear leading coefficients by $a^6$ or $b^6$, so $\rho_{a,b}(O)=(a/b)^6$. It has the same unnormalized norm identity: its divisor is fixed by $[V]$ on the chosen ray. To evaluate the constant in its norm, multiply its values over $T\in E[V]\setminus\{O\}$. In a centered list of representatives $T=jv$, each old multiplier in the six numerator or six denominator factors induces a permutation of the nonzero labels. Changing lifts in the reduced sigma introduces paired signs and a symplectic phase whose exponent contains $\sum_{j=-(p-1)/2}^{(p-1)/2}j^2\in2p\mathbf Z$; $pv$ is a period. The phase is one for each multiplier, as in the original norm proof. The Gaussian factors cancel by equality of the norm sums. Thus the punctured product is one. The proof of (7)–(9), replacing $I,J$ by the two lists of six scaled multipliers, now gives $R'_{a,b}(0)=-6\ell_V(a/b)\log_{\mathfrak p}V\ne0$. Nonvanishing follows since $(a)$ and $(b)$ are distinct conjugate primes.

Hence even on the same first elliptic curve the difference of the two usual Mellin derivatives can vanish identically while the derivative of the logarithms of their oriented mass ratios is nonzero. Any proposed comparison using that difference alone already fails this calibration. It remains meaningful to seek a relation involving additional rank-two arithmetic data.
