# R2112 应用附页：严格极点的基本 Heegner 点、固定 CM 靶与全层局部正交

**状态：已证明；本课题未完成。** 本页承接[R2112](R2112-two-rational-points-in-the-original-eisenstein-CM-Selmer-group.md)的同一原曲线、实际 P 挠同构和真实 Kummer 类。基础冻结源 `c691b51ebde268df3c5799d10211f5570719c9f6` / blob `e82c8e65de8ae681a00ef07d5bec2f9c7edc2049` 全31179字符已由 root 完整读取及独立核验。末节的临界 corank 与全P加强使用直接核过的 Mazur–Rubin 2007 定理。

奇偶增量的独立冻结源为 `5d9b76775e766ca01d9a0e248413dfee3a684d53` / blob `191e6e100081dbb95611571509a00848e4789dec`；最终源34033字符，新增2854字符已root逐字读取，以下第八节给完整证明并直接核原刊引用。


前六节的严格 Heegner 测试需要匹配的二分域，适用全部端点。第七节的固定四 CM 靶与后面的两局部结构不要求匹配；用到原有理秩至少二的结论时始终要求 \(u,v>1\)。原课题只在真正得到全部非CM曲线的绝对界或完整反例族时完成，下面各证书不替代这一量词。

## Local orders of basic Heegner points at the strict poles of the original matched curve

Let \(u,v\) be the coprime positive endpoints, prime to \(6\), of the negative-square-pole family. Write \(U=u+v,\ V=u-v\ne0,\ S=UV,\ D=u^2+v^2,\ P=p^h,\ p>37\). Assume the original exceptional depth and the matched two-division fields as in R2112 and R2114. Thus \(M=\mathbf Q(\sqrt{-3})\), \(u=x^P,v=y^P\), and the actual comparison of
\[
 C:y^2=x^3-3S^2x+2DS^2
\]
with a rational Mordell curve at level \(P\) selects one \(W\in\{U,V\}\). Put \(W'\) equal to the other factor, let \(\sigma=-1\) for \(W=U\) and \(\sigma=1\) for \(W=V\), and put \(T=\sigma uv\). The fixed positive Mordell target can be written \(A:y^2=x^3+(W'/W)^2\). The notation \(E=C^{(T)},B=A^{(T)}\) denotes quadratic twists in short Weierstrass form. The point
\[
   Q=(-\sigma uv,\,2(uv)^2/W)\in B(\mathbf Q)
\]
is rational for every pair of endpoints. Let \(p^a\) be its order in \(B(\mathbf Q)/P B(\mathbf Q)\), allowing \(a=0\). This order, or any certified lower bound \(a_0\le a\), is admissible in the tests below. In particular \(a=h\) when the point is primitive at \(p\). The field \(H\) below is a freely chosen auxiliary field; it need not be the original Cartan field.

### The local and global conclusions

Let \(N\) be the conductor of \(E\), and take an imaginary quadratic field \(H\) of fundamental discriminant different from \(-3,-4\) in which every prime divisor of \(N\) splits. Choose an ideal \(\mathfrak n\subset\mathcal O_H\) with \(\mathcal O_H/\mathfrak n=\mathbf Z/N\), and a rational modular parametrization \(X_0(N)\to E\) carrying infinity to zero. Let \(Y_H\in E(H)\) be the trace from the Hilbert class field of the image of the conductor-one cyclic CM isogeny belonging to \(\mathfrak n\), and let \(c\) denote the nontrivial automorphism of \(H/\mathbf Q\). Then
\[
             (1-c)Y_H\ \in\ p^a E(H).                              \tag{1}
\]
For every original pole \(q\mid uv\) and every \(w\mid q\) in \(H\),
\[
  p^a\,\operatorname{ord}\big(Y_H\bmod P E(H_w)\big)\ \le P,
       \qquad             Y_H\in p^a E(H_w).                      \tag{2}
\]
The order inequality in (2) holds at any place where the restriction of the original transported class is zero. Its divisibility formulation at the poles uses their actual local groups. Both (1) and (2) apply with any reduction type at \(p\), including additive reduction, and give an exclusion if an actual Heegner point violates either test. They do not require a rank computation or a prediction about the sign. In (1) a single good reduction at a prime different from \(p\) can certify failure of \(p^a\)-divisibility. The same conclusions hold on \(E^{(-3)}\), taking that curve's own conductor, parametrization and Heegner point.

### The class on the non-CM curve

The inverse comparison in the note on the two independent Mordell sections and the fixed pole division point gives
\(\xi\in\operatorname{Sel}_{P}(E/\mathbf Q)\) of order \(p^a\), the image of the actual Kummer class of \(Q\) under the inverse \(P\)-torsion isomorphism. At \(q\mid uv\) its localization is zero. Indeed \(q\ge5\), \(q\ne p\) and \(W,W'\) are units there. For odd \(v_q(uv)\) the Mordell twist \(B\) has type \(I_0^*\), whose group of local points modulo \(P\) is zero. For positive even \(v_q(uv)=2k\), scaling to the good local curve divides the \(y\)-coordinate by \(q^{3k}\); the resulting point has \(y\)-valuation \(k>0\) and reduces to a nonzero two-torsion point. This reduction has a \(P\)-multiple lift, since the formal group is uniquely \(P\)-divisible. At \(p\), \(T\) is a unit and the inverse comparison uses the same tame good-reduction extension of absolute ramification degree at most \(12<p-1\). The construction away from the poles is given in the inverse comparison note. In particular its quantitative lower bounds (from \(s=v_p S\) and from the canonical height of \(Q\)) can be substituted for \(a\). For example if \(p\nmid W\) and \(2h\le s\le3h\), then \(a\ge h-\lfloor(s-1)/3\rfloor>0\).
The rational isogeny \(B\to B^{(-3)}\) of degree three on the \(j=0\) curves transports this point class with its exact \(p\)-power order. Twisting the original comparison by \(-3\) gives the corresponding class on \(E^{(-3)}\), with the same strict pole localizations. At \(p\) and the odd poles this additional twist is unramified. At \(3\), restriction to the quadratic twisting field, followed by corestriction, preserves the local Kummer condition since \(p\) is odd.

### The Heegner input at the exceptional prime

Use Kolyvagin's bound in the precise form of Matar and Nekovář, §§0.1–0.4 and 0.11 (revised version of JTNB 31 (2019), 455–501). If \(Y_H\) has infinite order, the group \(E(H)\otimes\mathbf Z_p\) is free of rank one and
\[
    p^m\Sha(E/H)[p^\infty]=0,\qquad
    m=v_p[\,E(H)\otimes\mathbf Z_p:\mathbf Z_pY_H\,].             \tag{3}
\]
Their (0.3) assumes \(p\ne2\), the stated Heegner data, residual irreducibility over \(\mathbf Q\), \(E(H)[p]=0\), and the vanishing of \(H^1(H(E[p^{i+j}])/H,E[p^i])\) for all \(i,j\ge0\). These hypotheses hold here. The full residual normalizer in the original exceptional range acts irreducibly. A quadratic twist leaves the projective action unchanged. More explicitly all scalar squares of the original residual scalar group occur after twisting, by squaring a lift, and a further square is realized over \(H\). Since \(p>37\) this gives a nonidentity residual scalar of order dividing \(p-1\). At each finite torsion level, take the prime-to-\(p\) part of any lift in the actual image over \(H\). It is the scalar Teichmüller lift: the kernel of reduction is a \(p\)-group and the scalar Teichmüller matrix commutes with that lift, so their ratio is both of prime-to-\(p\) order and congruent to the identity. It follows that \(E(H)[p]=0\) and Sah's lemma gives the required cohomology vanishings. The same argument applies after the second quadratic twist. Thus (3) uses neither residual surjectivity nor good reduction at \(p\). The cited theorem already bounds the exponent in (3).
[Primary source, revised text](https://arxiv.org/pdf/1808.09544#page=1).

### Cancellation of the global index

Restriction from \(\mathbf Q\) to \(H\) preserves the full order of \(\xi\) by corestriction. Its restriction is fixed by \(c\). Let \(L\) denote either localization to a strict place or the homomorphism \(1-c\) on \(\operatorname{Sel}_{P}(E/H)\). The restricted class is in the kernel of \(L\). When restricted to \(E(H)/PE(H)\), the former map is the usual localization followed by the injective local Kummer map; the latter is \(1-c\) on rational points modulo \(P\).

If \(Y_H\) is torsion, it is \(p\)-divisible to all depths, since \(E(H)[p]=0\). Otherwise let \(Z\) generate \(E(H)\otimes\mathbf Z_p\); write \(Y_H=p^m bZ\) with \(b\in\mathbf Z_p^\times\). Put \(p^\ell=\operatorname{ord}(L(Y_H)\bmod P)\). If \(\ell>0\), the image of \(Z\) under \(L\) has exact order \(p^{m+\ell}\), so the kernel of \(L\) in the global Mordell–Weil line modulo \(P\) has order \(p^{h-m-\ell}\). By (3), \(p^m\xi\) belongs to that kernel. Its order is \(p^{\max(a-m,0)}\). This gives \(a+\ell\le h\); the same inequality holds at once if \(\ell=0\). On the global free line modulo prime-to-\(p\) torsion, this is precisely (1). At a strict place this proves the first assertion of (2).

For the second assertion of (2), \(H_w=\mathbf Q_q\) since \(q\mid N\). The twist of \(C\) has potentially multiplicative reduction. When the twist is ramified, its additive component group has order at most four and its connected group contributes no \(p\)-primary quotient. With nonsplit multiplicative reduction the component group has order at most two and the \(p\)-primary part of the smooth reduction is cyclic of order the \(p\)-part of \(q+1\). For split multiplicative reduction, use \(\mathbf Q_q^\times/q_E^\mathbf Z\), where the Tate parameter \(q_E\) depends only on \(J\) and is an actual \(P\)-th power in \(\mathbf Q_q^\times\) at every original pole split in \(M\), by the original Tate condition. At an inert pole of \(M\) the original exponent \(-v_q J\) is divisible by \(P\) and \(q\equiv-1\bmod P\), so every unit of \(\mathbf Q_q\) is a \(P\)-th power and the same conclusion holds. In all cases \(q\equiv\pm1\bmod P\). Each nontrivial cyclic direct factor in the \(p\)-primary part of \(E(H_w)\) therefore has order at least \(P\): the smooth factor in the split case has \(p\)-valuation zero or at least \(h\), the free valuation coordinate is killed by \(v_q(q_E)\in P\mathbf Z\), and the full Tate relation is in \(P\) times the local multiplicative group. Equivalently, its nonzero Smith factors have exponent at least \(h\). On such a group an element of order at most \(p^{h-a}\) modulo \(P\) is \(p^a\)-divisible. This completes (2).

### Which of the two rational twists has positive sign

The product of the two root numbers is determined even when their individual signs have not been computed. In this negative-square-pole setting
\[
 w(E)w(E^{(-3)})=(-1)^t,\quad
 t=\#\{q\ge5:q\mid uv,\ q\equiv2\bmod3,\ 2\mid v_q(uv)\}.          \tag{4}
\]
At \(3\), \(3\mid S\) since \(u,v\) are prime to three. The simultaneous good model from the local comparison can be used at an auxiliary Tate prime different from three: put \(b'=S\sqrt{2D}\) in \(\mathbf Q_3\), take \(\gamma^3=-b'^2,\ \lambda^4=3\gamma^2\), and translate and scale \(x=\gamma+\lambda^2 X,\ y=\lambda^3Y\). Both \(C\) and \(A_{b'^2}:y^2=x^3+b'^2\) have the same good special fibre, since the differences in their two coefficients have valuations \(2v_3(S)/3\) and \(2v_3(S)/3-1/2>0\). They have identical descent actions on it. Thus their auxiliary Tate modules over \(\mathbf Q_3\) are isomorphic. Twisting by \(T\) preserves the comparison and the two local Mordell twists by \(1,-3\) are three-isogenous. The local root numbers at three agree.

At every other finite place the quadratic character of \(M\) is unramified, so the local root-number ratio is its Frobenius sign raised to the conductor exponent. At two the original curve has a good model after an unramified extension and a tame extension of degree dividing three: set \(\lambda^3=4S\sqrt{D/2}\); the short-to-long substitution \(x=\lambda^2X,\ y=\lambda^3(Y+1/2)\) gives \(Y^2+Y=X^3-3S^2\lambda^{-4}X\), whose linear coefficient has positive valuation. The square root of \(D/2\) requires at most the unramified quadratic extension, since \(u\equiv\pm v\bmod16\) gives \(D/2\equiv v^2\equiv1\bmod8\). Therefore the conductor exponent is zero or two before twisting. If \(T\) is ramified as a quadratic character at two, its positive-depth inertia action is scalar and both characters acquire the same positive conductor, giving an even conductor exponent again. At odd primes \(q\ge5\) dividing \(S\), one scales after extracting a cube root of \(S\) to a good model with \(j=0\) when \(v_q(S)>0\); hence the conductor exponent is zero or two. At a pole it is one precisely when \(v_q(uv)\) is even, and two otherwise. At all remaining odd primes the equation is good up to an unramified twist. At infinity both curves have the same sign. This proves (4).

If \(t\) is odd, at least one of the two explicitly specified rational curves has sign \(+1\). For that curve every \(Y_H\) is divisible by \(p^a\) in \(E(H)\). Indeed the usual action of complex conjugation on the traced CM isogeny is the Fricke involution up to ideal-class permutation: its action on the modular quotient is multiplication by \(-w(E)\), up to a cuspidal torsion translation. That translation has order prime to \(p\) since \(E(H)[p]=0\). Now (1) gives the asserted divisibility, as \(p\) is odd. Equivalently the same implication for an infinite \(Y_H\) follows from Gross–Zagier: nonvanishing of the first derivative over \(H\) and the factorization into the two rational twists give analytic rank zero over \(\mathbf Q\) for the sign \(+1\) curve, and hence rank zero there by Gross–Zagier–Kolyvagin. Formula (1) and the strict local conclusions also apply when \(t\) is even.

These conclusions specify actual Heegner points on the original twist, including cases in which the two-division cubic field or the numerator support is large. A uniform nondivisibility theorem for these particular Heegner points at a strict place has not been obtained.

### 6. Which pole can detect a failure of local divisibility?

At an odd pole \(q\mid uv\) the Heegner hypothesis gives \(H_w=\mathbf Q_q\). Up to a rational torsion translation, a basic Heegner point specializes to the identity component. This is the geometric reduction statement in Jetchev, *Global divisibility of Heegner points and Tamagawa numbers*, Compositio Math. 144 (2008), §4.3.1, Lemma 4.2, extracted there from Gross–Zagier, III.1 and III.3. Tracing from the unramified class field preserves the identity component. The rational torsion translation is \(p\)-divisible, by the scalar calculation above. The separate global Tamagawa theorem in that paper assumes surjectivity of the residual representation and \(p\nmid 2N_E\); the local tests here use the geometric lemma only. [Jetchev, pp. 819–820](https://doi.org/10.1112/S0010437X08003497).

When \(v_q(uv)\) is odd the additive group and the component group both have order prime to \(p\). When it is even, let \(\delta_q=1\) for split multiplicative reduction of \(E\) and \(-1\) for nonsplit. The smooth reduction has order \(q-\delta_q\). Consequently the local condition on a basic Heegner point is automatic at poles with \(\delta_q\ne\chi_M(q)\), since \(q\equiv\chi_M(q)\bmod P\). When both signs are positive the split component group itself has order divisible by \(P\), since \(-v_q(J)=2v_q(uv)\). For both signs negative the smooth group has order divisible by \(P\) and the rational component group has order at most two.

In particular consider \(uv\) square, \(W=U\), and every \(q\mid uv\) inert in \(M\). Then \(E\) is rationally isomorphic to \(C^{(-1)}\). Write \(t_0\) for the member of \(\{u,v\}\) that is a unit at \(q\). The reduced short equation is
\[
 y^2=(x+t_0^2)^2(x-2t_0^2).
\]
Its tangent directions at the node are \(\pm t_0\sqrt{-3}\). All poles therefore have nonsplit multiplicative reduction. At all other finite places the curve is potentially good, so every rational Tamagawa number of \(E\) is prime to \(p\). Multiplication by two sends \(Y_H\) into the smooth subgroup at the pole. For its reduced point put \(d=y/(x+t_0^2)\) and
\[
 z_q=\frac{d+t_0\sqrt{-3}}{d-t_0\sqrt{-3}}
       \quad\in\ker(\mathbf F_{q^2}^{\times}\longrightarrow
                         \mathbf F_q^\times),
 \qquad z_q(O)=1 ,
\]
where the arrow is the norm. This parametrization identifies the smooth group with the cyclic norm-one torus. The formal reduction kernel and the component group are prime to \(p\) in the sense of \(p\)-divisibility. Formula (2) is thus equivalent in this case to the concrete equality
\[
 z_q^{(q+1)/p^a}=1 .
\]
Changing the square root inverts \(z_q\) and preserves the test. This gives an actual reduction test on any specified basic Heegner point and includes the branch with completely \(p\)-prime Tamagawa product. Establishing a violation on all original curves in that branch would require an additional nondivisibility input.

For \(W=V\), \(uv\) square and \(u,v>1\), the inverse twist is \(E=C\). The two original independent rational points give rank at least two. Gross–Zagier–Kolyvagin then forces every such basic Heegner point on this curve to be torsion, and \(E(H)[p]=0\) makes these tests automatic on this member of the pair.

### 7. A basic Heegner point that excludes all exceptional primes on the smallest two-prime CM support

This application uses the positive CM comparison already supplied by the original curve. It does **not** require a match of the two-division fields. Write the associated curve as \(A_b:y^2=x^3+b^2\), so that multiplying \(b\) by a rational cube leaves its rational isomorphism class unchanged. Assume \(u,v>1\), and that \(C\) has nonsplit multiplicative reduction at every \(q\mid uv\), equivalently \((3/q)=-1\) at each such \(q\). If
\[
 [b]=[4n]\text{ in }\mathbf Q^\times/\mathbf Q^{\times3},
 \qquad n>0\text{ cube-free},\qquad \operatorname{rad}(n)=5\cdot7,
 \tag{5}
\]
then there is **no** original exceptional \(p>37\), at any depth. In terms of the cube-free part of \(b\), this is the complete first two-prime support \(R=35\) with \(v_2(b)=2\bmod3,\ v_3(b)=0\bmod3\). Both a positive and a negative local cubic orientation are allowed. The proof in the two rank-one cases supplies a basic Heegner point indivisible by every prime \(p>37\) in one fixed imaginary quadratic field.

Indeed R2112 transfers the full Kummer image of \(C(\mathbf Q)/P\) into \(\operatorname{Sel}_P(A_b/\mathbf Q)\) under these pole conditions. At a nonsplit multiplicative pole the rational component group has order at most two. After restricting to the maximal unramified extension, the smooth group is \(P\)-divisible, so every local Kummer class is unramified and is in the good Mordell curve's Kummer image. Away from the poles the common good models and the finite-flat comparison at \(p\) are those in R2112. The two original rational sections are independent for \(u,v>1\); hence the **saturated rational Mordell–Weil group** has rank at least two and its image contains \((\mathbf Z/P)^2\). This applies even if the two displayed sections do not generate a \(p\)-saturated subgroup.

For the odd integer \(n\) of (5) set \(E_n:Y^2+Y=X^3+(n^2-1)/4\). The transformation \(x=4X,\ y=8Y+4\) identifies this model with \(A_{4n}\). The four possibilities, written in Cremona numbering, are as follows.

| \(n\) | Curve | Rank over \(\mathbf Q\) | Generator of the free part if the rank is one |
|---:|---|---:|---|
| \(35\) | 33075ci1 | 1 | \([-6:9:1]\) |
| \(175\) | 33075v1 | 0 | |
| \(245\) | 11025j1 | 0 | |
| \(1225\) | 33075ch1 | 1 | \([37758:448244:343]\) |

Here the projective coordinates mean \(X=X_0/Z_0,\ Y=Y_0/Z_0\). In all four rows \(E_n(\mathbf Q)_{\rm tors}\) has order three. The models, optimality code 1, and Manin constant 1 are certified by Cremona's modular-symbol and saturation tables. In particular the modular parametrization used below is the optimal one, normalized at infinity; the integral in the Gross–Zagier formula uses its Néron differential. No isogeny of unknown degree is used. See also the computed Manin constant for every optimal conductor at most 60000, Grigorov–Jorza–Patrikis–Stein–Tarnita, Prop. 3.18. In each rank-zero row the **exact modular-symbol** analytic BSD quotient is 1, so Burungale–Flach, Cor. 2 and its rational CM consequence, gives trivial Tate–Shafarevich group, contradicting the transfer. The printed rank-one analytic Sha entries are not used. [Cremona's data and exactness conventions](https://johncremona.github.io/ecdata/); [generators](https://github.com/JohnCremona/ecdata/tree/master/allgens); [optimality and Manin constants](https://github.com/JohnCremona/ecdata/tree/master/opt_man); [rank-zero modular symbols](https://github.com/JohnCremona/ecdata/tree/master/allbsd); [Burungale–Flach](https://arxiv.org/abs/2206.09874).

For both rank-one rows take \(H=\mathbf Q(\sqrt{-59})\). The discriminant is \(-59\), and \(3,5,7\) split, since \(-59\) is congruent to \(1,1,4\) at those primes. Thus this is a Heegner field for \(N=33075\). Its only units are \(\pm1\). Write \(Y_H\) for the trace of the conductor-one point under the optimal parametrization. The following bounds use only fixed-curve calculations:
\[
\begin{array}{c|cc|c}
 n&L'(E_n,1)&L(E_n^{(-59)},1)&
       \Omega_n=\int_{E_n(\mathbf R)}|\omega|\\ \hline
 35 &(3.95,3.97)&(2.18,2.21)&(1.61,1.63)\\
 1225 &(4.46,4.48)&(0.66,0.68)&(0.49,0.50).
\end{array} \tag{6}
\]
In particular \(L(E_n/H,s)\) has a simple zero at one. Write \(\Lambda_n\) for the period lattice of \(\omega=dX/(2Y+1)\). Gross–Zagier for the traced point, with \(u_H=\#\mathcal O_H^\times/2=1\) and \(c_\varphi=1\), gives
\[
 h_H(Y_H)=
 \frac{\sqrt{59}\,L'(E_n,1)L(E_n^{(-59)},1)}
 {2\,{\rm area}(\mathbf C/\Lambda_n)} .
\]
The height \(h_H\) is relative to \(H\); it restricts to twice the rational height. These are (3.2), (3.5) and Lemma 3.19 in Grigorov et al.; for the Galois and Kolyvagin hypotheses we use the later corrected theorem of Matar–Nekovář. The factor \(\deg\varphi\) cancels after writing the Petersson norm as the period integral using \(\varphi^*\omega\). Since \(\mathcal O_M\) has class number one, \(\Lambda_n=\alpha\mathcal O_M\). It is stable under complex conjugation, so \(\bar\alpha/\alpha\in\mu_6\). Its primitive real period is \(\Omega_n\) (the real curve is connected). Up to a unit either \(\alpha\) is real or \(\alpha\sqrt{-3}\) is real, giving
\[
             2\,{\rm area}(\mathbf C/\Lambda_n)
                      \ \ge\ \Omega_n^2/\sqrt3 .
\]
Consequently \(h_H(Y_H)<46\) in the first row of (6), and \(<172\) in the second. Gross–Zagier–Kolyvagin gives rank one over \(H\). If \(Z\) generates the torsion-free quotient over \(H\), the rational generator \(G\) in the table has index one or two there. Indeed conjugation acts trivially on this rank-one quotient, and \(Z+cZ\) is rational. This argument allows new torsion over \(H\). [Gross–Zagier](https://math.bu.edu/people/svh/GZ1.pdf); [Grigorov et al., §§3.2–3.5](https://ctarnita.scholar.princeton.edu/sites/g/files/toruqf2676/files/bsd_0.pdf); [Matar–Nekovář, (0.3), (0.12)](https://arxiv.org/pdf/1808.09544v2#page=1).

Here is a height check independent of the tabulated regulator. In short coordinates put \(z=x^3/(4n)^2\). Doubling induces
\[
 f(z)=z(z-8)^3/(64(z+1)^3).
\]
For a reduced fraction \(z=A/B\), the two homogeneous output coordinates have gcd dividing \(2^6 3^6\). At two, either the numerator is odd or \(B,A+B\) are odd. At three any common divisor requires \(A\equiv-B\bmod3\), and the two linear factors \(A-8B,A+B\) differ by \(9B\). If \(H_0=\max(|A|,|B|)\), the maximum of the two unreduced output coordinates is between \(H_0^4/8192\) and \(729H_0^4\). For the lower bound use \(|A|\ge16|B|\), or \(|A+B|\ge |B|/2\) with \(|A|<16|B|\), or \(|A+B|<|B|/2\). Thus \(|h(f(z))-4h(z)|<20\). Two exact iterations at the displayed \(G\)'s give \(117<h(f^2(z))<118\) and \(432<h(f^2(z))<433\), respectively. The absolute canonical height in the half-\(x\)-height convention is \(\lim_j4^{-j}h(f^j(z))/6\). This gives lower bounds \(1.14,4.42\), even with the telescoping error \(20/(3\cdot 6\cdot16)\). These smaller convention-independent lower bounds suffice also for the rational height \(h_{\mathbf Q}\) used in (3.5). It follows that \(h_H(Z)\ge h_{\mathbf Q}(G)/2>0.57,2.21\) in the two cases. Therefore
\[
 \big[E_n(H)/E_n(H)_{\rm tors}:\mathbf Z Y_H\big]<10
\]
in both cases. For every \(p>37\) inert in \(M\), \(E_n\) has good supersingular reduction at \(p\), with irreducible residual inertia of level two. Theorem (0.12)(1) of Matar–Nekovář now gives \(\Sha(E_n/H)[p^\infty]=0\), also when \(p=59\). Restriction and corestriction give \(\Sha(E_n/\mathbf Q)[p^\infty]=0\). Thus \(\operatorname{Sel}_P(E_n/\mathbf Q)\) is cyclic of order \(P\), contradicting the actual rank-two transfer. This finishes all four rows without a rank-one BSD assertion.

#### Fixed arithmetic for (6)

Put \(c=2\pi/\sqrt{33075}\), \(\chi(j)=(j/59)\), the quadratic character of \(-59\). Set \(a_1=1\). At \(r=3,5,7\), \(a_r=0\) and the Euler polynomial is 1. At all other primes \(r\equiv2\bmod3\), \(a_r=0\) (including the good prime two). At the remaining primes use
\[
 a_r=-\sum_{j\bmod r}\left(\frac{j^3+(4n)^2}{r}\right).
\]
For \(m=rk\) with \(r\) prime, use \(a_m=a_ra_k-r a_{k/r}\) if \(r\mid k\) and \(r\nmid33075\); otherwise \(a_m=a_ra_k\). These relations give all the integers required below. Deligne's bound gives \(|a_m|\le d(m)\sqrt m\le2m\). The two real sums \(\sum_{j\ge1}a_j e^{-cjt}\), for \(t=3/2,2/3\), have opposite signs in both cases: the respective pairs lie in \((-0.43,-0.42),(0.95,0.96)\) and \((0.85,0.86),(-1.94,-1.92)\). The Fricke functional equation therefore gives the odd sign of \(L(E_n,s)\). Twisting by \(-59\) reverses the sign since \(\chi(-33075)=-1\). Its conductor is \(59^2\cdot33075\). The two approximate functional equations in this normalization are
\[
 L'(E_n,1)=2\sum_{j\ge1} \frac{a_j}{j} E_1(cj),\quad
 L(E_n^{(-59)},1)=2\sum_{j\ge1}\frac{\chi(j)a_j}{j}e^{-cj/59},
 \qquad E_1(z)=\int_1^\infty e^{-zt}\,\frac{dt}{t}.
\]
For clarity the following finite bounds reproduce the enclosures using just exponentials and integers.

* For the two Fricke tests truncate at 1300. For \(x=e^{-ct}\), add error \(2x^{1301}(1301-1300x)/(1-x)^2\). For the twisted value truncate at 40000, with error \(4e^{-40001c/59}/(1-e^{-c/59})<7\cdot10^{-7}\).
* For the derivative take \(M_0=1024,\ K_0=1244857,\ J=\lfloor K_0/M_0\rfloor\). For \(j\le J\) sum
\[
 B_j=\sum_{k=M_0}^{\lfloor K_0/j\rfloor} e^{-cjk/M_0}/k .
\]
Monotonicity gives \(B_j-e^{-cj}/M_0\le E_1(cj)\le B_j+e^{-40}\). After the \(J\)-th term use \(4e^{-c(J+1)}/(1-e^{-c})\) as absolute tail. Including the signs of \(a_j\), the lower and upper endpoints lie in \((3.956,3.962)\) and \((4.463,4.469)\), respectively for the two curves.
* All exponentials in these tests can be enclosed by fixed-point powers. For exponents \(3c/2,2c/3,c/59,c/M_0\), use \(d=949497065813750,977230847485059,999414602609938,999966261741688\), respectively, with \(|e^{-\text{exponent}}-10^{-15}d|<10^{-15}\). These four inequalities follow from the alternating exponential series through degree 12 and \(3.1415926535897932384<\pi<3.1415926535897932385\). Start \(A_0=10^{25}\), \(A_{i+1}=\lfloor d A_i/10^{15}\rfloor\). For each \(i\) the difference between \(A_i/10^{25}\) and the true \(i\)-th power is at most \(i(10^{-15}+10^{-25})\). All remaining sums and the rounding-error comparisons are rational. For \(B_j\) one can use the uniform error \(K_0(10^{-15}+10^{-25})(1+\log(K_0/(jM_0))+1/M_0)\).
* The real period on the minimal model is \(2(4n)^{-1/3}\Omega_1\), where \(\Omega_1=\int_{-1}^{\infty}(1+t^3)^{-1/2}\,dt\). Integrating the three monotone functions \(2/\sqrt{3-3s^2+s^4}\), \(1/\sqrt{1+s^3}\), \(2/\sqrt{1+s^6}\) on \(0\le s\le1\) gives this integral after splitting at 0 and 1. The left and right endpoint sums on 1000 equal intervals give \(4.20<\Omega_1<4.21\).

This certificate concerns the given positive CM target and the rank of the actual original curve. The rank-zero rows can also be read from earlier small-support methods. The rank-one rows use a nondivisible point over the same field \(H\), and do not depend on an unspecified threshold for fixed support or on an upper bound for the denominator of \(J\).

#### One or two split multiplicative poles

Let \(t\) count the distinct split multiplicative poles of the original \(C\). For the rank-zero rows of (5) there must be at least two such poles. For a rank-one row with \(1\le t\le2\), let \(G\) denote its tabulated generator on the fixed CM model. At every split multiplicative pole \(q\) of \(C\) that is inert in \(M\), the point reduced on the good CM curve satisfies
\[
 \begin{array}{ll}
 t=1:&[(q+1)/P]\,\bar G=O,\\
 t=2:&[(q+1)/p^{\lceil h/2\rceil}]\,\bar G=O .
 \end{array}                                                     \tag{7}
\]
In particular a single nonzero reduction in (7) excludes that original depth. The condition uses the integral reduction of an actual fixed generator; it does not require identifying the image of a Tate line between the two curves by a separate local choice. At a split pole \(q\) that splits in \(M\), the corresponding condition is membership in the quotient by the transported unramified unit line described below.

To see this at the full allowed depth, use the globally marked module \(D_0=C[P]\simeq A_b[P]\). The two Weil pairings on it differ by a single unit of \(\mathbf Z/P\). At each place write \(L_{C,w},L_{A,w}\) for the two local Kummer images, and \(I_w=L_{C,w}\cap L_{A,w}\). The Kummer images equal their own annihilators for the perfect local Tate pairing. Hence \(L_{C,w}/I_w\) and \(L_{A,w}/I_w\) pair perfectly. Away from the poles the two conditions coincide by the common prime-to-\(p\) good-reduction extension (at \(p\), the common finite-flat model after the small tame extension) and restriction–corestriction in both directions. At a nonsplit multiplicative pole, \(C\)'s condition lies in the unramified condition by the component-group argument above. The two groups have equal orders, since at \(q\ne p\) both orders equal \(\#D_0(\mathbf Q_q)\), so these conditions coincide too. At infinity the local cohomology is zero.

At a split multiplicative pole the Tate parameter is in \(\mathbf Q_q^{\times P}\) at the actual exceptional depth. The local extension of \(\mathbf Z/P\) by \(\mu_P\) consequently splits. The Tate curve's Kummer image is the embedded \(H^1(\mathbf Q_q,\mu_P)=\mathbf Q_q^\times/\mathbf Q_q^{\times P}\). Its intersection with the good curve's unramified condition consists exactly of the images of units: a unit has a \(P\)-th root over the maximal unramified extension, while valuation modulo \(P\) detects the restriction of the Kummer class to inertia. Thus the quotient of the Tate condition by the intersection is a single cyclic group of order \(P\); by local duality the same is true of the quotient on the good curve. If \(q\equiv-1\bmod P\), the unit part already vanishes and the intersection is zero. If \(q\equiv1\bmod P\), the intersection is the unramified line of order \(P\) contributed by the units.

Write \(S_C,S_A,S_I\) for the two full Selmer groups and the group cut out by all the \(I_w\). The image of \(S_C/S_I\) in the sum of local quotients annihilates the image of \(S_A/S_I\) under the sum of the local pairings, by global reciprocity. Their ambient groups are in perfect duality and have order \(P^t\). Thus for the same original level,
\[
 \# S_C\ \le\ \frac{\# S_A\,P^t}{[S_A:S_I]^2}.                 \tag{8}
\]
This uses only the local orthogonality and global reciprocity for the two actual Kummer structures. The rank of \(C(\mathbf Q)\) gives \(\#S_C\ge P^2\). In the two rank-zero rows \(S_A=0\) as a group, giving \(t\ge2\). In the rank-one rows \(S_A\) is cyclic of order \(P\), generated by the Kummer image of \(G\); hence if \([S_A:S_I]=p^d\), then \(2d\le (t-1)h\). In particular \(t=0\) is impossible. The localized class of \(G\) in each one of the quotient groups has order at most \(p^d\).

Finally, if \(q\mid uv\) is an inert prime of \(M\) and a split pole of \(C\), then \(q\equiv-1\bmod P\), \(I_q=0\), and the good \(j=0\) model has trace zero and \(\#A_b(\mathbf F_q)=q+1\). This group's \(p\)-Sylow subgroup is cyclic: \(\operatorname{Frob}_q\) on \(A_b[p]\) has distinct eigenvalues \(1,-1\). Reduction identifies the local quotient by \(P\) with \(A_b(\mathbf F_q)/P\). In a cyclic \(p\)-group of order at least \(P\), a class of order at most \(p^d\) modulo \(P\) has a representative divisible by \(p^{h-d}\). This proves precisely (7), with no loss from an unknown saturation of the original sections.

## 8. 临界极点数、原曲线的 corank 与完整 P 层

沿用第七节实际比较 \(C[P]\simeq A_b[P]\)，仍设 \(u,v>1\)。令 \(t\) 为原 \(C\) 的不同分裂乘法极点的个数。设实际正 CM 靶已知有理秩为 \(r\)，且 \(\Sha(A_b/\mathbf Q)[p^\infty]=0\)。固定四靶中 \(r=0\) 或 \(1\)，但以下论证对任何满足这两个条件的实际靶成立。

若 \(r+t\in\{2,3\}\)，则
\[
 \operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(C/\mathbf Q)=r+t,
 \qquad
 \Sha(C/\mathbf Q)[p^\infty]/
       \Sha(C/\mathbf Q)[p^\infty]_{\rm div}=0.                 \tag{9}
\]
在同一实际层 \(P=p^h\)，整个 \(\operatorname{Sel}_P(A_b/\mathbf Q)\) 均满足两曲线所有局部条件，即 \(S_I=S_A\)。若 \(r+t=2\)，进一步有
\[
             \operatorname{rank}C(\mathbf Q)=2,\qquad
             \Sha(C/\mathbf Q)[p^\infty]=0.                   \tag{10}
\]
当 \(r+t=3\) 时不作秩三或可除 Sha 为零的断言。

证明先在层 \(p\) 比较两个真实自对偶局部结构。原同构输运的 Weil 配对只相差一个全局 \(\mathbf F_p^\times\) 标量，因而有同样的自对偶空间。奇数 \(p\) 的局部二次型是 Tate 自配对的一半，故没有额外的 theta 选择。第七节已证明两结构在每个分裂乘法极点相对维数为一，其他所有地点为零。[Mazur–Rubin, Annals 166 (2007), Th. 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf#page=6) 直接给
\[
      \dim_{\mathbf F_p}\operatorname{Sel}_p(C/\mathbf Q)
                         \equiv r+t\pmod2.                   \tag{11}
\]
这也等于 [Klagsbrun–Mazur–Rubin, Lem. 3.4 与 Th. 3.9](https://annals.math.princeton.edu/wp-content/uploads/annals-v178-n1-p05-p.pdf#page=7) 的奇数 \(p\) 情形；这里直接使用前一原刊定理，不需要任何二次扭族统计结论。

两条曲线均无有理 \(p\) 挠，故
\(\operatorname{Sel}_{p^k}(C/\mathbf Q)=
\operatorname{Sel}_{p^\infty}(C/\mathbf Q)[p^k]\)。
Kummer 正合列中的 \(C(\mathbf Q)\otimes\mathbf Q_p/\mathbf Z_p\) 可除，因而 Selmer 群除以最大可除子群的有限商等于 Sha 的相应商。该有限商有完美交替 Cassels–Tate 配对，其 \(p\) 挠维数为偶数。因此 \(s_C=\operatorname{corank}\operatorname{Sel}_{p^\infty}(C/\mathbf Q)\) 满足与 (11) 相同的奇偶；这正是同一 Mazur–Rubin 论文 [Prop. 2.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf#page=7)。原饱和有理点群的秩至少二给 \(s_C\ge2\)。在 \(r+t=2\) 或 \(3\) 时，奇偶分别强迫 \(s_C\ge r+t\)。

另一方面，第七节式 (8) 在原实际层给
\[
 P^{s_C}\ \le\
 \#\operatorname{Sel}_P(C/\mathbf Q)
 \ \le\ \frac{P^{r+t}}{[S_A:S_I]^2}.                            \tag{12}
\]
故处处等号，\(s_C=r+t\) 且 \(S_I=S_A\)。Selmer 群的有限商若非零，则已有非零 \(p\) 挠，令 (12) 第一处严格大于，矛盾。这证明 (9)。在 corank 为二时，原有理秩已经用满全部 corank，Sha 的可除部分也为零，得到 (10)。

特别是固定两个秩一靶，在 \(t=1\) 与 \(t=2\) 时，式 (7) 同时加强为
\[
            [(q+1)/P]\,\overline G=O                           \tag{13}
\]
对每个在 \(M\) 惰性且是原 \(C\) 分裂乘法极点的 \(q\) 成立。这里是实际生成点 \(G\) 的完整 \(P\) 层约化测试。其原因是 \(S_I=S_A\)，而这类极点的交空间为零；良好 CM 曲线的 \(p\)-主部分循环、阶被 \(P\) 整除，故局部 Kummer 类为零恰等价于 (13)。若该分裂乘法极点在 \(M\) 分裂，则相应结论为生成点的完整 \(P\) 局部类落在输运的未分歧单位线中，不能在这一行把交空间误删为零。

## 9. 固定数值证书的独立复核与覆盖边界

第七节仅用四条指定 CM 曲线的数据，不用浮点形式的秩一 BSD 商。root 从 Cremona 原始 allgens、opt_man、allbsd 文件读取相应行，并直接核其全生成性及秩零 exact 的数据约定。原始文件的 blob 为：allgens.30000-39999 的 845c019ba9bc2b8df10c09c97bb378a4c237e06e；opt_man.30000-39999 的 3329af399626b45b5e6e5fcfb98156bd892fedce；allbsd.30000-39999 的 c5ecff6830d4f049d3490d376f30c9732c6ba062；allbsd.10000-19999 的 20f543302081a670c051f11ff63d68535d4ec086。首曲线的 optimal 性及所有相关导子小于60000时的 Manin 常数1另由原刊 Prop. 3.18 支持。

按第七节给出的整数递推，root 独立生成 \(a_j\) 到40000，重算固定点舍入幂与 \(B_j\) 和。在保守误差下，两导数分别落在
\[
 (3.956718732,\ 3.961459000),\qquad
 (4.463856791,\ 4.467532618).
\]
两扭值的中心为 \(2.1921260890846\) 与 \(0.6701564203224\)，总误差分别小于 \(4.609\cdot10^{-7}\) 与 \(4.606\cdot10^{-7}\)。这些仅用于验证原文更宽的区间 (6)；最终推论不依赖打印小数的最后数位。

误差比较可全在有理数中完成：以 \(10^{20}\) 缩放取 \(\sqrt{33075}\) 的相邻整数界，配合正文的有理 \(\pi\) 界；\(e^{-x}\) 的第十三和第十二交错部分和分别给下上界，验证四个固定底数的误差都小于 \(10^{-15}\)。固定点幂逐步取整累积误差使用正文给出的界。三项周期积分的1000等分端点和，以每个平方根的相邻 \(10^{-20}\) 有理界算得
\[
 \frac{420568427211314950923815}{10^{23}}
 <\Omega_1<
 \frac{420740825123121061516594}{10^{23}}.
\]
这严格蕴涵 (6) 的两个实周期界。两有理生成点的曲线方程用整数恒等式检验；两次倍点输出取既约分数后，最大分子分母的对数严格落在 \((117,118)\) 和 \((432,433)\)。这里可用 \(e\) 的第二十项正级数和及加 \(2/21!\) 的上界比较相应整数幂，无须把对数小数当作认证。

四靶的秩零排除与原先小支撑消费者重合，不另算新原族；两个秩一靶的基本 Heegner 点证书、严格局部测试及临界全层正交为本页所付新输入。若实际靶变化、分裂极点更多、基本点满足全部已知可除条件，仍须继续处理原曲线。特别是 (9) 的 corank 三保留可能的可除 Sha，不能借此声称原曲线秩三或本题已完成。
