# R1081：实际非挠Heegner四邻、两真横向与完整split-q迹

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**实际导3单点非挠、四次两分量与同一q完整横迹已证明；主目标未完成。** 19处好超奇异形式群直接排挠，所得两个横向是真正点值且模除固定有限p后独立。它们在K19的物理母场；尚未等同K−7上的原Θ系数。

Let $E_0=X_0(49)$, with the cusp at infinity as origin and complex multiplication by the integers of $K=\mathbf Q(\sqrt{-7})$. Write $L=\mathbf Q(\sqrt{-19})$, let $H_c$ denote the ring class field of the order of conductor $c$ in $L$, and let $A=E_0^{(-19)}$, $E=E_0^{(57)}$. At $7$, which splits in $L$, choose one of the two primes and its square once and for all. It gives a cyclic level-$49$ subgroup in every lattice of conductor prime to $7$. Denote the corresponding Heegner point of conductor $c$ by $x_c$, and set $y_c=x_c-\infty\in E_0(H_c)$. The identification of the modular curve with its Jacobian is an isomorphism, so $y_c$ determines $x_c$, including its elliptic $j$ invariant. We use CM reciprocity for the actual lattice ideal-class action, in particular $L(j(x_c))=H_c$. For this description of the conductor and field see Cornut, *Mazur's conjecture on higher Heegner points*, §1 (https://webusers.imj-prg.fr/~christophe.cornut/papers/mcinv.pdf).

### H1. Ramification proves that the actual point has infinite order

The field $L$ has class number one and units $\{\pm1\}$. For the class number, the imaginary quadratic Minkowski bound is $2\sqrt{19}/\pi<3$ and $2$ is inert, so every ideal class has the unit ideal as a representative of permissible norm. The prime $3$ is inert in $L$, so
$$
 \operatorname{Gal}(H_3/L)=
 (\mathcal O_L/3)^\times/\mathbf F_3^\times=C_4=\langle\sigma\rangle .
$$
Over $\mathbf Q$ the Galois group is dihedral of order eight, with conjugation inverting the rotation. There are four distinct discriminant $-171$ singular moduli. The action of the rotations on them is regular. The stabilizer of each is a reflection: it has order two, intersects the rotations trivially, and all elements outside the rotations are reflections. Its core is trivial. In particular the normal closure of $\mathbf Q(j(x_3))$ is $H_3$ and contains $L$. At $19$, $H_3/L$ is unramified, while $L/\mathbf Q$ is ramified of degree two. In the dihedral group the inertia group above $19$ has order two and lies outside the rotations. Even if one chosen prime of the quartic $j$ field has smaller ramification, all its conjugates cannot simultaneously be unramified.

The elliptic curve $E_0$ has good reduction at $19$. Therefore if $y_3$ were of order prime to $19$, the entire normal field of its point coordinates, and hence that of its $j$ invariant on the modular curve, would be unramified at $19$ by good reduction and finite étaleness of prime-to-$19$ torsion. This contradicts the preceding paragraph. If the order of $y_3$ were divisible by $19$, then $H_3$ would contain a nonzero point of $E_0[19]$. Here $19$ is inert in the CM field $K$, $a_{19}(E_0)=0$, and the reduction is supersingular. In the good integral formal parameter every nonzero point of $E_0[19]$ specializes to the origin. In $[19](T)/T$ the constant is $19$, intermediate coefficients before degree $19^2-1$ are divisible by $19$, and the coefficient at that degree is a unit by height two. With $v_{19}(19)=1$, the valuation of $T$ at each nonzero point is exactly $1/(19^2-1)$: otherwise the constant term or the term of degree $19^2-1$ alone has smallest valuation. All the later terms have larger valuation. Thus the local ramification degree of a field of definition is divisible by $360$, already more than the entire eightfold extension. This gives a direct local point-degree bound without any classification of possible global residual images. We conclude that $y_3$ is nontorsion.

The same argument supplies a useful uniform torsion bound. For $(c,19)=1$, $H_c/L$ is unramified at the prime above $19$, and its Frobenius there has order at most two: the prime's square is the principal rational ideal $(19)$ in the ring class group. The absolute local ramification degree is two and the residue degree is at most two. The height-two calculation excludes all $19$-primary torsion. All the remaining torsion embeds by reduction into $E_0(\mathbf F_{19^2})$, killed by $20$ since $\mathrm{Fr}_{19}^2=[-19]$. Hence $20$ annihilates $E_0(H_c)_{\rm tors}$, independently of $c$. If $3\mid c$, $(c,7\cdot19)=1$, the class group surjects onto $C_4$. In the generalized dihedral group acting on the distinct singular moduli, the stabilizer again has order two outside the class group and has trivial core (inversion acts nontrivially). Thus the normal closure of the field of a single singular modulus still contains $L$, and the preceding good-reduction argument proves that $y_c$ is nontorsion.

### H2. Which components of this single point survive

Put $Y=y_3$ in the Mordell–Weil group tensored with $\mathbf Q$. The four $3$-neighbours of the conductor-one $L$-point form the actual $C_4$-orbit, since $3$ is inert in $L$. The Hecke relation gives
$$
 (1+\sigma+\sigma^2+\sigma^3)Y=a_3(E_0)y_1=0.                  \tag{H1}
$$
Indeed $3$ is also inert in the CM field of $E_0$. Differences from $\infty$ give the usual Hecke relation on the Jacobian; the rational cusp at infinity has the full degree of the prime-to-level Hecke correspondence.

The quadratic character $\upsilon$ of $C_4$ is $\chi_{-3}\circ N_{L/\mathbf Q}$. Its primitive conductor is $3$ and its field is $L(\sqrt{-3})$. One may see this directly from its local value on $\mathbf F_9^\times/\mathbf F_3^\times$: reduction of the norm followed by the quadratic character of $\mathbf F_3^\times$ is nontrivial, trivial on rational units, and the maximal order class group is trivial. Artin induction yields the Rankin function
$$
 L(E_0/L,\upsilon,s)=L(E_0^{(-3)},s)L(E_0^{(57)},s).
$$
The first factor has negative sign by the quadratic-twist formula ($-3$ is prime to $49$, and $\chi_{-3}(-49)=-1$). The second vanishes at $1$ by the existence of a nontorsion point on the CM curve $E$ and the rank-zero theorem, or by the rank statement and the rank-zero implication of Gross–Zagier–Kolyvagin. Their product and its first derivative vanish at $1$. The Heegner hypothesis at level $49$ and conductor $3$ is satisfied, with $7$ split and prime to the discriminant and conductor. The Gross–Zagier formula with ring class character gives height zero for $e_\upsilon Y$, hence
$$
 (1-\sigma+\sigma^2-\sigma^3)Y=0.                              \tag{H2}
$$
For the precise character version one can use Coates–Li–Tian–Zhai, [*Quadratic Twists of Elliptic Curves*](https://arxiv.org/pdf/1312.3884), Theorem 2.1, with $C=49$, $M=3$, $D_L=-19$. Its conductor, discriminant and Heegner hypotheses all hold here. See also Cai–Shu–Tian, [*Explicit Gross–Zagier and Waldspurger formulae*](https://arxiv.org/pdf/1408.1733).

Combining (H1) and (H2) gives $\sigma^2Y=-Y$ and $\sigma^3Y=-\sigma Y$ in the rational Mordell–Weil group. Because $Y\ne0$ and $T^2+1$ is irreducible over $\mathbf Q$, $Y,\sigma Y$ are independent over $\mathbf Q$. Each of the two primitive order-four projections over $\mathbf Q(i)$ is nonzero. This also proves $L'(E_0/L,\rho',1)\ne0$ by Gross–Zagier for either primitive character $\rho'$ of $C_4$. These are assertions about actual single conductor-three points. After inverting $2$ and $5$ the height-zero terms already vanish in the integral Mordell–Weil module by H1's uniform torsion bound. After discarding the finite set of primes dividing the saturation index of the fixed lattice spanned by $Y,\sigma Y$ in $E_0(H_3)$ modulo torsion, the two vectors are independent modulo $p$. No index depending on the auxiliary conductor has been excluded here.

The irreducible Artin representation $R=\operatorname{Ind}_{L/\mathbf Q}\rho'$ has both self twists $\chi_{-19}$ and $\chi_{-3}$. The first restricts trivially to $G_L$, and the second restricts to $(\rho')^2$, so the inducing character changes from $\rho'$ to $(\rho')^{-1}$. It follows that
$$
 V_pE_0\otimes R \;\simeq\; V_pA\otimes R \;\simeq\; V_pE\otimes R . \tag{H3}
$$
At $p$ odd the literal permutation of the two inducing lines and the usual quadratic twist isomorphisms give this comparison on lattices over $\mathbf Z_p[i]$, without dividing by $p$. Equivalently, over $L$ the negative quadratic twist by $-3$ interchanges the two primitive components of the very same conductor-three Kummer source. The field $K$ is distinct from all three quadratic subfields $L,\mathbf Q(\sqrt{-3}),\mathbf Q(\sqrt{57})$ of $H_3$. Thus $R|_{G_K}$ is still irreducible in characteristic zero and absolutely irreducible over $\overline{\mathbf F}_p$ for odd $p$. Formula (H3) supplies an actual shared Artin twist, with a different coefficient module from the one-dimensional CM character in the original usual-Selmer elliptic-unit packet.

### H3. The exact relative-frame test

Label the genuine four lines by $0,1,2,3$ in their $\sigma$ order. A simply transitive $C_4$ on these four lines has a unique quadratic weight, with plus signs on one opposite pair and minus signs on the other. Up to sign the three possible weights are
$$
 (1,-1,1,-1),\quad(1,1,-1,-1),\quad(1,-1,-1,1).
$$
The first gives zero by (H2). On these same four points the other two give respectively $2(Y+\sigma Y)$ and $2(Y-\sigma Y)$. Both are nontorsion and they are independent. In particular, if another actually identified nonsplit Cartan on this four-line set has a different opposite-pair partition, its quadratic functional on the Heegner tetrad gives a nontorsion value. A change of the sign convention merely negates it. In $\mathrm{PGL}_2(\mathbf F_3)=S_4$ the three cyclic subgroups of order four have precisely these three partitions. This calculation specifies what a physical comparison of trees would have to do at $3$.

### H4. The horizontal trace on the original split-prime ray

The comparison has a fixed nonzero specialization even on the precise auxiliary ray for $E$. Let the research prime $p$ be large and split in $K$, and take $q=\lambda\bar\lambda$ and primitive labels as in the integral packet for $E$, with $\lambda\equiv-1\bmod57\sqrt{-7}$ and the two $p$-adic components of $\lambda$ congruent to $d,d^{-1}\bmod p^b$, $d\not\equiv\pm1\bmod p$. Then $q\equiv1\bmod 19$ and $q\equiv1\bmod3$. Consequently $q$ splits in $L$ and the Frobenius $\sigma_{\mathfrak q}$ of either prime $\mathfrak q$ over $q$ in $H_3/L$ lies in $\{1,\sigma^2\}$: its quadratic character is $\chi_{-3}(q)=1$. The conjugate prime acts by the inverse. For any compatible orientation of $x_{3q}$,
$$
 \operatorname{Tr}_{H_{3q}/H_3} y_{3q}
 = (a_q(E_0)-\sigma_{\mathfrak q}-\sigma_{\mathfrak q}^{-1})Y .       \tag{H4}
$$
This is the complete Hecke relation. Two of the $q+1$ lines are horizontal and represent the two displayed Frobenius actions. The other $q-1$ lines are exactly the orbit of conductor $3q$. The class group is the product of the two local unit quotients by CRT since $\mathcal O_L^\times=\{\pm1\}$ and $h_L=1$. In particular all four $3$-translates can be taken simultaneously and commute with the trace. On the two primitive components in (H4) the two horizontal terms act as $2$ or $-2$. Modulo the ordinary research place the CM value $a_q(E_0)$ is $-(d+d^{-1})$: the primitive character at $\sqrt{-7}$ takes value $-1$ on $\lambda$ and its conjugate, both congruent to $-1$. Indeed these two quantities reduce respectively to $-(d+1)^2/d$ and $-(d-1)^2/d$, so each is a $p$-unit. For either of the transverse weights of H3, the full horizontal norm gives a $p$-unit times the corresponding fixed nonzero Mordell–Weil vector at conductor $3$.

More precisely write $M=q-1$ and take its cyclic quotient of order $h=p^b$, including when $v_p(M)>b$. First take the actual norm by the kernel of order $M/h$, then sum the remaining $h$ conjugates. This is (H4) by transitivity of trace, without any idempotent or division by the kernel size. Its value in the base $E_0(H_3)/p^b$ is the fixed transverse vector times that same $p$-unit. If the normalized finite horizontal group-ring packet is used, this statement is about its full augmentation in the base after trace. It cannot by itself be transported to the second binomial moment of the packet over the different CM field $K$. The trace uses the true operator for the parent over $L$, and all $q-1$ off-axis lines.

In characteristic zero the parent elliptic curves at level one in the two CM constructions have singular moduli $-15^3$ and $-96^3$. A literal identification of their unmarked good reductions would force the auxiliary characteristic to divide $96^3-15^3$. Also the definite algebra ramified at $7$ has no embedding of $L$, since $7$ splits in $L$. Thus an integral correspondence on the actual varying horizontal cycles or a finite–singular law comparing their images must establish the remaining contact. The explicit nonzero evaluations (H3)–(H4) do not supply a rank bound on the native Selmer group by themselves.


## Relation to the native fixed rank-two packet

The fixed curve, its two independent rational points, and the original single-neighbour square are in [R1081, the fixed \(E_0^{57}\) integral square](R1081-fixed-e57-single-three-neighbour-and-integral-square.md). The nonzero vectors in H3 and H4 are actual points on \(E_0\) in the indicated ring class fields. Their fixed saturation index is the only Mordell–Weil index removed in this note.

The common Artin-twisted representation (H3) is integral away from the stated fixed primes, but its restriction to the CM field remains irreducible. It therefore supplies neither a one-dimensional CM projection nor a comparison of the two cyclic horizontal fields. The complete \(q-1\)-branch trace (H4) is established before taking any \(C_{p^b}\) quotient; its transitivity remains valid when the omitted kernel has order divisible by \(p\). No average by that kernel is used.
