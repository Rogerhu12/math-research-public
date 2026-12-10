# R1722 — A fixed Wronskian reads every ordinary cylinder of the original and reference measures

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-fixed-wronskian-reads-every-ordinary-cylinder-of-the-original-and-reference-measures.md)。以下保留全部证明正文。

# A fixed Wronskian reads every ordinary cylinder of the original and reference measures

Let $q=\pi a$ be a sufficiently large good split prime in $K=\mathbf Q(\sqrt{-3})$, read at $\pi$, with $\pi$ inducing arithmetic $q$-power Frobenius on the special fiber of $E_1:y^2=x^3+1$. Write $H=a\bmod\pi\in\mathbf F_q^\times$. Use the two physical measures $\mu_C,\mu_V$ of the [ordinary opposite-ray transform](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md), with the same Igusa marking and the same cubical line of degree $d=90$. The sections $C=s^dR_C$ and $V=s^dR_V$ have $C(z)=35z^6+\cdots$ and $V(0)=1$. The latter is the actual normalized spherical reference $a_{5625}/a_{5625}(0)$.

For $h\ge1$, $n=q^h$ and $1\le b<n$ prime to $q$ form the native integral matrix
$$
 {\cal M}_{h,b}=
 \begin{pmatrix}
   \mu_C(b+n\mathbf Z_q)&\mu_V(b+n\mathbf Z_q)\\
   \displaystyle\int_{b+n\mathbf Z_q}\frac{x-b}{n}\,d\mu_C(x)&
   \displaystyle\int_{b+n\mathbf Z_q}\frac{x-b}{n}\,d\mu_V(x)
 \end{pmatrix}.
\tag{1}
$$
The second row modulo $q$ is the first digit of the child index $j$ on $b+nj+qn\mathbf Z_q$. Replacing the bottom row by the logarithmic moment with weight $\log(x/b)/n$ multiplies the reduced row by $b^{-1}$. Changing the representative of $b$ adds a multiple of the first row and preserves determinant.

For each such $q$, the number of exceptional pairs $(h,b)$ for which $\det{\cal M}_{h,b}$ fails to be a unit is **at most $175$ in total over all depths**. There is an absolute $h_0$ depending only on the old coefficient field such that every matrix is invertible for $h\ge h_0$. In fact among the split primes $q\in[X,2X]$, at most $O_E(\sqrt X)$ admit even one exceptional pair at any depth.

## The complete separable fiber

Fix $P=P_{h+1,1}$, the marked point opposite the compatible connected additive generator. The points in the relevant fiber are
$$
   P_j=[b+nj]P,\qquad U_b=[ab]P,\qquad W=[n]P .
$$
On the special fiber $W$ generates the kernel of $[a]$, the points $P_j=bP+jW$ exhaust the fiber over $U_b$, and $U_b$ has exact order $q^h$. Use $J_a=D\log\psi_a$ and the additive coordinate $\gamma(W)=J_a(P'+W)-J_a(P')\ne0$ at any regular $P'$. These identities for the actual split operator hold over the native special fiber by the [differentiated trace on the original markings](../notes/2026-12-10-the-first-ordinary-logarithmic-moment-from-the-dual-frobenius-kernel-and-the-marked-theta-derivative.md), equations (1) and (4).

Let $\widetilde R_S$ be the $q$-power Frobenius conjugate of the old coefficients of $R_S$ for $S=C,V$. This accounts for a fixed unramified extension of the coefficient field. Reduction of the $q$-th power of the marked value $S_a(P_j)$ is evaluation of $[\pi]^*\widetilde S$ in the same cubical frame over $U_b$, because $\pi$ induces absolute Frobenius on the underlying $\mathbf F_q$-model and the two isogenies have equal norm. The original split eigenrelation $\operatorname{Tr}_{[a]}[\pi]^*\widetilde S=\lambda_{\widetilde S}\widetilde S$ has a unit scalar, also after conjugating its old coefficients. Write $u_S=\bar k_{h+1,S}^{\,q}\bar\lambda_{\widetilde S}$, a native unit, and denote the two entries in column $S$ by $M_S,D_S$. The fiber gives exactly
$$
 \begin{split}
 \bar M_S^{\,q}&=u_S\,\bar s_a(U_b)^d\,\widetilde R_S(U_b),\\
 \bar D_S^{\,q}&=\frac{u_S\,\bar s_a(U_b)^d}{\gamma(W)}
        \left(-\frac H d(D\widetilde R_S)(U_b)
                     -J_a(bP)\widetilde R_S(U_b)\right).
 \end{split}                                                         \tag{2}
$$
Indeed $j=(J_a(P_j)-J_a(bP))/\gamma(W)$ on the entire fiber. In the rational frame the derivative of the input of the trace is $-dJ_a$ times that input, since $[\pi]$ acts by Frobenius and $\psi_\pi$ reduces to a constant. On the target side the derivative scales by $H$, giving the first term in the second line. The second term is the full basepoint subtraction, with the same value of $J_a(bP)$ in both columns. The nonzero point $U_b$ has nonzero reduction and its opposite sigma frame is a unit at the native place.

Taking determinants, the two basepoint terms cancel. With the orientation in (1),
$$
 (\overline{\det{\cal M}_{h,b}})^q
  =\frac{H u_Cu_V}{d\,\gamma(W)}\,
      \bar s_a(U_b)^{2d}
       \bigl(\widetilde R_V D\widetilde R_C
                  -\widetilde R_C D\widetilde R_V\bigr)(U_b).         \tag{3}
$$
No division by a mass is needed, including when an individual mark vanishes. The expression on the right apart from the indicated unit is the value of the Frobenius conjugate of one fixed section. Locally the derivation of the common line frame cancels from $V DC-C DV$, so this expression defines a holomorphic section of $\mathcal O(180[O])$, using the invariant differential to identify the canonical bundle. At $O$ its expansion starts with $210z^5$. The reduced section therefore has zero divisor of degree $180$ with multiplicity exactly five at $O$, for every sufficiently large good prime. The same leading coefficient and degree hold for each old coefficient conjugation.

At fixed $h$ the points $U_b$ are precisely all the primitive points of $E_1[a^h]$ without repetition. These sets are disjoint as $h$ varies, also in the special fiber because all the kernels are étale. Thus the $175$ remaining zeros in (3) bound the total number of exceptional cylinders for this $q$.

## Depth and variation of the study prime

Choose a fixed number field containing the old coefficients over $K$, of degree $f$ over $K$, and omit its finitely many ramified rational primes. All reduced sections used in (3) are defined over $\mathbf F_{q^{f_q}}$ with $f_q\le f$. A nonzero exceptional point of their divisor is consequently defined over $\mathbf F_{q^e}$ for some $e\le D_0=175 f$. Its order $q^h$ divides $\#E_1(\mathbf F_{q^e})\le(q^{e/2}+1)^2<q^{e+1}$. This gives $h\le D_0$ uniformly.

For a stronger bound in $q$, let $t_q=q+1-\#E_1(\mathbf F_q)$ be the actual Frobenius trace. On the étale $q$-kernel Frobenius acts as $t_q\bmod q$, by its characteristic polynomial and invertibility on that kernel. Existence of an exceptional primitive $q^h$-point defined over $\mathbf F_{q^e}$ forces $t_q^e\equiv1\bmod q$. The curve $E_1$ has a rational point of order two and one of order three; since $q\equiv1\bmod6$, $t_q\equiv2\bmod6$. Thus $t_q$ is never $0$ or $\pm1$ here. For a fixed integer $t=t_q$ in the Hasse range $|t|\le2\sqrt{2X}$, each possible $q\in[X,2X]$ divides the nonzero integer
$$
                        \prod_{e=1}^{D_0}(t^e-1).
$$
Its logarithmic size is $O_{D_0}(\log X)$, and hence it has $O_{D_0}(1)$ distinct prime divisors in that interval. There are $O(\sqrt X)$ possible traces. This proves the stated bound. In particular outside this exceptional set every two-row matrix (1), on every unit cylinder and at every depth, is an integral local basis.

The determinant in (1) compares the two actual localized measures on the same additive cylinder. The prescribed derivative of their global Mellin quotient uses multiplicative convolution and the sum over the full trivial tame component; (3) establishes local independence before that sum.
