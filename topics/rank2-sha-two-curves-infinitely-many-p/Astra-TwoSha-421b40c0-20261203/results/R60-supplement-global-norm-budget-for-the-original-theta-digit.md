# R60 supplement — A global norm budget for the true first ordinary angular derivative

**已证明（R60 补充）。** Use the actual level-one sections and derivative of R56, extended to all sufficiently large ordinary primes by R60. In the formulas for the projected section its scalar is $\alpha_d^{-1}$, with $\alpha_d=\chi_d(p)\bar\pi$; this unit sign changes none of the bounds below. Thus
$$
   N=p,\quad M=p-1,\quad V_a=S'_a(O)\quad(a\in\mathbf F_p^\times),
   \qquad E=\sum_a [a]^{-1}V_a.
$$
Primes and traces in this note always refer to the same CM orientation as R56. The absolute logarithmic normalizations are $|p|_v=p^{-1}$, $v(p)=1$ and $w_v=[K_v:\mathbf Q_v]/[K:\mathbf Q]$, for any common number field $K$ containing the indicated algebraic numbers. Fix a finite Galois field $k$ containing $I$, the original curve, differential, theta line in its origin rigidification, section and other fixed data. It may be enlarged once so both curves have everywhere good reduction as explained below. Statements using both rows can use the same $k$. Set
$$
                L=[k(\mu_M):k]\ge\varphi(M)/[k:\mathbf Q].
$$
Whenever $E\ne0$,
$$
 \frac1{[K:\mathbf Q]}\sum_{\sigma:K\to\mathbf C}\log|\sigma E|
       \ \le\ \log C +\log M-\tfrac12\log L,                    \tag{1}
$$
with a constant depending only on the fixed data. Away from $p$,
$$
            \sum_{v\nmid p\infty}w_v\max\{0,-v_l(E)\}\log l
                     \le C',\qquad v_l(l)=1.                   \tag{2}
$$
In particular, if $m_+$ and $m_-$ denote the two **separately normalized** averages of $v_p(E)$ at places over $\pi$ and $\bar\pi$, then
$$
    \tfrac12(m_++m_-)\le
     \frac{\log M-\frac12\log L+C''}{\log p}
        =\tfrac12+o(1).                                        \tag{3}
$$
Both weighted halves have total weight $1/2$ because $I/\mathbf Q$ is imaginary quadratic and $p$ splits. No estimate here treats the opposite Gaussian place as the connected original criterion.

**All complex embeddings.** Under an embedding of the fixed field the curve with its nonzero invariant differential still has a square Gaussian complex period lattice. The Laurent model $s=\sigma_\Lambda^m R$ and the normalized Weierstrass sigma function give its corresponding actual reduced frame. This is compatible with the algebraic coefficient identity: the Weierstrass $\wp$ expansion follows from the differential equation in the given invariants and the integration constants of sigma are fixed by oddness and $\sigma'(0)=1$. The two identities $j_{\gamma\lambda}(\gamma Z)=j_\lambda(Z)^N$ hold for the conjugates of $\pi,\bar\pi$, with both complex absolute values $\sqrt p$. In the canonical smooth metric the rigidified pullback identifications are isometries, as are the translations linearized by the descent along $[\bar\pi]$. The Chern connection gives a uniform bound
$$
    |V_a^\sigma|\ \le\
      \frac{|\sigma\pi|}{|\sigma\bar\pi|}
      \sup_{P\in A^\sigma(\mathbf C)}
                    \|\nabla^{1,0}_{d/dZ}s^\sigma(P)\|
      \ \le C .
$$
The connection form in the reduced frame is zero at the origin, so this is the derivative actually used in R56. The supremum is finite by compactness and there are only finitely many embeddings of $k$.

For a fixed embedding of $k$, choose one reference image of the generator $h_1$ of the cyclic group $H=A[\bar\pi]$ and one reference embedding of $\mu_M$. The algebraic section identifications and linearizations are defined over $k$. The exact $h_a=a h_1$ rule and R56(9) show that changing the image of $h_1$ only permutes the list $V_a$ by $a\mapsto u a$, $u\in\mathbf F_p^\times$. In a multiplicative Fourier coefficient this changes the value by a scalar of complex modulus one. As the embeddings of $K$ above this fixed embedding vary, the characters from $\mu_M$ run equally often over $L$ distinct multiplicative characters, regardless of any intersection between $k(H)$ and the cyclotomic field. Parseval on $\mathbf F_p^\times$ gives
$$
 \sum_{\chi}\left|\sum_a \chi(a)V_a\right|^2
       = M\sum_a |V_a|^2\le C^2M^2 .
$$
Restrict to the indicated $L$ characters and use the inequality between geometric and quadratic means. This proves (1). In particular the bound on the mean is $p^{1/2+o(1)}$ even if no individual square-root bound for its complex conjugates is known.

**A uniform budget at the original bad places.** Both curves have CM, integral $j$, and potentially good reduction everywhere. One can take the fixed common field enlarged by the full 3- and 5-torsion of each curve: at each finite residue characteristic pick one of 3,5 different from it. The finite potentially good inertia image on that Tate module lies in the torsion-free subgroup $1+\ell M_2(\mathbf Z_\ell)$ after adjoining its $\ell$-torsion, hence is trivial. The Néron–Ogg–Shafarevich criterion gives good reduction. Enlarge to a fixed Galois closure if necessary. This step changes the denominator in the lower bound for $L$ only by a fixed factor.

At a finite place of $k$ use the proper smooth abelian scheme and an integral model $\mathscr L$ of the given generic line with its fixed actual theta rigidification of value 1 at $O$. The model $\mathcal O(m[O])$ can be adjusted at a formerly bad place by a vertical twist, so that its origin fiber with its generic rigidification is an integral rank-one lattice generated by 1. Equivalently rescale its identification with the generic line by a uniformizer to the unique requisite power. This is a choice at finitely many **fixed** places. In this model both original isomorphisms from the Gaussian pullbacks to $\mathscr L^{\otimes p}$ are integral and invertible: their generic divisors are vertical multiples of the integral special fiber, and the exact value 1 on the two integral origin frames forces that multiple to be zero. The identification with the reduced theta presentation and the cancellation of the factors $\gamma^m$ at the origin are exactly the computation in the integral unit supplement. The translation used in $S_a=\bar\pi^{-1} T_{h_a}[\pi]^*s$ is integral by the pullback descent along $[\bar\pi]$. This remains true after base extension containing the torsion points. Away from $p$, $\bar\pi^{-1}$ is a unit, so a single fixed scalar that renders the section $s$ integral renders all these global sections integral in their corresponding tensor lines at this place.

For precision about their derivatives, take any integral smooth local parameter $w$ at $O$, and an integral local line generator $e_v$ whose value in the actual rigidification is 1. In the reduced presentation its first expansion is $1+b_v Z+O(Z^2)$. Its first two coefficients are algebraic-local by the same algebraic Weierstrass expansion; all these choices at a fixed bad place are independent of $p$. If an integral section near $O$ has coefficients $a_0+a_1 w+\cdots$ in $e_v^{\otimes p}$, its derivative in the **original** $dZ$ frame is $a_1(dw/dZ)(O)+p b_v a_0$. Its denominator is bounded by a place-dependent constant independent of $p$, since $|p|_v\le1$. At all but finitely many places the original $s,\omega$ are integral with $\omega$ a generator; take $w=-x/y$ in a good short model and $e_v=w^{-m}$ with the differential normalization. Its representative $\sigma_\Lambda^m/w^m$ is even, with derivative zero; a fixed normalization of its leading coefficient is a unit there. Thus the bounds are integral at all but fixed finitely many places. The weights $[a]$ are roots of unity, so the same nonarchimedean bound applies to their sum. This proves (2); summing the product formula gives (3). If $E=0$, (1)–(3) have no nonzero norm to which to apply.

For example, using the opposite-place estimate $m_-\ge-1/2-o(1)$ from the separate integral inertia/character analysis gives $m_+\le3/2+o(1)$. Since the selected orientation is integral for large $p$, at least $1/4-o(1)$ of its normalized place mass must then have $v_p(E)<2$ whenever $E\ne0$. This is a statement about varying Teichmüller characters. The original badness test requires valuation at least two only in its **one specified character**. At a completely split $p$ of $k$, changing the embedding of $\mu_M$ gives $L$ characters rather than $L$ copies of the original one. A valuation-two lower bound at this single class has only weight $1/L$ within its orientation even if granted on all conjugate fixed-data embeddings. Inferring a contradiction from (3) by valuation-two lower bounds on the selected side alone, with just the given opposite-side estimate, would require a fraction exceeding $3/4$ by a fixed margin. The current arithmetic criterion supplies no such fraction.
