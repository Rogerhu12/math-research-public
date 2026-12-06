# R1 — Exact all-depth distribution of the original negative real angular row

**Proved relative to the registered full marked image and integral comparison, not horizontal nonvanishing.** We use the original $E_{137}$, fixed generalized Jacobian $J_T$, and fixed marked point $v_0$; no change of curves, markings, or usual Kummer conditions. The new input is the negative progression theorem R364 of Astra-Sha2-95751727-20261202 (research f4e4f6a0284619bd72c5648eaa7a5a1e50644552, canonical f8464483fa08b5928331ef6fe7cc4bde2734e58c; public issue #85 comment 7464811823). Its proof was read in full at the research commit. The full marked image and its finite-set independence are the public 6f31c8b2 R1, ea01c4b64d316660dde1b7e675c91a507e40e3b9, also read in full. We extend the actual negative-row distribution beyond the fixed 29 first-digit computation of R364, using those registered inputs. No general full-field equality is assumed.

## 1. Statement and negative old condition

Use $Q\equiv1\bmod8$, $(Q\mid137)=-1$, $K=\mathbf Q(i)$, $F=-\bar\pi$ actual elliptic residue Frobenius, $F^\dagger=Q/F$, and $V_Q=[2b]\bar v_0+[Q-1]w_i$ as in R364 (1). Fix a sufficiently large permitted odd study prime $p$, and integers $a\ge j\ge1$. Write $m_p=p-1$ at split $p$ and $m_p=p+1$ at inert $p$. Then, relative to the negative progression and $Q\equiv1\bmod p^a$, the natural density of
$$V_Q\in(\mathbf F_Q^\times)^{p^j}$$
is exactly
$$
D_p^-(j)=p^{-j}\left[1+\frac{j(p-1)+(1-p^{-2j})/(p+1)}{m_p}\right]. \tag{1}
$$
Set $D_p^-(0)=1$. These densities are independent of the conditioning depth $a\ge j$. The analogous true angular probability is
$$
\Pr\left(\mathcal B_{\Re,Q}\in(\mathbf F_Q^\times)^{p^j}\right)
=D_p^-(\max(0,j-v_p(c_p))), \tag{2}
$$
where $v_p(0)=+\infty$ and the same $c_p$ as in the positive row is used.

For finite sets of sufficiently large study primes the events in (1) or (2) are jointly independent under the corresponding simultaneous determinant conditions and the fixed negative old progression.

There is a base-field detail here: the full-image theorem ea01 is stated over $k=K(\zeta_8,\sqrt{137})$, where a rational negative auxiliary prime cannot split completely. The marked object is defined over $K$ and the image over $k$ is already the full allowed block group. Thus the image over $K$ is the same group, and the joint image with $\operatorname{Gal}(k/K)$ is a direct product: the subgroup over $k$ gives the whole block group as a pure factor, and surjectivity to $\operatorname{Gal}(k/K)$ gives the remaining factor. The same argument for any finite product of the marked images uses ea01 section 2. This is why a *nontrivial* negative old Frobenius condition, rather than splitting over $k$, is legitimate. At degree-one primes over $K$, the condition on the old quotient is precisely the fixed sign $-1$ and $\zeta_8$ condition. The determinant-one restriction is imposed at each study prime. The two Gaussian places above a rational auxiliary prime yield the same valuation event directly: the modulus [T]+[-T] is invariant under conjugation, the torus coordinate h(T)/h(-T) is inverted when T is replaced by -T, and the fixed scalar c=barGamma/Gamma is conjugated to its inverse. Thus the fixed lift v_0 is invariant as a generalized Jacobian point under the descent identification. Changing the embedding changes b to -b and replaces a lift of [i]P by a lift of [-i]P, which differs from the negative of the former lift only by a torus point killed by Q-1. The intrinsic V_Q is consequently replaced by its inverse (possibly with the additional inversion of torus coordinates). Divisibility of its logarithm is unchanged. The angular event follows from the actual comparison with the same c_p. Higher-degree primes over $K$ have density zero. Chebotarev on the finite Galois compositum over $K$ therefore gives the claimed relative rational-prime natural and Dirichlet densities, with no uniform effective or infinite-product Chebotarev assumption.

## 2. Exact Cartan-fibre law

Let $A=\mathbf Z/p^a$. On the determinant-one fibre use the full image
$$g=\begin{pmatrix}1&r&z\\0&C&s\\0&0&1\end{pmatrix},$$
with independent uniform $r\in A^{1\times2}, s\in A^{2\times1},z\in A$ for each $C$. The actual R364 (8) and its toric identification give, up to the common log generator,
$$d^-_Q=j_{Q,a}(V_Q)=2bz-r[i](1+C^{-1})s. \tag{3}$$
Indeed $F^\dagger=C^{-1}$ on this fibre; no division by $N_Q$ has occurred. The scalar $2b$ is $i(F-F^\dagger)$, so as a scalar endomorphism it is represented by $i(C-C^{-1})$. Over the split ring $C$ has components $u,u^{-1}$; over the inert ring it is a norm-one unit. Define truncated $t_\pm=\min(a,v_p(C\mp I))$ (thus $t_+$ measures distance to $+I$ and $t_-$ to $-I$). In the split case both component valuations coincide. For odd $p$, at most one of $t_\pm$ is positive.

* If $C\not\equiv\pm I\bmod p$, then $2b$ is a unit; (3) is uniform in $A$, so the probability of $p^j\mid d^-_Q$ is $p^{-j}$.
* If $C\equiv-I\bmod p$, write $t=t_-$. Both the scalar and the matrix in (3) are divisible by $p^t$, and if $t<a$ their quotients are units (the matrix is invertible): use $C-C^{-1}=(C+I)(C-I)C^{-1}$ and $1+C^{-1}=(C+I)C^{-1}$. Consequently $d^-_Q$ is uniform in $p^t A$. The conditional probability is $p^{-\max(0,j-t)}$, including $t=a$.
* If $C\equiv I\bmod p$, put $t=t_+$. The row-column matrix in (3) is invertible, while the scalar is $p^t$ times a unit if $t<a$ (and zero at $t=a$). Absorb the invertible matrix into the uniform column. For a fixed row whose two entries have truncated minimum valuation $b_0$, its pairing with the uniform column is uniform in $p^{b_0}A$. Adding the independent central term makes it uniform in $p^{\min(b_0,t)}A$. Since $\Pr(b_0\ge h)=p^{-2h}$, the probability is
$$
p^{-j}\mathbf E p^{\min(b_0,t,j)}
=p^{-j}(1+p^{-1}-p^{-1-\min(t,j)}). \tag{4}
$$
The finite geometric sum is $(1-p^{-2})\sum_{h=0}^{\min(t,j)-1}p^{-h}+p^{-\min(t,j)}$. This includes the actual identity Cartan, not just the nonsingular strata.

In particular the two singular residues have different laws: the full negative cofactor is forced to vanish on $-I\bmod p$, but at $+I\bmod p$ it is a genuine rank-two bilinear form. The earlier positive cofactor cannot be substituted here, since its determinant vanishes on $+I$ and its adjugate has a common factor there.

## 3. Average and actual row

The determinant-one Cartan at depth $a$ has order $m_p p^{a-1}$, and reduction to any lesser depth is surjective. Each of the two singular residues has probability $1/m_p$. Conditional on either one, the valuation $t$ has truncated tail $\Pr(t\ge h)=p^{1-h}$ for $1\le h\le a$. For computing mod $p^j$ truncate at $j$, so its mass is $(p-1)p^{-h}$ for $1\le h<j$ and $p^{1-j}$ at $h=j$.

The average over the $-I$ residue is therefore
$$
\sum_{h=1}^{j-1}(p-1)p^{-h}p^{-j+h}+p^{1-j}
=p^{-j}(1+j(p-1)).
$$
For the $+I$ residue,
$$
\mathbf E p^{-1-\min(t,j)}
=\sum_{h=1}^{j-1}(p-1)p^{-2h-1}+p^{-2j}
=\frac1{p(p+1)}+\frac{p^{-2j}}{p+1}.
$$
Hence (4) averages to $p^{-j}(1+(1-p^{-2j})/(p+1))$. The remaining $m_p-2$ residues each give $p^{-j}$. Weighted addition proves (1). It is valid for $j=1$ as well as arbitrary finite $j$. At split $p$ its first-digit failure probability is $2/p+1/p^3$, agreeing exactly with R364's fixed-29 value $1-27/29+1/29^3$. At inert $p$ it is $2/(p+1)+(1-p^{-2})/[p(p+1)^2]$.

The actual comparison R364 (3) is $j_{Q,a}(\mathcal B_{\Re,Q})=\xi c_p\,d_Q^-$ and $j_{Q,a}(\mathcal B_{\Im,Q})=0$. Here $\xi=\pm1$ is a unit, and $p^j$-power is equivalent to divisibility of the logarithm by $p^j$ (the ambient cyclic group has $p^a\mid Q-1$). This proves (2), including $c_p=0$, without asserting $\mathcal B_{\Re,Q}^4=V_Q^\xi$ as a full-field equality. Finite-set independence follows from section 1 and the finite compositum theorem, since all conditions are on the corresponding Frobenius factors.

For a fixed permitted $p$ with $k_p=v_p(c_p)<\infty$, conditional on $p^{k_p+h}\mid Q-1$ for any $h\ge1$, the probability that the original real row is **not** a $p^{k_p+h}$-th power equals $1-D_p^-(h)$. This tends to one as $h\to\infty$; for each fixed $h$ it is an exact density and the first $k_p$ digits remain identically zero. Conversely if $c_p=0$, every allowed digit is zero. Thus the full negative progression has the same horizontal scalar obstruction as the positive progression, while its exact high-depth local distribution has now been evaluated. In particular, geometric nonzero values at the previously singular identity Frobenius cannot by themselves eliminate a zero $c_p$.

## 4. Boundary

This is an exact finite-group distribution for the actual original negative row using the registered comparison and marked-image results. It supplies no new nonzero $c_p$, no new successful study prime, and no proof that the nonzero set is infinite. It does not prove the stronger full-field identity or establish any claim about all but finitely many Sha[p]. The two user goals remain open; keep the usual conditions, the existing topic and QUEUE unchanged. The derivation is independent of external unproved preprints and uses no new Lean assumption. The registered comparison dependencies are not independently reproved in this session.
