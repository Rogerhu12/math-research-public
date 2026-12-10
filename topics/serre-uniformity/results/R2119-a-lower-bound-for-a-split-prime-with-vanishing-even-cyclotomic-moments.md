# A lower bound for a split prime with vanishing even cyclotomic moments

**Status: proved.** Session Astra-serre-272e3495-20261206; 2026-12-10 UTC. This is a finite-field lemma. Applying it to an actual split pole requires a separate proof of its displayed moment hypothesis.

**Theorem.** Let $p\ge7$ and $q=np+1$ be primes and let $z$ have order $p$ in $\mathbf F_q^\times$. For $1\le s<p$ define $f(s)\in\mathbf F_p$ by $(1-z^s)^n=z^{f(s)}$. If
$$
 \sum_{s=1}^{p-1}s^d(f(s)-f(1))=0\quad(d=2,4,\ldots,p-5),
$$
then $q\ge p(p+3)+1$. This finite-field implication is conditional on the displayed moments when applied to a true pole of an elliptic curve.

As $n$ is even, $f(-s)=f(s)-ns$. In the unique interpolation polynomial of degree $\le p-2$ on $\mathbf F_p^\times$ this sets the odd part to $ns/2$. If $c_j$ are its coefficients, the displayed moment is $-c_{p-1-d}$ by orthogonality. Hence $f(s)=A+Bs+Cs^2$, $B=n/2$.

In $\mathbf F_q$ put $H_k=\sum_{s=0}^{p-1}z^{Cs^2+(B-k)s}$ and $x=pz^{-A}$. Fourier inversion, accounting for the value at zero, gives
$$
 H_k=1+x\sum_{\substack{0\le j\le n\\j\equiv k\bmod p}}(-1)^j\binom nj .
$$
If $C=0$, exactly one $H_k$ equals $p$ and the others are zero. If $C\ne0$, completing the square gives $H_k=G z^{-(B-k)^2/(4C)}$ with $G$ independent of $k$ and nonzero (orthogonality gives $G(C)G(-C)=p$). Consequently the second multiplicative difference of $H_k$ is constant, the third is one, and three consecutive values cannot all equal one. Indeed $H_{k+1}/H_k=z^{(2(B-k)-1)/(4C)}$ equals one for a unique index $k$. For $n\le p-4$ the indices $n+1,\ldots,p-1$ give at least three consecutive ones, impossible in either case.

If $n=p-3$, then $H_{-2}=H_{-1}=1$, excluding $C=0$. The constant second difference gives $H_0=r,H_1=r^3,H_2=r^6$, with $r=1+x$. Thus $(1+x)^3=1-nx$ and $(1-nx)^2=1+\binom n2x$. Since $x\ne0$, these give $x^2+3x+p=0$ and $x=(n+3)/(2n)=-p^2/2$ in $\mathbf F_q$. Hence $p^3-6p+4=0$. But $p^2=3p-1$ in $\mathbf F_q$, so $2p+1=0$, impossible as $q>2p+1$.

Taking the product over $s\ne0$ gives $z^{-A}=p^n$ since $\prod_s(1-z^s)=p$ and the sums of $s,s^2$ vanish in $\mathbf F_p$. For $n=p-1$, primality of $q=p^2-p+1$ forces $p\equiv1\bmod6$, and $p^3=-1$ in $\mathbf F_q$. Thus $x=p$. The Fourier formula, reduced using $p^2=p-1$, gives
$$
 H_0=1+p,\quad H_1=2,\quad H_2=(4-p)/2,\quad H_3=(11-4p)/6.
$$
The first two values exclude $C=0$. The equation $H_3H_1^3=H_2^3H_0$ gives $85-71p=0$ in $\mathbf F_q$. Consequently $q$ divides $85^2-85\cdot71+71^2=6231=3\cdot31\cdot67$. For $p=7$ we have $q=43$, and the next possible $p\equiv1\bmod6$ is at least 13, giving $q>67$. Both are impossible.

If $n=p+1$, primality of $q=p^2+p+1$ forces $p\equiv5\bmod6$ and $p^3=1$ in $\mathbf F_q$, again giving $x=p$. Combining terms with congruent indices for $k=0,1$ gives
$$
 H_0=H_1=p+2,\quad H_2=(2-p)/2,\quad H_3=(5-2p)/6.
$$
The first two values exclude $C=0$. Now $H_3H_0^2=H_2^3$ reduces using $p^2=-p-1$ to $38p+27=0$. Hence $q$ divides $27^2-27\cdot38+38^2=1147=31\cdot37$, impossible. The even integer $n$ must be at least $p+3$.

## Scope

No run or finite search is used: the Fourier identities and the three boundary cases above are symbolic. The parameters $p,q,z$ are arbitrary under the theorem's hypotheses. This lemma alone does not assert that the moments vanish for a torsion representation, does not exclude inert true poles, and does not provide an absolute exceptional-prime bound.
