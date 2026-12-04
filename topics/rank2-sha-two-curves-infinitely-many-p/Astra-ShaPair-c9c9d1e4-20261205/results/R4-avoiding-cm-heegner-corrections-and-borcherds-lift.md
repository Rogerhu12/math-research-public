# R4 — Clearing the Borcherds obstruction using Humbert divisors away from the fixed CM markings

状态：已证明，中间结果。会话 Astra-ShaPair-c9c9d1e4-20261205，2026-12-05（Asia/Taipei）。

Let $D=4Z_0-Z_{\rm all}$ on the fixed level-eight Siegel threefold as in [the tangent construction](../notes/toric-fixed-siegel-humbert-tangent-norm.md). There exist $m>0$ and a weight-zero Borcherds function (or a finite product of conjugates of one on a common further cover) on this threefold with divisor
$$
                  mD+D_{\mathrm{away}}.
$$
Here $D_{\mathrm{away}}$ is an integral linear combination of Heegner divisors whose supports miss **all** of the marked CM surfaces $(A,\eta_\beta)$ in that construction. The weight-zero conclusion requires correcting $D$; the uncorrected divisor has negative degree. The proof below gives a finite coefficient cutoff for a rational linear system yielding the corrections. It does not compute their coefficients or the integer $m$.

## Residues which miss every required marking

Use the lattices of [the integral orthogonal model](../notes/auxiliary-humbert-marked-divisor-obstruction.md). To avoid ambiguity with the CM surface, denote the trace-zero integral selfadjoint lattice here by $\mathcal A=U(4)^2\oplus\langle-4\rangle$ and set $N=8\mathcal A$. Let $J_5$ be the integral unimodular matrix $U^2\oplus\langle-1\rangle$, so the Gram matrix for $\mathcal A$ is $4J_5$ and that for $N$ is $256J_5$. The finite quadratic module is $D_N=(\mathbf Z/256)^5$, $Q(x)=x^tJ_5x/512$. Inside it set $H=\mathcal A/8\mathcal A$; its coordinates are $32w,\ w\in(\mathbf Z/8)^5$. Every vector in a coset labelled by $H$ is an **integral** selfadjoint endomorphism under $T\mapsto b_T=E(T\,\cdot,\cdot)$.

In the $w$-coordinates let $M$ be the image of the pure-quaternion integral ternary lattice $J\mapsto b_{L_JR_i}$. For $J=xi+yj+zk$ the norm is $Q_{\mathcal A}(b_{L_JR_i})=-2(x^2+y^2+z^2)$. Hence the pairing induced by $J_5$ on these three generators is $-I_3$. In particular they span a direct nondegenerate summand modulo eight,
$$
              H=M\oplus M^\perp,\qquad |M^\perp|=8^2 .
$$
At the initial CM surface every integral trace-zero selfadjoint endomorphism is of this form. At target marking $\eta_\beta$, the right-Gaussian-linear similitude corresponds at 2 to a left quaternion $\beta\in O_2^\times$ of multiplier $1\bmod 8$; it replaces $J$ by $\beta^{-1}J\beta$, still pure and integral. Therefore for any $\mu=32w$ with $w\in H\setminus M$ and any positive $n$, the Heegner divisor $Z(n,\mu)$ misses all target markings. This statement is invariant under full-level-eight changes of lift because the endomorphism matrix modulo eight stays fixed. No assertion about nonintegral cosets is needed. Call these $\mu$ admissible for corrections. They are stable under sign.

The prescribed negative part representing $D$ is supported on $H$ at index $-438$, with coefficient $4\,1_{\mathcal M_0}-1$ on $\mathcal A/8\mathcal A$, under the common convention for unoriented embeddings. A global factor of two, if used for signs in the Heegner divisor formula, can be absorbed into $m$.

## A finite Fourier transform on the integral labels

Put $W=M_{5/2}(\rho_{-N})$, the full space of holomorphic modular forms for the dual Weil representation. For an admissible correction label write $\ell_{n,\mu}$ for its coefficient at $q^n$, $n>0$; all its exponents are integral. We prove that if all these functionals vanish on $G\in W$, then every component $G_{32w}$, $w\in H$, is identically zero. Initially the components with $w\notin M$ have only a constant term. A scalar component transforms in weight $5/2$ on a lift of a principal congruence subgroup in the Weil kernel. A constant modular form of positive weight on this subgroup vanishes. Thus $G_{32w}=0$ for $w\notin M$.

Use the metaplectic element $\gamma=ST^{32}S^{-1}$. By the defining matrices for $S,T$, an entry of $\rho_{-N}(\gamma)$ for labels $x,y$ is proportional to
$$
 \sum_{t\in D_N}e\!\left(\pm t^tJ_5t/16\mp (x-y)^tJ_5t/256\right),
 \qquad e(s)=\exp(2\pi i s).
$$
Changing both signs has no effect on the support argument. The quadratic term is periodic mod 8; summing on the fibres of $D_N\to(\mathbf Z/8)^5$ gives zero unless $x-y\in32(\mathbf Z/256)^5$, since $J_5$ is unimodular. In particular the block on $H$ receives no contributions from outside it. For $x=32v,\ y=32w$, completing the square gives a fixed nonzero scalar times
$$
                e\bigl(\mp(v-w)^tJ_5(v-w)/16\bigr).
$$
The scalar is nonzero: the absolute square of the reduced quadratic Gauss sum modulo eight is $8^5$ by orthogonality of the nondegenerate bilinear character $e(v^tJ_5w/8)$. Thus on $H$ the operator is a nonzero scalar times diagonal phases, the Fourier transform for this bilinear pairing, and diagonal phases.

For each $\tau$ the input block is supported in $M$. The output is supported in the same $M$ by modularity, since it is a common nonzero factor times the block of $G(\gamma\tau)$. The Fourier transform of a function supported on $M$ is invariant under translations by $M^\perp$. A function with that invariance supported inside $M$ must vanish, since $M^\perp$ has a nonzero element outside $M$. The diagonal phases do not change the supports, so the whole block at $\tau$ is zero, which proves the assertion.

## Paying the obstruction and descending the function

Let $L_D\in W^\vee$ pair with the proposed negative part; its entries all lie in $H$. We have proved that $L_D$ annihilates the common kernel of the admissible positive coefficient functionals. By finite dimensionality it belongs to their linear span, using finitely many of them. The space $W$ has a basis with integral Fourier coefficients by W. McGraw, *The rationality of vector valued modular forms associated with the Weil representation*, Math. Ann. 326 (2003), https://doi.org/10.1007/s00208-003-0413-1. For a convenient published formulation of the same integral-basis statement and its extension to weakly holomorphic forms, see J. H. Bruinier, *Borcherds products with prescribed divisor*, Theorem 2.1, [arXiv:1607.08713](https://arxiv.org/abs/1607.08713). The linear system for the correcting negative coefficients therefore has a rational solution by elimination. Average with $\mu\mapsto-\mu$ to match the sign symmetry of the prescribed coefficients, and clear denominators. The corrected integral negative part pairs to zero with every form in the **full** holomorphic space $W$.

Borcherds, *The Gross–Kohnen–Zagier theorem in higher dimensions*, Theorem 3.1 (https://arxiv.org/abs/alg-geom/9710002), allows this prescribed negative part and zero constant terms at every isotropic residue: the criterion for singularities and constants uses the full holomorphic dual just tested. Thus the weakly holomorphic input of weight $-1/2$ exists. The Borcherds lift has weight $c(0,0)/2=0$, and its divisor comes from exactly the prescribed negative coefficients, by *Automorphic forms with singularities on Grassmannians*, Theorem 13.3 (https://arxiv.org/abs/alg-geom/9609022). Its multiplier is of finite order in signature $(2,3)$, also following from finite abelianization of the higher-rank arithmetic lattice for a weight-zero character; take a fixed power to obtain a function. The full-marking group fixes every $H$-label individually. Passing first to the intersection with the discriminant kernel and then taking a finite norm gives a function downstairs; all conjugates have the same labelled divisor there, up to the common degree. Equivalently average its weakly holomorphic input before lifting; no translate of a correction meets the marked orbit. On the period domain all these operations at most multiply the target divisor by a fixed positive integer. The resulting function can be normalized over a fixed number field: the labelled real-multiplication loci are algebraic over the level field, and a principal divisor defined over a number field has a defining function after a finite extension (descent of its one-dimensional space of sections on the normal projective compactification). The boundary has codimension two.

## A coefficient cutoff

There is an explicit, nonoptimal finite cutoff, even with all constant terms set to zero. It suffices to use admissible coefficients $1\le n\le327680$. Indeed the discriminant form has level 512. Each scalar component $u=G_\mu$ is modular on the chosen metaplectic section of $\Gamma(512)$ in the Weil kernel; see Bruinier–Stein, *The Weil representation and Hecke operators for vector valued modular forms*, §2, immediately after (2.5), [authors’ text](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/bruinier/publikationen/weil5.pdf). The square $F=u^2$ is consequently an ordinary weight-five modular form for $\Gamma(512)$. If all indicated positive integer coefficients of $u$ vanish, $F(\tau)-F(2\tau)$ is a holomorphic weight-five form on $\Gamma(1024)$ vanishing to exponent at least 327681 in $q$. The cusp width is 1024; the valence bound is at most
$$
 \tfrac5{12}[\mathrm{SL}_2(\mathbf Z):\Gamma(1024)]
 =\tfrac5{12}\,1024^3(1-2^{-2})=1024\cdot327680 .
$$
Thus this difference vanishes identically. Its Fourier expansion gives $F=F(2\tau)$, so $F$ is constant and hence zero by its positive weight. This recovers the hypothesis in the Fourier argument using only finitely many indices. No huge Weil-space matrix needs to be evaluated to prove existence.

At each of the finitely many target markings the new Heegner support is disjoint, so a local equation for the lift has initial rational function $c_yR_h(X)^m$ with $c_y\ne0$. The separately normalized directional quotient cancels $c_y$ at each marking and returns the original residue to the $m$-th power; study primes dividing this one fixed $m$ can be excluded. In the full, unnormalized Hecke norm the factors $c_y$ **remain** with their branch multiplicities. This construction neither computes those constants nor proves nonvanishing of the prescribed original power-residue class at unbounded study primes.

