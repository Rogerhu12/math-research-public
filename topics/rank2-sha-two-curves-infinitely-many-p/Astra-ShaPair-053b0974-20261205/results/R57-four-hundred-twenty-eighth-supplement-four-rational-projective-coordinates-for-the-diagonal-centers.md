# R57.428. Four rational projective coordinates for the diagonal centers

Keep the diagonal $s=k=Bt$ of R426. Put $D=-30003$ and take the four labels $e=1,73,137,10001$ with genus character $\tau_e=\chi_e|_{G_F}$. Here $10001=73\cdot137$, and all four labels are $1\bmod8$. They represent all genus characters by the three prime discriminants $-3,73,137$ and complementation. At label $e$, replace $\tau$ in R423–426 by $\tau_e$, writing $L_{t,e}$ for the primitive center. We prove that, for all sufficiently large $t$, there are **primitive integer coordinates** $[u_1:u_{73}:u_{137}:u_{10001}]$, unique up to signs of the coordinates, such that
$$
                   L_{t,e}/L_{t,1}=(u_e/u_1)^2.                       \tag{1}
$$
At all large ordinary matching primes as in R425 (2), both $u_1,u_{73}$ are units and
$$
       2v_p(u_{137})=\operatorname{length}_{\mathbf Z_p}
          \operatorname{Sel}_{\rm BK}(\mathbf Q,A_{t,t,p}).
                                                                         \tag{2}
$$
In particular $p^{2n}\mid u_{137}$, and $p^{4n}\mid u_{137}$ if G1 fails. The integer $t$ is common to all these tests.

## 1. Common test line

The induction at angular parameter zero gives the two elliptic twists labelled $e$ and $30003/e$, of residues 1 and 3 modulo 8 and hence both of positive sign. Each genus character is trivial on rational ideals. Thus every line of R426 §§1–3 applies unchanged, and the four centers are all nonzero for large $t$, with the same positive first moment. The CM induction and critical comparison at the diagonal do not require either base value to be nonzero.

Write $\pi$ for the unitary representation of $f_s$, with trivial central character, and $\xi_e=b_F^{s/h}\tau_e$ for the toric character on $F$, in the ideal convention. It is trivial on rational ideles, of conductor one, and has absolute angular weight $2s$ at infinity. We use Waldspurger's formula in L. Cai, J. Shu and Y. Tian, [*Explicit Gross–Zagier and Waldspurger formulae*](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf), Algebra Number Theory 8 (2014), §2A, pp. 2542–2543, (2-1), and the local multiplicity-one criterion of §3A. For the existence and uniqueness of the global quaternion algebra when the center is nonzero, see also C. Chan, [*Period identities of CM forms on quaternion algebras*](https://websites.umich.edu/charchan/CM.pdf) (2020), Theorem 4.1.

The algebra must be Hamilton's, denoted $B_0$. It is split at every odd prime since $\pi$ is spherical and there is no division transfer there. At infinity the definite transfer of weight $2s+2$ has torus weights $-2s,-2s+2,\ldots,2s$, so local dichotomy forces the definite choice. Even cardinality of the ramification set forces ramification at 2. Fix an embedding $F\hookrightarrow B_0$, possible because 2 is inert and infinity is complex. At odd $l$ identify the two-dimensional space with $F_l$ and use the maximal compact stabilizing a lattice $b_l\mathcal O_{F_l}$, with the standard choices almost everywhere. At 2 the toric character is trivial, since $F_2/\mathbf Q_2$ is unramified and $2$ is a rational uniformizer. Use the unique invariant line under $F_2^\times$, given by the local criterion (the torus modulo center is compact). At infinity take the common required weight line. This specifies one pure tensor line for all four labels.

At a ramified odd $l\mid D$, write $x=\xi_e(\varpi_F)=\pm1$ by unramifiedness and the trivial restriction. The torus modulo center and units has order two. For the odd spherical vector the two matrix coefficients, normalized by its norm, are $1$ and
$$
          S_l=\frac{(\alpha+\alpha^{-1})l^{-1/2}}{1+l^{-1}},
$$
where $\alpha,\alpha^{-1}$ are the unitary Satake roots. Indeed multiplication by the uniformizer has elementary divisors $1,l$, so the second value is the spherical Hecke eigenvalue divided by $l+1$. Thus the integral in (2-1) is a fixed volume times $1+xS_l$. The inverse of the local central factor is
$$
       (1-x\alpha/\sqrt l)(1-x\alpha^{-1}/\sqrt l)
                      =(1+l^{-1})(1-xS_l).
$$
Their product is independent of $x$, nonzero since $|S_l|\le2\sqrt l/(l+1)<1$. The other odd normalized spherical factors are 1 in the unramified normalization. At 2 and infinity the torus projections are nonzero and identical for all labels. Consequently for toric periods $P_e$ of the same vector,
$$
                      L_{t,e}/L_{t,1}=|P_e/P_1|^2.
$$
Here one pairs with the complex conjugate vector in (2-1); all norms, volumes, adjoint values and archimedean factors are common.

## 2. Rationality of the period ratios

Here is the descent, including the normalizer sign. On the trace-zero space of $B_0$ with reduced norm, take the rational representation $W_s$ of degree-$s$ harmonic polynomials with the conjugation action. This gives the required real infinity representation (highest angular weight $2s$ on the quadratic torus). The common finite vector can be realized as a rational-valued $W_s$-form $\Phi$ on $B_0^\times(\mathbf A_f)$. In detail, take right invariance at the indicated odd compact subgroups and at 2 under an open normal subgroup modulo center fixing the local representation, then project to $F_2^\times$-invariants. The latter is a rational finite averaging operator since the torus modulo center is compact. The double quotient modulo the center at this open level is finite by definiteness; the equations
$\Phi(\gamma x)=\gamma\Phi(x)$ for $\gamma\in B_0^\times(\mathbf Q)$ and the spherical Hecke equations at all odd primes are rational linear equations on its tuple of values (use the unnormalized double cosets). The unnormalized eigenvalue at $l$ is $a_l(f_s)/l^s$. Their simultaneous solution space is a line over $\mathbf C$ by strong multiplicity one, Jacquet–Langlands and the local line choices, hence has a rational generator.

Choose the corresponding torus weight covector $l_s$ at infinity over $F$, since the torus splits over $F$. Use the sign for which the integral with $\xi_e$ is nonzero. Up to one common scalar the periods are
$$
        P_e=\sum_{[a]\in\mathrm{Cl}(F)}\xi_{e,f}(a)\,l_s(\Phi(a))\in F.
$$
Indeed choose finite idele representatives, integrate out the finite units and the compact archimedean torus modulo center, and use the weight condition. The ideal values are in $F$ by construction. The covector may equivalently be conjugated if one inverts every $\xi_e$.

Take a rational normalizer element $j\in B_0^\times(\mathbf Q)$ inducing conjugation on $F$, by Skolem–Noether. Then $\bar l_s$ is a scalar times $l_s\circ j$ by the opposite weight and multiplicity one. At each odd $r$, in the model $F_r$, $j$ acts by $x\mapsto\gamma_r\bar x$. Put
$$
             u_r=\gamma_r\bar b_r/b_r,\qquad u_2=1.
$$
Then $u_r^{-1}j$ stabilizes the chosen lattice and $N_{F_r/\mathbf Q_r}u_r=-\operatorname{nrd}(j)$ by the determinant of conjugation. This gives a finite idele $u$. At 2, right translation by $j$ preserves the $F_2^\times$-invariant line by normalization, acting by a common scalar. Conjugating the class sum, applying left equivariance by $j$, then using $ja=\bar a j$, gives
$$
        \bar P_e=c_*\sum_{[a]}\xi_{e,f}(\bar a)\,l_s(\Phi(\bar a u))
                    =c_*\,\xi_{e,f}(u)^{-1}P_e
$$
for the same constant $c_*$. The sign in the ratio is trivial:
$$
       \tau_e(u)=\prod_{r\ \mathrm{odd}}\chi_{e,r}(-\operatorname{nrd}j)=1,
$$
by the principal idele identity, since $\chi_e$ is even and its component at 2 is trivial. It follows that $P_e/P_1\in F\cap\mathbf R=\mathbf Q$. This proves (1) by clearing denominators and dividing out the common gcd.

## 3. The two unit coordinates

For the base twists one can check nonvanishing directly by J. Tunnell, [*A classical Diophantine problem and modular forms of weight 3/2*](https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf), Invent. Math. 72 (1983), Theorem 3 and pp. 328–329. If $R_c(n)$ counts $2x^2+y^2+cz^2=n$, the pairs $(R_{32},R_8)$ for $1,30003,73,411$ are respectively
$$
               (2,2),\quad(272,480),\quad(12,16),\quad(40,72).
$$
These finite sums are reproducible by looping over $0\le z\le\sqrt{n/c}$, $0\le x\le\sqrt{(n-cz^2)/2}$, setting $b=n-cz^2-2x^2$, and adding
$(2-[z=0])(2-[x=0])(2-[b=0])[\lfloor\sqrt b\rfloor^2=b]$.
All four differences $2R_{32}-R_8$ are nonzero, giving analytic rank zero, hence rank zero and finite usual Tate–Shafarevich groups by the rank-zero theorem. For $10001$ the pair is $(320,640)$; no unit assertion for this row follows.

For clarity, R423–426 apply to each label separately in the length comparison. Indeed the two residual summands are the twists by $e,D/e$. The checks at 5 and at the ordinary local roots use good reduction at 5, rational 2-torsion and Hasse for those same curves. In R424 use $M K(E_e[p])$ instead of $M K(E_{137}[p])$; the branch remains induced from $K$ and all the degree and inertia arguments are identical. In R425 the period frame is unchanged and on the boundary in R426 the only change in the unit test is replacing $\chi_{137}(p)$ by another sign. Thus the valuations of the common normalization in R425 are nonnegative for all labels and equal to their respective finite lengths. For labels 1 and 73 the full original groups at exponent $p$ vanish for all large $p$. By R423 (4) the whole high-weight discrete group is then zero, since a nonzero $p$-primary group would have $p$-torsion. Thus the two normalized values have valuation zero.

All comparison factors in (1) of R425 are independent of the label. Taking valuations of the ratios in the present (1) now gives $2(v_p(u_e)-v_p(u_1))\ge0$ for every $e$, with equality at 73. Primitivity gives $v_p(u_1)=v_p(u_{73})=0$, proving (2) by R424. The statement does not control primes outside the matching locus.