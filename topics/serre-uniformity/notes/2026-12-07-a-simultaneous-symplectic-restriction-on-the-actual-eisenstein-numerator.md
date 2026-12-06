# A simultaneous symplectic restriction on the actual numerator and denominator for the Eisenstein Cartan field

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

## 1. A single global linear marking

Write $A_1:y^2=x^3+1$. By R21 §6, choose the $p$-adic CM orientation so that on $G_K$ the original character is $\lambda=\psi\nu$, with $\psi$ from $A_1[p]$, $\nu^{12}=1$ and $\nu^\iota=\nu^{-1}$ for a fixed complex conjugation $\iota$. Decompose $\nu_4=\nu^9$, $\nu_3=\nu^4$, so $\nu=\nu_4\nu_3$. Lift the latter cubic character to the geometric automorphisms $\mu_3$ of $A_1$. Sending $\iota$ to one extends this character to a crossed cocycle on $G_{\mathbf Q}$, since conjugation inverts it. Kummer theory realizes the cocycle as a rational cubic twist $A:y^2=x^3+d^2$; taking the inverse Kummer parameter if required gives the chosen label $\psi_A=\psi\nu_3$ over $K$. In particular $A$ has no inertia of order four away from $2,3,p$.

Use $\mathbf F_{p^2}$ as the two marked underlying linear spaces, with $m_x$ denoting multiplication by $x$. There is **one** $\mathbf F_p$-linear isomorphism $T:E[p]\to A[p]$ under which the two marked Cartan actions over $G_K$ differ by $\nu_4$, and the two matrices of $\iota$ coincide. Indeed the identification of the two nonsplit Cartan algebras supplies the first property. Both conjugation matrices act as $v\mapsto a v^p$ with $N(a)=1$, and multiplication by an $x$ as in finite-field Hilbert 90 arranges the second while preserving the first. Consequently
$$
 T\rho_E(g)T^{-1}=m_{\kappa(g)}\rho_A(g),\qquad
 \kappa|_{G_K}=\nu_4,\quad\kappa(\iota)=1,\quad\kappa(g)\in\mu_4. \tag{2}
$$
The action on $\mu_4$ in this crossed cocycle is trivial over $K$ and inverse otherwise. Squaring gives an ordinary real quadratic character $\xi=\kappa^2$ (the trivial character is allowed). Write $s_T$ for the Legendre symbol of the unique $d_T\in\mathbf F_p^\times$ satisfying $e_{A,p}(TP,TQ)=e_{E,p}(P,Q)^{d_T}$. The same $T$ and $s_T$ will be used at all primes. The residual ambiguity after imposing the two markings is multiplication by $\mathbf F_p^\times$, whose determinant is a square.

## 2. Which rational quadratic character can occur

For any $u\ge5$, $u\ne p$, the field $K$ and the original CM curve $A_1$ are unramified at $u$. The original $p$-image on inertia consequently lies in the Cartan. If $v_u(J)<0$ the inertia is scalar of order at most two, since its unipotent part is killed in the prime-to-$p$ group. Thus $\xi=\nu^6$ is unramified there. If $v_u(J)\ge0$, the original tame defect is $12/\gcd(12,v_u(\Delta_{\min}))$. Its genuine geometric inertia remains faithful on the $p$-torsion. Hence $\xi$ is ramified exactly for defect four. For $u\mid n$ one has $u\nmid X$. For $u\nmid n$, the identity $J-1728=c_6^2/\Delta$ shows that $v_u(\Delta)$ is odd precisely when $v_u(X)$ is odd. In the latter case $v_u(J)=0$ because $u\nmid1728$ and $u\mid X$, so $3\mid v_u(\Delta)$ by $c_4^3=J\Delta$; the defect is four. Conversely defect four forces $v_u(\Delta)$ odd and hence $v_u(X)$ odd. This proves
$$
 [d_\xi]=[2^a3^b p^c |X|]\quad\hbox{in }\mathbf Q^\times/\mathbf Q^{\times2}
 \qquad(a,b,c\in\{0,1\}), \tag{3}
$$
including the case $\xi=1$. Positivity follows from $\kappa(\iota)=1$. No assignment at $2,3,p$ is needed.

## 3. Determinants of the actual local conjugations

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

## 4. Why the denominator test can reject an input

For every prime $p>37$, $p\equiv11\bmod24$, choose two distinct primes $\ell,r\equiv23\bmod24$ that are squares modulo $p$. Choose a third prime $s\equiv-1\bmod{3p}$ with opposite quadratic symbols at $\ell$ and $r$; these prescriptions are compatible by CRT and Dirichlet. Put $n=s^p$ and take any positive $m$ coprime to $s$ with $v_\ell(m)=v_r(m)=1$ (discard the finitely many rational CM invariants). The numerator and denominator prime tests of R2 at the pole allow $s$ as an inert negative-one place for the proposed Eisenstein Cartan field. Yet this proposed field for the prime $p$ fails (1), since $n$ has opposite symbols at $\ell,r$. The construction shows that these individual pole conditions do not imply (1). It asserts no realization of the remaining necessary conditions and no exclusion for Cartan fields other than the one in the theorem.


## 5. A square-root test for $p\equiv5\bmod12$, including integral inputs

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
