# R4248 — One integral tame Rankin–Eisenstein orbit has a unit zeta integral at every nontrivial character of the original conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-integral-tame-rankin-eisenstein-orbit-has-a-unit-zeta-integral-at-every-nontrivial-character-of-the-original-conductor.md)。以下保留全部证明正文。

# One integral tame Rankin–Eisenstein orbit has a unit zeta integral at every nontrivial character of the original conductor

Let $q$ be an odd auxiliary prime, $p>3$ a different prime, and $n=p^a\mid q-1$. Write $D=\mathbf F_q^\times$, $\Delta$ for its order-$n$ quotient, $A=\mathbf Z_p[\Delta]$ and $I$ for the augmentation ideal. Take a nontrivial residue-field additive character $\psi_0$ with values in the unramified coefficient extension containing $\mu_q$. Set
$$
                         \mathcal T=\sum_{u\in D}[u]\psi_0(u).
$$
Its augmentation is $-1$, so it is a unit over the unramified coefficient ring tensored with $A$. We give a single integral local datum on the determinant-level Rankin–Eisenstein variety. For every nontrivial $\chi$ of $\Delta$ its local Rankin–Selberg zeta integral, with the normalization below, is exactly $\mathcal T(\chi)$. In particular there is no factor $q-1$ at any of these characters, including the ones of order strictly smaller than $n$.

## The full geometric orbit

Put $K=\mathrm{GL}_2(\mathbf Z_q)$, $H=\mathrm{GL}_2(\mathbf Q_q)$, and $K_0=K_0(q^2)$. Use the diagonal action of $H$ on the two modular factors. At determinant level the second factor carries a label in $D$ through its determinant modulo $q$. One can take the quotient to $\Delta$ after forming the datum. For $u,y\in D$ put
$$
 m_u=\begin{pmatrix}1&\widetilde u/q\\0&1\end{pmatrix},\qquad
 \phi_y=\mathbf 1_{q^2\mathbf Z_q\,\times\,(\widetilde y+q\mathbf Z_q)},\qquad
 t_{u,y}=u/y^2\in D.                                                     \tag{1}
$$
The tildes are arbitrary integral lifts. In the Hecke-set notation the two cosets have images $K,m_uK$ at spherical level and the determinant of their second representative has residue $t_{u,y}$ at determinant level. Such a representative is obtained by multiplying $m_u$ on the right by an integral matrix of determinant $t_{u,y}$ modulo $q$. The choice has no effect on the coset.

The sum of all the data in (1) is a single diagonal $K_0$ orbit. Indeed for $k=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\in K_0$, direct multiplication gives
$$
        (u,y,t)\longmapsto(\bar a\,u/\bar d,\ y/\bar d,\ \bar a\bar d\,t).
$$
For the second modular coset, $km_u=m_v k'$ with $k'\in K$ and $v=\bar a u/\bar d$. For the Schwartz function, the new value is $\phi_y(xk)$, so the second coordinate on the indicated support is multiplied by $\bar d$. These transformations preserve $t=u/y^2$. The map $(\bar a,\bar d)\mapsto(\bar a/\bar d,1/\bar d)$ is a bijection on $D^2$. Thus there are exactly $(q-1)^2$ terms, including the full determinant label.

Multiply the orbit sum by $q(q+1)$ and denote the result in diagonal coinvariants by $\delta_q$. It is an integral determinant-level datum in the sense of Groutides, Definition 2.2.2, even before localizing at the study prime. To see this, after passing to coinvariants it is $q(q+1)(q-1)^2$ times the single term $u=y=t=1$. A subgroup fixing this latter term, its Schwartz function, and the determinant level is
$$
             K_*=\{k\in K_0:\bar a=\bar d=1\}.
$$
The inverse of its volume for $\operatorname{vol}K=1$ is $q(q+1)(q-1)^2$, since $[K:K_0]=q(q+1)$. The full simultaneous stabilizer lies in $K$ by the first modular factor, contains $K_*$ and has inverse volume dividing this integer. This proves the exact lattice assertion. It accounts for the two residue-unit indices that would be missing if the Schwartz function and the translated spherical vector were treated independently. The input vanishes at the origin. The associated smoothed Rankin–Eisenstein construction is the genuine one on the determinant-level product of modular curves. See Groutides, Proposition 5.2.2, Definition 5.2.4, Theorem 5.2.10 and Section 5.2.5 for the standard geometric map and the integral etale classes. The assertion here at the variable tame place is integral input to that map. [Groutides, On Rankin–Selberg integral structures and Euler systems for $\mathrm{GL}_2\times\mathrm{GL}_2$](https://arxiv.org/pdf/2407.01377).

## The entire nontrivial spectrum

Let $W_f,W_g$ be normalized spherical Whittaker functions for two unramified generic representations at $q$, using opposite Whittaker characters to define the Rankin integral. Choose the conductor-zero additive character for $W_g$ so that its value on $u/q$ is $\psi_0(u)$. Take $\chi$ to have value one on $q$. In the character specialization use $W_g$ twisted by $\chi\circ\det$. The determinant label then multiplies each term of (1) by $\chi(u)\chi^{-2}(y)$. In other words the test is the pair
$$
 \begin{split}
 V_\chi(h)&=\chi(\det h)\sum_{u\in D}\chi(u)\,W_g(hm_u),\\
 \Phi_\chi(x,y)&=\mathbf 1_{q^2\mathbf Z_q\,\times\,\mathbf Z_q^\times}(x,y)\,
                                                    \chi^{-2}(y).
 \end{split}                                                               \tag{2}
$$
Combine these with $W_f$ and the scalar $q(q+1)$. The twisting convention in (2) evaluates the actual level vector at its determinant-labelled Fourier component; reversing the determinant convention simultaneously replaces the character by its inverse everywhere. Indeed in the determinant-twisted representation an integral right representative $k_t$ contributes $\chi(\det k_t)$ on the underlying spherical vector, giving the factors in (2).

For $k\in K_0$, $V_\chi(hk)=\chi^2(\bar d)V_\chi(h)$. The right factor from $\Phi_\chi$ on its support is the inverse. Write an Iwasawa representative modulo the upper unipotent as $z\,\operatorname{diag}(x,1)k$, $k\in K$. The support of the row Schwartz function forces $z\in\mathbf Z_q^\times$ and $k\in K_0$. All central unit characters cancel. On the diagonal the unipotent translation gives
$$
 V_\chi(\operatorname{diag}(x,1))=
 \chi(x) W_g(\operatorname{diag}(x,1))
                      \sum_{u\in D}\chi(u)\psi(x\widetilde u/q).            \tag{3}
$$
For negative $v_q(x)$ the spherical Whittaker value is zero. For $v_q(x)>0$ the sum is zero for every nontrivial $\chi$. For $x\in\mathbf Z_q^\times$ it is $\chi(x)^{-1}\mathcal T(\chi)$. Here the spherical values of both forms equal one on unit diagonal arguments. With $K$ and each multiplicative unit group of volume one, the remaining compact-group factor is $\operatorname{vol}K_0=1/(q(q+1))$. The prefactor of $\delta_q$ cancels it. All modulus and complex-power factors take value one on the surviving units. This proves the stated zeta integral on every nontrivial character, independently of the Satake parameters and the complex interpolation variable. Dividing by the universal unit $\mathcal T$ normalizes all these local answers to one.

At trivial $\chi$, (3) has multiplier $-1$ on the unit shell and $q-1$ on every positive valuation shell. This term must be retained before character comparison. In the intended application $q$ can be inert both in the CM field of the original $E_{225}$ and in the imaginary quadratic field $M$ of the weight-one source. At the center $a_{q^{2j}}(E)=(-q)^j$, $a_{q^{2j}}(\mathrm{Eis}_1(1,\epsilon_M))=1$ and all odd-index powers have zero coefficient. Thus in the classical Dirichlet-series normalization at $s=1$ the positive shells sum to $\sum_{j\ge1}(-1/q)^j$ by continuation of the geometric series. Its denominator $q+1$ is a study-prime unit. Also $E^{\epsilon_M}$ has trace zero at $q$, so the augmentation of its Kato tame norm factor is a unit: either convention for the Euler factor gives $q+1$ up to a $q$-power.

## Integral passage through the second augmentation quotient

If two scalar elements of $A$ become equal at every nontrivial character over characteristic zero, their difference equals $cN_\Delta$ with $c\in\mathbf Z_p$, where $N_\Delta=\sum_{h\in\Delta}h$. Character inversion over $\mathbf Q_p$ first gives a rational multiple of the norm, and its coefficient at the identity gives the integrality of that multiple. The same proof holds coefficient by coefficient in any fixed free integral module. For a generator $1+T$,
$$
 N_\Delta\equiv n+\binom n2T+\binom n3T^2
                         \equiv0\pmod{(n,I^3)}.
$$
Thus integral primitive-character equalities suffice for the complete quadratic group-ring reading. A common $p^e$ denominator independent of $a$ loses at most $e$ digits of that reading. This assertion requires integral representatives in the same module. Equality after separate character-dependent period choices does not supply them.

The [cyclotomic mixed cochain formula](../notes/2026-12-14-a-transverse-principal-part-of-the-genuine-beilinson-flach-class-has-the-original-strict-heegner-bockstein-as-its-boundary.md) is proved over the ordinary cyclotomic germ. A tame application to the original second modular symbol would require the corresponding equality, on this integral family of data, between the quadratic-character component of the Beilinson–Flach specialization and the product of the original modular-symbol element with the tame Kato class of $E^{\epsilon_M}$. The local calculation supplies a unit interpolation factor simultaneously at every nontrivial tame character. It does not identify a global etale cochain from its complex local period. The normalization of the theta family, the fixed old test data, the global reciprocity comparison and its denominators must still be matched before using the resulting quadratic coefficient to test the entire usual primary.
