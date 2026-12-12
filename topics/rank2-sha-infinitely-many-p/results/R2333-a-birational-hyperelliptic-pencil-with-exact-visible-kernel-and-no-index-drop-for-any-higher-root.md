# R2333 — A birational hyperelliptic pencil with exact visible kernel and no index drop for any higher root

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-birational-hyperelliptic-pencil-with-exact-visible-kernel-and-no-index-drop-for-any-higher-root.md)。以下保留全部证明正文。

# A birational hyperelliptic pencil with exact visible kernel and no index drop for any higher root

Let $E/k$ be an elliptic curve over a number field and $K=k(E)$. Let $p$ be odd, $n=p^h>1$ and $\xi\in\Sha(E/k)$ of exact order $n$. Write $\alpha_\xi$ for the normalized generic Brauer class and $S_\xi/K$ for the Severi–Brauer variety of its degree $n$ division algebra, allowing either sign. We use the [degree $n$ hyperelliptic construction](../notes/2026-12-12-minimum-degree-hyperelliptic-splitting-of-a-usual-class-with-prescribed-fiber-and-visibility-in-the-jacobian.md).

There is a family with **$n-1$ independent parameters** $\mathbf v$ over $k$, with generic fiber $f:C\to E$ over $k'=k(\mathbf v)$ of degree $n$ and genus at most $2n-2$, satisfying the following field equality up to $K$-isomorphism:
$$
                           k'(C)=K(S_\xi).                               \tag{1}
$$
In particular on constant Weil–Châtelet classes the exact kernel is
$$
 \ker\big[H^1(k,E)[p^\infty]\xrightarrow{f^*}
                  H^1(k',J_C)[p^\infty]\big]=\langle\xi\rangle.           \tag{2}
$$
If $p\eta=\xi$ in the usual group, the restriction of $\alpha_\eta$ to the field (1) has **period $p$ and index $pn$**. It is unramified on $C$ and vanishes after every constant completion $k\to k_v$. Even though $f$ is a minimum-degree splitting cover for $\alpha_\xi$, the next root needs its entire original splitting degree all over again. These exact kernel and index assertions concern the generic parameters. No arithmetic specialization of them is presumed.

## A constant degree $n$ field in the algebra

Take $T$ representing $\xi$, an actual degree $n$ line bundle $\mathcal L_0$, and an effective divisor $D_0$ representing it. This divisor is a single separable closed point of degree $n$, since every closed point degree is a multiple of the period. Put $L=k(D_0)$. On the parameter curve $E$ use the twisted bundle $W$ of sections of $\mathcal L_0$ times the degree-zero Poincaré bundle, **before dualizing**, of rank $n$ and geometric degree $-1$. Write $B$ for the target of evaluation on $D_0$. By the [evaluation determinant calculation](../notes/2026-12-12-determinants-of-evaluation-and-pairwise-descent-give-actual-reduced-norms-at-every-odd-depth.md), here with the parameter itself instead of its multiple, we have an inclusion
$$
                            W\longrightarrow B
$$
which is an isomorphism off $O$ and has cokernel of length one at $O$. Indeed the kernel and cokernel on the special fiber at $O$ are the geometric $H^0$ and $H^1$ of the trivial line bundle, and the connecting derivative is the identity on the Picard tangent space. Both vector bundles have the same scalar twist. Their endomorphism bundles are untwisted, and we identify their generic algebras with $D/K$, the division algebra of $\pm\alpha_\xi$.

Multiplication on the evaluation target gives a copy of $L$ in $D$. At $O$, split the twist, and write $r$ for a nonzero vector in the kernel line of $W|_O\to B|_O$. Let $t$ be a uniformizer at $O$ with $X=t^{-2}+\cdots$ in a monic Weierstrass model. The local inclusion is equivalent to $\operatorname{diag}(t,1,\ldots,1)$ with the first source direction $r$. Consequently $v\in L$ viewed on $W$ has at worst a simple pole with polar matrix $r\phi_v$, where $\phi_v(r)=0$. The map
$$
                  L/k\cdot1\longrightarrow\operatorname{Ann}(r),
                          \qquad v\mapsto\phi_v
$$
is a $k$-linear isomorphism. Its kernel before quotienting consists precisely of the scalars by geometric stability of $W$, and both dimensions after quotienting are $n-1$.

Choose $s$ independent of $r$ in $W|_O$ and a functional $\psi$ with $\psi(s)=0$ and $\psi(r)=1$. As in the simple-pole construction, trace duality and geometric stability give an endomorphism $U_0$ regular off $O$ with polar matrix $s\psi$. On a fixed linear complement of $k\cdot1$ in $L$ take $v$ with independent coordinates $\mathbf v$ and put $U=U_0+v$. Its polar matrix has rank at most two. The second elementary symmetric coefficient of that matrix is $-\phi_v(s)$, nonzero at the generic point. Thus
$$
             \operatorname{Nrd}(Z-U)=A_{\mathbf v}(Z)+X B_{\mathbf v}(Z),
                \qquad \deg A_{\mathbf v}=n,\quad\deg B_{\mathbf v}=n-2.
$$
Indeed the polar minors give pole order at most two and the trace has no pole. The division algebra remains division under a purely transcendental extension by the parameters. The Gauss valuation at $O$ therefore proves irreducibility exactly as in the preceding construction, since a multiplicity would divide both $n$ and two. With $E$ written $Y^2=F_3(X)$ the smooth model of
$$
              Y^2=F_3(-A_{\mathbf v}(Z)/B_{\mathbf v}(Z))
$$
has the required degree and genus bound and is geometrically integral by oddness. It has a degree-two zero-cycle over $Z=\infty$ mapping to $O$.

## Recovering the whole Severi–Brauer function field

Over $K$ the variables $(Z,\mathbf v)$ together parametrize the affine space of $L\otimes_k K$ by $w=Z-v$. The equation is $\operatorname{Nrd}(w-U_0)=0$. We show that sending such a matrix to its kernel line gives a birational map to the variety of lines of the twisted generic space, namely $S_\xi$ up to the sign already allowed.

Over a geometric splitting field, work in the coordinates of $B$ indexed by the $n$ embeddings of $L$, in which $w$ is diagonal with independent entries $w_i$. All off-diagonal entries of $U_0$ in these coordinates are nonzero as functions. In fact in the lattice of $B$ the double-pole term of $U_0$ at $O$ is the tensor of the image of $s$ in $B|_O$ with a nonzero functional vanishing on the image of $W|_O$. This follows by conjugating $s\psi/t$ by $\operatorname{diag}(t,1,\ldots,1)$ and using $\psi(r)=1$. Both factors are nonzero and defined over $k$ in the split fiber at $O$. Their components in the $L$-decomposition are all nonzero by transitivity on the embeddings. One can use local frames respecting this decomposition, since the evaluation target splits into the corresponding line bundles after constant extension.

Write $M$ for the resulting matrix over the geometric generic field. The polynomial $\det(\operatorname{diag}(w_i)-M)$ is absolutely irreducible. A nontrivial factorization would partition the variables into two nonempty parts by multiaffinity and the leading monomial $\prod w_i$. For $i,j$ in distinct parts, comparing coefficients missing first one and then both of these variables would imply
$$
              M_{ii}M_{jj}-M_{ij}M_{ji}=M_{ii}M_{jj},
$$
a contradiction. Every diagonal cofactor is nonzero generically on this hypersurface, having smaller degree and a nonzero leading term. Its generic matrix therefore has corank one, with a kernel vector $b$ having every coordinate nonzero. Conversely, on the open of lines with all coordinates nonzero the equation gives
$$
                          w_i=(Mb)_i/b_i .
$$
This reconstructs $w$ and proves birationality. These constructions descend because the kernel line is intrinsic and the inverse is the unique solution in the given étale algebra. This proves (1).

## Exact kernel and index

The kernel of $\operatorname{Br}(K)\to\operatorname{Br}(K(S_\xi))$ is generated by $\alpha_\xi$. Indeed the geometric Picard group of a Severi–Brauer variety is generated by the hyperplane bundle, whose descent obstruction is the defining Brauer class up to sign. Use the low-degree Hochschild–Serre sequence and injectivity into the function field. If a constant $p$-primary Weil–Châtelet class maps to zero on $J_C$, its normalized Brauer class pulls back to a class from $\operatorname{Br}(k')$, by the Picard sequence and geometric Brauer vanishing for a curve. This constant vanishes by evaluation on the degree-two cycle over $O$ and oddness of $p$. Conversely zero generic Brauer restriction gives zero in $H^1(k',J_C)$ because the obstruction from $\operatorname{Pic}^1(C)$ has order dividing two. The normalized correspondence on $E$ is injective, giving (2).

For clarity the ordinary Severi–Brauer index reduction used below is
$$
      \operatorname{ind}(\gamma_{K(S_\xi)})
               =\gcd_{i\in\mathbf Z}\operatorname{ind}(\gamma+i\alpha_\xi).
                                                                          \tag{3}
$$
This is the classical index reduction formula, a case of [Merkurjev, Panin and Wadsworth's list](https://mathweb.ucsd.edu/~wadswrth/list/list.html). Here is a direct verification. The left side divides every term. Take a twisted vector space of twist $\gamma$ and geometric rank equal to the left side at the generic point of $S_\xi$, and extend it to a twisted coherent sheaf on $S_\xi$ by clearing denominators in an Azumaya module. On geometric projective space tensor its geometric realization by $\mathcal O(i)$. All its cohomology groups carry scalar descent cocycle of class $\gamma\pm i\alpha_\xi$, since the cocycles for the original constant twist and the geometric hyperplane bundle multiply. Their dimensions are divisible by the corresponding index. Thus the gcd divides every value of the Hilbert polynomial for large $i$. Its $(n-1)$-st forward difference is the generic geometric rank. This proves the reverse divisibility.

Every usual class over the number field has generic index equal to its order, by the degree-equals-period divisor on its torsor and the section bundle construction. Applying (3) to any $\eta\in\Sha(E/k)[p^\infty]$ gives
$$
 \begin{split}
    \operatorname{per}(\alpha_\eta|_{k'(C)})&=\operatorname{ord}(\eta\bmod\langle\xi\rangle),\\
    \operatorname{ind}(\alpha_\eta|_{k'(C)})&=\min_{i\in\mathbf Z}\operatorname{ord}(\eta+i\xi).
 \end{split}                                                            \tag{4}
$$
For $p\eta=\xi$ every term in the minimum has order $pn$. This proves the initial assertions, including local vanishing because $\eta$ is locally trivial already on $E$.

There is a simultaneous version. Put $A_j=\Sha(E/k)[p^j]$, choose generators of $A_h$, omitting zero, and take the function field over $K$ of the product of their respective Severi–Brauer varieties. Equivalently take the compositum with independent parameters of the fields (1) over $K$, using the generic point of the fiber product over $E$. By iteration the Brauer kernel on usual classes is $A_h$ and the minimum in (4) runs over all translates by $A_h$. Every nonzero class of $A_{h+1}/A_h$ maps to a period-$p$ class of index exactly $p^{h+1}$. Thus at each fixed $p$ finiteness of the usual primary group is equivalent to absence at some $h\ge1$ of any such new period-$p$ class coming from the next layer. In fact equality $A_h=A_{h+1}$ precludes any higher orders. This comparison uses fields whose transcendence degree grows with the chosen generators and their orders. It supplies no uniform period-index bound over them for infinitely many primes.
