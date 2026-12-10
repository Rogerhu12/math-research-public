# The odd critical CM carrier of the marked elliptic cup and its integral Eisenstein specialization

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and let $p>7$ split in $K$. Choose $\mathfrak p=(\pi)$ and $\pi\bar\pi=p$. Use arithmetic Frobenius and the embedding at $\mathfrak p$. Write $\psi_p,\bar\psi_p$ for the characters on the two integral CM Tate lines of $E$. Their product is $\chi_{\rm cyc}$. The marked elliptic cup has coefficient $\bar T=\mathbf Z_p(\bar\psi_p)$, input $v_0=\pi/\bar\pi$, and odd central sign at $p$. We exhibit a weight-two CM system at the levels $Y(p^a,90p^a)$ with this sign and coefficient. The realization uses a character twist on $G_K$. We compute its critical slope, its integral Eisenstein specialization, and its tangent on the two actual prime units. See [the marked elliptic cup](2026-12-10-the-original-marked-elliptic-cup-as-a-difference-of-two-cm-specializations-of-katos-siegel-unit-class.md) and [the torus coordinate and the central sign](2026-12-10-a-primitive-torus-coordinate-of-the-marked-cm-divisors-and-their-exact-central-sign.md).

## Removing the old conductor

Let $\omega$ be the Teichmüller character of $\mathbf Z_p^\times$ and put $\langle u\rangle=u/\omega(u)$. Set $\widetilde\alpha=\omega\circ\psi_p$. For ideals away from the conductors the algebraic Hecke character $\psi$ of $E$ has $\psi((x))=\epsilon(x)x$, where $\epsilon(x)\in\mu_6$. Its conjugate has value $\epsilon(x)^{-1}\bar x$. All sixth roots of unity are Teichmüller units at $\mathfrak p$. Hence the algebraic Hecke character corresponding to $\bar\psi_p\widetilde\alpha$ extends across the entire old conductor:
$$
                 \nu((x))=\bar x\,\omega(x),\qquad ((x),\mathfrak p)=1.
                                                                    \tag{1}
$$
The value is independent of the generator because $\bar u\,\omega(u)=1$ for $u\in\mu_6$. Since $K$ has class number one, (1) defines it on every ideal prime to $\mathfrak p$. Its infinity type in this convention is $(0,1)$ and its exact finite conductor is $\mathfrak p$, as seen from the nontrivial residual character at that prime.

The classical theta series of $\nu$ is a normalized cuspidal eigenform of weight two, level $3p$ and nebentype $\chi_K\omega$. Indeed $\nu((r))=r\omega(r)$ on rational $r$ and the conjugate infinity types differ. One can equally form the holomorphic series of $\nu^c$ and conjugate the index ideals. The sole $p$-Euler root is $\nu(\bar{\mathfrak p})=\pi\omega(\bar\pi)$, of valuation one. The local central $-1$ at $p$ acts by $-1$. The old conductor divides $90$. Twisting the marked CM summand of the induced representation over $K$ by $\widetilde\alpha^{-1}$ gives $\bar T\otimes\mathbf Q_p$. On the subgroup fixing the Weil component of the two original marked CM sections, the finite coefficient weight $\psi_p^{-1}\chi_{\rm cyc}^{-1}\bmod p$ equals $\widetilde\alpha^{-1}\bmod p$. Thus the character on the divisor permitted by this component agrees with the one used on the marked line.

## The integral system

For $a\ge1$ take $\Gamma_a=(1+p\mathbf Z_p)/(1+p^a\mathbf Z_p)$ and $R_a=\mathbf Z_p[\Gamma_a]$. Denote the class of a principal unit by $[u]_a$. In the following sums every nonzero integral ideal $(x)$ prime to $\mathfrak p$ occurs once:
$$
 \begin{split}
       f_a(q)&=\sum_{(x)}\bar x\,\omega(x)[\langle x\rangle]_a q^{Nx},\\
       h_a(q)&=\sum_{(x)}\langle x\rangle^{-1}[\langle x\rangle]_a q^{Nx}.
 \end{split}                                                       \tag{2}
$$
The sums are independent of the generators, integral, and compatible under $R_{a+1}\to R_a$. With $\vartheta=q\,d/dq$ they satisfy
$$
                   \vartheta h_a=f_a,\qquad
 U_p h_a=\langle\bar\pi\rangle^{-1}[\langle\bar\pi\rangle]_a h_a,\qquad
 U_p f_a=\pi\omega(\bar\pi)[\langle\bar\pi\rangle]_a f_a.             \tag{3}
$$
Multiplication by $\bar{\mathfrak p}$ bijects the ideals of norm $n$ occurring in (2) with those of norm $pn$, and $Nx/\langle x\rangle=\bar x\omega(x)$. At a finite-order character $[u]_a\mapsto\xi(u)$ the first series is the classical cusp form for $\nu((x))\xi(\langle x\rangle)$. Its level is $3p^j$, where $j=1$ for $\xi=1$ and $p^j$ is the exact conductor of $\xi$ otherwise. All are available at $Y(p^a,90p^a)$ and retain the odd local center. The second sum has a weight-zero ordinary interpolation: replace $\langle x\rangle^{-1}$ by $\langle x\rangle^k$, $k\in\mathbf Z_p$. At positive integers $k\equiv0\bmod(p-1)$ these specialized sums are classical ordinary CM theta series of weight $k+1$ with the $\mathfrak p$ factor omitted. For $\xi=1$ this is the ordinary stabilization of the unramified form. Such $k$ approach $-1$ $p$-adically. The factors $\langle x\rangle^k$ approach $\langle x\rangle^{-1}$ uniformly in the integral $p$-units $x$ and the nonarchimedean triangle inequality preserves the bound for every coefficient sum. This proves the asserted interpolation without projecting $f_a$ to slope zero. See [the classical CM family constructions](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.816.pdf).

The evaluation
$$
     {\rm sp}_a:R_a\longrightarrow\mathbf Z/p^a,\qquad [u]_a\mapsto u\bmod p^a
$$
is a ring homomorphism at every depth. Let $e_K$ be the weight-one theta series of the trivial ideal character normalized by the count of integral ideals of each positive norm. Put $V_p e(q)=e(q^p)$. The constant cancels in $e_K^{\rm ord}=(1-V_p)e_K$. Ideal by ideal,
$$
                {\rm sp}_a(h_a)=e_K^{\rm ord},\qquad
                {\rm sp}_a(f_a)=\vartheta e_K^{\rm ord}\pmod {p^a}.     \tag{4}
$$
At $n=p^t m$, $p\nmid m$, the coefficients on the right are $\sum_{d\mid m}\chi_K(d)$ and $p^t m\sum_{d\mid m}\chi_K(d)$. Thus (4) retains all higher-depth terms at indices divisible by $p$. In the inverse limit $\Lambda=\mathbf Z_p[[1+p\mathbf Z_p]]$, the specialization $[u]\mapsto u$ gives exact equality of integral $p$-adic $q$-series.

Put $\mathcal X(g)=\widetilde\alpha(g)[\langle\psi_p(g)\rangle]$. The induced CM lattice is
$$
             \mathcal V={\rm Ind}_{G_K}^{G_{\mathbf Q}}
                    \Lambda(\bar\psi_p\mathcal X).
$$
Every finite-character specialization gives the corresponding induced CM representation. Over $G_K$ the identity coset is an integral direct summand. Twisting this summand by $\mathcal X^{-1}$ gives $\Lambda\otimes\bar T$ identically. Under $\operatorname{sp}$ the untwisted lattice splits integrally as
$$
         \mathbf Z_p(1)\oplus\mathbf Z_p(\chi_K)(1),                    \tag{5}
$$
since $\bar\psi_p{\rm sp}(\mathcal X)=\chi_{\rm cyc}$ and $2$ is a unit. At finite depth $\operatorname{sp}_a(\mathcal X)=\psi_p\bmod p^a$. Twisting the marked coset back by this character recovers $\bar T/p^a$. This calculation takes place on the induced lattice and uses no integral Hecke projector on a modular Jacobian.

## The tangent on two prime units

Put $\ell(g)=\log_p\psi_p(g)/\log_p(1+p)$ and $\bar\ell(g)=\log_p\bar\psi_p(g)/\log_p(1+p)$. The lift of $\operatorname{sp}$ defined by $[u]\mapsto u(1+\varepsilon\log_p(u)/\log_p(1+p))$, $\varepsilon^2=0$, is integral. On $G_K$ the tangent of $\mathcal V$ after removing $\chi_{\rm cyc}$ is diagonal with entries $\ell,\bar\ell$ in the CM coset basis. In the sum and difference basis of (5) it is
$$
     \begin{pmatrix}
       (\ell+\bar\ell)/2&(\ell-\bar\ell)/2\\
       (\ell-\bar\ell)/2&(\ell+\bar\ell)/2
     \end{pmatrix}.                                                    \tag{6}
$$
The off-diagonal character is anticyclotomic. Put $L=\log_p(\bar\pi)/\log_p(1+p)\in\mathbf Z_p$. For local reciprocity taking a uniformizer to arithmetic Frobenius in an unramified extension one has
$$
 \begin{array}{c|rr}
        &\ell\circ{\rm rec}_{\mathfrak p}&
                        \bar\ell\circ{\rm rec}_{\mathfrak p}\\ \hline
   p    &-L& L\\
   v_0=\pi/\bar\pi & L&L .
 \end{array}                                                          \tag{7}
$$
Indeed $\ell$ is unramified at $\bar{\mathfrak p}$ with Frobenius value $L$. The logarithm kills all old finite inertia. Global reciprocity on $\pi$ gives $\ell({\rm rec}_{\mathfrak p}\pi)=0$ and on $\bar\pi$ gives $\ell({\rm rec}_{\mathfrak p}\bar\pi)=-L$. The character $\bar\ell$ is unramified at $\mathfrak p$ with Frobenius value $L$, yielding $L,0$ on $\pi,\bar\pi$ there. Generator unit factors have zero logarithm. A unit in $\mathbf Q_p$ with zero logarithm is a root of unity, while $|\bar\pi|_{\mathbf C}=\sqrt p$. The determinant is therefore $-2L^2\ne0$ at every such split prime. The index of the rows in these two integral coordinates is $p^{2v_p(L)}$.

After the twist by $\mathcal X^{-1}$ on $G_K$ the marked coset is constant $\bar T$ with zero tangent. The conjugate coset at $\operatorname{sp}$ is also $\bar T$, with tangent $\bar\ell-\ell$. Its evaluation on $v_0$ in (7) vanishes. Thus the two-unit determinant concerns the untwisted system and specifies exactly which entry survives on the elliptic coefficients. A Selmer bound would require a class on the marked coset with the required local conditions. Equations (4) and (7) alone do not supply one.

## The integral congruence length at every finite-order specialization

Use $1+U=[1+p]/(1+p)$ as coordinate on $\Lambda$, so that $\operatorname{sp}(U)=0$. As characters on $G_K$ there is an exact equality
$$
       \bar\psi_p\mathcal X=\chi_{\rm cyc}(1+U)^\ell .
$$
The half sum $m=(\ell+\bar\ell)/2$ extends to $G_{\mathbf Q}$ as $\log_p\chi_{\rm cyc}/(2\log_p(1+p))$. Normalize $\mathcal V$ by the inverse scalar $\chi_{\rm cyc}(1+U)^m$. On $G_K$ the normalized characters are $z=(1+U)^d$ and $z^{-1}$, where $d=(\ell-\bar\ell)/2$. Complex conjugation interchanges the cosets. On the sum and difference lines it is $\operatorname{diag}(1,-1)$. A $G_K$ element acts in that basis by
$$
        \frac12\begin{pmatrix}z+z^{-1}&z-z^{-1}\\
                               z-z^{-1}&z+z^{-1}\end{pmatrix}.         \tag{8}
$$
On any split Frobenius the trace difference from the normalized Eisenstein representation $\mathbf 1\oplus\chi_K$ is $(z-1)^2/z$. Inert Frobenius has trace zero in both representations.

There is a split good prime with $d$ a unit. Inertia at $\mathfrak p$ acts surjectively on principal units on the $\psi_p$ line by Lubin–Tate theory, and trivially on the conjugate line. Choose an element with $\ell=1\bmod p$, $\bar\ell=0\bmod p$, and use Chebotarev in the finite Galois extension cut out by both reductions of the logarithms modulo $p$ and the quadratic character of $K$. The two conjugate choices interchange the logarithms and preserve the property that $d$ is a unit. Finitely many old primes can be excluded. For such a prime $z-1$ is $U$ times a unit and $z+1$ is a unit. This one prime, depending on $p$, therefore attains the ideal $(U^2)$ of normalized trace differences.

In fact $(U^2)$ is the reducibility ideal in the coefficient ring $\Lambda$, allowing arbitrary pairs of extending characters. To see the lower bound, let $I\subset\Lambda$ be a proper ideal such that the normalized trace modulo $I$ is $\chi_++\chi_-$ with the two characters taking $+1,-1$ respectively on complex conjugation $c$. These signs are forced by the residual distinct characters and $2$ invertible. Taking the traces at $g$ and $cg$ shows that the two diagonal matrix entries of every $g$ in the eigenbasis of $c$ are exactly $\chi_+(g)$ and $\chi_-(g)$ modulo $I$. Multiplicativity of the first diagonal at $g,h$ now gives $b(g)c(h)\in I$ for their off-diagonal entries. In (8) both entries generate $(U)$, hence $U^2\in I$. Conversely, modulo $U^2$ every off-diagonal product vanishes, so the two diagonal entries give characters. This proves the claim without a freeness assumption on a modular cohomology module.

The closed $\mathbf Z_p$-algebra of normalized traces is exactly $\mathbf Z_p[[J]]$, $J=U^2/(1+U)$. Indeed it is fixed by $1+U\mapsto(1+U)^{-1}$. The change of parameter to $t=((1+U)-(1+U)^{-1})/2$ has unit linear coefficient and sends the involution to $t\mapsto-t$. Its invariant ring is $\mathbf Z_p[[t^2]]=\mathbf Z_p[[J]]$, since $t^2=J+J^2/4$. For the prime chosen above the trace difference has first coefficient $d^2$ in $J$. This coefficient is a unit, so formal inversion gives the entire invariant ring from that prime. On the marked CM coset the normalized eigenvalue $z$ itself generates $\mathbf Z_p[[U]]$ at the same prime.

For a finite-order specialization of exact order $p^j$, $j>0$, let $O_j=\mathbf Z_p[\zeta_{p^j}]$. Its value of $U$ is $\zeta_{p^j}^{\,b}/(1+p)-1$, with $b$ prime to $p$. This is a uniformizer of $O_j$, because $\zeta_{p^j}^{\,b}-1$ has strictly smaller valuation than $p$. For the trivial character $U=(1+p)^{-1}-1$ generates $p\mathbf Z_p$. It follows in either case that the normalized trace congruence with the Eisenstein representation has exact length **two** in the corresponding DVR, and the oriented eigencharacter congruence has exact length **one**. The same split prime at a fixed $p$ works at all these depths. Formula (8) also proves the length-two assertion for general reducible congruences over each such DVR. These are bounds for the specified induced lattice and its character traces. The original specialization has $U=0$, and the twisted marked summand in that specialization is the constant elliptic line described after (7). Deduction of any analogous bound on its degree-two cup requires an additional map on cohomology.
