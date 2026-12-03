# Fixed first and second Gaussian difference lifts of the torsion Heegner primitive

Use R67's actual map $f_\ell$, its based elliptic primitive $J=J_\ell$, and its same-marked first radial integral $K_\ell$. The following construction works in the original algebraic parameter $t$. Fix one of R43's prime-to-mark Gaussian split primes $\alpha$, put $\gamma=\alpha/\bar\alpha$ in the chosen orientation, use its algebraic marked correspondence branch $A=A_\gamma$ at the center, and set $\delta u=u\circ A-u$. The tangent of $A$ is $\gamma$. Over the fixed number field of all these data, the triangular equations
$$
       \delta U_1=J,\qquad \delta U_2=U_1,\qquad U_1(0)=U_2(0)=0          \tag{1}
$$
have unique formal solutions in $tK[[t]]$. The diagonal at degree $m>0$ is $\gamma^m-1\ne0$. These definitions use the actual algebraic $A$ and the actual elliptic logarithm, independently of $p$.

## Exact first-shell obstruction

At a sufficiently large inert $p$ let $M=p+1$, let $s_p$ be the order of $\gamma\bmod p$, and put $e_2=p(p+1)$. Use the integral disk, first nodes $C$, period $X=T/B$, and angular projector $P_M$ of R24/R27/R44. Here $C$ also denotes its geometric parameter value. Define $D_X=X\,d/dX$ near the center; it is used for the analytic computation, without changing the definition (1). On any strict closed disk in $v_p(t)>1/e_2$ and any analytic $f$ there, R44's cyclic-averaging proof yields
$$
 \mathcal A_\gamma(f)=\lim_{j\to\infty}\frac1{s_pp^j}
        \sum_{k=0}^{s_pp^j-1} f\circ A^k .
$$
Indeed $A^{s_pp^{j_0}}$ is sufficiently close to the identity in the operator norm of that Tate algebra. After expanding the subsequent averages in the difference from the identity, their coefficients tend to $(-1)^r/(r+1)$ with a uniform geometric majorant times $|r+1|_p^{-1}$; this proves convergence. For $f(0)=0$ its germ in $X$ is $(\log_p\gamma) D_X\delta^{-1}f$, by the finite geometric sum and $\lim_j(\gamma^{ms_pp^j}-1)/(s_pp^j)=m\log_p\gamma$ for every fixed $m>0$. At a first node its value is the average of $f$ on the actual $A$-orbit. Since $\gamma$ is a global nontorsion number, its nonarchimedean logarithm at these unit places is nonzero.

Now suppose $s_p=M$; no principal-unit primitivity is imposed. The cyclic first orbit is then the full first fiber. R67 gives $J(0)=J_{*,\ell}=0$. Thus $\mathcal A_\gamma(J)$ vanishes at $0$ and separately at every first node. The form
$$
            dU_1=(\log_p\gamma)^{-1}\mathcal A_\gamma(J)\,d\log X
$$
is analytic throughout $v_p(t)>1/e_2$: the only possible poles there were the simple logarithmic poles at zero and the first nodes. An analytic 1-form on an open disk has a single centered analytic primitive there (on each smaller closed disk use a still larger interior radius before dividing the coefficients by their indices). Its germ is exactly (1). This proves unconditional continuation of $U_1$ on this full disk.

The arithmetic obstruction to the same continuation for $U_2$ can be read without choosing a branch of any endpoint logarithm. On the slightly enlarged first radial disk of the R67 companion, pull back $K_\ell$ to the $t$-disk. It starts at zero and
$$
                    dK_\ell=-M\, P_M J\,d\log X .
$$
The fixed angular group commutes with $A$. Applying the just-proved cyclic average to $K_\ell$ on that smaller stable disk gives the identity of analytic functions
$$
             \mathcal A_\gamma(K_\ell)=-M\log_p\gamma\, P_M U_1.         \tag{2}
$$
This follows coefficientwise from the formula near $X=0$, then by the identity theorem. At every first node $K_\ell$ has value $K_{*,\ell}$, since the nodes have the same radial coordinate. It follows that the common full-orbit mean of $U_1$ is
$$
                    P_M U_1(C)=-K_{*,\ell}/(M\log_p\gamma).             \tag{3}
$$
Applying the cyclic construction with $f=U_1$, the meromorphic form $dU_2=\mathcal A_\gamma(U_1)d\log X/\log_p\gamma$ has no first-shell logarithmic residues if (3) vanishes, and has a nonzero residue at every first node otherwise. The centered $U_2$ therefore extends holomorphically throughout $v_p(t)>1/e_2$ if and only if $K_{*,\ell}=0$. Necessity also follows by summing $\delta U_2=U_1$ over the finite orbit. R67's nonzero-reference comparison identifies this with the zero of $I_{*,F_\theta}$. An infinite usual primary group forces this zero and thus gives the enlarged lower bound $p^{-1/(p(p+1))}$ on the $t$-radius of the **fixed** $U_2$. R43 supplies a finite table and a divergent sum of $\log p/p$ for the tame-full primes of at least one fixed entry. There is no assertion about the heights of those primes in the next coefficient estimate.

## The arithmetic cost in the original algebraic parameter

Put $u_{k,m}=[t^m]U_k$. For a finite place $v\mid p$ write $v(p)=1,\ w_v=[K_v:\mathbf Q_p]/[K:\mathbf Q]$, with the corresponding weights at infinity. At good places the algebraic differential $dJ$ has integral local $t$-expansion, so $m[t^m]J$ is integral. Hence the common denominator through $n$ at all good places divides ${\rm lcm}(1,\ldots,n)$, whose logarithm is $O(n)$ by the elementary Chebyshev bound. At the finitely many excluded places the local analytic positive radius gives $O(n)$ weighted logarithmic cost. At the complex places likewise the regular original differential has positive local radius. In this sense the elliptic forcing in the original parameter has exponential arithmetic size, without a factorial denominator.

At any good finite place the truncated matrix $D_n$ of $\delta$ on $tK[[t]]/(t^{n+1})$ is integral upper or lower triangular (depending on basis order). Its determinant is $\prod_{j=1}^n(\gamma^j-1)$. Thus the maximum negative valuation of the coefficients of $U_k$ is bounded by the forcing's common denominator valuation plus $k\sum_{j\le n}v(\gamma^j-1)$. Summed over $p\le n$ this proves
$$
 \sum_{p\le n}\sum_{v\mid p}w_v\,\max_{m\le n}(-v(u_{k,m}))_+\log p
                       =O_{\alpha,J}(n^2/\log(2n)).                     \tag{4}
$$
Indeed, at good unramified odd $p$ with residual order $r$, only multiples $j=rj'$ occur and $v(\gamma^j-1)=v(\gamma^r-1)+v_p(j')$. The contribution of the first term per rational prime is $O_\alpha(n)$: $v(\gamma^r-1)\log p\le\log |N_{\mathbf Q(i)/\mathbf Q}(\alpha^r-\bar\alpha^r)|=O_\alpha(r)$ at these primes, and there are $\lfloor n/r\rfloor$ multiples. The extra term costs $O(n\log n)$ in all, using $\sum_{p\le n}(\log p)/(p-1)\ll\log(2n)$. There are $O(n/\log(2n))$ primes up to $n$. At the finitely many excluded places one may instead linearize in the convergent characteristic-zero germ $X$ with convergent inverse near zero. For $|\gamma|_v=1$, the denominator loss on the diagonal is $O_{\alpha,v}(\log(m+1))$ by the fixed local logarithm and the finitely many nonresonant residues. For $|\gamma|_v\ne1$ the inverses of $\gamma^m-1$ are bounded. Hence $U_k$ has positive local radius, giving $O(n)$ for these finitely many places. The same conclusion holds at all complex embeddings since $|\gamma|=1$ and the inverse small divisor there grows at most polynomially by the logarithm bound used in R46/R47.

For clarity the exact missing contribution for $p>n$ is known. Let $j_m=[X^m]J(t(X))$; (1) in this auxiliary coordinate gives $j_m/(\gamma^m-1)^k$. At any good $p>n$, the change to $X$ and its inverse preserve the integral truncated lattice in all degrees through $n$. For $B$ and $T$ this follows from the Picard–Fuchs recursion: the coefficient of degree $r<p$ has denominators with factors $r,r-1$ only in the recursion leading to that degree, and $X=T/B$ has unit linear term. Consequently
$$
 \max_{m\le n}(-v(u_{k,m}))_+
   =\max_{1\le m\le n}\bigl(kv(\gamma^m-1)-v(j_m)\bigr)_+ .             \tag{5}
$$
Zero coefficients have valuation $+\infty$. In particular the unproved divisibility in the angular numerators has **reappeared as the integral cokernel test of the original triangular operator**. In the good algebraic coordinate the forcing bound preceding (4) does not control positive large-prime valuations of these discrete orbit tests. For instance, when $r\le n$ is the exact order and $p>n$, the functional extracting degree $r$ of $\sum_{j=0}^{r-1}J(A^j(t))$ modulo $v$ is exactly $rj_r$: the geometric sum kills all degrees below $r$ and $X=t+O(t^2)$. Thus this obstruction is present without ever writing a denominator in the definition of (1).

The possible, uncancelled-by-design mass from the Lucas factors is $O_\alpha(n^2)$. R47's quadratic supplement proves that even the factors from the degrees $n/2<r\le n,\ 4\mid r$, with primes $p>n$, have candidate logarithmic mass $(3\log N\alpha/(16\pi^2))n^2+O_\alpha(n^2/\log n)$. This is before the true $v(j_r)$ in (5) is subtracted. It gives neither a lower bound for the actual denominator nor the $o(n)$ summed tail required there by André. At the largest-prime places of (5), $r\le n<p$; a tame-full inert order $p+1$ cannot occur. Thus the real continuation in (3) does not by itself control (5). Nor can the thirteen separate equations (1) be viewed as simultaneous equations $(A_{\gamma_i}^*-1)U=J$ for one fixed $U$. That would impose $\gamma_i^m=\gamma_j^m$ at every supported $j_m\ne0$, impossible for any positive such $m$ since their valuations at the distinct defining Gaussian primes separate these independent numbers. Composing the commuting operators gives the product of their diagonal factors. No common-denominator cancellation is asserted for that different germ.

These estimates implement the elliptic forcing in the algebraic parameter itself, including its genuinely smaller known numerator denominators, and give the exact arithmetic and analytic consequences of the original bad-prime assumption. They do not establish an infinite-prime nonzero central reading.