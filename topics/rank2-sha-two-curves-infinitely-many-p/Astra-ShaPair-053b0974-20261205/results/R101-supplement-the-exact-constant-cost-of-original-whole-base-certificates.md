# The exact constant terms of whole-base certificates for the original ordinary donor

**Proved intermediate result.** The main infinitude statement remains open.

Let $p=\pi\bar\pi>5$ be a sufficiently large ordinary study prime. Choose either original source $P=P_d$ with $\epsilon_d=+1$. Use the fixed R101 donor $H=U(\beta z)-U(\bar\beta z)$, $\beta=1+100i$, and its original Amice measure in the same ordinary frame. Both measures have total mass zero, are invariant under $i$, and satisfy
$$
  \mu|_{p\mathbb Z_p}=\bar\pi^{-1}[\rho]_*\mu,\qquad
               \rho=\pi/\bar\pi=pv,\quad v=\bar\pi^{-2}.
$$
Write $q=p^k,\ A=W[[X]],\ R=W[[Y]],\ 1+Y=(1+X)^q,\ K_0=W[1/p]$ as in R101. Let $V=\sum_{\alpha}R[\alpha]P\subset A$. The finite sums use Gaussian integer dilations which are units at the chosen embedding. They may be restricted by $dN\alpha\equiv C\bmod q$, with $C$ a prescribed unit, and one fixed congruence away from $p$. The resulting set of study coordinates is dense in $\mathbb Z_p^\times$, by CRT at $\pi,\bar\pi$ and the old modulus.

A whole-base certificate here is an exact finite identity $H=\sum_\alpha B_\alpha(Y)[\alpha]P$, with $B_\alpha\in R[1/p]$. Its **constant-term cost** is the least nonnegative integer $D$ with all $p^D B_\alpha(0)\in W$. The higher coefficients have a finite common denominator for each certificate, and that denominator may exceed $p^D$. We give the exact minimum of this cost, assigning $+\infty$ if no certificate exists.

**Passage to the origin.** The Gaussian-restricted and unrestricted integral modules coincide. Indeed the former is a finite submodule of the finite free $R$-module $A$, hence closed for $(p,Y)$. Approximating any study unit by allowed Gaussian integers gives convergence of the associated series in $(p,X)$, which induces the same topology on the finite free module since $X^q=Y\bmod p$. The geometric-fibers supplement of R101 consequently gives $\operatorname{Supp}_{R[1/p]}(A[1/p]/V[1/p])\subseteq\{(Y)\}$. The quotient by $YV[1/p]$ has the same support bound, since $Y$ is invertible at every other prime. Given finitely many constants $c_\alpha\in K_0$, a whole-base certificate with these constant terms (and extra dilations of zero constant term allowed) exists precisely when
$$
       H-\sum_\alpha c_\alpha[\alpha]P\ \in\ Y V[1/p].                 \tag{1}
$$
It suffices to test (1) in the completion $K_0[[Y]]$ of the local discrete valuation ring $R[1/p]_{(Y)}$. Completion is faithfully flat there, and the given class already vanishes at every other prime. We may extend the complete coefficient field finitely to contain $\mu_q$ and the character values.

**Strictly earlier jets.** Put $b=\log(1+Y)$ and use the sheets $1+X=\xi\exp(b/q)$, $\xi\in\mu_q$. For $a\in G=(\mathbb Z/q)^\times$, let $E_n$ be the span, as $a$ varies, of the vectors $((\Theta^n P)(\xi^a-1))_{\xi\in\mu_q}$, where $\Theta=(1+X)d/dX$. In this sentence $E_n$ is a single vector space at each $n$. The $n$-th coefficient of a generator $[\alpha]P$, $\alpha\equiv a\bmod q$, is its corresponding vector times $\alpha^n/(q^n n!)$. For each $a$ and each truncation $n\le N$, choose $N+1$ distinct allowed $\alpha\equiv a$ and invert their Vandermonde matrix over the coefficient field. This produces each pure monomial $b^n v$, $v\in E_n$, in the image modulo $b^{N+1}$. Conversely the coefficient in degree $n$ of any element of the module belongs to $\sum_{m\le n}E_m$, by multiplication of power series. The finite completed submodule is closed. Thus the coefficients in different degrees can be prescribed independently in these cumulative spaces. Multiplying by $Y=b\cdot\mathrm{unit}$ makes the space at order $n$ exactly $\sum_{m<n}E_m$, with the space at degree zero equal to zero. This strict inequality is essential for prescribed constant terms.

**The finite data.** For each nontrivial character $\chi$ of $G$ of primitive conductor $p^c$, write
$$
    P_{\chi,n}=\int_{\mathbb Z_p^\times}\chi(x)x^n\,d\mu_P(x),
    \qquad H_{\chi,n}=\int_{\mathbb Z_p^\times}\chi(x)x^n\,d\mu_H(x).
$$
Pass from sheets to cell moments by finite additive Fourier inversion and then take the $\chi$-weighted sum within each shell. The vector of $P$ at order $n$ is $P_{\chi,n} v_{\chi,n}$ and that of $H$ is $H_{\chi,n} v_{\chi,n}$, where
$$
       v_{\chi,n}=\big((\chi(v)\rho^n/\bar\pi)^l\big)_{0\le l\le k-c}.
$$
The vector for $[\alpha]P$ has the additional factor $\chi(\alpha)\alpha^n$; the scalar $1/(q^n n!)$ is common. Finite character projection is over the characteristic-zero field. As the unit dilations range over $G$, all character components can be isolated at each order. The vectors at distinct $n$ are geometric progressions in distinct bases. Up to $k-c+1$ of them are linearly independent. At each $n\ge0$ for which fewer than $k-c+1$ earlier orders $m<n$ have $P_{\chi,m}\ne0$, impose
$$
       P_{\chi,n}\sum_\alpha c_\alpha\chi(\alpha)\alpha^n=H_{\chi,n}.
                                                                        \tag{2}
$$
A zero left scalar requires a zero right scalar. After that many independent earlier orders have occurred the multiplicity space is full. The support calculation in R101 gives the uniform end of this finite test at $4k+O_{p,d}(1)$. Orders on which $\chi(i)i^n\ne1$ have both scalars zero.

For $\chi=1$ use cumulative ball coordinates with $l=0,\ldots,k$ including the central ball. Their progression is $((\rho^n/\bar\pi)^l)_l$ times the **full** $n$-th moment. Both sources have zero total mass. For $P$, R49 shows that all positive multiples of four give nonzero full moments. Consequently the only constraints here are (2) at $n=4,8,\ldots,4(k+1)$, now with the two full moments. Their ratio is precisely $H^{(n)}(0)/P_d^{(n)}(0)$ in the common horizontal frame. Together (2) and the trivial-character equations are necessary and sufficient for (1). There are no conditions on the size of $B_\alpha'(0)$ or higher coefficients in this calculation.

**Exact integral interpolation.** If a forced zero left scalar has nonzero right scalar, the minimum is $+\infty$. Omit equations with two zero scalars. Choose one admissible Gaussian $\alpha_0$ and a Gaussian integer $\gamma$ whose study component generates $\mathbb Z_p^\times$ topologically, with $N\gamma\equiv1\bmod q$ and $\gamma\equiv1$ at the old modulus. This is possible by prescribing its primitive residue mod $p^2$ on the study axis, lifting to accuracy $p^k$, and prescribing the inverse residue on the other axis and the old congruence. Every $\alpha_0\gamma^j,\ j\ge0$, is admissible. Set $Z_{\chi,n}=\chi(\gamma)\gamma^n$, $\eta_{\chi,n}=\omega(Z_{\chi,n})$, $T_{\chi,n}=Z_{\chi,n}/\eta_{\chi,n}-1$, where $\eta_{\chi,n}\in\mu_{p-1}$ denotes the lift of its residue. At this node prescribe
$$
      A_{\chi,n}=\frac{H_{\chi,n}}{P_{\chi,n}\,\chi(\alpha_0)\alpha_0^n}.
$$
Use the full-moment convention on the trivial row. All $Z_{\chi,n}$ are distinct. Equality first gives equality of the weights since $\gamma$ is nontorsion, and then equality of the characters since $\gamma$ generates $G$. Within any fixed $\eta$, the nodes and values are Galois-equivariant over $K_0$, by the genuine measures, unchanged ranks of the earlier jets, and the rational $p$-adic study coordinates of the dilations. Thus $F_\eta(T)=\prod_{\eta_{\chi,n}=\eta}(T-T_{\chi,n})$ is monic distinguished in $W[T]$. Let $G_\eta(T)$ be the unique interpolating polynomial of degree smaller than $\deg F_\eta$, with coefficients in $K_0$. Use the zero polynomial for an empty set. The minimum is
$$
                 \max\big(0,\ \max_{\eta,j}-v_p([T^j]G_\eta)\big).
                                                                        \tag{3}
$$
Indeed write each $\alpha/\alpha_0=\omega(\gamma)^{t_\alpha}\langle\gamma\rangle^{u_\alpha}$ with $t_\alpha\in\mathbb Z/(p-1)$ and $u_\alpha\in\mathbb Z_p$. On the nodes at $\eta$, its response $\chi(\alpha/\alpha_0)(\alpha/\alpha_0)^n$ is $\eta^{t_\alpha}(1+T)^{u_\alpha}$. If $p^Dc_\alpha$ are integral, the resulting interpolant has $p^D$-integral coefficients. Weierstrass division by $F_\eta$ with its monic distinguished normalization preserves this property, proving necessity in (3).

Conversely the polynomials $\eta^{\deg F_\eta}F_\eta(Z/\eta-1)$ are pairwise comaximal in $W[Z]$, since their reductions are powers of distinct linear factors. Apply integral CRT to the scaled residues $p^D G_\eta(Z/\eta-1)$, and divide the result by $p^D$. Its ordinary polynomial coefficients on $Z^j$ give the costs asserted in (3) on precisely the allowed rotations $\alpha_0\gamma^j$. The origin and support steps now complete this finite constant table to a whole-base certificate. This final use of support bounds no higher coefficient norms.

**The trivial row alone.** Its prescribed derivative ratios have denominator valuations $O_{p,d}(k\log(2k))$. Indeed the common horizontal period cancels, the numerator is an integral Gaussian Hurwitz coefficient since $U_n\in\mathbb Z$, and the nonzero integer denominator $P_d^{(n)}(0)$ has $\log |P_d^{(n)}(0)|=O_d(n\log(2n))$ by Cauchy's estimate on any fixed circle of holomorphy. The ratios of the $\alpha_0$ factors are units. In one tame residue center the valuation of the Lagrange denominator for the node with $n=4j$ is at most
$\sum_{l\ne j}(1+v_p(j-l))=O_p(k)$, since $\gamma$ generates the principal units after its tame factor is removed. The remaining numerator factors in each cardinal polynomial are integral. This gives an actual $O_{p,d}(k\log(2k))$ integral interpolation bound for the entire trivial-character table. The other characters in (2) include arbitrarily deep wild characters as $k$ increases. The bound for this one table therefore does not yield the same bound for (3).

**A lower bound involving only the constants in any whole-base certificate.** This implication allows both original sources simultaneously, and also a bounded multiplier $B(Y)$ on $H$ with $B(0)=1$. Assume that at least one used source has sign $+1$, and let $s=1$ if all used signs are positive and $s=2$ if both signs occur. Suppose both original principal Mellin derivatives vanish, as under the double-bad hypothesis, and write $D$ for the common cost of the constants alone. Then
$$
                      D\ \ge\ (2/s)k^2-O_{p,H}(k).                    \tag{4}
$$
Here a certificate still consists of actual measures with bounded coefficients separately for each $k$. Only its constant terms enter the estimate.

Average the exact identity under the four rotations by $i$; the sources and donor are unchanged, the coefficient measures then have vanishing moments outside $4\mathbb Z_{\ge0}$, and their constant terms are unchanged. Use the connected-isogeny base coordinate so the small shifts are $\pi^ky$. For $0\le l\le L<k$, integrate on the shell $p^l\mathbb Z_p^\times$ against $\chi(x/p^l)(x/p^l)^r$, with $\operatorname{cond}\chi\mid p^{k-L}$. The small shift changes neither shell nor character. After dividing by the common $(\chi(v)v^r/\bar\pi)^l$, a term from $C([\pi^k]X)[\alpha]P_d$ is exactly
$$
 \sum_{\substack{0\le h\le r\\4\mid h}}
   (\epsilon_d\rho^{-h})^l
   {r\choose h}\pi^{kh}\!\left(\int y^h\,d\mu_C(y)\right)
   \chi(\alpha)\alpha^{r-h}\!
   \int_{\mathbb Z_p^\times}\chi(x)x^{r-h}\,d\mu_{P_d}(x).
$$
The donor has sign $+$ and $\alpha=1$. The bases $\epsilon\rho^{-h}$ are distinct for different $(\epsilon,h)$. For $L=L_r=s(\lfloor r/4\rfloor+1)-1<k$, Vandermonde inversion over the coefficient field isolates the positive $h=0$ equality exactly. No bound on any $h>0$ moment or on the inverse matrix is used. Choose $\chi=\omega^{-r}\psi$ with $\psi$ wild. Then the one bounded series
$$
   G(T)=M_H(T)-\sum_{\epsilon_d=+1,\alpha}C_{d,\alpha}(0)
                        (1+T)^{\ell(\alpha)} M_{P_d}(T)
$$
vanishes on $\kappa^r\mu_{p^{n_r}}-1$, where $\kappa=1+p$, $\ell(\alpha)=\log\langle\alpha\rangle/\log\kappa$, $n_r=k-L_r-1$. This holds for $0\le r\le R_*=4\lfloor k/s\rfloor-1$. The measure bound $p^DG\in W[[T]]$ follows from the constants alone. Thus $p^DG$ is divisible in $W[[T]]$ by the product of the monic distinguished factors $(1+T)^{p^{n_r}}-\kappa^{r p^{n_r}}$ in this range. The nodes are distinct. The product has a simple zero at zero, and the valuation of its derivative there is
$$
         n_0+\sum_{r=1}^{R_*}(n_r+1+v_p(r))
              =\sum_{r=0}^{R_*}(n_r+1)-1+v_p(R_*!)
              =(2/s)k^2+O_p(k).
$$
The two source principal masses and derivatives vanish, whereas $G'(0)=M_H'(0)=\ell(\beta/\bar\beta)(1-\bar\pi^{-1})\ne0$ for the original donor. This proves (4). The test (1)–(3) computes the minimum with one positive source and right side exactly $H$. Inequality (4) applies to the larger class of certificates just specified.
