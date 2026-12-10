# A dyadic three-isogeny fixes the numerator disk and the signed side of the original Eisenstein comparison

Consider the simultaneous original Eisenstein data of [the signed-denominator theorem](R2119-the-denominator-determines-the-oriented-square-class-on-a-wild-eisenstein-comparison.md). In particular $J\ne0,1728$ is the invariant of the given non-CM rational curve, $k=\mathbf Q(\sqrt{-3})$ is its two-division sign and the rotation field of the attained primes, and there is an actual comparison at $2$ and at the attained odd product $P>1$ with the one rational Mordell curve $A_c:y^2=x^3+c$. All $p\mid P$ exceed $37$, and $p=2\bmod3$. Use the reference normalized by the rational degree-three isogeny of the signed-denominator theorem. Thus the actual $2P$ isomorphism can be taken strictly symplectic. Write

$$
 J=1728-3(M/N)^2=1728(1-y^2),\qquad y=M/(24N),\qquad W=(1+y)/(1-y).

$$
Here $N>0,\ (M,N)=1,\ (N,6P)=1$. The unique sign $s=\pm1$ has $[c]_3=[W^s]_3$, and $D_*=-sB/(cy)$ has square class $[\delta N]_2$, where $B$ is the constant term of the original short equation and $\delta=\pm1$. Brackets with subscripts 2 and 3 denote square and cube classes. Set $\chi_{-4}(N)=(-1/N)$ and $\chi_{12}(N)=(-1/N)(N/3)$.

**Theorem (proved).** Every such original marking satisfies

$$
 M\equiv 24N\ \text{or}\ -24N\pmod {512},\qquad v_2J\ge13.                 \tag{1}

$$
In particular $r=v_2W\ne0$. Write $k_0=|r|$, $a=\operatorname{sgn}(sr)$. Then

$$
 \begin{split}
 k_0&\ge5,\qquad v_2J=k_0+8,\\
 a&=\delta\chi_{-4}(N),\\
 3\nmid k_0&\ \Longrightarrow\ a=1,\quad s=\operatorname{sgn}(r),
                                  \quad \delta=\chi_{-4}(N).                \tag{2}
 \end{split}

$$
When $k_0\not\equiv1\bmod3$ and some $p\mid P$ is $5\bmod12$, the stronger necessary congruence is

$$
                         a\delta N=1\bmod8.                                \tag{3}

$$
In particular $N=3,5\bmod8$ excludes all such $p$ in this case.

If $W\notin\mathbf Q_3^{\times3}$, every attained $p$ on this branch has the explicit common orientation

$$
              s=\chi_{12}(N)\operatorname{sgn}(v_2W).                      \tag{4}

$$
Thus $\chi_{12}(N)=-1$ and $3\nmid v_2W$ exclude every such $p$. Even when $W$ is a cube at three, if $3\nmid r$ the single companion for every original marked group on a fixed curve is determined over $\mathbf Q$: its cube class is $W^{\operatorname{sgn}(r)}$, and its square class is $-sB/(y\chi_{-4}(N)N)$. This determines its sextic class. The reference curve on the original side must be held fixed for this last identification.

## The dyadic isogeny line

Simultaneously twist the curves by $c$. This preserves the Weil multipliers of all the prescribed markings and the square class of $D_*$. The target coefficient $c^4$ differs from $W^{4s}$ by a twelfth power, which can be removed by a rational change of frame. Write $E'$ for the source on this normalization and $A'$ for the target. With $b_0=W^{2s}$, the substitution $y_A=b_0(1+2Y)$, $x_A=(4b_0^2)^{1/3}X$ gives the good equation $Y^2+Y=X^3$. Every dyadic rational unit is a cube by Hensel. Hence $A'$ has good reduction over $\mathbf Q_2$ when $v_2(4b_0^2)=0\bmod3$. Otherwise it has exact tame defect three: the indicated cube extension suffices, and $v_2(\Delta_{A'})=4+8s v_2 W$ is nonzero modulo three. The source has the same inertia order, since finite potentially good inertia embeds modulo any $p\mid P$ (the principal congruence kernel is torsion-free), and the actual modules match.

In defect three the action of inertia on $E'[3]$ is nontrivial unipotent. Reduction of a finite subgroup of $\mathrm{GL}_2(\mathbf Z_3)$ modulo three is faithful because $1+3M_2(\mathbf Z_3)$ is torsion free. Hence the unique invariant line is stable under the decomposition group. In good reduction $A'$ has trace zero on the displayed good model over $\mathbf F_2$, which has three points. Therefore $E'$ has trace zero by the $p$-marking and Hasse. On $E'[3]$ the two Frobenius eigenvalues $1,-1$ are distinct, so there are exactly two stable lines. In both cases inertia acts trivially on each stable line. Isogeny lines are unchanged by quadratic twist, so the original curve has a dyadic rational cyclic three-isogeny in all cases.

We give the needed $X_0(3)$ parameter directly. Twist a local curve with a rational line so that one generator is rational, bring it and its tangent to $(0,0)$ and $Y=0$, and use the flex condition. This gives $Y^2+a_1XY+a_3Y=X^3$ with $a_3\ne0$, unique up to scaling for the chosen generator. Its negative gives the same parameter by negation. Here $a_1\ne0$ since $J\ne0$. With $t=a_1^3/a_3,\ z=t-27$, the discriminant identities give

$$
 J=(z+27)(z+3)^3/z,\qquad J-1728=(z^2+18z-27)^2/z.                       \tag{5}

$$
Conversely the model $a_1=t,\ a_3=t^2$ realizes this parameter and a rational three-point; it is nonsingular in our fiber. The parameter corresponds bijectively to the geometric isomorphism classes of a curve with one cyclic three-line: a pair with a generator determines its displayed normal form up to scaling, and the two possible generators are isomorphic by negation. As $\operatorname{Aut}(\bar E')=\{\pm1\}$, this identifies the rational parameters above $J$ with the distinct stable lines, including when the chosen generator needs twisting.

By the second equality of (5), $z=-3u^2$ in $\mathbf Q_2$; choose the unique sign of $u$ such that

$$
 y=g(u):=(u^4-6u^2-3)/(8u),\qquad J=27(u^2-9)(1-u^2)^3/u^2 .

$$
If $v_2u>0$ or $v_2u<0$, the valuation of $J$ is respectively $-2v_2u<0$ or $6v_2u<0$, impossible at two. For odd $u$, $u^2-9,u^2-1$ are multiples of eight, with difference eight, so one has valuation at least four. This gives $v_2J\ge13$, and $y=g(u)$ is an odd unit (its numerator is $8\bmod16$ for $u^2=1,9\bmod16$). Consequently $y=\epsilon\bmod64$ for a unique $\epsilon=\pm1$ by $v_2(1-y^2)\ge7$. This is precisely (1). In this disk $\epsilon=-\operatorname{sgn}(r)$, $v_2(y-\epsilon)=k_0+1$ and $v_2J=k_0+8$.

## Exact line count on the disk

Since $g$ is odd it suffices to take $\epsilon=1$. The identity

$$
                g(u)-1=(u+1)^3(u-3)/(8u)

$$
shows that solutions must have $u=3\bmod4$ (for $u=1\bmod4$ the valuation is one). There is exactly one solution $u=3\bmod8$ for every $y=1\bmod64$. Indeed $u=3+8v$ gives

$$
                    (g(u)-1)/64=v(1+2v)^3/(3+8v).

$$
For any right side in $\mathbf Z_2$, the cleared equation has a unique root modulo two and odd derivative everywhere, so Hensel gives the asserted bijection. If $u=-1\bmod8$, write $u=-1+2^j v,\ j\ge3,\ v$ odd (the center $y=1$ is excluded). Then

$$
 \frac{g(u)-1}{2^{3j-1}}
         =v^3\,\frac{-1+2^{j-2}v}{-1+2^jv}.

$$
For any odd right side there is again a unique odd $v$ by Hensel. Thus there is a second solution exactly when $v_2(y-1)=3j-1$, equivalently $k_0=1\bmod3$, since $k_0\ge5$. Returning both signs, the distinguished solution is $u=3\epsilon\bmod8$. The marked source has good reduction exactly when $k_0=1\bmod3$ by the one-line and two-line alternatives just proved. The target has good reduction exactly when $sr=1\bmod3$. Hence

$$
                      k_0=1\bmod3\quad\Longleftrightarrow\quad
                      a k_0=1\bmod3.                                      \tag{6}

$$
For either nonzero residue of $k_0$ modulo three this forces $a=1$.

## The character on the chosen three-line

Use the distinguished $u=3\epsilon\bmod8$ and its rational-point model $C_z$ from (5). Its invariant is $c_6(C_z)=-t^4(z^2+18z-27)$, of square class $-2uy$ because $z^2+18z-27=72uy$. The equation of $E'$ has $c_6=-864 B'$, with $[-sB'/(W^{4s}y)]_2=[D_*]_2=[\delta N]_2$. Consequently $[c_6(E')]_2=[6s\delta Ny]_2$. For the two models with this $J$, their quadratic-twist parameter, hence the character on the corresponding generator of $E'[3]$, has square class

$$
                   b=[c_6(E')/c_6(C_z)]_2=[-3 s\delta N u]_2 .

$$
Inertia is trivial on this line, as proved above. The unramified dyadic square classes are the odd units $1,5\bmod8$. The representative $-3s\delta N u$ is $a\delta N\bmod8$, since $u=3\epsilon\bmod8,\ \epsilon=-\operatorname{sgn}(r)$. This proves $a\delta N=1\bmod4$, i.e. the middle formula of (2).

In the defect-three case (6) gives $sr=k_0\bmod3$ (also true when $3\mid k_0$). The two discriminant valuations are equal modulo three, since

$$
 v_2\Delta_{E'}=-v_2J \bmod3=1-k_0\bmod3,\qquad
 v_2\Delta_{A'}=4+8sr=1-k_0\bmod3.

$$
Minimalization does not change these residues. Apply [N. Freitas and A. Kraus, *On the symplectic type of isomorphisms of the p-torsion of elliptic curves* (2022 version), Theorem 1(i)](https://arxiv.org/pdf/1607.01218#page=13) over $\mathbf Q_2$, to the actual strictly symplectic $p$-isomorphism. The discriminant exponent in their sign formula is zero. The target has the rational three-point $(0,W^{2s})$; hence the sign formula is $(3/p)^{[b\ne1]}$. If $p=5\bmod12$ this forces $b=1$ in the square-class group. The odd representative is one modulo eight, proving (3). Formula (4) follows by inserting the signed-denominator theorem's $\delta=(N/3)$ at a wild three. For $3\nmid r$, (2) determines both $s,\delta$; solving $D_*=-sB/(cy)$ in square classes and combining with the original cube class gives the assertion about the sextic class.

## Actual exclusions at unbounded contact depth

The $p$-independent contradictory conditions in (2),(4) occur at unbounded dyadic depth even subject to the pole congruence for any prescribed prospective group product. For example take any odd $P$ supported on primes $p>37,\ p=2\bmod3$. Choose a prime $q=5\bmod12,\ q=-1\bmod P$ by Dirichlet and set $N=q^P$. For any $k_0\ge5$ coprime to three set $M=24N+2^{k_0+4}b$ with $(b,6q)=1$. Then $r=-k_0,\ \chi_{12}(N)=-1,\ (M,N)=1,\ 3\nmid M$. The wild-at-three condition holds since $v_3y=-1$ and $v_3(W+1)=1$, whereas an odd-prime-adic unit cube at three reducing to $-1$ is $-1\bmod9$. Thus no actual group as in the theorem exists at any $p>37$. The only true pole has order $2P$ and obeys the original inert pole congruence for the prescribed product. Varying $b$ gives infinitely many distinct $J$, apart from finitely many rational CM values. This is an exclusion of the stated simultaneous comparison for given original invariants; other rotation fields and unmatched representations have separate hypotheses.

The [earlier tame dyadic tests](R2052-one-original-cm-marking-quartic-denominators-and-unbounded-cubic-support.md) already give the good-model condition $v_2J\in\{4,8\}\cup[12,\infty)$ for positive valuation and prove separate restrictions on a positive integral branch. The [wild-three comparison](R2119-one-normalized-eisenstein-companion-for-all-matched-levels-at-a-wild-three.md) already identifies a common normalized companion at wild three. The local three-line and its generator here give the sharper signed disk, the explicit formula (4), and a determined common companion also at tame three when $3\nmid r$.

Whenever the normalized $D_*$ is a rational square, (2) fixes $s=\operatorname{sgn}(r)$ even if $3\mid r$ and $W$ is a local cube at three: necessarily $\delta=1$ and $N$ is a square. In all cases with $a=1$, the direct side of the signed-denominator theorem is exactly the one of $M+24N,M-24N$ with the larger dyadic valuation, because $r=v_2(M+24N)-v_2(M-24N)$. Thus the split-contact test of that theorem can be applied on this specified side alone.
