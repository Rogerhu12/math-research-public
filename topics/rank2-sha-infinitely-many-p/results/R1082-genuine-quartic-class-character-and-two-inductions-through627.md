# A genuine quartic class character and two distinct inductions through the original 627 packet

**会话核验：2026-11-30。** 本文 I 指[627 原完整种数单位](R1082-norm627-complete-original-genus-period-is-a-p-unit.md)，J 指[四完整种数包](R1082-four-complete-genus-packets-and-actual-wild-group-ring-units.md)，K 指[原 companion 完整 wild 周期](R1082-exact-companion-wild-period-on-the-ramified627-packet.md)。新 CRT 子列只保留 I/J1 的两个完整单位，不能与 J2 的 p≡1 mod11·19 同用。根手核五素 Monsky 的全部十个方程及两个真实诱导格。

Let $E=E_{137}:y^2=x^3-137^2x$. Retain the fixed positive squarefree discriminant $d$ of R1082, *The primitive genus Heegner comparison*: $d>1$, coprime to $2,7,137$ and a local square at those three places. Use $L=\mathbf Q(\sqrt{-627p})$, of discriminant $D_L=-4\cdot627p$, and the fixed field $K_1=\mathbf Q(\sqrt{-33})$, of discriminant $-132$.

**N1. A separate progression with the same old reference.** In place of the simultaneous signs used for the four-edge matrix in (J2), take
$$
 p\equiv627\pmod {2^a7^c137^e},\quad p\equiv1\pmod3,\quad
   (p/11)=(p/19)=-1,\quad \chi_d(p)=1 .
$$
Here $a\ge3,c,e\ge1$ are the fixed oriented-ray exponents. These conditions contain a positive-density Dirichlet progression. Indeed $d$ has a prime factor outside $2,3,7,11,19,137$. Otherwise $d=1\bmod8$ leaves only $33,57,209$ among the products $>1$ of distinct primes $3,11,19$. But $33,209$ are nonsquares modulo $7$ and $57$ is a nonsquare modulo $137$. Choose arbitrary permissible unit residues at all but one of the outside prime factors of $d$, and use this last prime factor to arrange $\chi_d(p)=1$ by the Chinese remainder theorem. Thus the same fixed reference works. In particular $p=11\bmod56$, $p=3\bmod8$ and $(p/137)=-1$. The assertions below use the pointwise descent on this progression and require no transfer of a density-one statement from an ambient squarefree family to this prime subray. This replaces, and does not impose, the separate conditions $p=1\bmod11\cdot19$ of (J2).

The proof of (I1)–(I4) for $\theta_{33}$ only used the specified local conditions at $2,7,137$, $(p/137)=-1$, and the flexibility in Monsky's two off-diagonal cases. It is therefore still valid here, as is its version for $\theta_{33}\theta_{-4}$ in (J1). In particular their complete original $h$-periods are units. The order-$p$ class kernel and the proof (K1)–(K8) apply to each of these two characters on this progression; the four-row determinant (J2) is not needed here.

**N2. A proper unramified character of order four.** On $C=\operatorname{Pic}(\mathcal O_L)$ put $\theta=\theta_{33}\theta_{-4}$. Equivalently this genus character can be evaluated by either $\chi_{-132}\circ N$ or $\chi_{19p}\circ N$, since their quotient is $\chi_L\circ N=1$. It is nontrivial: its genus extension is $L(\sqrt{-33})/L$, which is quadratic, and the two relatively prime fundamental discriminants are $-132,19p$. Its value on every element of $C[2]$ is one. To verify this it suffices to check the ramified ideals over $2,3,11,19,p$. For completeness, every class of order dividing two is invariant under conjugation. If $\overline{\mathfrak a}=u\mathfrak a$, then $N(u)=1$ and Hilbert 90 lets one rescale $\mathfrak a$ to a conjugation-invariant ideal. Its inert prime factors and its pairs of split prime factors are rational principal ideals, leaving only ramified ideals. The values are as follows:
* locally at $2$, $L_2=\mathbf Q_2(i)$, $33$ is a square and $\chi_{-4}$ is trivial on norms, so the character is trivial even on the ramified uniformizer;
* at $3$ use $(19p/3)=1$;
* at $11$ use $(19p/11)=(8/11)(p/11)=1$;
* at $19$ use $(-132/19)=(-1/19)(33/19)=1$ (the symbol of $14=33\bmod19$ is $-1$);
* at $p$ use $(-132/p)=(-1/p)(p/3)(p/11)=1$.
The square map on the character group of a finite abelian group has image the annihilator of its two-torsion, as seen separately on every cyclic factor. Therefore $\theta=\phi^2$ for an actual character of $C$ of order exactly four.

The class field cut out by $\phi$ is Galois over $\mathbf Q$. Complex conjugation acts by inversion and has order two, hence its Galois group is the dihedral group of order eight. Set $\rho=\operatorname{Ind}_{G_L}^{G_{\mathbf Q}}\phi$. In the usual two-dimensional integral dihedral realization it is irreducible, real and odd, and has determinant $\chi_L$. Characteristic-zero induction, or the two explicit eigenlines for a rotation of order four, gives
$$
 \rho\otimes\rho=1\oplus\chi_L\oplus\chi_{-132}\oplus\chi_{19p}.
$$
This also holds over $\mathbf Z_p$ with its natural dihedral lattice: after adjoining $i$ the two weight lines have unit-order idempotents, and the four rational character idempotents have denominator dividing eight, a unit. They give four direct summands of rank one already over $\mathbf Z_p$. The three nontrivial lines of $\operatorname{ad}^0\rho$ are exactly those displayed.

The index-two group corresponding to $K_1$ is a Klein four subgroup of the dihedral group. Restricting $\rho$ to it gives two distinct quadratic characters $\phi',\phi'^c$; inducing either gives $\rho$. They satisfy $\phi'^c/\phi'=\chi_L|_{G_{K_1}}$. The Artin discriminant-conductor formula for an induced character gives
$$
 \operatorname{cond}(\rho)=|D_L|
    =|D_{K_1}|\,N_{K_1/\mathbf Q}\mathfrak f_{\phi'},\qquad
 N\mathfrak f_{\phi'}=19p .
$$
Both $19,p$ split in $K_1$ by the above symbols, so exactly one prime over each occurs, with exponent one and no further finite conductor. In particular at $p$ the two summands of $\rho|_{G_{\mathbf Q_p}}$ consist of an unramified character and its product with the ramified quadratic $\chi_{L,p}$. This is also seen from the first induction: $\phi$ is unramified on $L_p$, and its value on the ramified prime ideal is $\pm1$, so it has an unramified extension to $\mathbf Q_p$. The two distinct inertia types remain distinct modulo $p$. The associated weight-one theta series has an honest ordinary line at this prime. The second induction is over the fixed imaginary field split at $p$, with a one-sided $p$-conductor. The order-four inducing character over the ramified field is not an ordinary CM weight family at this prime.

**N3. The original curve is the sole central vanishing corner.** The three twists in $L(E,\operatorname{ad}^0\rho,s)$ are the rational curves $E_{137\cdot627p}$, $E_{137\cdot33}$, $E_{137\cdot19p}$. A negative quadratic twist of this congruent-number curve gives the identical rational Weierstrass coefficient. The latter two twists have ordinary $2$-Selmer of minimal dimension by the three-prime descent of (I2). For clarity the five-prime descent for the first twist is different. Use the same Monsky block convention with order of primes $137,3,11,19,p$. Now
$$
D_2=\mathrm{diag}(0,1,1,1,1),\quad D_{-2}=0,\quad
A=\begin{pmatrix}
0&1&0&0&1\\
1&0&1&0&0\\
0&0&0&1&1\\
0&1&0&0&1\\
1&1&0&0&0
\end{pmatrix}.
$$
The entries use $(11/137)=(19/137)=1$, $(3/137)=(p/137)=-1$, $(11/3)=-1$, $(19/3)=(p/3)=1$, and $(19/11)=(p/11)=(p/19)=-1$; reverse the off-diagonal symbols between two primes $3\bmod4$. All row sums of $A$ are zero.

In the kernel of $\left(\begin{smallmatrix}A&D_2\\D_2&A+D_2\end{smallmatrix}\right)$ let $x_1=x_4=u$, $y_1=y_4=b$, from the index-zero rows, with indexing $0,1,2,3,4$. The four other upper rows give $b=x_0+x_2$, $y_2=x_3+u$, $y_3=0$, $b=x_0+u$. Thus $x_2=u$. The lower rows successively give $y_0=x_3+b$, $b=x_3$, $x_3=0$, $u=0$. Hence all ten entries vanish. The unconditional Monsky description gives $\mathrm{Sel}_2(E_{137\cdot627p})/E_{137\cdot627p}[2]=0$, as for the other two twists. All three have algebraic rank zero and trivial usual $2$-primary Tate–Shafarevich group. Burungale–Tian, Theorem 1.1, applied to these rational Gaussian CM curves at $2$, gives analytic rank zero. In particular $L(E,\operatorname{ad}^0\rho,1)\ne0$ pointwise on this ray. The residual $p$-primary strengthening requires the additional argument in the companion note; the $2$-descent is not that argument.

**N4. Two actual axes through this representation.** For any actual anticyclotomic character $\nu$ on $L$, including a character of the conductor-$p$ proper ring class group trivial on its prime-to-$p$ factor,
$$
 \rho\otimes\operatorname{Ind}_L^{\mathbf Q}(\phi\nu)
       =\operatorname{Ind}_L^{\mathbf Q}\nu
               \oplus\operatorname{Ind}_L^{\mathbf Q}(\theta\nu).
$$
The formula uses $\phi^c=\phi^{-1}$ and $\nu^c=\nu^{-1}$, which does not affect the induced constituent. For a nontrivial order-$p$ character of the first wild kernel, the second constituent supplies exactly the two complete periods of (J3),(K5) (scalar $E$ and its specified new companion). The first constituent has the untwisted genus. When $\nu_p$ is wild, $\operatorname{Ind}_{L_p}^{\mathbf Q_p}(\phi\nu)$ is irreducible locally since the two wild characters are inverses and not equal; that specialization has no ordinary unramified quotient.

For an anticyclotomic $\mu$ over $K_1$, the other genuine inducing presentation gives
$$
 \rho\otimes\operatorname{Ind}_{K_1}^{\mathbf Q}(\phi'\mu)
     =\operatorname{Ind}_{K_1}^{\mathbf Q}\mu
           \oplus\operatorname{Ind}_{K_1}^{\mathbf Q}((\chi_L|_{K_1})\mu).
$$
At the common node the first axis groups $(1,\chi_L)$ and $(\chi_{-132},\chi_{19p})$, and the second groups $(1,\chi_{-132})$ and $(\chi_L,\chi_{19p})$. These are identities of actual Galois representations with their induced lattices at odd $p$, not identifications between evaluations on unrelated class groups. Comparing genuine leading classes or periods across the two axes needs their global source and local conditions.


## Primary inputs checked by the root

The Monsky block convention is the explicit odd squarefree descent in Watkins, §4.1, https://www.dpmms.cam.ac.uk/~taf1000/papers/rankcongr.pdf . The analytic conclusion uses Burungale–Tian, Theorem 1.1 at the prime 2 for the rational Gaussian CM curves, https://arxiv.org/pdf/2506.03465 . This is a rank-zero converse only; it does not prove the original rank-at-least-two target.
