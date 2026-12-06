# R2052: One original CM marking, quartic denominator tests, and unbounded cubic support

Date: 2026-12-07 (UTC+8). Status: **proved in the stated ranges; the full Serre uniformity problem remains open.**

This result uses one global marking of the actual exceptional representation. Its cubic twist, its Weil multiplier, and its CM embedding are held fixed when comparing different rational places. The proof below combines the full arguments, rather than selecting a separate twist or a separate direction at each prime.

## Main conclusions and their quantifiers

Throughout the local assertions, \(E/\mathbf Q\) is non-CM, \(p>37\) is an actual exceptional prime, \(J=j(E)=m/n\) is reduced with \(n>0\), and the actual Cartan field is \(M=\mathbf Q(\sqrt{-3})\). Put \(X=m-1728n\). These hypotheses force \(p\equiv2\pmod3\). The two unconditional families in items 4 and 6 are conclusions about rational inputs, not constructions of exceptional curves.

1. **One multiplier at all numerator primes.** Part I constructs the common marking. Part II calibrates it at the original residual prime for \(p\equiv11\pmod{24}\). With
   \[
   d_3=(-1)^{v_3X}\left(\frac{3^{-v_3X}|X|}{3}\right),\quad
   e_X=[X<0],\quad e_3=[d_3=-1],
   \]
   one bit \(a\) satisfies
   \[
   \left(\frac n\ell\right)=
   \left(\frac{\operatorname{sgn}(X)n}{p}\right)d_3
   \left(\frac{-1}\ell\right)^{e_X+e_3}
   \left(\frac{-2}\ell\right)^a
   \]
   simultaneously for every \(\ell\ge5\), \(\ell\ne p\), \(\ell\equiv2\pmod3\), \(3\nmid v_\ell(m)>0\), and \((\ell/p)=1\). In particular the unknown bit disappears for \(\ell\equiv11,17\pmod{24}\), with the exact individual tests in Part II.

2. **A quartic denominator and a determined cubic direction.** For \(p\equiv5\pmod{12}\), write \(X=\eta\,3V^2\), \(\eta=\operatorname{sgn}(X)\), \(V>0\). For one actual rational cubic twist \(A_b:y^2=x^3+b^2\), define \(r_\ell=0\) if \(v_\ell(b^2)\equiv v_\ell J\pmod3\), and \(r_\ell=1\) otherwise. Then every \(\ell\ne p\), \(\ell\equiv5\pmod{12}\), \(3\nmid v_\ell(m)>0\), satisfies
   \[
   (\ell/p)^{r_\ell}=[-\eta n]_{4,p}[-\eta n]_{4,\ell}.
   \]
   Both quartic symbols are defined. The two initially possible extra quadratic factors at \(2\) and \(p\) vanish; this includes \(p\mid m\). If \(J>1728\) is integral, it has the necessary form \(J=1728+48v^2\) with \(v>0\) odd. For \(p\equiv17\pmod{24}\), one further has \(v\equiv1,7\pmod8\). There is no conductor or height bound in these assertions.

3. **A common direction cancels an unbounded set of conductor primes.** At a split numerator prime \(q\), the actual direction agrees with \(v_qJ\) unless
   \((\pi_q/\bar\pi_q)^{12}=1\bmod p\), where \(N\pi_q=q\). A candidate reversal has \(q\ge p/2\); in the \(p\equiv5\pmod{12}\) branch it has \(q\ge p^2/4\). For the integral inputs
   \[
   J=a u^3,\quad a>0\text{ cubefree},\quad(a,6p)=1,\quad
   a\equiv\pm4\pmod9,\quad v_3J\ge6,\quad
   \sqrt[3]J\equiv20\pmod{32}\text{ in }\mathbf Z_2,
   \]
   take either \(p\equiv23\pmod{24}\) with all inert \(q\mid a\) quadratic nonresidues modulo \(p\), or \(p\equiv11\pmod{12}\) with all \(q\mid a\) split in \(M\). If the product \(R_{\rm rev}\) of the remaining split reversal candidates is at most \(p^{1-\varepsilon}\), then \(p\) is bounded solely in terms of \(\varepsilon\). In particular \(R_{\rm rev}=1\) gives an absolute bound. Arbitrarily many of the cancelled numerator primes can all exceed any prescribed size relative to \(p\).

4. **A family surjective at every prime above 37 from one quartic test.** For each fixed \(p>37\), \(p\equiv5\pmod{12}\), Part III constructs infinitely many nonintegral
   \[
   J=1728\{1-(v_1v_2/q^p)^2\}
   \]
   with unbounded square denominator for which every mod-\(r\) representation, \(r>37\), is surjective. The genuine Tate pole leaves only \(r=p\), and the common quartic test excludes it. The stated local models at \(2,3,p\) can simultaneously be kept compatible with the CM reference.

5. **An obstruction at 3 with one fixed ordinary prime.** If \(J=7c\,u^3\), \(u\in\mathbf Q^\times\), \(7c>0\) is cubefree, \((c,42)=1\), every prime of \(c\) is \(\pm1\bmod9\), and \([J-1728]_{\mathbf Q_3}=[3]\), then no \(p>37\), \(p\equiv11\pmod{12}\), has actual Cartan field \(M\). This allows \(p\mid c\), arbitrary numbers and sizes of the other factors, and nonsquare denominators. The same rational cubic class would require \(14\) to be a cube in \(\mathbf Q_3\). No central \(L\)-value estimate is used.

6. **A second family surjective at every prime above 37, with no bound on its denominator.** Set
   \[
   A+iB=(81+106i)(x+iy)^3,\qquad
   J=1728\{1+(A/B)^2\}.
   \]
   Assume \((x,y)=1\), \(AB\ne0\),
   \[
   v_2A=0,\quad v_2B=1,\quad v_3A=4,\quad v_3B=0,\qquad
   (x,y)\equiv(1,0)\pmod{13},\pmod{37}.
   \]
   Every non-CM elliptic curve of this invariant is surjective at every \(p>37\). The dyadic inertia forces the original Cartan field to be \(M\) for every possible exception, and the fixed ordinary numerator prime \(13\) contradicts the same cubic class at \(3\). Part VII also proves an infinite subfamily with **no positive split Gaussian contact prime**, by applying the published prime-value theorem for binary cubic forms. Thus the positive-contact criterion of R2051 has no place to evaluate in that subfamily.

## Scope, source checks, and non-duplication

The statements in Parts I–VII below form one proof package. Equation numbers are local to their part. Their model, twist, and denominator letters are also local; the comparison always concerns the same original \(E[p]\), not an independently chosen representation.

The root reviewer read each complete proof, the full original inertia argument R294, Freitas–Kraus Theorems 1 and 2 including the dyadic table, Fukuda–Yoshikawa Corollary 6.1, and Heath-Brown–Moroz Theorem 1 in the authors' text. The 32 dyadic residue cases and the fixed identity for \((1+2\sqrt{-3})^{12}\) were independently checked exactly. These are fixed proof certificates, not a scan of original residual primes.

The former original range \(M=-3,\ v_3J=0\) of R2034 is empty by R1318 and is not used as new coverage. Parts IV–V use only its separately valid CM-embedding and coefficient computations, with the actual positive-\(v_3J\) local types and root numbers paid again as in R2036. A single large inert factor was already cancellable by choosing a sign in R2036; the new point is a common sign for an arbitrarily large set of factors. The full primitive neighbour character was already present by R2030 and is not counted again. The dyadic fact that $v_2J=4$ gives projective inertia $C_3$ and an unramified inert original Cartan field is already [R1986, equations (4.5)–(4.7)](R1986-original-CM-local-baselines-low-conductor-reciprocity-and-two-negative-branches.md); its short proof is reproduced in Part VII only to check the actual field of the new family. The discarded \(J=1728(1+w^4)\), \(w\) odd, branch has forbidden \(v_2J=7\); it gives no additional family.

The source proofs are preserved in full below. Their notes remain linked for provenance. The all-curve absolute bound still requires the remaining arbitrary Cartan fields and cubic supports; none of the displayed families supplies that missing quantifier.


## I. A simultaneous original marking

Source: [complete reviewed note](../notes/2026-12-07-a-simultaneous-symplectic-restriction-on-the-actual-eisenstein-numerator.md).

Let $J=m/n$ be the invariant of a non-CM elliptic curve over $\mathbf Q$, written in lowest terms with $n>0$. Suppose $p>37$ is exceptional, $K=\mathbf Q(\sqrt{-3})$ is its genuine Cartan field, and $p\equiv11\bmod24$. Write $X=m-1728n$, and put
$$
\mathcal S=\left\{\ell\ge5:\ \ell\ne p,\quad \ell\equiv2\bmod3,\quad v_\ell(m)>0,\quad 3\nmid v_\ell(m),\quad
  \left(\frac{\ell}{p}\right)=1\right\}.
$$
There are $\eta\in\{1,-1\}$ and $i,j\in\{0,1\}$, common to the entire input, for which
$$
  \left(\frac{n}{\ell}\right)
    =\eta\left(\frac{-1}{\ell}\right)^i\left(\frac{2}{\ell}\right)^j
       \qquad(\ell\in\mathcal S). \tag{1}
$$
In particular, if an even number of distinct members of $\mathcal S$ have product $1\bmod8$, the Jacobi symbol of $n$ at that product equals $1$. Conversely these product tests suffice for (1), by linear algebra over $\mathbf F_2$ on the columns $(1,[(-1/\ell)],[ (2/\ell)])$; brackets identify signs with $\mathbf F_2$ by $+1\mapsto0$. Two primes in the same class modulo $8$ are the shortest test. Square denominators pass (1). No height or conductor bound enters the proof.

### 1. A single global linear marking

Write $A_1:y^2=x^3+1$. By R21 §6, choose the $p$-adic CM orientation so that on $G_K$ the original character is $\lambda=\psi\nu$, with $\psi$ from $A_1[p]$, $\nu^{12}=1$ and $\nu^\iota=\nu^{-1}$ for a fixed complex conjugation $\iota$. Decompose $\nu_4=\nu^9$, $\nu_3=\nu^4$, so $\nu=\nu_4\nu_3$. Lift the latter cubic character to the geometric automorphisms $\mu_3$ of $A_1$. Sending $\iota$ to one extends this character to a crossed cocycle on $G_{\mathbf Q}$, since conjugation inverts it. Kummer theory realizes the cocycle as a rational cubic twist $A:y^2=x^3+d^2$; taking the inverse Kummer parameter if required gives the chosen label $\psi_A=\psi\nu_3$ over $K$. In particular $A$ has no inertia of order four away from $2,3,p$.

Use $\mathbf F_{p^2}$ as the two marked underlying linear spaces, with $m_x$ denoting multiplication by $x$. There is **one** $\mathbf F_p$-linear isomorphism $T:E[p]\to A[p]$ under which the two marked Cartan actions over $G_K$ differ by $\nu_4$, and the two matrices of $\iota$ coincide. Indeed the identification of the two nonsplit Cartan algebras supplies the first property. Both conjugation matrices act as $v\mapsto a v^p$ with $N(a)=1$, and multiplication by an $x$ as in finite-field Hilbert 90 arranges the second while preserving the first. Consequently
$$
 T\rho_E(g)T^{-1}=m_{\kappa(g)}\rho_A(g),\qquad
 \kappa|_{G_K}=\nu_4,\quad\kappa(\iota)=1,\quad\kappa(g)\in\mu_4. \tag{2}
$$
The action on $\mu_4$ in this crossed cocycle is trivial over $K$ and inverse otherwise. Squaring gives an ordinary real quadratic character $\xi=\kappa^2$ (the trivial character is allowed). Write $s_T$ for the Legendre symbol of the unique $d_T\in\mathbf F_p^\times$ satisfying $e_{A,p}(TP,TQ)=e_{E,p}(P,Q)^{d_T}$. The same $T$ and $s_T$ will be used at all primes. The residual ambiguity after imposing the two markings is multiplication by $\mathbf F_p^\times$, whose determinant is a square.

### 2. Which rational quadratic character can occur

For any $u\ge5$, $u\ne p$, the field $K$ and the original CM curve $A_1$ are unramified at $u$. The original $p$-image on inertia consequently lies in the Cartan. If $v_u(J)<0$ the inertia is scalar of order at most two, since its unipotent part is killed in the prime-to-$p$ group. Thus $\xi=\nu^6$ is unramified there. If $v_u(J)\ge0$, the original tame defect is $12/\gcd(12,v_u(\Delta_{\min}))$. Its genuine geometric inertia remains faithful on the $p$-torsion. Hence $\xi$ is ramified exactly for defect four. For $u\mid n$ one has $u\nmid X$. For $u\nmid n$, the identity $J-1728=c_6^2/\Delta$ shows that $v_u(\Delta)$ is odd precisely when $v_u(X)$ is odd. In the latter case $v_u(J)=0$ because $u\nmid1728$ and $u\mid X$, so $3\mid v_u(\Delta)$ by $c_4^3=J\Delta$; the defect is four. Conversely defect four forces $v_u(\Delta)$ odd and hence $v_u(X)$ odd. This proves
$$
 [d_\xi]=[2^a3^b p^c |X|]\quad\hbox{in }\mathbf Q^\times/\mathbf Q^{\times2}
 \qquad(a,b,c\in\{0,1\}), \tag{3}
$$
including the case $\xi=1$. Positivity follows from $\kappa(\iota)=1$. No assignment at $2,3,p$ is needed.

### 3. Determinants of the actual local conjugations

Take $\ell\in\mathcal S$. Since $\ell$ is inert in $K$, inertia lies in $G_K$. Its prime-to-$\ell$ original tame part has order three or six: $v_\ell(J)>0$, $3\nmid v_\ell(J)$ implies $3\nmid v_\ell(\Delta)$, while $v_\ell(J-1728)=0$ gives $2\mid v_\ell(\Delta)$. Therefore $\kappa|_{I_\ell}=\nu_4|_{I_\ell}$ has order at most two and $\psi_A|_{I_\ell}$ has order three, as $A$ is a cubic twist of a good model. Choose a local quadratic twist $E'$ of $E$ by $\epsilon$ whose inertia restriction cancels $\kappa|_{I_\ell}$. Such a character exists because $\ell$ is odd (take the trivial character or a ramified quadratic). The geometric twist isomorphism to $E$ respects the Weil pairings; it replaces $\kappa$ by $\kappa'=\epsilon\kappa$ in (2). Both curves $E'$ and $A$ have tame defect three. Write $g$ for an arithmetic Frobenius lift at $\ell$. Because $g$ is outside $G_K$, one has $\kappa'(g^2)=1$, and hence $\kappa'$ is trivial on $G_{\mathbf Q_\ell}\cap G_K$. An actual local intertwiner is obtained from this single twisted $T$ by multiplying by $x$ with $x^{p-1}=\kappa'(g)$ (using the reciprocal instead has the same quadratic character). This equation is soluble as $\kappa'(g)$ has norm one. The quadratic character of its multiplier determinant is
$$
 \left(\frac{N(x)}p\right)
   =(x^{p-1})^{(p+1)/2}
   =\kappa(g)^2=\xi(\ell), \tag{4}
$$
since $p\equiv11\bmod24$ gives $(p+1)/2\equiv2\bmod4$. The local isomorphism has symplectic type $s_T\xi(\ell)$.

Apply Freitas–Kraus, *On the symplectic type of isomorphisms of the $p$-torsion of elliptic curves*, Theorem 1(i) and its uniqueness statement (Memoirs AMS, no. 1361, §4.1, [authors' PDF](https://arxiv.org/pdf/1607.01218)). The two true modules just proved locally isomorphic have exact defect three, $\ell\equiv2\bmod3$, and $p\ne\ell$. Its formula gives type $(\ell/p)^r(3/p)^t$ for the indicated valuation and rational-three-torsion bits, with no ambiguity between positive and negative. Both bases are squares because $\ell\in\mathcal S$ and $p\equiv11\bmod12$. Hence
$$
  \xi(\ell)=s_T\qquad (\ell\in\mathcal S). \tag{5}
$$

Finally $X\equiv-1728n\bmod\ell$, so $(X/\ell)=(-3/\ell)(n/\ell)=-(n/\ell)$. In (3) the symbol of $3$ equals $-(-1/\ell)$ and quadratic reciprocity gives $(p/\ell)=(-1/\ell)$ because $(\ell/p)=1$ and $p\equiv3\bmod4$. The sign from $|X|/X$ is a fixed power of $(-1/\ell)$. Substitute into (5) to obtain (1).

### 4. Why the denominator test can reject an input

For every prime $p>37$, $p\equiv11\bmod24$, choose two distinct primes $\ell,r\equiv23\bmod24$ that are squares modulo $p$. Choose a third prime $s\equiv-1\bmod{3p}$ with opposite quadratic symbols at $\ell$ and $r$; these prescriptions are compatible by CRT and Dirichlet. Put $n=s^p$ and take any positive $m$ coprime to $s$ with $v_\ell(m)=v_r(m)=1$ (discard the finitely many rational CM invariants). The numerator and denominator prime tests of R2 at the pole allow $s$ as an inert negative-one place for the proposed Eisenstein Cartan field. Yet this proposed field for the prime $p$ fails (1), since $n$ has opposite symbols at $\ell,r$. The construction shows that these individual pole conditions do not imply (1). It asserts no realization of the remaining necessary conditions and no exclusion for Cartan fields other than the one in the theorem.


### 5. A square-root test for $p\equiv5\bmod12$, including integral inputs

Now assume $K=\mathbf Q(\sqrt{-3})$ and $p\equiv5\bmod12$. Keep $J=m/n$, $X=m-1728n$ and the set $\mathcal S$ defined above with this $p$. Every $s\nmid6p$ occurs in $X$ to an even power. Define
$$w=\prod_{s\nmid6p} s^{v_s(X)/2}.$$
There are fixed $\eta=\pm1$ and $i,j\in\{0,1\}$ such that
$$
 \left(\frac{w}{\ell}\right)=\eta\left(\frac{-1}{\ell}\right)^i
                     \left(\frac2\ell\right)^j
 \qquad(\ell\in\mathcal S). \tag{6}
$$
The same row-dependence criterion as in (1) applies to (6).

Take the rational model
$$
 E_*: y^2=x^3-3kx-2k,\qquad k=m/X,\qquad
 c_4=144k,\quad c_6=1728k,\quad \Delta=1728^2m^2n/X^3.
$$
It has invariant $J$. Moving from the original curve to this quadratic twist preserves its projective representation, exception and Cartan field. For this fixed model let $\nu$ be R21's oriented difference from $A_1$. Its order divides six. Write $\nu=\nu_2\nu_3$ for the projections of orders dividing two and three. As in §1 realize $\nu_3$ by $A:y^2=x^3+d^2$ and extend $\nu_2$ to a rational quadratic character of square class $u$; the real value can be chosen positive. Hilbert 90 at $\iota$, as in §1, now gives a genuine global identification
$$ E_*^{(u)}[p]\simeq A[p]. \tag{7} $$
Here the two sides have one common symplectic type, since their global centralizer is scalar. The displayed $A$ contains the rational point $(0,d)$ of order three.

We compute the square class of $u$. At $s\ge5$, $s\ne p$ the original $\nu_2$ is the quadratic projection of the finite Cartan inertia (the reference $A_1$ has good reduction). With $s\mid m$ the valuation of $\Delta$ is $2v_s(m)$, so the tame defect is $6/\gcd(6,v_s(m))$. It is even exactly when $v_s(m)$ is odd. With $s\mid X$ the valuation of $\Delta$ is $-3v_s(X)$ and $J$ is a unit. Odd $v_s(X)$ would give defect four and a nontrivial quartic inertia character, contradicting $\nu^6=1$. For even $v_s(X)$ the defect is two precisely when $v_s(X)/2$ is odd. At $s\mid n$, the displayed model has unit $c_4$ and positive discriminant valuation, hence multiplicative reduction; the possible splitting twist is unramified. Its mod $p$ inertia is trivial by the prime-to-$p$ image. All remaining $s\nmid6p$ are good for the displayed model. It follows that
$$
 [u]=[\pm2^a3^bp^c\,m w],\qquad [X]=[\pm2^{a'}3^{b'}p^{c'}] \tag{8}
$$
in rational square classes, with all unspecified exponents bits. The passage from the character on $G_K$ to either rational extension changes at most the square class of $-3$ and has no effect on these claims.

If $\ell\in\mathcal S$, then in (7) both curves have defect three, since $3\nmid v_\ell(m)$ and the quadratic projection is removed. Freitas–Kraus Theorem 2(A) says $E_*^{(u)}$ has a rational local three-torsion point precisely when the unit part of $-6c_6(E_*^{(u)})$ is square at $\ell$. A change to a minimal model scales $c_6$ by a sixth power and does not affect this square test. The square class of $-6c_6(E_*^{(u)})$ is $[-2mu/X]$. By (8) this is $[\pm2^\alpha3^\beta p^\gamma w]$, a unit class at all our $\ell$. By Theorem 1(i), the symplectic sign of (7) equals this unit's Legendre symbol: $(\ell/p)=1$, $(3/p)=-1$, and $A$ has rational three-torsion. Finally $(p/\ell)=(\ell/p)=1$ because $p\equiv1\bmod4$. Together with $(3/\ell)=-(-1/\ell)$ this gives (6).

For integral $J=1728-3V^2$, (6) can be tested using $V$ in place of $w$, after a fixed sign and powers of $2,3,p$ are absorbed in the table. If $\ell,r\equiv23\bmod24$ in $\mathcal S$ divide respectively $V-24$ and $V+24$, then $V$ is congruent to $24$ and $-24$ at the two primes. Their symbols of $24$ coincide, whereas their symbols of $-1$ equal $-1$. This contradicts (6). The remaining numerator support and height are unrestricted.

For completeness these hypotheses can coexist with the local Eisenstein CM image at $2,3,p$ and with an arbitrarily large noncube numerator. For each proposed $p\equiv5\bmod12$ choose such $\ell,r$ distinct from $p$ and squares modulo $p$ by Dirichlet, now without imposing any conditions on $V$. Choose a nonzero integer $D$ with $v_\ell(D)=1$ and $v_r(D+48)=1$. For $V=24+D t^6$, choose $t$ a unit at $\ell$ and $t\equiv1\bmod r^2$. Then $\ell,r$ divide $V-24,V+24$ to valuation one, and $J$ is a noncube. Also let $t$ tend to zero at $2,3,p$ by CRT. The change $x=t^2x',y=t^3y'$ on $E_*$ gives the model
$$ y'^2=x'^3-\frac{3D t^2(48+D t^6)}{(24+D t^6)^2}\,x'
                  -\frac{2D(48+D t^6)}{(24+D t^6)^2}. $$
Its limit at each of these three places is the same nonsingular rational CM curve $y^2=x^3-D/6$. At each fixed place, $p$-torsion with its Galois action is locally constant at this characteristic-zero nonsingular fibre, by finite étaleness and Hensel's lemma (equivalently label the finitely many points over the fixed torsion splitting field and lift each disk uniquely, including the group law). Thus the family can pass these three actual local CM tests simultaneously. Only the indicated $K$ and $p$ are ruled out. The fourth and fifth sections use neither numerical scans nor an asserted realization of every other necessary condition.

## II. Calibrating the p = 11 mod 24 multiplier at the residual prime

Source: [complete reviewed note](../notes/2026-12-07-fixing-the-eisenstein-symplectic-multiplier-at-the-residual-prime.md).

Retain the fixed marking and notation of the [simultaneous numerator test](../notes/2026-12-07-a-simultaneous-symplectic-restriction-on-the-actual-eisenstein-numerator.md), with $p\equiv11\bmod24$. Let $u_v(x)=x/v^{v_v(x)}$ for a rational prime $v$. Define
$$
 d_3=(-1)^{v_3(X)}\left(\frac{u_3(|X|)}3\right),\qquad
 e_X=[X<0],\quad e_3=[d_3=-1].
$$
Then for some one bit $a$ common to the entire original input,
$$
 \left(\frac n\ell\right)
 =\left(\frac{\operatorname{sgn}(X)n}{p}\right)d_3
      \left(\frac{-1}\ell\right)^{e_X+e_3}
      \left(\frac{-2}\ell\right)^a
  \qquad(\ell\in\mathcal S). \tag{1}
$$
In particular every $\ell\in\mathcal S$ satisfies the following **individual** tests in two residue classes:
$$
 \begin{array}{c|c}
 \ell\bmod24 & (n/\ell)\\ \hline
 11 & (n/p)\\
 17 & (n/p)(-1)^{v_3(X)}(u_3(X)/3).
 \end{array}\tag{2}
$$
Here the pole restriction R2 guarantees $p\nmid n$. All square symbols of $p$-units or $3$-units mean the symbols of their residues. No assumption of quadratic or trivial original quartic difference is made.

### 1. The ramification and quaternion norm of the original character

The preceding note identified $\xi=\kappa^2=\nu^6$ over $K$ and determined its rational square class away from $2,3,p$. At $p$ itself one has
$$ \xi|_{I_p}\ne1\quad\Longleftrightarrow\quad 2\nmid v_p(X). \tag{3}$$
In fact if $e$ is the tame defect of $E$ at $p$, then $\nu|_{I_p}$ has order dividing $e$. To see this use the endpoint on the inertia of the good extension in R21 §§3–4. Its orientation agrees with that fixed by $\lambda^{12}=\psi^{12}$: either lifted endpoint on $I_p$ differs from the corresponding fundamental character by a character trivial on the good inertia with quotient of order $e\mid12$. Their twelfth powers on all $I_p$ are therefore respectively $\omega_2^{12}$ and $\omega_2^{12p}$, which differ for $p>37$ as $p+1\nmid12$. Thus $\xi$ is unramified if $4\nmid e$.

For $e=4$ suppose that $\nu^6$ were unramified. Then $\nu|_{I_p}$ has order at most two. Twist locally by a quadratic character whose inertia cancels it. The resulting elliptic curve still has defect four (the order-four inertia acts on the good special fibre, and multiplication by a quadratic central sign preserves its order). Its residual representation over the strict unramified base is isomorphic to $A_1[p]$: after fixing the marked CM coordinate over $I_p\subset G_K$, the two characters coincide there. Over an extension of the strict unramified base with ramification degree four both curves have good reduction. Full faithfulness of the generic fibre for finite flat $p$-groups when $e<p-1$ extends the isomorphism and its inverse, uniquely and compatibly with the descent action of the inertia group. On the good special fibre the degree-four inertia generator must consequently act trivially on the original $p$-kernel, as it does on that of the already good $A_1$. An automorphism $i$ of order four has $\deg(i-1)=2$, and cannot fix a finite group scheme of rank $p^2$. This proves the contradiction. One can work over the completion of the maximal unramified base, with the same ramification inequality. Finally $p\nmid n$ and $v_p(J-1728)=v_p(X)$; if it is odd then $J$ is a unit, $3\mid v_p(\Delta)$ and $v_p(\Delta)$ is odd. Conversely a defect four has odd discriminant valuation. This proves (3).

The real square class of $\xi$ therefore has the form $[d]=[2^a3^b|X|]$. Moreover
$$                           (3,d)_v=1\quad\hbox{at every place }v. \tag{4}$$
Here is a cochain proof which also applies if $\xi=1$. Fix a generator of $\mu_4$ and write the exponent of $\kappa(g)$ modulo four as $\alpha(g)+2\beta(g)$ with $\alpha,\beta\in\{0,1\}$. Thus $\alpha$ is the quadratic character of $d$. With $\epsilon$ the quadratic character of $K$, (2) of the preceding note gives
$$
 \beta(gh)-\beta(g)-\beta(h)
     =\alpha(g)\alpha(h)+\epsilon(g)\alpha(h)\pmod2 .
$$
In $H^2(G_{\mathbf Q},\mu_2)$ this says $[d]\cup[d]+[-3]\cup[d]=0$. Since the quadratic Hilbert symbols satisfy $(d,d)=(d,-1)$, this is exactly (4). Applying (4) at $3$ now gives the genuine bit relation $(-1)^{a+b}=d_3$.

### 2. A common totally ramified base and its degree-one special fibre

Use $L=\mathbf Q_p(p^{1/12})$, with uniformizer $\pi=p^{1/12}$. Every potentially good curve over $\mathbf Q_p$ in question has a good model over $L$: take an integral short minimal model with discriminant valuation $v$, and scale its invariants by the change of variables with scalar $\pi^v$. Integrality follows from $3v_p(c_4)\ge v$ and $2v_p(c_6)\ge v$; the discriminant is then a unit. The residue field is **$\mathbf F_p$**. These statements apply to both $E$ and $A$ and include all the original tame defects. The resulting special fibres are supersingular by R15 and by the CM inertness of $p$.

The character $\kappa|_{I_L}$ is trivial: $\nu_4|_{I_p}$ is tame of order at most four and $I_L$ has tame index twelve. Choose a degree-one arithmetic Frobenius $g\in G_L$. It is outside $G_K$ and $\kappa(g^2)=1$, so the same one-scalar correction $m_x T$ in the preceding note is a true $G_L$-isomorphism with symplectic sign
$$                         s_T\,\xi(g)=s_T\left(\frac{u_p(d)}p\right). \tag{5}$$
Indeed $p$ is a square in $L$, so $\mathbf Q(\sqrt d)$ restricts to $L$ as an unramified quadratic character specified by the displayed unit symbol.

Raynaud full faithfulness, now with $e(L)=12<p-1$, extends this isomorphism, its inverse and its comparison of the Weil pairings. The special-fibre comparison is thus an $\mathbf F_p$-isomorphism of the finite group schemes with the very same multiplier. For a supersingular elliptic curve over $\mathbf F_p$ all $\mathbf F_p$-automorphisms of its $p$-kernel have square Weil multiplier. This follows from the two-dimensional Dieudonné module: Frobenius is linear of rank one over $\mathbf F_p$, with image equal to its kernel; each invertible matrix commuting with this nonzero nilpotent has repeated diagonal and square determinant, and the alternating multiplier is the determinant or its inverse in the contravariant convention. See Freitas–Mocanu, Proposition 8.5 and the pairing comparison of their Lemma 8.3 ([primary text](https://arxiv.org/pdf/2509.04294#page=35)). Consequently (5) equals $(\deg\phi/p)$ for any separable $\mathbf F_p$-isogeny between the two special fibres. Such an isogeny exists: they have the same Frobenius polynomial $T^2+p$; an isogeny may be divided by its purely inseparable Frobenius factor, since the source is defined over $\mathbf F_p$; supersingularity makes the remaining separable degree prime to $p$.

For each odd prime $q$ dividing this degree to an odd power, remove scalar $[q]$ factors until the residual $q$-primary kernel intersects $E[q]$ in a nonzero proper $\mathbf F_p$-stable line. This forces $(-p/q)=1$, equivalently $(q/p)=1$ as $p\equiv3\bmod4$. To compute the parity at $2$, put $H=\mathbf Q_2(\sqrt{-p})$ and write $O$ for its maximal order. Here $H$ is unramified quadratic and $\mathbf Z_2[\sqrt{-p}]=\mathbf Z_2+2O$. On either rational $2$-adic Tate module Frobenius has polynomial $T^2+p$ and identifies its space with an $H$-line. Normalize any Frobenius-stable lattice $\Lambda$ by homothety so that $O\Lambda=O$. Then $2O\subset\Lambda\subset O$, of colength $0$ or $1$, and colength $0$ is equivalent to $(\sqrt{-p}-1)/2$ preserving $\Lambda$. This in turn is precisely the assertion that its full two-torsion is $\mathbf F_p$-rational. Every $H$-homothety has even $2$-adic determinant valuation. The parity of the isogeny degree is therefore the difference of the two colengths at the level of $v_2(\deg\phi)$. The reference reduces to a nonsingular curve of invariant zero. It has exactly one nonzero rational two-torsion point since cubing permutes $\mathbf F_p$. On the original side trace zero gives a rational two-torsion point; it has *full* two-torsion exactly when its discriminant is a square in $\mathbf F_p^\times$. The above good scaling changes $\Delta$ into $u_p(\Delta)$. Its square symbol is that of $u_p(J-1728)$ by the identity $c_6^2=\Delta(J-1728)$. As $(2/p)=-1$, the resulting sign of the isogeny degree is
$$                       -\left(\frac{u_p(J-1728)}p\right). \tag{6}$$

From (5)–(6), $d=2^a3^b|X|$ modulo squares, and $(2/p)=-1$, $(3/p)=1$, we obtain
$$ s_T=-(-1)^a\left(\frac{\operatorname{sgn}(X)n}{p}\right). $$
At $\ell\in\mathcal S$ this equals $\xi(\ell)=(d/\ell)$. Substituting $X\equiv-1728n\bmod\ell$ and the identity $(-1)^{a+b}=d_3$ yields (1). For $\ell=11\bmod24$ the signs of $-1,2$ are both negative, whereas for $\ell=17\bmod24$ both signs are positive. This gives (2).

## III. Quartic denominator and dyadic tests for p = 5 mod 12

Source: [complete reviewed note](../notes/2026-12-07-the-quartic-denominator-at-a-single-eisenstein-numerator-prime.md).

Let $E/\mathbf Q$ be non-CM, $J=j(E)=m/n$ in lowest terms, $n>0$, and put $X=m-1728n$. Suppose $p>37$ is exceptional, $p\equiv5\bmod12$, with actual Cartan quadratic field $M=\mathbf Q(\sqrt{-3})$. Write $\eta=\operatorname{sgn}(X)$. For a prime $s\equiv1\bmod4$ and a unit $x$ square modulo $s$, write $[x]_{4,s}=x^{(s-1)/4}\in\{\pm1\}$ in $\mathbf F_s$. For every prime $\ell\ne p$ with
$$
 \ell\equiv p\bmod24,\qquad (\ell/p)=1,\qquad
 v_\ell(m)>0,\quad 3\nmid v_\ell(m),
$$
both symbols on the left are defined and
$$
 [n]_{4,\ell}=[n]_{4,p}=
 \begin{cases}\chi_{-3}(n)&p\equiv5\bmod24,\\
 1&p\equiv17\bmod24.\end{cases}                                      \tag{1}
$$
The hypotheses place no bound on $m,n$, or the other bad primes. This uses the same global linear marking at the residual and numerator primes.

### 1. A prime-to-six isogeny and its multiplier at the residual prime

Use the rational model $E_*:y^2=x^3-3kx-2k$, $k=m/X$. R21 and the [simultaneous marking argument](../notes/2026-12-07-a-simultaneous-symplectic-restriction-on-the-actual-eisenstein-numerator.md) give an actual $G_\mathbf Q$-isomorphism
$$
 T:E_*^{(u)}[p]\longrightarrow A_d[p],\qquad A_d:y^2=x^3+d^2 .
$$
The rational cubic twist comes from the cubic projection of the oriented linear character. Its quadratic projection extends with value $+1$ at complex conjugation, so $u>0$ may be chosen. Let $s_T$ be the Legendre sign of the Weil multiplier of $T$; this choice is kept throughout. R1927 gives $X=\eta\,3V^2$ for an integer $V>0$: indeed the discriminant character is $[X/n]$, the Cartan sign is $[-3]$, and their product is $[-\eta\,\operatorname{sf}(n)]$. The ramification of $u$ outside $6p$ gives
$$             [u]=[2^a3^bp^c |m| V],\qquad a,b,c\in\{0,1\}.         \tag{2}
$$
At $s\mid m$, $s\nmid6p$, its inertial quadratic sign is ramified exactly for $v_sm$ odd, since the model has discriminant valuation $2v_sm$ and cubic twist has odd inertia. At $s\mid X$, the discriminant has valuation $-3v_sX$ on the given model, $v_sX$ is even, and the quadratic sign ramifies exactly when $v_sX/2$ is odd. At $s\mid n$ the model is multiplicative and the relative quadratic sign is unramified. The remaining primes have good reduction. These conditions and positivity give (2).

Put $L=\mathbf Q_p(p^{1/12})$, with residue field $\mathbf F_p$. Both curves acquire good supersingular reduction over $L$. Indeed their integral $j$ gives potentially good reduction, in residue characteristic $p>37$ the inertia order divides $12$, and the original Cartan condition rules out potentially ordinary reduction. Equivalently scale the integral short equations by the appropriate power of the chosen twelfth root. The $G_L$-isomorphism extends to the finite flat $p$-kernels with its Weil pairing since $e(L)=12<p-1$ (Raynaud, Corollaires 3.3.3 and 3.3.6). Every automorphism of a supersingular $p$-kernel over $\mathbf F_p$ has square Weil multiplier: on its two-dimensional Dieudonné module it commutes with nonzero rank-one nilpotent Frobenius, whose invertible centralizer has square determinant. Thus one can compute $s_T$ with any $\mathbf F_p$-isogeny of degree prime to $p$ between the two reduced curves. [Freitas and Mocanu, Proposition 8.5](https://arxiv.org/pdf/2509.04294#page=35).

Here one can take an isogeny $\phi$ of degree $D$ prime to $6p$. Both reductions have characteristic polynomial $t^2+p$, so an $\mathbf F_p$-isogeny exists. At $s=2,3$ the order $\mathbf Z_s[\pi]$ for $\pi^2=-p$ is the maximal order of $\mathbf Q_s\otimes\mathbf Q(\sqrt{-p})$ since $p\equiv1\bmod4$ and its global discriminant is $-4p$. Each of the two $s$-adic Tate lattices is free of rank one over this order, including the split case by its idempotents. The rational Frobenius centralizer $\mathbf Q(\sqrt{-p})$ therefore has a scalar at each of $2,3$ correcting the initial map of lattices to an isomorphism. By weak approximation choose a single element making both corrections, an open condition. Clear the other denominators. Integrality at $s$ suffices to remove any factors $s$ from a remaining common denominator: an integral map divisible by $s^c$ on the Tate module kills the full $s^c$-torsion and factors through $[s^c]$. Finally remove the purely inseparable Frobenius part, an endomorphism here since the curve is over $\mathbf F_p$. A separable isogeny of supersingular elliptic curves has degree prime to $p$.

Every odd $s\mid D$ with odd exponent has $(-p/s)=1$. If $t^2+p$ is irreducible modulo $s$, its order acts as the unramified quadratic maximal order on the $s$-adic lattices and their relative index has even $s$-valuation. Quadratic reciprocity for $p\equiv1\bmod4$ now gives $(D/p)=(-1/D)$. Both reduced curves have precisely one nonzero rational $2$-torsion point since $\#E(\mathbf F_p)=p+1\equiv2\bmod4$. Their discriminants are nonsquares. Let $\Delta_*,\Delta_A$ denote their classes in $\mathbf F_p^\times/(\mathbf F_p^\times)^{12}$. The isogeny identity $\Delta_*=\Delta_A^{D}$ makes
$$ s_T=(D/p)=(-1/D)=[\Delta_*/\Delta_A]_{4,p}.                      \tag{3} $$
Indeed the quartic symbol of $\Delta_A^{D-1}$ is $(-1)^{(D-1)/2}$. This identity holds over the actual finite residue field. [Fukuda and Yoshikawa, Corollary 6.1](https://arxiv.org/pdf/1503.06449#page=21).

For a rational nonzero $z$ write $z_0=z/p^{v_pz}$. On passing to good models over $L$, the reduced discriminant classes are exactly the unit parts of the original discriminants. One can divide by powers of $p^{1/12}$ to scale; changing a remaining unit frame only multiplies by a twelfth power. They are thus the unit parts of $1728^2m^2nu^6/X^3$ and $-432d^4$. Using $X=\eta3V^2$ and $p\nmid n$, their quotient modulo fourth powers is $-\eta n(m_0 u_0 V_0)^2$. In particular $-\eta n$ is a square and since $(-1/p)=1$ the same holds for $n$. With (2) and $(3/p)=-1$ equation (3) reads
$$             s_T=[-\eta n]_{4,p}\,(2/p)^a\,(-1)^b.                 \tag{4} $$
This calculation includes $p\mid mX$.

### 2. The same multiplier at the numerator prime

Here $\ell\ge5$, $\ell\nmid 6pXn$, and $\ell\equiv2\bmod3$. Both source and target have defect three after the prescribed global quadratic twist. Indeed the target has cubic inertia, which the oriented marking identifies with the nontrivial cubic part of the source. $A_d$ has a rational point of order three. The criterion of Freitas–Kraus gives
$$
 s_T=\left(\frac{\operatorname{unit}_\ell(-2m u/X)}{\ell}\right).
                                                                        \tag{5}
$$
In detail, $(\ell/p)=1$, $(3/p)=-1$, and the source has a local point of order three exactly when $-6$ times its minimal unit $c_6$ is a square. Since $c_6=1728(m/X)u^3$, the square class after extracting its unit is the displayed one. Minimizing changes this unit by a sixth power. [Freitas and Kraus, Theorems 1(i) and 2(A)](https://arxiv.org/pdf/1607.01218#page=13).

By (2), (5) becomes
$$
 s_T=(-6\eta\,\operatorname{sgn}(m)/\ell)\,(V/\ell)
                         (2/\ell)^a(3/\ell)^b .
$$
Here $(p/\ell)=(\ell/p)=1$, and $m|m|$ contributes its sign since its unit is a square up to sign. Now $X\equiv-1728n\bmod\ell$ gives $V^2\equiv-\eta\,24^2 n\bmod\ell$. Hence $n$ is square at $\ell$ and $(V/\ell)=(24/\ell)[-\eta n]_{4,\ell}$. Signs disappear since $\ell\equiv1\bmod4$ and $(-6\cdot24/\ell)=1$. Comparing (4) and (5), $\ell\equiv p\bmod24$ identifies $(2/\ell),(3/\ell)$ and the quartic value of $-\eta$ at the two primes. This proves the first equality of (1).

Finally, at each $q\mid n$ the Tate prime satisfies $q\equiv\chi_{-3}(q)\bmod p$. Indeed its actual semisimplified Frobenius has eigenvalues $1,q$ up to twist. Inside the nonsplit Cartan it is scalar, while the exterior coset has trace zero. The Cartan field is unramified there and divides the two cases by $\chi_{-3}(q)$. R2 gives $p\nmid n$ and $(n,6)=1$, so multiplicativity gives $n\equiv\chi_{-3}(n)\bmod p$. Raising to $(p-1)/4$ proves (1).

### 3. A family with one prescribed numerator test and a genuine pole

Fix any $p>37$, $p\equiv5\bmod12$. There are nonintegral non-CM invariants with an arbitrarily large square denominator to which (1) applies as a contradiction. All residual primes greater than $37$ are surjective for these examples. The construction can keep the local representations at $2,3,p$ equal to those of a fixed CM curve and gives an allowed Tate marking at the pole.

Choose a prime $\ell\equiv p\bmod24$, $\ell\equiv4\bmod p$ by CRT and Dirichlet. Choose a prime $q\equiv1\bmod12p$ which is a nonsquare at $\ell$. Choose two distinct primes $v_1,v_2\equiv11\bmod12$, coprime to $6p\ell q$, and put $V'=v_1v_2$. We impose the following further residue conditions:
$$
 V'\equiv q^p+\ell\bmod\ell^2,\qquad
 V'\equiv v_0\bmod q,\quad -1728v_0^2\equiv1\bmod q,\qquad
 V'\equiv q^p(1+M_0^6)\bmod M_0^7,\quad M_0=(6p)^k .
$$
The second condition is possible since $(-3/q)=1$. The last is $1\bmod12$, consistent with the two prime factors being $11\bmod12$. Fix $v_1$ coprime to the moduli; CRT and Dirichlet then supply infinitely many $v_2$. Take $k$ as large as required.

Set
$$ J=1728\{1-(V'/q^p)^2\},\quad
 m=1728(q^{2p}-V'^2),\quad n=q^{2p}.
$$
These are reduced terms, $v_\ell(m)=1$, and $X=-1728V'^2$. Nonintegrality gives non-CM. Any exceptional prime $r>37$ must divide $v_q(n)=2p$ by the Tate unipotent criterion (a pole at $r$ itself is impossible). Thus $r=p$. R1927 gives its Cartan field from the square denominator, $J<1728$ and $[X]=[-3]$, namely $M$. But $[n]_{4,p}=1$ and $[n]_{4,\ell}=(q/\ell)^p=-1$. This contradicts (1).

For the local assertions, the Tate period at $q$ is $q^{2p}$ times a unit with residue one, since $-1728 V'^2\equiv1\bmod q$. This unit is a $p$th power by Hensel, and $\mu_p\subset\mathbf Q_q$. The Tate representation at the pole is thus projectively trivial. All primes $v_i$ of $V'$ are $3\bmod4$, and at them $j=1728$ in the residue field; they introduce no split Gaussian contact prime. At $2,3,p$, put $z=V'/q^p$. For increasing $k$, $z=1+M_0^6+O(M_0^7)$ at all three places and $k_*=m/X=1-z^{-2}=2M_0^6+O(M_0^7)$. After scaling the two coefficients of $E_*$ by $M_0^{-4}$ and $M_0^{-6}$, the short equation tends to $y^2=x^3-4$, a nonsingular rational CM model with CM field $M$. The scheme of ordered $p$-torsion bases with fixed pairing is finite étale over the characteristic-zero smooth locus, and its finite Galois action is locally constant on each of these three local fields. Thus for $k$ large the asserted local representations hold. This construction asserts the global exclusion and the stated local compatibilities.


### 4. Both extraneous local square-class exponents vanish

In (2) one always has $a=c=0$. At $2$ the curve $A_1:y^2=x^3+1$ has good reduction after adjoining $c_0=\sqrt[3]{2}$: the substitution $x=c_0^2 X$, $y=2Y+1$ gives $Y^2+Y=X^3$, whose discriminant is a $2$-unit. Over the strict unramified base there is a single tame extension of degree three. The rational cubic twist $A_d$ also becomes isomorphic to $A_1$ over an extension of degree dividing three of that base, so it has good reduction over this same tame extension. The true isomorphism $T$ gives the same property for $E_*^{(u)}$. More explicitly, both curves have potentially good reduction, so the action of inertia on their $p$-adic Tate modules is finite. A finite inertia group injects on $p$-torsion, since the kernel of reduction modulo $p>37$ is torsion-free. Néron–Ogg–Shafarevich for the extension therefore gives good reduction there. For any discriminant of a model over $\mathbf Q_2$, good reduction over a field of ramification index $e=1$ or $3$ gives $12\mid e v_2(\Delta)$ by the discriminant change of frame. In particular $4\mid v_2(\Delta)$. On our original twisted equation this valuation is
$$ 12+2v_2(m)-6v_2(V)+6v_2(u),$$
because $n$ is odd. This proves $a=0$ in (2).

At $p$, R294 (294.8) excludes $J\equiv1728\bmod p$ since $p\equiv1\bmod4$. In particular $p\nmid XVn$. Let $D_0$ be the valuation of the minimal discriminant of $E_*$ at $p$; $D_0\equiv2v_p(m)\bmod12$. Put $T_0=p^2-1$. By R294 (294.4)–(294.5) the two actual linear inertia characters are $\omega_2^{B_0}$ and $\omega_2^{pB_0}$, $B_0=1-D_0T_0/12$. The two characters of $A_1$ are $\omega_2,\omega_2^p$, with exponent $1$ referring to the same chosen tame parameter. The ratio prescribed by R21 has order dividing six. Since $D_0$ is even, comparison modulo $T_0/6$ pairs the two characters in the displayed order or its simultaneous reverse: $p-1<T_0/6$, so the opposite pairing is impossible. The quadratic projection $\nu^3$ thus restricts to $\omega_2^{-D_0T_0/4}$ or its $p$th power. It ramifies precisely when $D_0\equiv2\bmod4$, equivalently $v_p(m)$ is odd. Since $p\nmid V$, this proves $c=0$, including $p\mid m$. We have obtained
$$                            [u]=[3^b|m|V].                           \tag{6} $$

Take any $\ell\ne p$, $\ell\equiv5\bmod12$ with positive $v_\ell(m)$ prime to three. Let $r_\ell=0$ if $v_\ell(J)\equiv v_\ell(d^2)\bmod3$ and $r_\ell=1$ otherwise. Recall $d$ is the rational cubic-twist parameter in the actual fixed target $A_d$. The discriminant valuations modulo three, $2v_\ell(m)$ and $4v_\ell(d)$, give exactly the index $r_\ell$ in Freitas–Kraus Theorem 1. Formula (5) acquires the additional factor $(\ell/p)^{r_\ell}$ if $(\ell/p)=-1$. In (4) one now has $a=0$, and at $\ell$, $(3/\ell)=-1$ since $\ell\equiv5\bmod12$. The quadratic signs $\eta$ and $\operatorname{sgn}(m)$ are squares at $\ell$. Substituting (6), and using $V^2\equiv -\eta24^2 n\bmod\ell$, we obtain the single formula
$$       (\ell/p)^{r_\ell}=[-\eta n]_{4,p}\,[-\eta n]_{4,\ell}.       \tag{7} $$
All these quartic symbols are defined: the equality for $V^2$ proves this at $\ell$, and the two nonsquare discriminants in (3) prove it at $p$. This gives (1) when $\ell\equiv p\bmod24$ and $(\ell/p)=1$, and also determines the actual local direction at every such nonsquare prime. For example, if $n=1$ and $J>1728$, every inert $\ell\ge5$ dividing the cubefree part of $m$ is $5\bmod12$, since $V^2\equiv-24^2\bmod\ell$. Any such $\ell$ with $\ell\not\equiv p\bmod8$ must be a quadratic nonresidue modulo $p$ and must have $r_\ell=1$. At a nonresidue with $\ell\equiv p\bmod8$, one has $r_\ell=0$.

There is a useful local boundary on examples of this positive integral branch. On a good supersingular model over the tame extension at $2$ used above, $v_2(a_1)>0$ and all Weierstrass coefficients are integral. In the normalization $v_2(2)=1$, if $v_2(a_1)=1/3$ or $2/3$, then $c_4=(a_1^2+4a_2)^2-24(2a_4+a_1a_3)$ has valuation $4v_2(a_1)$. If $v_2(a_1)\ge1$, it has valuation at least four. Since the good discriminant is a unit, positive $v_2(J)$ must belong to $\{4,8\}\cup[12,\infty)$. In particular $J=1728(1+w^4)$ with $w$ odd, which has $v_2(J)=7$, is already locally excluded. It contributes no further application of (7).


### 5. A dyadic exclusion with no conductor bound in the positive integral branch

Suppose $J>1728$ is an integer. Every original example with $K=M$ and $p\equiv5\bmod12$ has $J=1728+48v^2$ with $v$ a positive odd integer. For $p\equiv17\bmod24$ it necessarily satisfies
$$                              (2/v)=1 .                              \tag{8} $$
In particular $v\equiv3,5\bmod8$ is excluded for every such $p$, with no bound on the prime factors of $J$ or $J-1728$.

For the shape, $X=3V^2$ by §1. When $V$ is odd, $J$ is a $2$-adic unit. The curve then has potentially good ordinary reduction, admits a good quadratic twist over $\mathbf Q_2$, and on this twist Frobenius has ordinary trace $1$ or $-1$. Indeed the geometric ordinary special fibre in characteristic two has automorphism group $\{\pm1\}$, so finite inertia acts by scalars and its quadratic character extends over the decomposition group (equivalently, use an ordinary model for the given unit $j$ and then its quadratic twists). This conflicts with the trace zero in the outer coset since $2$ is inert in $M$. For even $V$ its valuations $1,2,3,\ge4$ give $v_2(J)=2,4,7,6$, respectively. At $v_2(V)=3$, after extracting the common $2^6$ the remaining sum has valuation one. The end of §4 leaves only $V=4v$ with $v$ odd.

Let $k=(36+v^2)/v^2$. Using (6), an odd $2$-adic representative of the rational twisting class $u$ is $U=3^{b+1}(36+v^2)v$. The short equation with this representative has $(v_2c_4,v_2c_6,v_2\Delta)=(4,6,8)$, and is minimal since $v_2\Delta<12$. Its semistability defect is exactly three. Section 4 shows it divides three, and $12\nmid8$ rules out good reduction. Its nontrivial order-three inertia fixes exactly one line in the actual three-torsion: the reduction on $3$-torsion is nontrivial, since the kernel of $\operatorname{GL}_2(\mathbf Z_3)\to\operatorname{GL}_2(\mathbf F_3)$ is torsion-free, and a nontrivial unipotent fixes one line. Inertia acts trivially on the line. Frobenius acts by a sign. Consequently exactly one of this curve and its unramified quadratic twist by $5$ has a $\mathbf Q_2$-rational point of order three.

Apply Freitas–Kraus Theorem 2(B)(3) separately to $U$ and $5U$. The four accepted pairs $(\widetilde c_4\bmod32,\widetilde c_6\bmod16)$ are $(29,15),(5,3),(13,7),(21,11)$. They are computed by $\widetilde c_4=9kU^2$ and $\widetilde c_6=27kU^3$. Testing the odd classes modulo $32$ gives the following full table; the entries are constant on the displayed classes modulo $8$:

| $v\bmod8$ | $b$ | which curve has the $3$-point |
|---:|---:|---|
| $1$ | $1$ | unramified twist |
| $3$ | $0$ | unramified twist |
| $5$ | $1$ | original twisted curve $E_*^{(u)}$ |
| $7$ | $0$ | original twisted curve $E_*^{(u)}$ |

For the other choice of $b$ neither pair is on the accepted list. Thus $(-1)^b=-(-1/v)$. The index $t$ of Freitas–Kraus Theorem 1 at $2$ satisfies $(-1)^t=-(-2/v)$, since $A_d$ has its rational $3$-point. For $p\equiv17\bmod24$ one has $(2/p)=1$ and $(3/p)=-1$; the local multiplier is $(-1)^t$, while (4) gives $s_T=(-1)^b$ since $[-1]_{4,p}=1$. This proves (8). For $p\equiv5\bmod24$, the same comparison gives $(-1)^{r_2}=-(2/v)$. Here $r_2=0$ means $v_2(d^2)\equiv2\bmod3$, and $r_2=1$ means $v_2(d^2)\equiv0\bmod3$. Indeed the two possible target valuations come from defect three. If $v_2(d^2)\equiv1\bmod3$, the curve would be locally isomorphic to $y^2=x^3+16$, which has good reduction at two via $x=4x',y=8y'+4$. The remaining two valuations are distinguished by the equality modulo three of $8$ and $4+4v_2(d)$.

Here is the exact finite arithmetic for the table. Each residue computation uses positive integer representatives. The assertions check all $16$ input classes, both rational quadratic twists at two, and the unramified twist.
~~~javascript
const accepted = new Set(["29,15", "5,3", "13,7", "21,11"]);
for (let v = 1; v < 32; v += 2) {
  let inv = 1;
  while ((inv * v * v) % 32 !== 1) inv += 2;
  const k = (36 + v*v) * inv % 32;
  for (const b of [0, 1]) {
    const found = [1, 5].map(h => {
      const U = h * 3**(b+1) * (36+v*v) * v % 32;
      return accepted.has([9*k*U**2 % 32, 27*k*U**3 % 16].join(","));
    });
    const expected = b !== Number(v%4 === 1) ? [false, false]
      : [v%8 >= 5, v%8 <= 3];
    if (String(expected) !== String(found)) throw Error([v,b,found].join(";"));
  }
}
~~~

## IV. The ordinary Frobenius direction at split numerator primes

Source: [complete reviewed note](../notes/2026-12-07-the-ordinary-frobenius-orientation-in-the-original-cubic-conductor.md).

Let $p>37$ have original Cartan field $M=\mathbf Q(\sqrt{-3})$, and write $J=a u^3\in\mathbf Z$ with $a>0$ cubefree, $(a,6p)=1$. For each $q\mid a$ with $q\equiv1\bmod3$ choose a generator $\pi_q$ of either prime of $M$ above $q$. Call the following congruence the exceptional possibility for a reversal of the local cubic characters:
$$ (\pi_q/\bar\pi_q)^{12}=1\quad\text{in }(\mathcal O_M/p)^\times .\tag{1} $$
The definition is unchanged on conjugating or multiplying the generator by a sixth root of unity. Among the $p+1$ possible directions in $(\mathcal O_M/p)^\times/\mathbf F_p^\times$, at most twelve satisfy (1). Each prime satisfying (1) has $q\ge p/2$. Indeed $(\pi_q/\bar\pi_q)^2$ then equals some $u\in\mu_6$ modulo $p$; the reduction of the geometric $\mu_6$ gives all these roots. The algebraic integer $\pi_q^2-u\bar\pi_q^2$ belongs to $p\mathcal O_M$, is nonzero by the distinct prime ideals, and has complex absolute value at most $2q$.

### 1. The actual local labelling at an ordinary contact

Use the fixed $T,\kappa,A_b:y^2=x^3+b^2$ from the [inert-place proof](../notes/2026-12-07-cancelling-an-unbounded-inert-cubic-conductor-in-one-original-neighbour-direction.md), initially for any $p\equiv2\bmod3$. At $q\mid a$ split in $M$, put $k=J/(J-1728)$ and $B=-2k$. The canonical $E_*:y^2=x^3-3kx-2k$ has a specific $G_{\mathbf Q_q}$-equivariant prime-to-$q$ torsion identification with $A_B:y^2=x^3+B$. In both models scale $x$ and $y$ by the square and cube of one sixth root of $B$. In the good coordinates the constant is one, and the first model has $x$ coefficient $-3k/B^{2/3}$ of strictly positive valuation $v_q(J)/3$. The special models coincide with $y^2=x^3+1$ over their common residue field. The transformations of the reductions under each Galois element are identical, using the same factors $g(B^{1/6})/B^{1/6}$ on the two sides. Étale specialization of the prime-to-$q$ torsion and preservation of the Weil pairing give the asserted marking $\Phi:E_*[p]\to A_B[p]$. Both elliptic twists $A_B$ and $A_b$ can now be marked in the common CM algebra using their geometric sextic-twist isomorphisms to $A_1$; changing such a choice by a root of unity changes neither the common algebra nor its orientation. Their local linear characters are $\psi_1\theta_B$ and $\psi_1\theta_{b^2}$ in this same CM embedding, where the two $\theta$ take values in $\mu_6$. Splitting of $q$ puts the entire decomposition group inside $G_M$.

The linear map $T\Phi^{-1}$ conjugates $m_{\psi_1\theta_B}$ to $m_{\kappa\psi_1\theta_{b^2}}$ locally. Since $3\nmid v_q(B)$, choose an inertia element producing a primitive order-three scalar, after squaring if necessary. It generates the whole nonsplit quadratic Cartan algebra over $\mathbf F_p$; therefore this conjugating map lies in its normalizer. If it were semilinear with the nonidentity automorphism, a Frobenius lift $g$ would give
$$
 (\psi_1(g)\theta_B(g))^p
      =\kappa(g)\,\psi_1(g)\,\theta_{b^2}(g).
$$
Hence $\psi_1(g)^{p-1}\in\mu_{12}$, which implies (1) because $\psi_1(g)$ is the reduction of a generator above $q$ with either global CM orientation. Outside (1) the map is consequently CM-linear. On cubic inertia its two characters must agree, since $\kappa$ has order dividing four. The tame Kummer inertia of the two sextic twists gives
$$ v_q(b^2)\equiv v_q(B)=v_q(J)\equiv v_q(a)\pmod3 .\tag{2} $$
The same congruence (2), with the same rational $b$ and sign, was proved for inert $p$-nonresidues when $p\equiv23\bmod24$. The present argument for split $q$ works for every $p\equiv2\bmod3$; it does not require that the prime $q$ be small or that the ordinary Frobenius have any specified size. At $p\equiv5\bmod12$ the order of the original discrepancy divides six, so $\kappa$ has order at most two and the exceptional reversal actually requires $\pi_q/\bar\pi_q\in\mu_6$ modulo $p$, implying $q\ge p^2/4$ by the same nonzero-integer argument without squaring $\pi_q$.

### 2. Reduction of the conductor in the original central-value test

Assume the local conditions (1) of the [inert-place proof](../notes/2026-12-07-cancelling-an-unbounded-inert-cubic-conductor-in-one-original-neighbour-direction.md): $a\equiv\pm4\bmod9$, $v_3J\ge6$, $t_2=\sqrt[3]J\equiv20\bmod32$. Put
$$ R_{\rm rev}=\prod_{\substack{q\mid a,\ q\equiv1\ (3)\\
                (\pi_q/\bar\pi_q)^{12}=1\bmod p}}q. $$
Each of the following branches forces $p$ bounded by a constant depending only on $\varepsilon>0$ if $R_{\rm rev}\le p^{1-\varepsilon}$:
* $p\equiv23\bmod24$ and every inert $q\mid a$ is a quadratic nonresidue modulo $p$.
* $p\equiv11\bmod12$ and all $q\mid a$ split in $M$.

Indeed all split $q$ outside (1) obey (2), as do all the inert factors in the first branch. By the one globally oriented comparison of linear and projective markings in §2 of the inert-place proof, one sign $i\in\{-1,1\}$ makes $v_q(a m^i)=0\bmod3$ at **all** these places. The actual finite cubic conductor outside $6p$ is therefore supported on a divisor of $R_{\rm rev}$. There are only split primes remaining, giving $S_i=+1$. The root calculation at $2$ and $3$, the primitive-orbit average with the Euler factors of the product character and the nonvanishing contradiction at $F_1$ or $F_5,F_{11},F_{17}$ are exactly those of §3 of that proof. In the entirely split branch these uses do not require $p\equiv23\bmod24$; their geometric and analytic scope is all $p\equiv11\bmod12$ by R2034 and R2036. None of the cancelled places become missing Euler factors. As $q\ge p/2$ in (1), for sufficiently large $p$ the hypothesis $R_{\rm rev}\le p^{1-\varepsilon}$ simply requires that there be no such reversal candidate.

For example under the other indicated assumptions, any number of distinct split factors $q<p/2$ costs no conductor, even when their product exceeds every fixed power of $p$. There are also genuine unbounded-input families for each sufficiently large $p$ in the indicated progressions. For split primes of arbitrary size with $q\equiv4\bmod9$ or $1\bmod9$ and (1) false, choose a principal generator in prescribed unit classes modulo $9p$ of $\mathcal O_M$. Modulo $9$ choose $2$ or $1$ to give the desired norm modulo nine. Modulo $p$ choose a residue of projective order greater than twelve (this is possible because $p+1>38$). Chebotarev, or the prime ideal theorem in ray classes, gives infinitely many degree-one prime ideals in each prescribed ray class; their generators can be chosen with the stipulated residues. Multiplying one prime of norm $4\bmod9$ by any number of further distinct primes of norm $1\bmod9$ gives a positive cubefree $a\equiv4\bmod9$. In the first branch one may instead use an arbitrary number of inert nonresidues as well, selecting their residues modulo $9$ by CRT. For instance one inert $q\equiv5\bmod9$ and the rest $8\bmod9$ have combined residue $\pm4\bmod9$. The integer $u$ can satisfy the two- and three-adic conditions by CRT. All selected numerator factors can be made greater than any prescribed bound relative to $p$, not just one at a time. These are integral noncube rational inputs to the exclusion, with no assertion about other Cartan fields.

## V. Cancellation at all the inert numerator primes in one direction

Source: [complete reviewed note](../notes/2026-12-07-cancelling-an-unbounded-inert-cubic-conductor-in-one-original-neighbour-direction.md).

Fix $\varepsilon>0$. Let $p>37$, $p\equiv23\bmod24$, and suppose a non-CM rational elliptic curve has exceptional prime $p$ with actual Cartan field $M=\mathbf Q(\sqrt{-3})$. Suppose its integral invariant is $J=a u^3$, with $a>0$ cubefree and $(a,6p)=1$. Assume
$$
 a\equiv\pm4\bmod9,\qquad v_3(J)\ge6,\qquad
 t_2=\sqrt[3]{J}\in\mathbf Z_2,\quad t_2\equiv20\bmod32 .
 \tag{1}
$$
Assume every $q\mid a$ inert in $M$ is a quadratic nonresidue modulo $p$. Put
$$ R_{\rm sp}=\prod_{\substack{q\mid a\\ q\equiv1\bmod3}}q. $$
Then $R_{\rm sp}\le p^{1-\varepsilon}$ is impossible for all sufficiently large $p$, with threshold depending only on $\varepsilon$. The inert product, $a$, $u$ and $J-1728$ have no size restrictions. For $R_{\rm sp}=1$ this gives an absolute threshold, by fixing $\varepsilon=1/2$. In particular $a$ may be a single arbitrarily large prime $q\equiv5\bmod9$ with $(q/p)=-1$ and then $R_{\rm sp}=1$.

### 1. The same linear marking at $p$ and all inert cubic places

Take the model $E_*$ with $k=J/(J-1728)$ and equation $y^2=x^3-3kx-2k$, and the actual rational cubic twist $A_b:y^2=x^3+b^2$ of $A_1$. As in §1 of the [simultaneous marking argument](../notes/2026-12-07-a-simultaneous-symplectic-restriction-on-the-actual-eisenstein-numerator.md), R21 and finite-field Hilbert 90 give one $\mathbf F_p$-linear marking $T$ such that
$$
 T\rho_{E_*}(g) T^{-1}=m_{\kappa(g)}\rho_{A_b}(g),\qquad
 \kappa|_{G_M}=\nu_4,\quad \kappa(c_\infty)=1,\quad
 \psi_{A_b}=\psi_1\nu_3,\quad \lambda_{\rm lin}=\psi_1\nu_3\nu_4 .
$$
The quartic discrepancy takes values in $\mu_4$; an element outside $G_M$ acts on it by inversion. $T$ has a fixed Legendre square class of Weil multiplier. For $p\equiv23\bmod24$, any correction $m_x$ with $x^{p-1}\in\mu_4$ has square determinant, since $(N x/p)=(x^{p-1})^{(p+1)/2}=1$.

This common sign is positive. Use $L=\mathbf Q_p(p^{1/12})$ as in §2 of the [local multiplier comparison](../notes/2026-12-07-fixing-the-eisenstein-symplectic-multiplier-at-the-residual-prime.md). The two curves acquire good supersingular reduction over $L$, with the same original residue field $\mathbf F_p$. The relative character $\kappa$ is trivial on $I_L$: it is tame of exponent at most four on $I_p$. A degree-one Frobenius $g$ acts by inversion and satisfies $\kappa(g^2)=1$, so multiplication by an $x$ with $x^{p-1}=\kappa(g)$ makes $T$ an actual isomorphism of $G_L$-modules. (Here and below inverting $x$ with the opposite marking convention has identical determinant sign.) Raynaud full faithfulness, $12<p-1$, gives an isomorphism of the special $p$-kernels preserving the same Weil multiplier. For a supersingular elliptic curve over $\mathbf F_p$ every automorphism of this finite group scheme has square multiplier: on its two-dimensional Dieudonné module, Frobenius is a nonzero rank-one nilpotent $\mathbf F_p$-linear operator, so matrices commuting with it have square determinant. Compare with any separable $\mathbf F_p$-isogeny between the two supersingular fibres, which exists since their Frobenius polynomials are both $X^2+p$. For each odd prime $s$ dividing its degree to an odd power, removing scalar $[s]$ factors leaves an $\mathbf F_p$-rational $s$-line, forcing $(-p/s)=(s/p)=1$. Also $(2/p)=1$. Its degree, prime to $p$ by supersingularity and separability, is consequently square modulo $p$. This proves the sign claim. The two special-fibre facts are also Freitas–Mocanu, Proposition 8.5 and Lemma 8.12 ([primary paper](https://arxiv.org/pdf/2509.04294)).

At each $q\mid a$ inert in $M$, the original inertia has order three or six. The reference $A_b$ has order three there; its cubic inertia is the cubic projection of $\lambda_{\rm lin}$ and the base $A_1$ has good reduction. Twist $E_*$ locally by a quadratic character clearing the possible scalar quadratic inertia of $\kappa$. As in §3 of the first linked note, the adjusted relative cocycle then kills $G_{\mathbf Q_q}\cap G_M$: it is unramified and trivial on the square of the outer Frobenius. A correction $m_x$ with $x^{p-1}\in\mu_4$ therefore gives an actual local isomorphism of the two defect-three torsion modules. This has sign $+1$, the same sign just computed from $T$ at $p$. By Freitas–Kraus, Theorem 1(i), this sign is $(q/p)^r(3/p)^t$, where $r=0$ exactly for equal discriminant valuations modulo three. Here $(3/p)=+1$ and $(q/p)=-1$. Thus $r=0$. A quadratic twist does not change the discriminant valuation modulo three, and at these $q$ the two valuations are $2v_q(J)$ and $4v_q(b)$. Hence, simultaneously at every such prime,
$$
                        v_q(b^2)\equiv v_q(a)\pmod3. \tag{2}
$$
[Freitas–Kraus, Memoirs AMS 277 (2022), no. 1361, §4.1](https://arxiv.org/pdf/1607.01218).

### 2. One common oriented cubic factor loses the entire inert support

Use the genuine label and one fixed CM embedding of R2034/36, so
$$
 \lambda_{\rm proj}=\delta\eta\,\kappa_m\xi,\quad
 \kappa_m=\psi_{m^{-2}}/\psi_1,\qquad
 \operatorname{cond}(\xi)\mid(2p).
$$
Here $\delta=\chi_{J-1728}|_M$, $\eta=\chi_d|_M$, $d=-1$ by (1). The displayed factorization uses only local markings and $h_M=1$; it has no upper bound on $a$. In those earlier proofs an upper bound was used to ensure $q\mid a$ is not a denominator prime. Integrality of the present $J$ guarantees this directly. Put $N=p+1$. Since $3\mid v_pJ$, the $p$-component of the actual ring-class character $\chi$ in $\delta\lambda_{\rm proj}^{3}=\eta\chi$ has exact order $N/3$ (R2029, original rotation formula (2), using R294.1, equations (294.5)–(294.7)). In R2034 §2 the chosen local lift satisfies $\xi_p^3=\chi_p$ and has exact order $N$: among the three lifts of its exponent modulo $N/3$ one chooses an exponent coprime to $N$. This is the order used in the coefficient orbit. It concerns the character on the full local torus. At a $1728$ fibre, fixing the square-root marking can cut inertia by two. The odd-slot calculation there uses the extensions from this subgroup as in R2027 and R2034.

At each $q\mid a$, $q\ge5$, the two quadratic characters are trivial on cubic inertia and $\xi$ is unramified. In fact $\delta$ is unramified there, since $J-1728$ is a unit. The restriction of $\kappa_m$ is the cubic inertia of $\lambda_{\rm proj}$. To see the importance of using the same orientation, the passage from the fixed linear $\mathbf F_{p^2}$ marking to **one** faithful character of its projective Cartan is $v\mapsto\operatorname{Teich}(v^{(p-1)h})$ for a single $h$ coprime to $p+1$. The possible interchange of physical CM embeddings replaces this by its conjugate, again globally. Thus on all cubic inertia groups the ratio between its exponent and that of $\nu_3$ in the chosen CM convention is the **same** $+1$ or $-1$; $p-1$ is prime to three. Equivalently, at all these places the tame Kummer classes from $m^{-2}$ and $b^2$ are the same up to a single common inversion. This assertion follows directly by comparing the two geometric cubic twist cocycles, which are powers of the same $G_M$ character on this set. The tame Kummer inertia at a prime of $M$ above $q\ne3$ detects the exponent of a rational radicand modulo three; using either prime at a split place conjugates both sides. Therefore (2) implies that **one** $i\in\{-1,+1\}$ satisfies
$$             v_q(a m^i)=0\bmod3\qquad
                  \text{for every inert } q\mid a. \tag{3}
$$
There is no need to choose that sign explicitly. At $q\nmid6pa$ the integral $J$ has $3\mid v_q(J)$, so the tame defect has no cubic part and no new cubic conductor appears in $m$. Consequently the prime-to-$6p$ conductor of the surviving finite cubic twist is supported on a divisor of $R_{\rm sp}$. There is no Euler factor to remove at any large inert $q$ in (3): one is evaluating the $L$-function of the product character after the two cubic factors have cancelled on inertia. An unramified value at $q$ is simply part of that character.

### 3. Fixed local signs and the original nonzero packet

Since $a$ is odd, $J$ is a cube in $\mathbf Q_2$ and the finite cubic angle of the original rotation at $2$ has no cubic inertia: the three partition roots of the $3$-marking are defined over $M_2$, whereas a geometric automorphism of order three remains nontrivial on projectivized $3$-torsion ($\deg(\zeta_3-1)=3<9$). Thus $\kappa_m\xi$ has no cubic part there. This is the cancellation with the genuine $\tau_2$ of R2034 §2/R2036 A§1. For both odd indices $i=\pm1$ in (1) of R2036 the actual binary root number is $-1$, and $d=-1$ from $t_2=20\bmod32$.

At $3$ write $k=J/(J-1728)$ as above. The hypothesis $v_3J\ge6$ gives $v_3(k)\ge3$. The root $y=\sqrt{1-k}$ close to $1$ is in $\mathbf Q_3$. The Cardano class producing the two-torsion over $M_3$ is
$$ k(1+y)\sim_3 -2J/1728\sim_3-2a, $$
since $J/1728$ has valuation at least three, $1+9\mathbf Z_3$ consists of cubes, and $1728=12^3$. To check the two-torsion assertion without a field convention, take $z^3=k(1+y)$; the three roots of $x^3-3kx-2k$ are $\zeta_3^j z+\zeta_3^{-j}k/z$. Under (1), $-2a\equiv\pm1\bmod9$, and so $E_*[2]$ is rational over $M_3$. Any actual geometric inertia of order three would act nontrivially on these two-torsion points, since $\deg(\zeta_3-1)=3$ is odd. Therefore the original $p$ rotation and $\kappa_m$ have no cubic inertia there. The anticyclotomic unramified cubic character at the ramified quadratic $M_3/\mathbf Q_3$ is trivial. Hence $m$ is a cube in $M_3$ and in $\mathbf Q_3$ (the restriction of rational classes modulo cubes across a quadratic extension is injective). The ternary cubic classes $a m^{\pm1}$ are both $\pm4\bmod9$ up to cubes. The true ternary factor in the odd row is $w_3(-d^3(am^i)^4)=w_3((am^i)^4)=+1$, by the Mordell table of R2029 and R2036. The infinity, local-$p$ and binary signs in R2036 now give the odd global sign $O_i=+1$ for the index of (3), as every remaining $q$ is split in $M$.

For this one actual index the heat kernel length on each required primitive $M$-coefficient orbit is $O(pR_{\rm sp})$, and its lower bound is a fixed positive constant times $p$; the factors at $2,3$ range over the previously bounded types. All the hypotheses in the first-moment proof of R2034 §3 hold with the actual prime-to-$6p$ conductor radical $R'\mid R_{\rm sp}$, including the scalar main term and the allowed removal of Euler factors precisely at $q\mid R'$. All finite angle phases are those of the product $\psi_{a^{-2}}\kappa_m^{-r}$ with the $p$-only lift; the character on rational principal idèles is unchanged, and $a$ and $m$ are not estimated separately. The class order, primitive orbit and ray multiplicity bounds depend on the fixed slot $r$, not the cancelled conductors. Thus $R_{\rm sp}\le p^{1-\varepsilon}$ suffices for central nonvanishing on the required single CM orbit. If $i=-1$ this gives $F_1=0$ and contradicts the first neighbour coefficient; if $i=1$, it gives $F_5=F_{11}=F_{17}=0$, excluded for each genuine non-CM source by R2034 §4. This closes the stated alternative.

For each fixed $p$ in the indicated progression, the single-prime examples $a=q$ can be arbitrarily large by Dirichlet: impose $q\equiv5\bmod9$ and a nonresidue class modulo $p$. The congruence on $t_2$ can always be met by choosing $u$ modulo $32$ since every odd $2$-adic unit is a cube; $u$ can simultaneously be a multiple of $9$. These give unbounded integral noncube invariants satisfying (1) with no restriction on $q$ relative to $p$. This last existence statement concerns the rational inputs of the exclusion test and does not assert an exception in any Cartan field. The result uses no scan of residual primes.

## VI. The cubic class at three and the fixed ordinary prime seven

Source: [complete reviewed note](../notes/2026-12-07-the-triadic-cubic-twist-obstruction-with-one-fixed-ordinary-prime.md).

Let $M=\mathbf Q(\sqrt{-3})$. Let $a=7c$ be a positive cubefree integer with $(c,42)=1$, all of whose prime divisors other than $7$ are congruent to $1$ or $-1$ modulo $9$. For any $u\in\mathbf Q^\times$ put $J=a u^3$. Assume
$$
                 [J-1728]_{\mathbf Q_3}=[3]_{\mathbf Q_3}
                    \quad\text{in }\mathbf Q_3^\times/\mathbf Q_3^{\times2}.        \tag{1}
$$
Then no non-CM rational elliptic curve with invariant $J$ can have an exceptional prime $p>37$, $p\equiv11\bmod12$, with actual Cartan field $M$. There is no bound on $c$, on its number of prime divisors, on the positive or negative valuations of $u$, or on the numerator of $J-1728$. The denominator of $J$ may be nonsquare. The argument also permits $p\mid c$. Its one fixed ordinary place is $7$.

### One global cubic class

Suppose such a curve exists. Use its model $E_*:y^2=x^3-3kx-2k$, $k=J/(J-1728)$. A quadratic twist does not change its projective representation. By R21 and the simultaneous marking, the linear character on $G_M$ has the form $\lambda_{\rm lin}=\psi_1\nu_3\nu_4$, where $\psi_1$ is the residual character of $A_1:y^2=x^3+1$ in the chosen CM embedding, and $\nu_i$ have orders dividing $i$. There is a single rational cubic twist $A_b:y^2=x^3+b^2$, $b\in\mathbf Q^\times$, such that $\psi_{A_b}/\psi_1=\nu_3$. Put $\gamma=[b^2]$ in $\mathbf Q^\times/\mathbf Q^{\times3}$. In this expression the two choices of CM embedding conjugate both of the characters. The same rational radicand $b^2$ is used at every place. Globally the marked $p$-representations of $E_*$ and $A_b$ differ by a cocycle with values in $\mu_4$ after the choice of the common linear coordinate. [Simultaneous marking, §1](../notes/2026-12-07-a-simultaneous-symplectic-restriction-on-the-actual-eisenstein-numerator.md).

**The dyadic exponent.** Since $a$ is odd, $J$ is a cube in $\mathbf Q_2$: its valuation is divisible by three and cubing is bijective on $2$-adic units. The projective $3$-division representation acts on the three partitions of four lines through the splitting field of $Z^3-J$ (R1320). Over $M_2$ this action is trivial; its kernel on the four lines is the Klein four group. A nontrivial geometric inertia element of order three could not have projective image of order dividing two here: an order-three automorphism $v$ of the good geometric fibre satisfies $\deg(v-1)=3<9$ and cannot kill all $3$-torsion after subtracting the identity. If it acted as $-1$ on these points its order would not divide three. Thus $E_*$ has no cubic inertia at $2$. It is potentially good by R2 (any denominator prime is $\pm1\bmod p$). The unramified quadratic $M_2$ contains inertia, and the quartic relative cocycle cannot change its cubic part. The finite inertia of $A_b$ has order prime to three: any cubic factor would be visible faithfully on its $p$-torsion. In the strictly unramified base $A_b$ therefore acquires good reduction at ramification index prime to three. The discriminant scaling law implies $3\mid v_2(-432b^4)=4+4v_2 b$. Hence
$$                         v_2\gamma=1\bmod3 .                         \tag{2}
$$
This argument applies to both of the actual $2$-adic cube-root classes $0,20\bmod32$. It only uses the cube condition. The base $A_1$ itself need not have trivial cubic inertia at two.

**The triadic class.** The sign of the action on the three nonzero $2$-torsion points is $[J-1728]$. By (1), its restriction to $G_{M_3}$ is the nontrivial unramified sign: $\mathbf Q_3(\sqrt3)M_3=M_3(\sqrt{-1})$. A degree-one Frobenius over $M_3$ therefore acts as a transposition. If the finite geometric inertia of $E_*$ contained a subgroup of order three, that subgroup would lie over $M_3$ since $[M_3:\mathbf Q_3]=2$. It would act by a nontrivial $3$-cycle on the $2$-torsion ($\deg(v-1)=3$). The action of Frobenius centralizes the full finite inertia over $M_3$: it does so on $E_*[p]$ because $G_{M_3}\subset G_M$, and the finite inertia action is faithful after reduction modulo $p>37$. To pass to $E_*[2]$, use the common finite inertia quotient on the good geometric fibre; the same Frobenius conjugation on inertia acts on every prime-to-three Tate module. The centralizer of a $3$-cycle contains no transposition. This proves that there is no cubic inertia at three. For $A_1$ this also follows from the fact that its three $2$-torsion abscissas all belong to $M$. Consequently the cubic character $\nu_3$ is unramified on $G_{M_3}$. The nontrivial automorphism of the ramified quadratic $M_3/\mathbf Q_3$ acts trivially on the unramified Frobenius quotient and by inversion on this character. It is thus trivial, and cubic Kummer theory over $M_3$ gives
$$                         \gamma=1\quad\text{in }\mathbf Q_3^\times/
                                \mathbf Q_3^{\times3}.                 \tag{3}
$$
Here restriction from $\mathbf Q_3$ to its quadratic extension is injective on cubic classes. This is an equality of local classes including the unit part. [R2036, part A, §4 and part B](../results/R2036-six-original-cm-directions-and-the-triadic-cardano-remainder.md).

**The residual place.** If $p\nmid a$, R2 gives $J\in\mathbf Z_p$ and $3\mid v_pJ$ even if $p\mid u$. Let $d=v_p\Delta_{\min}(E_*)$; then $3\mid d$ since $v_pJ=3v_p(c_4)-d$. With $T=p^2-1$, the two inertia characters are $\omega_2^{B},\omega_2^{pB}$ for $B=1-dT/12$. The base $A_1$ is good supersingular with corresponding characters $\omega_2,\omega_2^p$. Matching the same embeddings gives relative characters of order dividing four. Matching opposite embeddings cannot give an order dividing twelve: it would imply $\omega_2^{p-1}$ has order dividing twelve, whereas its order is $p+1$. Therefore $\nu_3$ is trivial on inertia and $3\mid v_p\gamma$. If $p\mid a$, then it divides $c$; its class as a rational number is already trivial in $\mathbf Q_3^\times/\mathbf Q_3^{\times3}$ by $p\equiv\pm1\bmod9$. No claim about its $p$-adic inertia is required in this case. [R294, (294.5)](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md).

### The direction at seven

The prime $7$ cannot be a denominator prime since $7\not\equiv\pm1\bmod p$. Hence $v_7J>0$ and $v_7J=1\bmod3$. It splits in $M$. The ordinary orientation comparison at a split cubic numerator prime $q$ shows that if 
$$                  (\pi_q/\bar\pi_q)^{12}\not\equiv1\bmod p ,          \tag{4}
$$
then $v_q\gamma=v_qJ\bmod3$. In that comparison one uses the same global $T$ and the prime-to-$q$ good-model comparison $E_*[p]\simeq A_{-2k}[p]$; equality of their original $j$-invariants is not required. Their common reduction gives the comparison, and its descent compares the linear CM character or its conjugate at Frobenius. A reversal forces failure of (4) since the remaining scalar factors have orders dividing twelve. Multiplying $\pi_q$ by an Eisenstein unit does not affect (4). [Ordinary orientation, §§1–2](../notes/2026-12-07-the-ordinary-frobenius-orientation-in-the-original-cubic-conductor.md).

Use $\pi_7=2+\sqrt{-3}$, of norm $7$. The exact identity
$$             (2+\sqrt{-3})^{12}=-76751+51480\sqrt{-3},\qquad
                       51480=2^3 3^2\cdot5\cdot11\cdot13
$$
follows by multiplying in $\mathbf Z[\sqrt{-3}]$. Thus (4) holds at every inert $p>37$, and $v_7\gamma=1\bmod3$. This computation is independent of $p$.

For any $q\ge5$ other than $7,p$ and not dividing $c$, if $J$ is integral at $q$, the tame potential-good inertia has no cubic part since $3\mid v_qJ$ and $v_q\Delta_{\min}=3v_qc_4-v_qJ$. At a denominator prime, Tate inertia on the residual representation is scalar up to a possible unipotent of order $p$. The original normalizer has order prime to $p$, excluding that unipotent. In both cases $\nu_3$ has no inertia, as $A_1$ has good reduction there. Therefore $v_q\gamma=0\bmod3$. All the remaining primes divide $c$ and are already rational cubes in $\mathbf Q_3$ because $q\equiv\pm1\bmod9$. Signs are cubes. Combining (2), (3), the $p$-comparison, and the exponent at $7$ now requires $14\in\mathbf Q_3^{\times3}$. This is impossible: $14\equiv5\bmod9$, whereas cubes of $3$-adic units are $\pm1\bmod9$.

More generally, when $a$ is odd and prime to $3p$, $3$-adic condition (1) holds, and all $q\ge5$ with $q\mid a$ are numerator primes, the same proof gives a test without the fixed prime $7$. Collect the $q$ where $v_q\gamma=v_q a$ is proved by either the split orientation criterion (4) or the symplectic test for $p\equiv23\bmod24$ and $(q/p)=-1$ at inert $q$. If each of the other prime divisors of $a$ is a local cube at three, then $2a$ must be a cube in $\mathbf Q_3$. In this statement one may ignore any $q$ with $q\equiv\pm1\bmod9$ throughout. The classes at three detect a numerator orientation obstruction even when the product of such ignored primes is arbitrarily large. The result uses no central nonvanishing hypothesis.

### Rational inputs and local markings

For every allowed $c$, $54000/a$ is a cube in $\mathbf Q_3$: its valuation is three, its unit is $2000/a$, and $a\equiv\pm2\bmod9$. We can choose $u$ arbitrarily close to a cube root and realize (1), since $54000-1728=3\cdot132^2$. The value $54000$ is the CM invariant of the order of discriminant $-12$ in $M$: equivalently, the rational $2$-isogeny from $y^2=x^3+1$ at $(-1,0)$, in the coordinate translating that point to the origin, has target invariant $54000$. Thus the condition at three can be realized inside an open set on which the entire $p$-torsion marking equals that of a genuine CM curve with CM field $M$, up to a common rational quadratic twist when passing to the canonical $E_*$ model. Such a twist does not affect the normalizer quotient.

At $2$ choose $u$ arbitrarily close to a sufficiently highly divisible square $t^2$. With $u=t^2$, replacing $x,y$ by $t^2 x',t^3 y'$ gives coefficients $-3k/t^4,-2k/t^6$ tending to $0,a/864$. For a fixed $p\nmid a$ one may do the same at $p$. Both limiting curves are nonsingular with $j=0$, and their CM is defined over $M$. Local constancy of the finite étale scheme of $p$-torsion markings in characteristic zero yields the asserted local compatibility. Weak approximation realizes the finitely many open conditions on $u$ together, and infinitely many integral choices with unbounded $J$ exist. For example one can let $c$ run over arbitrary products of primes $1\bmod9$ (hence split in $M$ and distinct from every $p\equiv11\bmod12$). Condition (1) and the two specified local models are genuine arithmetic inputs; eventual nonexistence is the global obstruction just proved. No sufficiency of individual local checks for an exceptional curve is used.

## VII. The fixed ordinary prime thirteen and an all-primes family

Source: [complete reviewed note](../notes/2026-12-07-the-ordinary-thirteen-obstruction-without-split-gaussian-contacts.md).

Let $M=\mathbf Q(\sqrt{-3})$. Fix the Gaussian integer $\alpha=81+106i$ of norm $13\cdot37^2$. For integers $x,y$ set
$$ A+iB=\alpha(x+iy)^3,\qquad J=1728\{1+(A/B)^2\}.                 \tag{1} $$
Take $x,y$ coprime, $AB\ne0$. Impose $v_2(A)=0,\ v_2(B)=1$, $v_3(A)=4,\ v_3(B)=0$, and at $13,37$ take $(x,y)\equiv(1,0)$ modulo the respective prime. These are nonempty local open conditions. In particular $(1,0)$ satisfies them. Each non-CM elliptic curve over $\mathbf Q$ of invariant (1) has surjective representation at **every prime $p>37$**. These conclusions impose no size bound on the denominator, the rational cube class of $J$, or its prime support.

For any designated $p>37$, $p\equiv5\bmod12$, there are infinitely many nonintegral invariants in the family for which every residual representation at a prime $r>37$ is surjective. One specified denominator prime eliminates all candidates except $r=p$ by its exact valuation, while its actual local Tate representation at $p$ is projectively trivial. These inputs can be chosen to have **no odd prime $s\equiv1\bmod4$ at which $v_s(J-1728)>0$**, and to satisfy the indicated local normalizer conditions at $2,3,p$. In particular the positive-contact split Gaussian test in R2051 has no place to evaluate on these inputs.

### The global cubic class

Suppose the original exceptional Cartan field is $M$ and $p>37$; then $p$ is inert in $M$ (R15). Use the cubic projection of the marked linear comparison of R21, on the canonical model $E_*:Y^2=X^3-3kX-2k$, $k=J/(J-1728)$. Let $\gamma=[b^2]\in\mathbf Q^\times/\mathbf Q^{\times3}$ be the rational cubic-twist parameter of its fixed comparator $A_b:Y^2=X^3+b^2$. Their relative linear cocycle has values in $\mu_4$. At $3$, $[J-1728]_{\mathbf Q_3}=[3]$, so $\gamma$ is a cube in $\mathbf Q_3$. Indeed a degree-one Frobenius over the ramified $M_3$ acts on $E_*[2]$ as a transposition and centralizes the true finite inertia on $E_*[p]$. No cubic inertia survives, since it would act faithfully on $E_*[2]$. The base $A_1[2]$ splits over $M$. The cubic relative character is unramified at $M_3$ and anticyclotomic, so it is trivial there. [Triadic cubic-twist argument, §1](../notes/2026-12-07-the-triadic-cubic-twist-obstruction-with-one-fixed-ordinary-prime.md).

Here $v_2J=4$. The original good-reduction index over the maximal unramified extension is divisible by three, by $12\mid e v_2\Delta_{\min}$ and $v_2\Delta_{\min}=3v_2c_4-4$. Its geometric cubic inertia is visible on $E_*[p]$, and persists on $A_b[p]$ under the quartic comparison. If $v_2\gamma=1\bmod3$, then $v_2 b=2\bmod3$, so $b/4$ is a cube in $\mathbf Q_2$ (cubing is bijective on odd units). But $A_b$ would then be isomorphic over $\mathbf Q_2$ to $Y^2=X^3+16$, which has good reduction by the substitution $X=4X',\,Y=8Y'+4$ giving $Y'^2+Y'=X'^3$. We have proved
$$                             v_2\gamma\in\{0,2\}\pmod3 .             \tag{2} $$

The identity
$$              J=\frac{1728\cdot13\cdot37^2(x^2+y^2)^3}{B^2}          \tag{3} $$
gives $v_{13}J=1$, $v_{37}J=2$. Any $q\ge5$ outside $\{13,37\}$ with positive valuation has $3\mid v_qJ$. In fact no such $q$ divides both $B$ and $x^2+y^2$: otherwise (3)'s norm identity would imply $q\mid A$, and $\mathbf F_q[i]$ is reduced, $\alpha$ a unit there, so $(x+iy)^3=0$ would imply $q\mid x,y$. At a denominator prime $q\ne p$, Tate inertia modulo $p$ is scalar (up to a unipotent excluded by the order of the normalizer). Thus $v_q\gamma=0\bmod3$ away from $2,3,13,37,p$: at good-integral $J$ this follows from the tame potential-good inertia formula and $3\mid v_qJ$. At $p$, $J$ must be integral and $p\notin\{13,37\}$. Hence $3\mid v_pJ$, including $v_pJ=0$, so $3\mid v_p\gamma$ by the linear R294 comparison in the preceding linked note. The argument works for $p\equiv5\bmod12$ as well: the matching embeddings for $\omega_2^{1-d(p^2-1)/12}$ and $\omega_2$ differ by a character of order dividing four when $3\mid d=v_p\Delta_{\min}$; opposite embeddings would require $p+1\mid12$.

At $13$, which splits in $M$, take $\pi=1+2\sqrt{-3}$. The actual ordinary comparison identifies $v_{13}\gamma=v_{13}J\bmod3$ unless $(\pi/\bar\pi)^{12}=1\bmod p$. But
$$ \pi^{12}=-4698791+637560\sqrt{-3},\qquad 637560=2^3 3^2\cdot5\cdot7\cdot11\cdot23 . $$
Every $p>37$ in question therefore has $v_{13}\gamma=1\bmod3$. This is an ordinary $j=0$ numerator comparison. The other fixed prime, $37$, is a cube in $\mathbf Q_3$ since $37\equiv1\bmod9$. The full rational class $\gamma$, evaluated at $3$ using (2), must be represented by $13$ or $4\cdot13$, both noncubes modulo $9$. This contradicts the local triviality just proved. [Ordinary orientation, §§1–2](../notes/2026-12-07-the-ordinary-frobenius-orientation-in-the-original-cubic-conductor.md).

In fact *every* exceptional $p>37$ in this family would have original Cartan field $M$. The discriminant character of the permutation of the three nonzero $2$-torsion points is $[J-1728]=[3]$. R1318 therefore places every odd ramified prime of the original imaginary quadratic field $K$ among the ramified primes of $\mathbf Q(\sqrt3)$, leaving only $3$. At $2$ the potential-good inertia has order divisible by three, as already proved solely from $v_2J=4$. Its projective image contains $C_3$; its mod-$p$ realization lies in the projective normalizer of a cyclic Cartan, in which there is a unique subgroup of order three. The whole projective inertia group normalizes this $C_3$. On the other hand the same geometric inertia group modulo scalar automorphisms embeds in $A_4$: on the prime-to-residue-characteristic $3$-torsion the full automorphism group acts through $\mathrm{SL}_2(\mathbf F_3)$ by preservation of the Weil pairing, and its quotient by $\{\pm1\}$ embeds in $\mathrm{PSL}_2(\mathbf F_3)=A_4$. Faithfulness follows since an automorphism $v\ne1$ has $\deg(v-1)\le4$, so cannot kill the nine $3$-torsion points after subtracting the identity; apply the same to $-v$ for projective faithfulness. Projectivization on $E[p]$ has exactly the same scalar kernel: determinant one allows only $\pm1$, and geometric inertia acts faithfully on this large prime-to-two torsion. Since $N_{A_4}(C_3)=C_3$, the entire projective inertia at $2$ equals that $C_3$. In particular $K$ is unramified at $2$. The only imaginary quadratic field unramified at all finite primes outside $3$ is $M$. By R5, $p$ is inert there. The cubic contradiction just proved thus applies to every exceptional $p>37$, without first selecting a denominator prime or a congruence class for $p$. For $p\equiv1\bmod4$ the same field identity also follows from R1927, since the denominator of $1728+1728(A/B)^2$ is a square and $J>1728$. [R1318, §1](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md).

### Local checks for the construction

At $3$ write $t=A/B$ and $h=v_3t=4$. In $X^3-3kX-2k$ with $k=(1+t^2)/t^2$, the three Newton points are $(0,-2h),(1,1-2h),(3,0)$. The first segment has length one and slope one since $h\ge2$. Its residual polynomial has degree one and nonzero constant, giving a rational root of valuation $-1$. The two-torsion therefore has no cubic inertia. Any cubic geometric inertia would be visible on it, so potential-good inertia is tame. Its order is four: $v_3\Delta(E_*)=3-6h$ forces divisibility by four, and the tame part of geometric automorphisms of a supersingular elliptic curve in characteristic three has order dividing four. Fix an inertia generator $I$ with $I^2=-1$ and a degree-one Frobenius $g\in G_{M_3}$. The tame relation gives $gIg^{-1}=I^3=-I$, so $g$ has trace zero and determinant $3$ on torsion. As $(-3/p)=-1$, $g^2=-3$ makes its centralizer a nonsplit Cartan. The subgroup $G_{M_3}$ is generated, on this representation, by $g$ and $I^2$; $I$ normalizes that Cartan by conjugating $g$ to $-g$ and lies outside it. Thus the prescribed ramified sign is genuinely locally possible. This check explains the choice of the depth $h$: at $h=1$ the length-three Newton segment gives a different inertia condition.

At $2$ one may additionally require $t$ arbitrarily close to $11/2$, so $J$ approaches the actual CM invariant $54000=1728(1+(11/2)^2)$ of the $2$-isogenous neighbour of $j=0$. To realize this direction, the target Gaussian direction $11+2i$ and $\alpha$ both have odd norm over $\mathbf Q_2$. Their quotient is a unit of $\mathbf Q_2(i)$; cubing is an automorphism of its unit group (the residue field is $\mathbf F_2$ and the higher units are pro-$2$). A unit representative of the cube root gives integral $x,y$ with $x+iy$ of odd norm. Near this choice $A$ stays odd and $v_2B=1$. For a fixed $p\equiv5\bmod12$, $i\in\mathbf Q_p$. Choose the two local components of $x+iy$ in $\mathbf Q_p[i]=\mathbf Q_p\times\mathbf Q_p$ to be $s^2$ and $1$ with $s=p^h$, $h\to\infty$. Then $A,B$ are units and $J/s^6$ tends to a unit. In $E_*$, scaling its short equation by $(s^2,s^3)$ gives coefficients approaching $(0,C)$ for a nonzero $C\in\mathbf Q_p$. Finite étaleness in characteristic zero of the $p$-torsion basis scheme gives for sufficiently deep open sets the marking of this fixed local $j=0$ CM curve, and likewise at $2$ the marking of a quadratic twist of the preceding genuine CM neighbour. The projective Cartan sign at these places is the one of $M$.

Choose $q\nmid 2\cdot3\cdot13\cdot37\cdot p$ splitting completely in the splitting field of the binary cubic $B$ composed with $\mathbf Q(\mu_{12p})$. Choose a simple projective zero of $B$ modulo $q$. Its $A$ and $x^2+y^2$ are units, by the same norm argument. Simplicity follows also from the distinct three roots of the cubing map on the ratio $(x+iy)/(x-iy)$ in characteristic different from three. In an affine chart about the root Hensel lifting can prescribe any nonzero residue $c$ of $B/q^p$ and $v_q B=p$. Choose $c$ so $c^2=1728 A^2\bmod q$, which is possible since $q\equiv1\bmod12$. Then $v_qJ=-2p$ and $J^{-1}/q^{2p}\equiv1\bmod q$. The Tate parameter is $J^{-1}(1+O(J^{-1}))$; $\mu_p\subset\mathbf Q_q$ and the remaining principal unit is a $p$th power. Thus at this designated pole the original projective representation is trivial. Every exceptional $r>37$ would divide $2p$ by the Tate criterion (an exceptional residual prime cannot itself be a pole). Only $r=p$ remains; it was excluded above.

### Removing all positive split Gaussian contacts

Impose $y=27z$ and write
$$ F(x,z)=\frac{A(x,27z)}{81}=x^3-106x^2z-2187xz^2+25758z^3 . $$
Indeed $A(x,y)=81x^3-318x^2y-243xy^2+106y^3$. The form is monic in $x$ and irreducible: a rational linear factor before the variable change would make $(x+iy)/(x-iy)$ a cube root of $-\bar\alpha/\alpha$ in $\mathbf Q(i)$, impossible since the valuations of the latter at the two primes over $13$ are $1,-1$. The case $y=0$ also gives no projective zero. Use CRT to fix arithmetic progressions in $(x,z)$ for all the local choices above, with $(x,z)$ close to $(1,0)$ at $3$ (hence $v_3 A=4$), and to $(1,0)$ at $13,37$. At every prime in the modulus $d$, the value $F$ is a unit: this was built into the choices at $2,3,13,37,p,q$. Multiplying the chosen $2$-adic pair by $-1$ if necessary also makes $F\equiv3\bmod4$, preserving its target direction. At every other prime the progression attains $(1,0)$ modulo that prime and $F(1,0)=1$. Thus the translated form $F(x_0+dX,z_0+dZ)$ has no fixed prime divisor and is primitive. Theorem 1 of Heath-Brown and Moroz now gives infinitely many distinct positive primes $s=F(x,z)$, all $3\bmod4$. Primality and homogeneity give $(x,z)=1$; $x$ is a $3$-unit so $(x,27z)=1$ as required. The primitive pairs give infinitely many invariants since the nonconstant rational map $\mathbf P^1\longrightarrow\mathbf P^1$ in (1) has finite fibres. [Heath-Brown–Moroz, *On the representation of primes by cubic polynomials in two variables*, Theorem 1](https://ora.ox.ac.uk/objects/uuid%3Af9bbed32-c170-427e-b683-8fd72a426827/files/m98f5c889f0f41496bdbd5f3cfca2b711#page=1).

For these inputs $A=81s$, so outside $2,3$ every positive contact with $1728$ can only occur at $s\equiv3\bmod4$. At $13$ the contact is with $0$ and the chosen $q$ is a pole. The simultaneous-coordinate and positive-contact Gaussian conditions of R2051 therefore have no positive split place to use. Other denominator primes can occur and could impose further local tests on individual members. The proof only requires the one designated valid pole, the stated $2,3,p$ models, and the absence of the split Gaussian contact in question. Nonintegrality at $q$ ensures non-CM.

## A direct unbounded denominator subfamily of item 6

For the basic all-primes assertion one need not use the prime-value theorem. Set \(x=1\) and take \(y\) through multiples of \(4\cdot3^4\cdot13\cdot37\). The four valuations and the two congruences in item 6 hold. No prime outside \(13,37\) can divide both \(A\) and \(B\), by the reduced-ring norm argument in Part VII, and neither \(13\) nor \(37\) divides them. Thus \((A,B)=1\), \(v_2B=1\), and \(3\nmid B\); the reduced denominator is exactly \((B/2)^2\). The cubic polynomial \(B(1,y)\) is unbounded, so these give unbounded denominators and, once \(|B|>2\), nonintegral hence non-CM invariants. For the stronger absence-of-contact subfamily in Part VII, the asymptotic form of Heath-Brown–Moroz Theorem 2 in the same primary source also lets the two progression variables grow in a common small box. Both leading values \(F(1,1)\) and \(B(1,27)\) are nonzero, so the denominators in that subfamily are unbounded as well.
