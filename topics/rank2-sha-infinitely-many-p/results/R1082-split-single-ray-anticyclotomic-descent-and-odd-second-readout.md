# R1082：两条真单射线的反圆逐点下降及二阶负号读取

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**给定文中真实整单射线参数化，几何逐点下降、完整框转移及共轭符号已证明；原源非零及主目标未完成。** 与某个Euler-system原系数的等式仍须使用该源的完整compact Gysin/tripod比较。本文不从两条单腿的整性单独推出原系数的单位比较，也不把新K=−7输入视为旧moving K=−43输入。

Fix $E=389{\rm a}1$ with $w_{389}=-1$. Let $A/\mathbf Q$ have CM by the full integer ring of an imaginary quadratic field $K$ of class number one. Take $p>3$ outside all fixed bad levels and the prime divisors of $|\mathcal O_K^\times|$. Let $q=\mathfrak q\bar{\mathfrak q}$ have $q-1=mp$ with $p\nmid m$. Assume the two ordinary-at-$q$ CM roots are distinct modulo $p$. Use actual weight-two one-ray parametrizations of the Jacobian of the appropriate marked modular curve at $q$, and the original opposite $389$-degeneracies. The geometric statements below require those maps, with their ray actions. A claimed equality with an Euler-system derivative additionally uses its whole compact Gysin/tripod comparison. We keep that hypothesis separate.

Let $L,\bar L$ be the degree-$p$ single-prime ray fields of $K$ at $\mathfrak q,\bar{\mathfrak q}$. They have trivial intersection, since a common subfield would be unramified over $K$ at every finite prime. Write $\Omega=L\bar L$. Choose conjugate labellings on the coordinates $\Phi_{+,i}$ over $L$ and $\Phi_{-,j}$ over $\bar L$ of the real packet $\operatorname{Res}_{L/\mathbf Q}A$. For $\sigma\in G_K$ write $\sigma\Phi_{+,i}=\Phi_{+,i+s_+}$ and $\sigma\Phi_{-,j}=\Phi_{-,j+s_-}$. Precomposition of either labelled map by the geometric diamond $P\mapsto [u]P$ translates its index by $\delta(u)$. The same convention applies on both curves. For the genuine covariant CM packet,
$$
\delta(\chi_q(\sigma))=-(s_++s_-).
\tag{1}
$$
Indeed on a coordinate map $\Phi_i$ the Frobenius acting on the source satisfies $\Phi_i{\rm Fr}_J={\rm Fr}_A\Phi_{i-s}$. On the two induced CM constituents over $K$ its determinant divided by the determinant of the old CM representation therefore acts by the group-ring shift $-s_+-s_-$. At good split rational primes $\ell$ Eichler--Shimura identifies the same operator with the actual covariant diamond $\langle\ell\rangle$, since dual Frobenius followed by Frobenius acts on the marked generator as multiplication by $\ell$. The old determinant is cyclotomic. Chebotarev on degree-one primes of $K$ gives (1). Equivalently one can use LLZ's geometric Artin convention in Definition 5.2.2 and their covariant determinant character. Reversing every Artin label reverses every shift in (1).

For a fixed Weil value $\zeta_q$ take a symplectic basis $(P,Q)$ on $B[q]$ for the varying elliptic curve $B$ with cyclic $389=N$ subgroup $H$. Write $\lambda:B\to B/H$ for the quotient. On this component the actual physical arguments of the two CM maps are $P$ and $\lambda Q$, and the first map is the modular parametrization after quotient by $\langle P+dQ\rangle$ with its transported $N$ subgroup. Write $Y_{ij}(d)$ for the first-leg pushforward of the pullback of the normalized Poincaré divisor on $A\times A$ by these two labelled maps, using the holomorphic/antiholomorphic cross projector. A fixed degree normalization and simultaneous rational cuspidal regularization are understood. In $\operatorname{Pic}^0(E)\otimes\mathcal O_{K,p}$ such pushforwards are literal points. One may define the cross using the Poincaré divisor and its pullback in one variable by a trace-zero CM element prime to $p$, with the two idempotent coefficients. Its conjugate is its transpose. The equality for the unprojected symmetric Poincaré divisor holds as well. All statements are linear in this divisor. The ambiguity from changing both signs of a chosen basis has zero ray label.

Let $F_\square$ be the quadratic subfield of $\mathbf Q(\mu_q)$. Over $KF_\square$ each $\sigma$ has $\chi_q(\sigma)=u^2$, with $u$ unique up to sign. On the fixed-Weil-value component one restores the basis of the conjugated moduli point by $(P',Q')=(u^{-1}\sigma P,u^{-1}\sigma Q)$. The true first isogeny kernel is unchanged by this common scalar. Both actual marked evaluations thus pick up $+\delta(u)$. From (1) the two changes of labels are
$$
(s_++\delta(u),s_-+\delta(u))=
((s_+-s_-)/2,-(s_+-s_-)/2).
\tag{2}
$$
In particular the diagonal $C_p$ fixes *each* point $Y_{ij}(d)$, including both physical $389$ maps. The change of determinant field of degree $m$ is prime to $p$. Hence each point descends to $K[q]F_\square$, where $K[q]$ denotes the degree-$p$ anticyclotomic subfield of $\Omega/K$. This is invariant descent on points, without corestriction by the diagonal group. The same argument works on either determinant square class, and after both are combined one can descend their sum over the remaining quadratic extension with its unit degree.

Choose $\epsilon$ nonsquare in $\ker\delta$, and set $d_0=1,\epsilon$. For the genuine paired frames the geometric determinant transfer in R1082 gives the linear coefficient readout
$$
-\tfrac12\sum_{d_0}\sum_{i,j}(i-j)Y_{ij}(d_0).
\tag{3}
$$
More generally the same transfer with any $W:\mathbf F_p\to\mathbf F_p$ gives $-\tfrac12\sum W(i-j)Y_{ij}(d_0)$ when we give all geometric functionals the common sign used in (3). An Euler-system convention which reverses the coefficient index must reverse it before extracting every coefficient. In fact the unreduced basis transfer is $-m^{-1}\sum_{d,s} W(s)Y_{s,\delta(d)}(d)$. For $d=d_0u^2$ the determinant-one basis change yields $i=s+\delta(u),j=\delta(u)$ on $d_0$ and every $j$ occurs $m/2$ times. No factor $p$ is divided out. In particular the second-coefficient test on the actual ray class, if its first two coefficients vanish, uses $W(s)=\binom{s}{2}$. This assertion about coefficients follows in $k[C_p]$ by expanding $(1+X)^s$; restriction to the whole splitting field reads the coefficients after the two lower cohomology classes vanish. If $E[p]$ has no invariants there, inflation-restriction gives injectivity back to the base. The transfer calculation by itself does not assert a nonzero cohomology class.

There is a geometric reflection on these exact frames. Let $c$ conjugate the CM physical lines and the Weil value. After applying $c$ and transposing the projector, interchange the two CM legs and apply $w_N$ to the varying $N$-isogeny. Its new basis on $B/H$ is
$$
 P'=\lambda Q,\qquad Q'=N^{-1}\lambda P,\qquad
 \lambda^\vee Q'=P,\qquad e_q(P',Q')=\zeta_q^{-1}.
$$
The old $N$-arrows now agree physically after their interchange. The first $q$-kernel matches with $d'=N/d$ since $\langle P'+d'Q'\rangle=\lambda\langle P+dQ\rangle$. The factor on $E$ is exactly $-1$ from $w_N$, modulo the fixed cuspidal translation which vanishes in the degree-zero push. To restore $d'$ to its chosen representative of the two ordered square classes, write $d'=d_1u^2$, $\delta(d_1)=0$. The determinant-one change $(P,Q)\mapsto(uP,u^{-1}Q)$ shifts the swapped indices to $(j+\delta(u),i-\delta(u))$. Since $\delta(d)=0$, the signed index $s=i-j$ goes to $\delta(N)-s$. The two representatives are permuted as a pair. It follows that the constant/linear/quadratic readouts transform by
$$
 c\,\mathcal Y(W)=-\mathcal Y\bigl(W(\delta(N)-s)\bigr).
\tag{4}
$$
Here $\mathcal Y$ denotes their sum with the common factor in (3). In particular the linear readout is $c$-even modulo the constant one. The quadratic readout is $c$-odd modulo the constant and linear ones, with no omission of its true mixed term $-ij$. Reversing all geometric indices changes the carry $\delta(N)$ by the same sign. Formula (4) uses the opposite $N$-arrows and the conjugate-transpose CM projector. It does not apply to a free choice of an unrelated tame test.

For $A=X_0(49)$, $K=\mathbf Q(\sqrt{-7})$, the prime $389\equiv4\bmod7$ splits in $K$, allowing horizontal $389$-markings there. In this case the quadratic readout, after the two lower vanishing statements, is in the correct sign for $E^{(-7)}(\mathbf Q)$ under a finite Kummer comparison. The formula identifies neither its multiplicity in that Mordell--Weil eigenspace nor the nonvanishing of its mixed term. In particular an independent nonzero genus Heegner point on a quadratic twist does not prove either of these statements.

The actual integral input on a single CM leg is Lei--Loeffler--Zerbes, *Euler systems for modular forms over imaginary quadratic fields*, Definition 5.2.2, Proposition 5.2.3 and Corollary 5.2.6, using the geometric Artin convention and the covariant Hecke action. The finite-field compact arithmetic transfer with the original normalized tripod is proved in R1082, *Two symplectic frames and the full first derivative*. The integrality of separate ray maps does not supply a unit equality of Petersson-normalized periods.

## Source conventions and scope

The integral CM module input is Lei–Loeffler–Zerbes, [*Euler systems for modular forms over imaginary quadratic fields*](https://antoniolei.com/wp-content/uploads/2014/11/cmeuler.pdf), Definition 5.2.2 and Proposition 5.2.3 on printed p.16, Theorem 5.2.4 on p.17, and Corollary 5.2.6 on p.18. The geometric Artin convention is stated in their footnote 2. These are covariant Hecke modules; reversing that convention changes all ray labels together.

The determinant transfer is [the complete two-frame calculation](R1082-two-symplectic-frame-good-prime-first-derivative.md). Here it is applied linearly to the full function \(W\), retaining both frames and both physical \(389\)-arrows. At degree two,
\[
 \binom{k-s}{2}=\binom{s}{2}+(1-k)s+\binom{k}{2},\qquad k=\delta(389),
\]
so the claimed negative sign holds precisely after the constant and linear readouts vanish. The mixed term in \(s=i-j\) is retained.

The descent in (2) is invariance of actual points under the diagonal \(C_p\), not division of a diagonal trace by \(p\). Only the remaining determinant extensions of degree prime to \(p\) are traced or averaged. The resulting original quadratic readout still needs a nonzero complete geometric evaluation.
