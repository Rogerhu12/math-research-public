# R1081：78400v1原norm-circle与有理模符号二阶的精确接口

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**本条结论已核清，主目标未完成。** 同原Cremona blob核78400v1与Néron周期Ω/√2；完整CRT和Gauss给Pq=√2F[NF]⁻¹GqΘq#，不除群阶。固定模符号分母排除后，原S2=−√2FΣbinom(ellq(a),2)M⁺E(a/q) modπ；这只识别原读数，未证明其非零。

Use the [native formal coefficient calculation](R1081-cm7-native-formal-coefficient-and-horizontal-fourier.md) with $\delta=\sqrt{-7}$, $F=40\delta$, the curve $B=X_0(49)^{(5)}$, and every original finite weight $\epsilon=(\cdot/7)(\chi_5\circ N)(\chi_8\circ N)$.

## The models, the real component, and the period

On $A=X_0(49): y^2+xy=x^3-x^2-2x-1$ put $X=4x-1$, $Y=8y+4x$. The new equation is $Y^2=X^3-35X-98$. Its twists have short coefficients $(-875,-12250)$ for $B$ and $(-3500,-98000)$ for $E=A^{(10)}$. The latter is the minimal model in Cremona's allgens.70000-79999, blob 50c88f0dda625c624274b84e0a85e67f10f930ba. The exact row is
$$
78400\ v\ 1\quad[0,0,0,-3500,-98000]\quad 2\quad[2]\quad
 [120:1100:1]\quad[84:448:1]\quad[70:0:1].
$$
For the two short-model differentials $dX/(2Y)$, the real isomorphism $\iota:E\to B$, $(X,Y)\mapsto(X/2,Y/(2\sqrt2))$, gives $\iota^*\omega_B=\sqrt2\,\omega_E$. The cubics have negative discriminant, so each real curve is connected. The period lattice of $B$ is $\Omega\mathcal O_K$ with $\Omega>0$ real. Indeed class number one gives this shape up to complex scaling. The quotient of a generator by its conjugate is a unit $\pm1$, so the scale is real or purely imaginary. For $\mathcal O_K=\mathbf Z+\mathbf Z(1+\delta)/2$ one has $g_3>0$: with $u=\exp(-\pi\sqrt7)<1/2500$, the tail of $E_6=1-504\sum_{n\ge1}\sigma_5(n)(-u)^n$ is bounded by $504u/(1-64u)<1$, since $\sigma_5(n)\le n^6\le64^{n-1}$. The physical short model has $g_3=49000>0$, excluding a purely imaginary scale. Therefore $\Omega$ is the least positive real period and the real Néron period of the physical $E$ is $\Omega_E^+=\Omega/\sqrt2$.

## Full CRT and the character identity

Take an inert rational auxiliary $q$ with $p\parallel q-1$, away from the fixed bad primes, and let $Z=\Omega/q$ on $B[q]$. Equation (2) of the native formal-coefficient calculation allows any generator, in particular $\beta C=Z$. Let $G=\mathbf F_q^\times/(\mathbf F_q^\times)^p$. All characters of $G$ are even. Write $f=d\log U/\omega_B$.

In complex uniformization,
$$
 f(z)=\sum_t^*\epsilon(t)\,Z_\Lambda(z-\Omega t/F),\qquad\Lambda=\Omega\mathcal O_K ,
$$
where $Z_\Lambda$ is the odd, residue-one periodic Eisenstein completion of Weierstrass zeta. The antiholomorphic terms cancel. Residues agree, and the Haar mean of each side is zero: the left is the distributional derivative $\partial_z\log|U|^2$, whose classical simple poles are locally integrable, and the right is a sum of translates of an odd integrable function. The kernel is the value at $s=1$ of the Eisenstein–Kronecker continuation of $\sum_{v\in\Lambda}\overline{z+v}/|z+v|^{2s}$. Apply CRT for $\operatorname{Re}s>3/2$ before continuing. For $b\in(\mathcal O_K/q)^\times$, $t\in(\mathcal O_K/F)^\times$, and $v\in\mathcal O_K$, the numerator
$$
 \gamma=Fb-qt+qFv
$$
runs over all elements coprime to $qF$, once each. Thus $\chi(Nb)=\chi(NF)^{-1}\chi(N\gamma)$, and $\epsilon(t)=\epsilon(-q)^{-1}\epsilon(\gamma)=\epsilon(\gamma)$, since $\epsilon(-1)=\epsilon(q)=-1$. The scaling factor becomes $qF/\Omega$ at $s=1$. The two units $\pm1$ give a factor two in passing to ideals; $\epsilon(\gamma)/\gamma=\bar\psi_E((\gamma))/N\gamma$. Conjugating ideals exchanges $\bar\psi_E$ and $\psi_E$ and preserves the norm twist. At every nontrivial $\chi$ of $G$ this proves
$$
 \sum_{b\ne0}\chi(Nb)f(bZ)=
 \frac{2qF}{\Omega}\,\chi(NF)^{-1}L(E\otimes\chi,1). \tag{8}
$$
For the trivial character the omitted $q$-Euler factor is retained in the ideal identity. Its value is zero since $L(E,1)=0$; rank-zero nonvanishing would contradict the two known rational independent points.

## Integral descent to the prescribed row

Let $F_E$ be the normalized weight-two newform of $E$; set $I_E(x)=-2\pi i\int_x^{i\infty}F_E(z)\,dz$, $M_E^+(x)=\operatorname{Re}I_E(x)/\Omega_E^+$. In the group ring on $G$ put
$$
 \Theta_q=\sum_{a\in\mathbf F_q^\times} M_E^+(a/q)[a],\quad
 \mathcal G_q=\sum_{a\in\mathbf F_q^\times}\zeta_q^a[a],\quad
 \mathcal P_q=\sum_{b\in\mathbf F_{q^2}^\times} f(bZ)[Nb].
$$
The additive twist gives $\Theta_q(\chi^{-1})=\tau(\chi^{-1})L(E\otimes\chi,1)/\Omega_E^+$ for $\chi\ne1$. The use of real parts is valid for complex even characters because $I_E(-a/q)=\overline{I_E(a/q)}$. Also $\tau(\chi)\tau(\chi^{-1})=q$. At augmentation the sum of modular symbols is $(a_q-2)L(E,1)/\Omega_E^+=0$ by the weight-two Hecke relation. Thus at all characters the exact identity is
$$
 \mathcal P_q=(\sqrt2 F)\,[NF]^{-1}\mathcal G_q\,\Theta_q^\#,
 \qquad [a]^\#=[a^{-1}]. \tag{9}
$$
This proof by characters is performed in characteristic zero. Its integral coefficients are then reduced directly, without division by $|G|$. The $f(bZ)$ are integral at the research place by disjoint good reduction. The denominators of all $M_E^+(a/q)$ divide a fixed integer: use a fixed rational modular parametrization of $E$, its fixed nonzero differential multiplier, the finite cusp set and the Manin–Drinfeld torsion assertion on cusp differences, and $2\operatorname{Re}\Lambda_E\subseteq\Lambda_E^+$. Exclude these finitely many primes. The scalar $\sqrt2F$ is a unit at all research primes away from $2,5,7$ and $\mathcal G_q$ has augmentation $-1$. From (9), the zeroth and first rows of $\Theta_q$ vanish mod $p$, since the corresponding rows of $\mathcal P_q$ vanish unconditionally. Inversion preserves its quadratic row when the two lower rows vanish, by $\binom{-j}{2}=\binom j2+j$. Hence the actual surviving norm-circle coefficient is
$$
 S_2=-\sqrt2F\sum_{a\in\mathbf F_q^\times}
      \binom{\ell_q(a)}2M_E^+(a/q)\pmod\pi . \tag{10}
$$
Changing $Z$ multiplies (9) by a fixed group element, harmless on this row after its predecessors vanish. Changing the physical differential on $B$ scales $f$ and $\Omega_E^+/\Omega$ by the same fixed scalar. Equations (9) and (10) identify the full original curve, period and integral coefficient. They leave open the nonvanishing of this quadratic moment for suitable $q$ at infinitely many research primes.

Primary model data: [John Cremona's elliptic-curve data, allgens.70000-79999](https://github.com/JohnCremona/ecdata/blob/master/allgens/allgens.70000-79999), blob 50c88f0dda625c624274b84e0a85e67f10f930ba, read and checked against the exact row above. The CRT, period, Gauss and group-ring identities used here are proved explicitly above and in the native formal coefficient calculation.
