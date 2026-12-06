# R475. An effective high-frequency arithmetic gate including the subprincipal phase

**Proved arithmetic lemma and conditional operator consequence.** Fix
$$
 \alpha=-\frac{127+\sqrt5}{278},\qquad
 139\alpha^2+127\alpha+29=0.                         \tag{1}
$$
This is the quadratic irrational proposed for the return of the [whole twofold candidate](../notes/2026-12-06-e68bc6c3-amplitude-twofold-fourth-order-closed-image-and-ray-return.md). The lemma below includes a phase correction of order $1/j$; it does not discard that correction as smaller than a Diophantine divisor.

It does **not** assert that the current candidate has this exact rotation number, a proved Jacobi normal form, a prescribed Maslov phase, or a bounded remainder. Its current piecewise cubic radial $u$ has only continuous $k=-u'$, so neither the smooth-turning-point phase nor a scalar subprincipal normal form has been established for that input. The complete negative propagation, both positive polar responses, actual coefficient interval and error bounds still have to be supplied on one genuine metric. The input may be changed to a smoother metric before applying this result.

## 1. Integer identities and the two arithmetic lattices

For $\chi\in\{0,1/2\}$ put
$$
 \mathcal L_0=(\mathbb Z\setminus\{0\})/\sqrt5,\qquad
 \mathcal L_{1/2}=(2\mathbb Z+1)/(4\sqrt5).
$$
For an integer $j\ge1$, an integer $m$ and
$$
 \delta=j\alpha-m-\chi,\qquad s=j\delta,
$$
there is an $\ell\in\mathcal L_\chi$ such that the exact equality
$$
 s-\ell=-\frac{139}{\sqrt5}\frac{s^2}{j^2}             \tag{2}
$$
holds.

Indeed, when $\chi=0$,
$$
 N=139m^2+127mj+29j^2
   =\sqrt5\,s+139s^2/j^2 .
$$
Here $N$ is a nonzero integer. It cannot vanish for $j\ne0$, since the two roots of $139x^2+127x+29$ are irrational. Take $\ell=N/\sqrt5$. For $\chi=1/2$,
$$
 D=139(2m+1)^2+127(2m+1)(2j)+29(2j)^2
   =4\sqrt5\,s+556s^2/j^2 .
$$
The integer $D$ is odd; take $\ell=D/(4\sqrt5)$. This proves (2) in both cases. In particular the possible bounded accumulation values of $j(j\alpha-m-\chi)$ lie in the indicated discrete set. This is only a sufficient spectral separation device: no claim that every point of either lattice occurs as an accumulation value is needed.


The same arithmetic proof works for any integers $A>0,B,C$ with $B^2-4AC=5$ and $A$ odd, using $\alpha=(-B-\sqrt5)/(2A)$. The lattices are unchanged, and every occurrence of $139$ in (2), (3) is replaced by $A$; the rational cutoff becomes $J^2\ge2AM^2/\eta$. Indeed $Q(m,j)=Am^2+Bmj+Cj^2=\sqrt5s+As^2/j^2$, while the half-integer numerator is odd because $A$ is odd. This covers the prospective threefold targets $-(587+\sqrt5)/902$ and $-(769+\sqrt5)/1178$, from $(A,B,C)=(451,587,191)$ and $(589,769,251)$. Their actual geometric return and subprincipal interval still require their own proof.

## 2. A uniform finite cutoff

Let $B$ be a compact real interval, and suppose
$$
 |b|\le B_*\quad(b\in B),\qquad
 \operatorname{dist}(B,\mathcal L_\chi)\ge\eta>0.
$$
Take any sequence of real numbers $b_j\in B$ and any real remainders satisfying $|e_j|\le R/j^2$. Thus an interval enclosure of the subprincipal coefficient suffices; it need not be evaluated exactly or even constant in $j$ for this lemma.

Set $M=B_*+\eta$ and choose an integer $J\ge1$ with
$$
 J\ge\frac{4R}{\eta},\qquad
 J\ge2M\sqrt{\frac{139}{\sqrt5\,\eta}}.                \tag{3}
$$
Then every $j\ge J$ satisfies
$$
 \operatorname{dist}\left(j\alpha+\frac{b_j}{j}+e_j,
                         \mathbb Z+\chi\right)
 \ge\frac{\eta}{2j}.                                 \tag{4}
$$

For otherwise choose $m$ for which the left-hand expression is smaller than $\eta/(2j)$. With $s$ as above,
$$
 |s+b_j+je_j|<\eta/2,\qquad
 |s|<B_*+\eta/2+R/j\le B_*+3\eta/4<M.
$$
Identity (2) and (3) give $|s-\ell|<\eta/4$. Consequently
$$
 |b_j+\ell|
 \le |b_j+s+je_j|+|je_j|+|s-\ell|<\eta.
$$
Both lattices are symmetric under sign, so this contradicts the stipulated distance of $B$. All inequalities concern the complete infinite integer tail, not a finite sampling of frequencies.

For a version using only rational bounds in the cutoff, one can replace the second condition in (3) by $J^2\ge278M^2/\eta$, since $\sqrt5>2$. As a transparent half-integer example, $B=[-1/50,1/50]$ permits $\eta=9/100$, because $1/(4\sqrt5)>11/100$. Then
$$
 J\ge\max\{7,\lceil400R/9\rceil\}
$$
is sufficient. This numerical interval is an example of the gate, **not** a computed subprincipal interval for the present geometric candidate.


### A slower remainder supplied by a turning-point estimate

For any fixed $\varepsilon>0$, the same conclusion (4) holds if the hypothesis on the phase remainder is instead
$$
 |e_j|\le R/j^{1+\varepsilon},
$$
provided the first condition in (3) is replaced by
$$
 J\ge(4R/\eta)^{1/\varepsilon}.                     \tag{3a}
$$
The other condition is unchanged: the proof uses the phase remainder only through $j|e_j|\le\eta/4$. In particular an independently proved $O(j^{-4/3})$ phase remainder corresponds to $\varepsilon=1/3$. This variant does not assert that such a turning-point estimate has already been proved for the present geometric input.

## 3. Divisors and a genuinely smaller operator remainder

Define the diagonal return divisors
$$
 d_j=1-\exp\!\left(2\pi i
             \left(j\alpha+\frac{b_j}{j}+e_j-\chi\right)\right).
$$
Using $|\sin(\pi t)|\ge2|t|$ for $|t|\le1/2$, (4) implies
$$
 |d_j|\ge2\eta/j,\qquad j\ge J.                     \tag{5}
$$
For the sine divisor itself the corresponding lower bound is $\eta/j$.

On sequences supported in $j\ge J$, use
$$
 \|v\|_s^2=\sum_{j\ge J}j^{2s}|v_j|^2.
$$
The diagonal inverse therefore obeys
$$
 \|D^{-1}f\|_s\le(2\eta)^{-1}\|f\|_{s+1}.           \tag{6}
$$
The loss of one derivative is retained in this statement. For finitely many lower frequencies, a nonvanishing lower bound has to be checked separately.

Here is a precise way to absorb a remaining nondiagonal term **after** a valid normal form has been constructed. Suppose an actual operator $\mathcal R$ has
$$
 \|\mathcal R v\|_{s+2}\le K_s\|v\|_s .
$$
Let $\Pi_J$ denote the complete high-frequency projection. Then
$$
 \|D^{-1}\Pi_J\mathcal R\Pi_J\|_{s\to s}
       \le\frac{K_s}{2\eta J}.
$$
If $J\ge K_s/\eta$, the Neumann inverse exists on the high subspace, and the solution of
$$
 (D+\Pi_J\mathcal R\Pi_J)v=f
$$
satisfies $\|v\|_s\le\eta^{-1}\|f\|_{s+1}$. Its domain is the graph domain where the displayed left-hand side lies in the required data space; no false assertion that the diagonal itself gains a derivative is being made.


More generally, if $\|\mathcal Rv\|_{s+1+\varepsilon}\le K_s\|v\|_s$ with $\varepsilon>0$, then the same argument gives
$$
 \|D^{-1}\Pi_J\mathcal R\Pi_J\|_{s\to s}
 \le K_s/(2\eta J^\varepsilon).
$$
It is enough to impose $J^\varepsilon\ge K_s/\eta$. In the possible Airy remainder case $\varepsilon=1/3$, this is $J\ge(K_s/\eta)^3$. The positive excess of smoothing over the one-derivative small-divisor loss is what is used; an unbounded same-order term cannot be absorbed by this statement.

After this high block is established, finite-low to high couplings must be included in the actual finite Schur complement. If they are denoted by $A,B_{\rm lh},C_{\rm hl}$ and the established high block by $T_{\rm h}$, that complement is
$$
 A-B_{\rm lh}T_{\rm h}^{-1}C_{\rm hl}.
$$
Its genuine invertibility, the norms of these couplings, and all excluded geometric and period rows are additional obligations. In particular an inverse of a finite Fourier truncation is not this Schur complement.

## 4. What remains in the geometric application

A complete application must identify the actual canonical return and phase of the Jacobi boundary problem, prove a valid conjugation on its fixed domain, bound its complete subprincipal coefficient in an interval avoiding the appropriate lattice, and bound the residual operator in the norm used above. A nonzero constant turning-point phase other than the proved $\chi$ cannot be moved into $b_j/j$. Derivative jumps at internal interfaces also require their own scattering analysis or a new smooth input; they do not disappear because the nonlinear collocation residual is small.

The exact rotation-number condition, finite block, full nonlinear correction and complete closed geometry remain open for the macroscopic candidate. The present result pays the infinite arithmetic part once those specific analytic data are available.
