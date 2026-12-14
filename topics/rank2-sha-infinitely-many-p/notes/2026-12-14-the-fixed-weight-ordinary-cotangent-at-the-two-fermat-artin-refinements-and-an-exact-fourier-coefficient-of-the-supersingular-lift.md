# The fixed-weight ordinary cotangent at the two Fermat Artin refinements and an exact Fourier coefficient of the supersingular lift

Let $q=19$ or $37$, $K=\mathbf Q(\sqrt{-3})$, $L_q=K(\sqrt[3]{q})$, and $\nu$ be either of the two faithful cubic characters of $L_q/K$. We use $\sigma=\operatorname{Ind}_{K}^{\mathbf Q}\nu$, $W_\nu=\theta_K(\nu)$, $N=3q^2$, and the actual projected supersingular section $\Xi$ of [the two-transfer comparison](2026-12-14-the-fixed-cuspidal-weight-one-artin-vector-lies-in-the-reductions-of-the-two-actual-cm-transfers-with-a-nonzero-ordinary-quotient.md). The extension $L_q$ is the field of the fixed Artin representation. The elliptic curve of rank two enters through the geometric inputs and the chosen cubic label.

Let $p$ be sufficiently large and inert in $K$. Let $c$ be complex conjugation on $L_q$ fixing the real cube root. Choose a prime $w$ of $L_q$ above $p$ with Frobenius $c$. Such a choice is possible since all transpositions in $S_3$ are conjugate. Take a nontorsion fundamental unit $u$ of the real cubic subfield, replacing it by its square if necessary to give it norm one. For a generator $s$ of $\operatorname{Gal}(L_q/K)$ write $u'=su$, $u''=s^{-1}u$, and $\delta=\sqrt{-3}$. Set
$$
 B_{q,p}=\frac{\log_w(u'/u'')}{p\delta}\in\mathbf Z_p,\qquad
 d_{q,p}=v_p(B_{q,p}).                                                   \tag{1}
$$
The logarithm kills the local Teichmüller factor. The displayed coefficient is rational over $\mathbf Q_p$ since $c$ inverts the ratio and negates $\delta$. The ratio is nontorsion. Indeed $u,u',u''$ have product one and generate, modulo torsion, a group of rank two. Their rational span is a nontrivial quotient of the augmentation representation of the three conjugates, which is irreducible. A torsion ratio would contradict this rank. In particular $d_{q,p}$ is finite. The large-prime exclusions below are fixed, including the class number of $L_q$, the index of the unit lattice generated modulo torsion by these conjugates, the old ramification primes, and the residue unit orders at places over $3q$.

**Theorem.** For either of the two ordinary refinements of $\sigma$ at $p$, and $A=\mathcal O/p^a$ for an unramified coefficient ring splitting the fixed characters, the first-order deformations of the reduction of the **Artin representation** over $A[t]/t^2$, with fixed determinant, an unramified free ordinary quotient lifting the chosen quotient, and minimal conditions at the old primes, form a module isomorphic to
$$
                         A[B_{q,p}]=\{y\in A:B_{q,p}y=0\}.               \tag{2}
$$
Let $\mathbb T_\pm$ be the full localized ordinary Hida algebra at the indicated residual refinement and tame type. Set $\mathbb T_{1,\pm}=\mathbb T_\pm\otimes_{\Lambda,\mathrm{wt}=1}\mathcal O$ at the arithmetic character of the marked Artin form. Let $I_\pm$ be the augmentation ideal of its actual ordinary Artin eigenvalue system. Then
$$
 I_\pm/I_\pm^2 \simeq \mathcal O/(p^{e_\pm}),\qquad
                         0\le e_\pm\le d_{q,p}.                          \tag{3}
$$
In particular both full refined weight-$p$ blocks in characteristic $p$ have embedding dimension at most one. If $B_{q,p}$ is a unit, each actual ordinary Hida algebra is $\Lambda$, and both full refined characteristic-$p$ weight-$p$ algebras are the residue field. The integral cotangent in (3) is at weight one. The weight-$p$ conclusion uses the common residual weight and does not identify the integral fixed-weight-$p$ determinant with the Artin determinant.

### The local condition and global units

Put $G=\operatorname{Gal}(L_q/\mathbf Q)=S_3$. Since $6$ is invertible, restriction identifies cohomology in degree one for the finite adjoint module with $G$-equivariant homomorphisms from the maximal permitted abelian pro-$p$ quotient over $L_q$. This also removes coboundaries on $G$, so a deformation can be treated relative to the fixed Artin matrices. At every old finite place there is no $p$-part of the local inertia abelianization over $L_q$ for large $p$: wild inertia has different residue characteristic, and the residue-field unit orders are fixed. Thus arbitrary such homomorphisms with ramification allowed at the old primes are already unramified there over $L_q$. Conversely, on inertia the Artin deformation is conjugate to the old type since restriction over $L_q$ is zero and the remaining inertia has order dividing six. This is precisely the minimally ramified condition used here. Everywhere else outside $p$ we impose unramifiedness. As the fixed class group has no $p$-part, global class field theory presents the resulting pro-$p$ group as the product of principal local units at the three places above $p$ modulo the image of all global units (take closures).

After $p^{-1}\log$ the product of local units is the induced module from $\mathcal O_{L_{q,w}}=\mathbf Z_p\oplus\delta\mathbf Z_p$ for $\langle c\rangle$. The two coordinate characters are $+$ and $-$. This logarithm is an integral isomorphism on principal units. We allow the unramified coefficient extension after taking these coordinates. In the standard basis with $s$ diagonal and $c$ interchanging basis vectors, use the three trace-zero matrices
$$
 S=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
 Z=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 T=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
The diagonal line is the sign representation. The two off-diagonal coordinates give the integral standard representation. Under $c$, $Z$ is even and $S,T$ are odd. By Frobenius reciprocity a homomorphism from the full product of local units to the trace-zero adjoint has three coefficients. Its values on the even and odd coordinates of the selected local unit group are respectively $xZ$ and $vS+yT$.

The determinant stays fixed. Both diagonal characters are therefore unramified on inertia if the marked quotient is unramified. In the Frobenius eigenbasis $(1,1),(1,-1)$ the inertial matrices must be strictly triangular in the indicated orientation. This imposes $x=0$ and $v=y$ or $v=-y$ according to the selected quotient. It also suffices. A lift of local Frobenius has two distinct eigenvalues modulo the maximal ideal, so its two free eigenlines lift across the square-zero extension. Changing the lift of the line by a first-order vector does not affect strict triangularity of the inertial terms, since the base Artin inertia is trivial. The chosen kernel line is then stable under Frobenius and inertia and the quotient is unramified.

For completeness, the factor from global units in the remaining odd coordinate is exactly $(B_{q,p})$ up to a unit. Label the three primes by the three cosets of $\langle c\rangle$ and identify their completions with the chosen one by the corresponding rotations. The odd coordinates of the global unit $u$ in these frames are $(0,B_{q,p}/2,-B_{q,p}/2)$ up to the ordering. Their $G$-span is $B_{q,p}$ times the standard summand in the induced odd module. In detail the rotations of $(0,1,-1)$ span the sum-zero lattice, the complement of its sign line since $3$ is invertible. The induced odd homomorphism with $y=1$ carries a generator in the selected copy to $T$ and has nonzero image in the off-diagonal standard module: the conjugates of $T$ span it integrally, with determinant a unit away from $2,3$. The sign coordinate $v$ vanishes on the global standard summand. The normalization of the two lattices is integral away from the fixed index specified above. Once $x=0$, killing all global units is consequently equivalent to $B_{q,p}y=0$, proving (2) at every $a$.

### The actual ordinary algebra

Use the branch of weight space through the ordinary $p$-stabilization of $W_\nu$ with $U_p=+1$ or $-1$. The ordinary weight-one point exists in Hida's algebra even though its entire weight-one fiber need not consist of classical weight-one forms. Finite flatness over the weight algebra and control in classical weights at least two are Hida's (C1), (C2). The true Artin point and the characteristic-zero étaleness at this regular non-real-multiplication point are also described by Bellaïche and Dimitrov. The integral upper bound here uses the Galois representation, without deducing integral étaleness from the characteristic-zero statement.

The localized big ordinary algebra admits a free two-dimensional representation with good traces $T_\ell$ by the absolutely irreducible trace construction. It has an unramified free ordinary quotient of the marked orientation. One can see the integral assertion by choosing a Frobenius lift whose cyclotomic character is one. Its characteristic polynomial has distinct residual roots. Hensel gives the two rank-one direct summands. At the dense ordinary arithmetic eigenpoints the marked kernel is stable and the quotient unramified. These identities descend to the big ring: it is torsion free over weight space and embeds into its systems at ordinary classical arithmetic points. At the minimal tame conductor there is no tame old multiplicity; at $p$ the ordinary stabilization in weights $>2$ is unique. These properties also follow from the ordinary Galois construction underlying Hida control. After restriction to fixed weight one the determinant is exactly the determinant of $\sigma$.

For each $a$ a homomorphism $I_\pm/I_\pm^2\to A$ gives the Hecke homomorphism to $A[t]/t^2$ whose constant term is the actual Artin system. The associated Galois deformation satisfies the preceding ordinary condition. This map on homomorphisms is injective. The traces determine the good Hecke operators. $U_p$ is determined on the unramified free quotient by the chosen Frobenius root. At $q$ invariants vanish on the two nontrivial cubic constituents, so $U_q=0$. At $3$ the two inertia characters are $1,\epsilon_3$, and the unramified eigenvalue is recovered by tracing Frobenius against the inertia idempotent $(1+\sigma(i))/2$ using the deformed matrix in place of $\sigma(i)$. These recovery formulas hold on dense characteristic-zero arithmetic points and hence on the localized algebra before specialization. The tame diamonds and weight-space operators are fixed. Thus the determinant and all level operators needed for the injection have been retained.

For $a=1$, (2) and Nakayama show that $I_\pm/I_\pm^2$ is cyclic; using all $a$ bounds its length by $d_{q,p}$. This gives (3) without assuming a modularity theorem for every abstract deformation. In the clean case $I_\pm/I_\pm^2=0$ implies $I_\pm=0$ by Nakayama. Finite generation over $\Lambda$ then shows that $1$ generates $\mathbb T_\pm$ as a $\Lambda$-module. Nonzero flatness gives $\mathbb T_\pm=\Lambda$. More generally reduction at the common residual weight identifies the cotangent of the characteristic-$p$ fiber with $(I_\pm/I_\pm^2)\otimes k$, using the Artin augmentation. Control identifies the ordinary weight-$p$ fiber with the corresponding ordinary stabilized system, and in characteristic $p$ the ordinary stabilization of the tame-level weight-$p$ space is the identity on $q$-expansions: its second degeneracy is multiplied by $p^{p-1}$ divided by a unit. The actual tame-level algebra is in particular a quotient of that controlled algebra. The two systems occur because $W_\nu$ has two distinct ordinary roots.

[Hida, *Hecke fields of analytic families*, p.54, (C1) and (C2)](https://www.math.ucla.edu/~hida/jamsOffP.pdf)  
[Bellaïche and Dimitrov, *On the eigencurve at classical weight one points*, Theorem 1.1](https://arxiv.org/abs/1301.0712)

### Reading the classical lift precisely

In the clean case the whole good-Artin-primary subspace of $S_p(N,\epsilon;k)$ has dimension two. Both localizations are ordinary by the unramified residual inertia test in the two-transfer comparison. Its two constituents both have dimension one by the full Hecke pairing. Their sum has the explicit basis $A_{\rm Hasse} W_\nu,W_\nu^p$: both are in the good block and their first and $p$-th Fourier coefficients give independent rows. Here $a_1(W_\nu)=1$, $a_p(W_\nu)=0$ by inertness, and the Fourier coefficients of the fixed Artin form are rational.

For the genuine projected $\Xi$ in that comparison take the cusp lift $h$ in this block. Then
$$
 \Xi=a_p(h)\, W_\nu^p|_Y,\qquad
 \langle \partial v,h\rangle=a_p(h)\langle\partial v,W_\nu^p\rangle,
 \qquad \langle\partial v,W_\nu^p\rangle\ne0                         \tag{4}
$$
for any $v$ whose boundary is nonzero in its saturated two-vector plane. Indeed $A_{\rm Hasse} W_\nu$ has zero restriction to $Y$ and its $p$-th Fourier coefficient is zero. The boundary pairs trivially with it. Since $\partial v$ is a nonzero covector on this entire two-dimensional block, it must be nonzero on the other basis vector. In particular the formula is independent of the choice of lift, with its actual boundary scalar retained. The first formula can also be read at any marked supersingular point where $W_\nu$ is nonzero, dividing in the corresponding Hodge fiber. The known nonzero complementary covector supplies the factor in (4). A nonzero value of the specific numerator $\Xi$ still needs an arithmetic input.

### Comparing the two fixed regulators

The two ratios $r_q=u'_q/u''_q$ for $q=19,37$ are multiplicatively independent. The two splitting fields intersect in $K$ by cubic Kummer theory, and every unit of $K$ is torsion. The compositum has group $(C_3\times C_3)\rtimes C_2$, with inversion on both factors. Over each admissible inert $p$ one can choose a common place whose Frobenius is the chosen complex conjugation in both factors, by independently conjugating the two reflections. In this embedding both $r_q$ reduce to norm-one units in $\mathbf F_{p^2}$ and
$$
 v_p(r_q^{p+1}-1)=1+d_{q,p}.
$$
Apply Corvaja–Zannier, Proposition 2, to $(r_{19}^n,r_{37}^n)$ in this fixed number field. Their multiplicative independence excludes every exceptional positive-dimensional subgroup in that proposition. The total logarithmic gcd of $r_{19}^n-1,r_{37}^n-1$ is $o(n)$. Its nonnegative contribution from the common place when $n=p+1$ gives
$$
               (1+\min_{q=19,37} d_{q,p})\log p=o(p).                 \tag{5}
$$
The same bound holds with $d$ replaced by the corresponding minimum of the actual cotangent lengths. For a single $q$ the height of $r_q^{p+1}-1$ gives the elementary $O(p)$ bound on $(1+d_{q,p})\log p$. Formula (5) does not imply that a clean block occurs at infinitely many primes. Even at a clean block, the nonvanishing in (4) pertains to its second factor; finiteness of the whole original primary group still requires the original arithmetic reading.

[Corvaja and Zannier, *A lower bound for the height of a rational function at S-unit points*, Proposition 2, (2.8)](https://arxiv.org/pdf/math/0311030)
