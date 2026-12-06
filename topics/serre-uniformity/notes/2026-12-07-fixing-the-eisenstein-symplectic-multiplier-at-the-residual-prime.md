# Fixing the original symplectic multiplier at the residual prime and the quartic norm obstruction

Retain the fixed marking and notation of the [simultaneous numerator test](2026-12-07-a-simultaneous-symplectic-restriction-on-the-actual-eisenstein-numerator.md), with $p\equiv11\bmod24$. Let $u_v(x)=x/v^{v_v(x)}$ for a rational prime $v$. Define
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

## 1. The ramification and quaternion norm of the original character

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

## 2. A common totally ramified base and its degree-one special fibre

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
