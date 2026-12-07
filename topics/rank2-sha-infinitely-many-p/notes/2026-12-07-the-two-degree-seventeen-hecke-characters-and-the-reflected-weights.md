# The two degree-17 Hecke characters and the quadratic twist in their reflected weights

Date: 2026-12-07 (Asia/Taipei). The actual degree-17 operators on $E:y^2=x^3+17$ determine both finite Hecke characters, including their sign at the index-two coset of the norm-one torus. On the correctly paired lines the complementary weights multiply to the norm times the quadratic Dirichlet character of conductor 17. This statement concerns the Hecke operators and the weights of the actual theta sections. The equality of their unit Mellin values with the corresponding Katz measures remains an additional problem.

## 1. Normalization on the full residue group

Put $K=\mathbf Q(\delta),\ \delta^2=-3,\ \omega=(-1+\delta)/2$. For a generator $a$ coprime to $2\cdot3\cdot17$ with $(a,\bar a)=1$, write $q_a=a\bar a$,
$j_a F(z)=F(az)$, and $L_a=M_{a,17}/a$. Here $M_{a,17}$ is the sigma-frame correspondence from the [degree-17 core calculation](2026-12-07-the-degree-seventeen-core-cubic-spectrum-and-original-type-zero-descent.md). For $a,b$ with $(b,\bar a)=1$, the fiber pairs $ay=x,\ bz=\bar a y$ are parameterized by $ab t=x,\ y=bt,\ z=\bar a t$. The division-function factors telescope by their definition as ratios of sigma frames. This gives $M_{ab}=M_aM_b$ whenever the indicated primitive operators occur, including powers of $a$. Complementary averaging gives $L_{\bar a}=L_a^{-1}$ when $(a,\bar a)=1$. Indeed the two complementary deck groups have perfect cross-pairing on level $17q_a$, so compression of either normalized group average between two copies of the other is $1/q_a$ times the latter. In particular $M_a^\dagger M_a=q_a I$. These arguments apply to primitive composite norm just as to prime norm.

We will use the following scalar formula. Write $a=u+v\omega,\ v\ne0,\ 17\mid v$, and let $s_\delta(a)\in\{1,-1\}$ represent the image of $a$ in $(\mathcal O_K/\delta)^\times=\mathbf F_3^\times$. Then
$$L_a=s_\delta(a)I.$$
For clarity, primitivity gives $\gcd(u,v)=1$ and $h=u+v$ coprime to $3v$. The fixed points of the correspondence are indexed by $\mathcal O_K/v\delta$; the local graph derivative is $\bar a/a$. The sigma transition factor in degree 17 is $\exp(2\pi i\,17h\,\mathrm N\lambda/(3v))$, as in §2 of the core note. Reduction modulo $(v/17)\delta$ gives $17^2$ equal lifts. With $w=v/17$, the remaining discriminant-form Gauss sum is $s_\delta(a)w\delta$ by Gauss–Milgram and the automorphism indexed by $h$. The trace is thus $17a\,s_\delta(a)$. Equality in the triangle inequality for the unitary matrix $M_a/\sqrt{q_a}$ gives the formula. None of these trace or pairing steps uses primality of $q_a$.

Consequently $L_a$ on prime generators factors through a representation $\mathcal L$ of $(\mathcal O_K/(17\delta))^\times$. To see independence of the representative, take generators $a,b$ of split primes of distinct good rational norms in the same invertible residue class. Then $a\bar b$ is primitive and real modulo 17, with $s_\delta(a\bar b)=1$, so $L_aL_b^{-1}=I$. Every invertible class has such split representatives by the prime ideal theorem in ray classes and class number one. To check multiplication of two classes, choose a third prime representative of their product, with a new rational norm. The same argument applied to $ab\bar c$ proves $L_aL_b=L_c$. On the real residues modulo 17 the scalar formula gives $\mathcal L=s_\delta I$. The result is
$$
 L_a=s_\delta(a)\,W(r_a),\qquad r_a=\bar a/a\bmod17,\qquad
 W:T_{17}\longrightarrow\mathrm{GL}(\mathcal S_{17}),
$$
where $T_{17}=\ker(\mathbf F_{17^2}^{\times}\to\mathbf F_{17}^{\times})$ has order 18.

## 2. The index-two coset and the two inducing characters

For $\gamma=(7+\delta)/2$, direct reduction gives $r_\gamma^3=\omega^2$ and $r_\gamma^9=1$. Thus $r_\gamma$ has order nine, and every $r_a$ is uniquely $(-1)^e r_\gamma^k$ with $e=0,1$ and $k\bmod9$. Since $s_\delta(\gamma)=-1$, $W(r_\gamma)=-L_\gamma$.

The other generator has an independent normalization. Take $a=(17+\delta)/2$ of norm 73, so $r_a=-1$ and $s_\delta(a)=1$. Let $J_{-}F(z)=F(-z)$. The graph for $J_-M_a$ compares $az$ with $-\bar a z$. Its fixed points are $z=\lambda/17$ modulo the period lattice scaled to $\mathcal O_K$; there are $17^2$. Since $az-(-\bar a z)=\lambda$, the fiber scalar is
$$
 (-1)^{17\mathrm N\lambda}
 \exp\!\left(-17\eta_\lambda\frac{\delta\lambda}{34}\right)=1,
 \qquad\eta_\lambda=2\pi\bar\lambda/\sqrt3.
$$
The local derivative is $-\bar a/a$, giving trace $17^2/(1+\bar a/a)=17a$. Unitarity now gives $W(-1)=J_-$. In particular the involution acts as $+1$ on the source $H_0$ and $-1$ on the target $H_5$ of the [elliptic-unit multiplier](2026-12-07-an-elliptic-unit-multiplier-between-reciprocal-degree-seventeen-lines.md).

Let $\rho^3=-\omega\gamma^3$ be a true $M_\gamma$ eigenvalue of $H_0$. The actual reciprocal map $P_1$ in that note sends this line isomorphically to the $M_\gamma$ eigenline of eigenvalue $\gamma^2/\rho$ in $H_5$. For $r_a=(-1)^e r_\gamma^k$ the eigenvalues of the normalized operators $L_a$ on these two lines are respectively
$$
 \varepsilon_{0,\rho}(a)=s_\delta(a)(-\rho/\gamma)^k,\qquad
 \varepsilon_{5,\rho}(a)=s_\delta(a)(-1)^e(-\gamma/\rho)^k .
$$
Both are characters of $(\mathcal O_K/(17\delta))^\times$. Their local factors have order two at $\delta$ and are primitive on the order-nine subgroup at 17; their finite conductors are exactly $17\delta$. For $u\in\mathcal O_K^\times$ they give $u^{-1}$ and $u$, respectively: check $u=-1,\omega$ using $r_\omega=r_\gamma^6$. Therefore
$$
 \Phi_{0,\rho}((a))=a\varepsilon_{0,\rho}(a),\qquad
 \Phi_{5,\rho}((a))=\bar a\varepsilon_{5,\rho}(a)
$$
are genuine Hecke characters of infinity type $(1,0)$ and $(0,1)$ in the convention showing their principal-ideal values. As $r_a^9=(\mathrm Na)^8\bmod17$, their relation on all ideals coprime to $17\delta$ is
$$
 \Phi_{5,\rho}=\chi_{17}\Phi_{0,\rho}^c
 =\chi_{17}\,\mathrm N/\Phi_{0,\rho},\qquad
 \chi_{17}(\mathfrak a)=\left(\frac{\mathrm N\mathfrak a}{17}\right).
$$
At the good split primes these are obtained from the operators above. On the other good ideals the displayed formulas define their Hecke-character extension. The operator calculation does not identify Mellin transforms with these Hecke $L$-values.

For an independent finite check on the nontrivial coset, $a=2+\delta$ has norm seven and division polynomial $r_a=(2+\delta)x^3+2-2\delta$ at $B=1$. With the monic fiber method of the multiplier note, use degree seven in place of thirteen and extract $[x^6]$. For $H_0$ multiply each $H_5$ summand for column $j$ by $x_{\bar a}\,a x'_{\bar a}/(s\bar a x'_a)$; here $x_b=x(bz)$, the derivatives are in $x$, and $s=2,3,4$ are the same three target $x$-coordinates. Direct arithmetic in $\mathbf Q(\delta)$ gives all nine entries of $M_{a,5}P_1M_{a,0}+a^2P_1$ equal to zero at seven. At thirteen the sign is positive. Both signs follow the displayed quadratic character.

## 3. Complementary weights and the ordinary place

For any good split auxiliary prime generator $a$ away from the study prime $p$, set $t_a=a/\bar a$ in the study embedding. The weight multiplier on the genuine $n$-th covariant jet is $t_a^n$. For the first jet introduce $w$ transforming by $w(z+\lambda)=w(z)+\eta_\lambda,\ w(az)=\bar a w(z)$, and write $\nabla_N F=DF-NwF$. The chain rule gives $\nabla_{Nq_a}j_a=a j_a\nabla_N$ with the indicated jet pullback. The lifted deck translations commute with this operation, since their linear sigma exponential is exactly accounted for by the change in $w$. Applying this identity to the defining pull–trace gives $M_a^{\rm jet}\nabla_N=t_a\nabla_N M_a$. Iteration gives the weight multiplier and distinguishes the true jet from a fixed holomorphic projection. In particular the once-raised $H_0$ at 13 has eigenvalues $t_\gamma\rho$; its ordinary holomorphic projection intertwining the same $M_\gamma$ into $H_5$ vanishes because their cubic spectra differ.

On the principal $H_0$ weight and complementary $H_5$ weight define the interpolated **auxiliary Hecke symbols**
$$
 T_{a,0}(s)=\langle t_a\rangle^s M_{a,0},\qquad
 T_{a,5}(-1-s)=t_a^{-1}\langle t_a\rangle^{-s}M_{a,5}.
$$
These are interpolations of the corresponding integer powers on the residue classes $0$ and $-1\bmod(p-1)$. In particular the second formula retains its full Teichmüller factor. For all such $a,s$,
$$
 T_{a,5}(-1-s)\,P_1\,T_{a,0}(s)=\chi_{17}((a))\,q_a P_1.
$$
At 13 this reads $13P_1$ and at seven it reads $-7P_1$. This is a weightwise identity of the tame symbols. The quantity $t_\pi$ at the study prime is not a unit to which the same interpolation applies.

In the usual Katz normalization, the branch at one ordinary place interpolates infinity types $(k_1,k_2)$ with $k_1\ge1,\ k_2\le0$, includes the period ratio $(\Omega_p/\Omega_\infty)^{k_1-k_2}$, and has Euler factor $(1-\psi(\mathfrak p)/p)(1-\psi(\bar{\mathfrak p})^{-1})$ for unramified $\psi$. Its functional-equation argument is $\mathrm N/(\psi^c)$. On the central family of $\Phi_{0,\rho}$ this argument fixes the character. Conjugation exchanges the ordinary places and the two infinity types. There remains the nontrivial conductor-17 twist in $\Phi_{5,\rho}$. On the core ray $\pi,\bar\pi\equiv1\bmod 17\delta$, at weight zero the standard Euler factors of $\Phi_{0,\rho}$ at the first type and $\Phi_{5,\rho}$ at the opposite type each equal $(1-1/\bar\pi)^2$. This equality of two explicit Euler factors gives no equality of the two complex $L$-values or the two independently normalized theta measures. In particular inserting the exponent $-1$ into a positive-weight depletion factor containing a nonunit power of $\pi/\bar\pi$ is not an interpolation rule. [Darmon–Lauder–Rotger, §3, equation (46) and the functional equation immediately following](https://people.maths.ox.ac.uk/lauder/papers/DLR-final-B.pdf); [Bertolini–Darmon–Prasanna, §3, Proposition 3.1](https://dept.math.lsa.umich.edu/~kartikp/research/bdp2.pdf).

## 4. Where the third theta type occurs in the original section

The actual six-cone source space $H_3=\sigma^{17}x\langle1,X,X^2\rangle$ has $J_-=-1$. Its order-nine eigenvalues are the same three as for $H_0$: from the unit action $L_u=u^{-1}j_{\bar u/u}$, one gets $L_\gamma^3=-\omega j_{\omega^2}$. The latter argument action is trivial on both $H_0,H_3$, and the resulting cubic is irreducible over $K$. Consequently the finite character of the $H_3$ line with the same $\rho$ is $\chi_{17}\varepsilon_{0,\rho}$.

There is an exact identity of the ordered original factors, beyond the calculation of their characters. Write $U_0,V_0$ for the type-zero factors and $U_3,V_3$ for the [six-cone factors, equation (1)](2026-12-07-six-sigma-factors-and-the-original-exceptional-cones.md). Then
$$
 U_3=7\delta\,V_0/y,\qquad V_3=4\delta\, y U_0,\qquad
 -U_3 V_3/84=U_0V_0=S.
$$
In the two-variable expression the multiplier is $y(w)/y(z)$ on the correspondingly ordered pair $V_0(z)U_0(w)$, and the canceled factors give holomorphic sections. On the diagonal the multiplier is one. The two quadratic twists cancel as characters of a tensor product. The addition test in the Mellin integral and the unit conditions on its two slots still have to be applied to their actual distributions. In particular a type-three factor by itself has zero integral against the principal weight by its odd $\mu_6$ character. An opposite-type nonvanishing assertion for the full original derivative needs an identity for these marked, unit-restricted measures.
