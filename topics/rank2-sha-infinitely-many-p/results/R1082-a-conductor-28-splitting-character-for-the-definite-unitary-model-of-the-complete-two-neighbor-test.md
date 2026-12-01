# A conductor-28 splitting character for the definite unitary model of the complete two-neighbor test

**已证明。** 令 $K=\mathbf Q(\sqrt{-7})$，$I=\mathbf Q(i)$，$F=\mathbf Q(\sqrt7)$，$H=KI$。对原 Hilbert 四元表示，可以选择一个在 $H$ 所有有限素点未分歧的分裂字符 $\xi$，使其中心 $L$ 值严格非零。证明只用导子 $28$ 的一份正则权二 theta 级数、一次 Poisson 求和与显式尾界。亦可用同一有理四元数把原双惰素数处的两条相邻边同时搬回可作酉 theta 积分的相似因子分支。这个换框保留整个角和以及其他地方的实际平移。

## The field and the character

Write $u=(1+\sqrt{-7})/2$, so $u^2=u-2$, $u\bar u=2$. The prime $\mathfrak l=(u)$ above $2$ has completion $\mathbf Q_2$. Define a Hecke character of $K$ of type $(1,0)$ on the prime-to-$\mathfrak l$ ideals by
$$
 \lambda((b))=b\,\chi_{-4}(b_{\mathfrak l}),
$$
where $\chi_{-4}$ on $\mathbf Z_2^\times$ is the primitive character of conductor $4$. The formula is unchanged under $b\mapsto-b$. It gives a character on all these ideals because $K$ has class number one. Its conductor is exactly $\mathfrak l^2$. Its normalized weight-two theta series $f=\sum a_n e^{2\pi i n z}$ has level $7\cdot4=28$ and character $\chi_{-7}\chi_{-4}=\chi_{28}$. The unitary version $\lambda^u((b))=b\,\chi_{-4}(b_{\mathfrak l})/|b|$ restricts to the rational idele class character $\chi_{-4}$.

Set $\xi=\lambda^u\circ N_{H/K}$, taking its conjugate if required to use the ordinary CM type $\Sigma$ induced by the chosen embedding of $K$. Restriction to the ideles of $F$ gives $\chi_{-4}\circ N_{F/\mathbf Q}=\epsilon_{H/F}$. The extension $H/K$ at $\mathfrak l$ is $\mathbf Q_2(i)/\mathbf Q_2$, whose norm units lie in the kernel of $\chi_{-4}$. Thus $\xi$ is unramified at every finite place. Since $H/F$ has relative different $1$ (the product of the three quadratic discriminants is $28^2$), this choice introduces no auxiliary finite conductor. A study prime split in $K$ and inert in $I$ has its unique place of $F$ split in $H$; it satisfies the ordinary CM type requirement.

Twisting $\lambda^u$ by $\chi_{-4}\circ N_{K/\mathbf Q}$ replaces $\chi_{-4}(b_{\mathfrak l})$ with its counterpart at $\bar{\mathfrak l}$. At every ideal this new character is $\overline{\lambda^u}$ after applying the nontrivial automorphism of $K$. Artin formalism therefore gives the primitive identity
$$
 L_H(1/2,\xi)=L_K(1/2,\lambda^u)L_K(1/2,\overline{\lambda^u})
             =|L(f,1)|^2
$$
for finite $L$-functions. Archimedean factors in the completed identity are nonzero. In particular the construction does not require a nonvanishing conjecture for a fixed integral period.

## A direct bound at the center

Identify $\mathcal O_K=\mathbf Z+\mathbf Zu$ with its lattice in $\mathbf C$ in the specified embedding. Its Euclidean covolume is $\sqrt7/2$. Give $\mathbf C$ the pairing $\operatorname{Re}(z\bar z')$. For $s=u^2$ the covolume of $s\mathcal O_K$ is $2\sqrt7$ and its Euclidean dual is $\delta\mathcal O_K$, where $\delta=2/(\sqrt{-7}\bar s)$ (the sign of the generator is immaterial). Thus $|\delta|=1/\sqrt7$.

The theta series on the imaginary axis is
$$
 f(iy)=\tfrac12\sum_{b\in\mathcal O_K}\chi_{\mathfrak l}(b)b\,e^{-2\pi y |b|^2},
$$
with $\chi_{\mathfrak l}$ extended by zero at nonunits modulo $\mathfrak l$. Apply Poisson summation on each coset of $s\mathcal O_K$. For the Fourier sign $e^{-2\pi i\operatorname{Re}(z\bar v)}$ the transform of $z e^{-2\pi y|z|^2}$ is $-i v(4y^2)^{-1}e^{-\pi |v|^2/(2y)}$. On frequencies $v=\delta b$ the finite sum over residues modulo $s$ is $\pm2i\,\chi_{\bar{\mathfrak l}}(b)$, with one common sign. Indeed the quotient by $s$ is $\mathbf Z/4$ with representatives $0,1,2,3$. Its dual quotient is indexed by $b\bmod\bar s$; the frequency for $b=1$ is primitive, hence on $1$ it has value $i$ or $-i$. Multiplication by $b$ changes the integer frequency by its residue at $\bar{\mathfrak l}$, and the two nonzero terms of the character give the displayed Gauss sum. Writing $f^*(z)=\sum\bar a_n e^{2\pi i n z}$, this proves
$$
 f(iy)=\frac{\epsilon}{28y^2}\,f^*(i/(28y)),\qquad
 \epsilon=\pm\sqrt7\,\delta .
$$
Its real part has absolute value at most $3/4$, since $s/2=(-3+\sqrt{-7})/4$ and $\epsilon$ is an associate by a fourth root of unity of $s/2$. In particular $|1+\epsilon|\ge1/\sqrt2$.

Partition the Mellin integral at $y=1/\sqrt{28}$ and use this transformation on the smaller half. If $t=e^{-2\pi/\sqrt{28}}$, $S=\sum_{n\ge1}a_n t^n/n$, then $L(f,1)=S+\epsilon\bar S$. We have $a_1=1$, $|a_2|=\sqrt2$ since only one of the two primes above $2$ occurs, and $a_3=0$ by inertness. In general there are at most $d(n)$ ideals of norm $n$, each of coefficient modulus $\sqrt n$, so $|a_n|/n\le2$. Using $t<1/3$ gives
$$
 \frac{|S-t|}{t}\le\frac{t}{\sqrt2}+\frac{2t^3}{1-t}
 <\frac1{3\sqrt2}+\frac19<\frac1{2\sqrt2}.
$$
It follows that $|L(f,1)|\ge t|1+\epsilon|-2|S-t|>0$. This also works for the conjugate character. It proves the fixed nonzero central factor required in a pull-back theta construction. With fixed CM periods the algebraic nonzero factor can have only finitely many prime divisors; no uniform claim about the other varying factors in a toric period follows.

## The actual upper representation and its global similitudes

The upper representation in the [Hilbert shell](R1082-the-hilbert-base-change-representation-and-the-torus-of-the-complete-inert-angular-shell.md) is attached to the inducing character $\alpha=(\nu\Lambda)\circ N_{H/K}$ in unitary normalization. Its quotient with its complex conjugate is $\alpha^2$, because $\alpha^c=\alpha^{-1}$. The fixed order-four conductor-$137$ character satisfies $\nu^2=\gamma_{137}$. For the definite unitary construction in which the ratio in the Rallis factor is $\xi^{-2}\widetilde\eta$, take the unitary part of $\eta$ equal to $\alpha\xi$. Here $\widetilde\eta(z)=\eta(z/z^c)$, so the ratio is identically $\alpha^2$, including the finite conductor. With the compatible orientation of $\xi$ the infinite angular exponents of $\alpha,\xi$ are $\kappa,-1$ relative to the two copies of the selected embedding of $K$; the norm power making $\eta$ algebraic gives type $(\kappa-1)\Sigma$. The entire tame conductor of $\eta$ divides the split places above $137$. Lee's conditions on the auxiliary $\xi$ in §3, including its central value and its local ordinary type, are therefore explicit in this example. The representation-theoretic identification of a dihedral quaternionic representation by global theta lifting is Chan's Theorem 6.1. Neither this identification nor the auxiliary central value determines a particular evaluation of its vectors. [Chan, *Period identities of CM forms on quaternion algebras*, §6](https://websites.umich.edu/charchan/CM.pdf) [Lee, *Hida family of theta lift from U(1) to definite U(2)*, §3 and Corollary 3.10](https://arxiv.org/pdf/2406.12351)

There is a global norm condition on applying such a description to the two adjacent vertices. In the original algebra $D_F=(-1,-7)_F$ choose generators $i^2=-1,j^2=-7,ij=-ji$. Then $1,i,j/\sqrt7,ij/\sqrt7$ exhibit $D_F=(-1,-1)_F$. Its unit norm group is $\mathrm{SU}(2)$ for the standard definite form over $H=F(i)$. Let $q$ be a prime inert in $K,I$ as in the [ordinary inert-prime criterion](R1082-an-inert-kolyvagin-prime-in-both-cm-fields-tests-the-entire-usual-sha-group.md). There are two places over $q$ in $F$, and $H/F$ is unramified nonsplit at both. An individual neighbor matrix of determinant valuation one at a single one of the two places has nonnorm similitude there.

For the full two-neighbor entry $g_{a,b}$ take determinant-$q$ neighbor representatives at both places and the identity elsewhere, retaining any original base frame $g_0$. Lagrange's four-square theorem gives integers $n_i$ with $\sum_{i=0}^3 n_i^2=q$. Use one rational quaternion for **every** $a,b$,
$$
 X=n_0+n_1i+n_2j/\sqrt7+n_3ij/\sqrt7,\qquad \operatorname{nrd}(X)=q.
$$
For an automorphic vector $B$ in the given space,
$$
 B(g_0g_{a,b})=B(X^{-1}g_0g_{a,b}).
$$
The reduced norm of the right argument, divided by $\operatorname{nrd}(g_0)$, is a local norm at every place of $F$. At both $q$-places the determinant valuations cancel. At other finite nonsplit places all remaining determinants are units, hence norms for the unramified quadratic extension. Split places allow all determinants, and the ratio at both real places is positive. This puts every entry of the complete matrix on the original global norm component. If $g_0$ has norm similitude, the transported arguments belong to $\mathrm{GU}^{+}$, where the Weil action uses the matching similitude in $H^\times(\mathbb A)$. The same transport acts on both dyadic and conductor-$137$ markings, the place over $7$, the study place and both archimedean vectors. Multiplying $X$ on the left changes no automorphic value. Discarding its other local components would give a different test.

For example the complete functional $\sum_{a,b}d(a)d(b)B(g_0g_{a,b})$ is exactly the same sum with all the transported arguments. This gives a simultaneous unitary-domain realization for the specified angular functional, without using separate choices of components for its rows and columns or dividing by $q+1$. Its nonvanishing on the original marked vector remains unproved.
