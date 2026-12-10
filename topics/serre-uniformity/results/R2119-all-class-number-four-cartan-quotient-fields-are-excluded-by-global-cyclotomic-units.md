# No class-number-four Cartan quotient: an absolute circular-unit vector and an outer Frobenius sieve

**Proved, including a finite calculation.** For every non-CM elliptic curve $E/\mathbf Q$ and every exceptional prime $p>37$, the ordinary class number of its actual quadratic Cartan field is **not four**. This removes all seven necessary candidates of [the ramified sign theorem](R2119-common-ramified-signs-and-the-seven-class-number-four-candidates-at-depth-one.md). We allow arbitrary rational $j$, including any true poles. The argument below is also a test for other pairs with the indicated cyclotomic class-number hypothesis.

Fix a rational elliptic curve without complex multiplication, a nonsplit-normalizer exceptional prime $p>37$, and its actual quadratic rotation field $K$. At any prime $q=1\bmod p$ inert in $K$ the original curve is potentially good and every degree-one Frobenius has trace zero modulo $p$. The result below compares *the same global cyclotomic-unit class* at all such $q$; independent Hasse tests at the individual $q$'s do not impose this condition. No bound on the denominator of $J=j(E)$, on its number of primes, or on its valuations is used.

The motivating reference is [H. Zheng, *Rational points on $X_{\rm ns}^+(41)$ and global Kummer localization on $X_{\rm ns}^+(43)$* (2026 preprint), §§2 and 5](https://hexagonmath.org/pdf/2612.00570v1), which discusses the earlier modular-unit method of Jaswal. We do not use any claimed localization, rank, local uniqueness, or computation in that manuscript. Here we prove the absolute descent and exhaust the outer Cartan reductions for the given $K$ directly.

## 1. An absolute class, including at every pole

Identify $E[p]$ as an $\mathbf F_p$-vector space with $\mathbf F_{p^2}$ so that its actual Cartan acts by multiplication. Its norm form $Q$ has $Q(gv)=\pm\det(g)Q(v)$ for its linear normalizer, with the minus sign on the semilinear coset. Let $I=\mathbf F_p^\times/\{\pm1\}$, choose representatives $1,\dots,(p-1)/2$, let $F=\mathbf Q(\zeta_p)^+$, and take an even $0<k<p-1$. The shell $[Q(v)]=n$, $v\ne0$, contains $2(p+1)$ vectors for every $n\in I$. Choose integers $e_n=n^k\bmod p$ whose sum is exactly zero: the sum of the residues is zero by character orthogonality. On any rational Weierstrass equation define
$$
       W_k(E)=\prod_{n\in I}\prod_{[Q(v)]=n}\psi_3(v)^{e_n},
$$
where $\psi_3$ is the third division polynomial. The values are nonzero. Weierstrass changes rescale every factor by the same nonzero constant, which cancels. The product lies in $F^\times$, since every $g\in G_F$ has determinant $\pm1$ by the Weil pairing and preserves each shell. Two zero-sum lifts at the same weight give a quotient in $F^{\times p}$. For $\sigma_d(\zeta_p)=\zeta_p^d$ the norm shells are permuted by $[n]\mapsto[dn]$. Reindexing gives
$$
                  \sigma_d[W_k]=d^{-k}[W_k]
                  \qquad\text{in } F^\times/F^{\times p}.
$$
Indeed the difference between the two zero-sum exponent vectors, after choosing any integer for the eigenvalue, is $p$ times another zero-sum vector. This proves the eigenspace assertion for the *absolute* value, without a CM base point.

At any prime $\ell\ne p$ of potentially good reduction evaluate on a good smooth model over a finite extension supporting all the labels. The rational function $\psi_3$ has horizontal divisor $[3]^*(O)-9(O)$; a change of integral model can only contribute a common vertical factor. The smooth special fiber is geometrically irreducible. More explicitly the relative Cartier divisor $[3]^*(O)-9(O)$ on the good elliptic scheme has that generic divisor and its two horizontal terms are finite flat. All nonzero prime-to-$\ell$ $p$-torsion sections remain of exact order $p$ and miss both terms on the special fiber, also at $\ell=2,3$. Thus every $\psi_3(v)$ has the same valuation and $W_k$ has valuation zero downstairs.

At a true pole take a quadratic Tate twist if required, and write in a splitting extension the Tate parameter as $t^p$. Its valuation over the original field equals the pole order $m_\ell=-v_\ell(J)>0$, and $p\mid m_\ell$ by the actual Tate inertia criterion. In this sentence it is the Tate parameter $t^p$ whose valuation is $m_\ell$, so in base-field valuation units $v(t)=m_\ell/p$. Write torsion coordinates $u=\zeta_p^b t^a,\ 0\le a<p$. Up to one common factor $\psi_3(u)$ equals $u^3\theta(u^3;t^p)/\theta(u;t^p)^9$, with $\theta(u;T)=(1-u)\prod_{n\ge1}(1-T^nu)(1-T^n/u)/(1-T^n)^2$. This follows by the functional equation $\theta(Tu;T)=-u^{-1}\theta(u;T)$, the elliptic divisor of the resulting function and uniqueness up to a constant. Put $3a=ph+r,\ 0\le r<p$. Its $t$-order is
$$
                   w(a)=3a-p h(h-1)/2-hr.
$$
For $a>0$ one has $r>0$, and the leading coefficient is a sign times a root of unity. For $a=0,\ b\ne0$ it is a root of unity times $(1-\zeta_p^{3b})/(1-\zeta_p^b)^9$. All leading coefficients are $\ell$-units, including at $\ell=2,3$. Therefore the valuation at any place above $\ell$ equals $m_\ell/p$ times the corresponding integer shell-order sum, in the original valuation normalization. The factors common to all labels, including the change to Tate coordinates, cancel. This comparison applies at every split or inert true pole, irrespective of the ramification degree of the auxiliary field used for the computation. $F/\mathbf Q$ is unramified outside $p$.

Choose the usable $k$'s by checking
$$
       \sum_{x,y\in\mathbf F_p}(x^2-\nu y^2)^k w(x)=0\pmod p
       \tag{1}
$$
for a nonsquare $\nu$; the zero vector contributes zero. In every possible Tate basis the first label is a nonzero linear functional. Multiplication by $\mathbf F_{p^2}^\times$ acts transitively on the nonzero dual vectors and rescales $Q$ by its norm. Thus every basis and every cusp has zero in (1), including when $Q$ itself is rescaled. The preceding valuation computation proves $[W_k]\in F(S,p)$, where $S$ is the singleton over $p$ and $F(S,p)$ consists of elements with all other valuations divisible by $p$.

For the primes used here $p\nmid h(F)$ by J. P. Buhler and D. Harvey, [*Irregular primes to 163 million* (2009), Kummer–Vandiver verification](https://arxiv.org/abs/0912.2121). Consequently $F(S,p)$ modulo $p$-th powers is the group of $S$-units modulo their $p$-th powers: the ideal away from $S$ with valuations divided by $p$ has trivial class in the localized class group. Each character of $G=\operatorname{Gal}(F/\mathbf Q)$ occurs once in this group. Indeed the logarithmic embedding for ordinary units gives the regular representation minus the trivial representation over $\mathbf R$. The valuation at the single prime above $p$ supplies one trivial summand (the rational number $p$ already has nonzero valuation). This determines the rational character, and after tensoring the free part with $\mathbf Z_p$ the character idempotents are integral since $|G|=(p-1)/2$ divides $p-1$. Each summand has rank one and retains dimension one on reduction; there is no $p$-power torsion.

Write $\eta_b=(1-\zeta_p^b)(1-\zeta_p^{-b})$. These are $S$-units and the vector $\sum_{b\in I}b^k[\eta_b]$ has character $d^{-k}$. For each weight actually used this vector is nonzero, as witnessed by a nonzero $H_q(k)$ in (3) below at the first probe. This direct test avoids any index assumption about an entire system of units. In particular a single number $c_k\in\mathbf F_p$ satisfies
$$
                 [W_k]=c_k\sum_{b\in I} b^k[\eta_b].
                 \tag{2}
$$
The vector $c=(c_k)$ is independent of the auxiliary prime.

## 2. Exhausting the local outer actions

Take $q\equiv1\bmod p$ inert in the specified $K$. A potentially multiplicative curve, after its scalar quadratic twist, would have on any Frobenius both Tate eigenvalues equal to 1. Since the residual normalizer has order prime to $p$, this would be a scalar, contradicting the outer quotient. Thus the curve is potentially good. Choose a degree-one Frobenius lift $g$ inducing a good model with residue field $\mathbf F_q$. One can in fact use any chosen such lift: quotient the local Galois group by the kernel of the finite action of geometric inertia on a prime-to-$q$ Tate module. The closed subgroup generated by the image of $g$ maps isomorphically onto $\widehat{\mathbf Z}$ because its generator has residue degree one. It has finite index, and the corresponding totally ramified extension has good reduction by the Néron–Ogg–Shafarevich criterion. Passing to this model preserves all labelled evaluations with their cancelling common factors. The residual $g$ is outer and has determinant 1, trace 0 and $g^2=-I$. In particular all the marked $x$-coordinates are defined over $\mathbf F_{q^2}$.

Fix an arbitrary primitive $p$-th root $z\in\mathbf F_q$, thereby choosing a place of $F$; set $\lambda(s)=\log_z(s^{(q-1)/p})$. Then (2) gives, wherever the chosen model is reduced,
$$
       \lambda(W_k)=H_q(k)c_k,\qquad
       H_q(k)=\sum_{b\in I}b^k\lambda(2-z^b-z^{-b}).
       \tag{3}
$$
For computations on the quadratic field use $s\mapsto2^{-1}\log_z(s^{(q^2-1)/p})$, which restricts to $\lambda$ on $\mathbf F_q$. The shell products have the same reduction as on the smooth model. Formula (3) is unaffected by different choices of $z$ at different primes: the evaluation of each side uses the same chosen place there.

The certificate enumerates every $j$ in $\mathbf F_q$. For each generic $j$ the equation $A=3t,\ B=2t,\ t=j/(1728-j)$ suffices: the other form is a quadratic twist, which multiplies the labelled $\psi_3$ by a common scalar and changes Frobenius by a central sign. At 0 and 1728 the code takes all sextic and quartic twist classes respectively. It counts the points exactly via $a=-\sum_x(\frac{x^3+Ax+B}{q})$ and retains every $p\mid a$. It uses only $q\not\equiv1\bmod p^2$; all the listed primes $p$ are 3 modulo 4. On the quadratic twist over $\mathbf F_{q^2}$ by any nonsquare $s$ the whole $p$-torsion is rational, because the original $q^2$-Frobenius is $-I$ there. Its group order is $(q-1)^2+a^2$, divisible by $p^2$ exactly: if $p^2$ divided both first quotients this assertion would need revisiting, but here $(q-1)/p\ne0\bmod p$ and $-1$ is a nonsquare. Thus multiplying by the group order divided by $p^2$ and scanning all quadratic-field $x$-values gives a basis. One square-root sign suffices for every $x$, since subgroup membership is unchanged under inversion. The scan $x=(j(q+1)+17)\bmod q^2$ permutes the field encodings. Actual orders, basis independence, the full number of signed labels, and the recovered Frobenius trace and determinant are independently checked inside the code.

In the twist coordinates just used, $x_E=x_{\rm tw}/s$; the true Frobenius therefore sends a signed $x_{\rm tw}$ to $s\,x_{\rm tw}^q/s^q$. Its actions on a basis and its sum determine a single matrix $A_q$ up to overall sign. All comparisons below are invariant under this sign. A simultaneous isomorphism or linear change of marked basis preserves the data once the norm form is transported; for each chosen basis the actual anisotropic form, modulo a scalar, has the shape
$$
         Q'(i,j)=i^2+hij+bj^2,\qquad
              \left({h^2-4b\over p}\right)=-1.
$$
All such forms are enumerated. The necessary outer test $Q'(A_qv)=-Q'(v)$ is checked on $(1,0),(0,1),(1,1)$, which determine an entire quadratic form in odd characteristic. Therefore the real $c$ must satisfy (3) for some enumerated signed model and form, up to the rescaling $(y_k)\mapsto(d^ky_k)$, $d\in\mathbf F_p^\times$. Indeed a transported norm form differs from its normalized representative by such a scalar. This relaxes the finite-field conditions and avoids having to select a symplectic basis. Evaluating the weight with the displayed polynomial $\psi_3(X)=3X^4+6AX^2+12BX-A^2$ on the twist is legitimate: its isomorphism to the original curve multiplies all evaluations by the same fourth power of $s$, and $\sum_{i,j}Q'(i,j)^k=0\bmod p$.

At the first probe discard any coordinate with $H_q(k)=0$; at all later probes keep the same coordinates, including the equation $\lambda(W_k)=0$ whenever a later multiplier vanishes. Representatives of scaling orbits are chosen lexicographically, testing $d=1,\dots,(p-1)/2$, sufficient for even weights. Starting with the absolute candidate vectors from the first probe, retain each at the next probe exactly when its coordinatewise product with $H_q$ has an enumerated local orbit. An empty set expressly rules out the original pair. Any nonempty set is only a necessary condition. Each probe can be duplicated without external tables: the source uses trial-division primality, finite-field arithmetic and basis/order tests, with no probabilistic search, external computational algebra or guessed Frobenius orientation.

## 3. Exhaustion and reproduction

The script takes even $k$ from 2 through $\min(18,(p-3)/2)$ satisfying (1), additionally dropping $3^{2k+2}=1\bmod p$ (discarding an equation only enlarges the test). In fact (1) holds throughout that range by summing over $y$ first: every exponent $2j$ is strictly smaller than $p-1$. At initialization it requires at least four nonzero $H_q(k)$ and uses just the visible weights. It takes the primes $q\le20000$ in increasing order subject to the displayed local conditions. For each of the seven input pairs, here is the list of probes up to and including the one at which the common vector becomes impossible:
$$
\begin{array}{c|r|l}
 D&p&q\\\hline
168&47&283,659,941\\
228&71&1279,5113,7243,7669\\
372&83&167,4483,8467,9463,9629\\
532&59&1063,3541,4603\\
708&47&659,1129\\
708&83&499,1163,5147,5479,9629\\
1012&43&173,431,947
\end{array}
$$
Here $-D$ is the field discriminant. These seven empty intersections prove the theorem by the exhaustive ramified-sign reduction.

[Exact script at 6699a602ac0be009da30613cf02fed63c3352799](https://github.com/Rogerhu12/math-research-public/blob/6699a602ac0be009da30613cf02fed63c3352799/topics/serre-uniformity/scripts/serre-class-four-global-units.cpp), [public Actions run 48534111594, job 149108807328](https://github.com/Rogerhu12/math-research-public/actions/runs/48534111594/job/149108807328). Compile with `g++ -std=c++17 -O3 topics/serre-uniformity/scripts/serre-class-four-global-units.cpp -o check`, run `./check` without arguments. SHA-256 of stdout: `6bafc8909696c7648e369dcc494f42ee068bae5fea3c1da6d063148067ab34bc`. A separate positive control `./check 4 43` for the Gaussian field retains two possible vectors up to scaling after ten probes, stdout SHA-256 `df5b0a7c877f97b78c0f057aea51c42a3bfbbeea7dd8484028dd273ee41e2247`. The control is not a premise of the proof.
