# Counting over fixed inertia characters, including depth one

**Theorem (proved).** We first use the notation and hypotheses of [the general count](R2119-a-closed-count-for-all-final-wild-layers-over-any-intermediate-field.md) with $h\ge2$. Equation numbers (1)–(8) and sections through §5 refer to that theorem.

## 1. What remains after fixing the inertia characters

Put $A_* = A+\langle\alpha_q:q\in S\rangle$ and $D_*=\langle[d_q]:q\in S\rangle$. Since
$$
                     T\alpha_q=\kappa p^{\ell_q}[d_q],
$$
$A_*$ is stable under $T$ and (4) simplifies to
$$
                    p^{\sum_q\ell_q}|A_* /(T A_*+D_*)|.                 \tag{9}
$$
Also $mA$ belongs to the $\mathbf Z_p[\Gamma]$-span of $D_*$ by taking the norm of $i v\in B_u$ for $v\in A$. Thus $A/(TA+D_*)$ is killed by $m$ without any hypothesis on capitulation.

For the arbitrary-coefficient count, fix a tuple of actual inertia characters at all $q\in S$ that occurs among the candidates. Then the number over that tuple is exactly
$$
                     e\,|A_*[T]|,\qquad e\in\{1,p\}.                    \tag{10}
$$
If every $u_q\ge1$ then $e=1$. If every $u_q<h$ then all first residues are determined by the inertia tuple, so over any tuple meeting the full-support requirement (10) counts exactly the fields even with that requirement.

Indeed let $\mathscr X_{\rm unr}$ consist of those elements of $\mathscr X$ unramified away from $p$. By (6) these are exactly the ones with $z_q=p^{\ell_q}t_q$. Here we use $q\ne p$, unramifiedness of $F/K$ at $q$ and that a local $N$-Kummer class in residue characteristic different from $p$ is unramified exactly when its valuation is divisible by $N$. Taking the class of $\operatorname{div}(y)/N$ gives an exact sequence
$$
                     0\longrightarrow U\longrightarrow
        \mathscr X_{\rm unr}\longrightarrow A_*[T]\longrightarrow0.
$$
For the image assertion, this class is $v+\sum t_q\alpha_q$ and is killed by $T$ by the Kummer character. Conversely write any class in $A_*[T]$ in this form with $v\in A$. Applying $T$ shows that $(z,v)\in H$ for $z_q=p^{\ell_q}t_q$. The lift in §4 then gives the specified class. The kernel is the ordinary subgroup by the divisor sequence. The local image of $\mathscr X_{\rm unr}$ has index $e$ in $\mathbf Z/N$, and the character $p\eta_0\bmod N$ belongs to this subgroup since its leading vector is $p m z_0=N z_0$. This proves $e\in\{1,p\}$, and when every $u_q\ge1$ the character $\eta_0\bmod N$ itself belongs. The locally trivial kernel has size (10), as asserted.


## 2. Depth one, including the local correction and all the invisible first digits

Now take $h=1$, with the notation of [the first weighted calculation](R2119-depth-weighted-reflected-ideal-classes-at-every-true-pole.md). Write $k=\mathbf F_p$, $D_u=\bigoplus_{q\in S}p^{u_q}\mathbf Z_p C_q$ with the $C_q$ of that calculation, $B=B_u$, $B'=B_{u^-}$, $U_0^{\rm ord}$ for the one-dimensional ordinary Kummer unit line, and $J_w=\ker(D_w\to B_w)$ for any depth vector $w$. Put
$$
             Y=\operatorname{im}(J_u\to D_u/pD_u),\qquad
             Y_0=\operatorname{im}(pJ_{u^-}\to D_u/pD_u).
$$
Identify $D_u/pD_u=k^S$ in the weighted basis. Thus $Y$ is the kernel of the map $k^S\to B/pB$ with columns $p^{u_q}[C_q]$. Let
$$
                   V=U_u/pU_{u^-}
$$
be the group of weighted Kummer classes, and $\lambda:V\to k$ the local character at $p$ with required nonzero value normalized to one. The lower field $M_0=K$ is fixed automatically. If $\lambda$ vanishes identically the count is zero. There are exact sequences
$$
 \begin{split}
       0&\longrightarrow A_0\longrightarrow V
                    \xrightarrow{\ d\ }Y/Y_0\longrightarrow0,\\
       0&\longrightarrow U_0^{\rm ord}\longrightarrow A_0
                    \longrightarrow B[p]\longrightarrow0 .
 \end{split}                                                        \tag{11}
$$
Indeed $d$ takes the divisor in the weighted basis and reduces modulo $p$, with ambiguity exactly $Y_0$ by the definition of $V$. In the kernel subtract an allowed $p$-multiple so that the divisor is $pD$ with $D\in D_u$. Then $[D]\in B[p]$, independent of this choice because the ambiguity in $D$ is principal. Every such class is possible by choosing $D$ above it; the kernel consists exactly of ordinary unit classes. This proves (11).

Let $Y_{\rm all}\subset Y/Y_0$ be the image of $Y\cap(k^\times)^S$. For a fixed inertia tuple retain in this set only those cosets having the prescribed coordinates at $u_q=0$, with the inertia generators scaled by the corresponding nonzero Kummer valuation factors. These coordinates are well defined since $Y_0$ is zero there. At the other primes the required inertia is trivial. Write $Y'$ for this filtered set, or $Y_{\rm all}$ if no inertia is prescribed. The exact number of distinct normalized fields satisfying the weighted test, including every nonzero digit, is
$$
 \begin{cases}
      |B[p]|\,|Y'|,& \lambda(A_0)=k,\\
      p|B[p]|\,|\{y\in Y':\bar\lambda(y)=1\}|,&\lambda(A_0)=0 ,
 \end{cases}                                                       \tag{12}
$$
where $\bar\lambda$ is induced on $Y/Y_0$ in the second case. Indeed every lift of a coset admits every representative in that coset by adjusting by $pJ_{u^-}$. Each fibre of $d$ has size $p|B[p]|$. The condition $\lambda=1$ therefore cuts a fibre by a factor $p$ or keeps or discards the entire fibre, exactly as displayed. The normalized classes descend by prime-to-$p$ Kummer descent with the indicated anticyclotomic action, and distinct normalized classes give distinct fields.

If one omits the full-support condition and fixes a feasible inertia tuple, the subgroup of $V$ with zero inertia at all $q$ is an extension of $B'[p]$ by $U_0^{\rm ord}$. Indeed division of its divisor by $p$ now gives exactly an element of $D_{u^-}$ with class in $B'[p]$, and every such class lifts. The number of normalized fields is accordingly $e|B'[p]|$ with $e=1$ or $p$ according as localization on this subgroup is nonzero or zero. In contrast with the deeper case, the full-support count can require the affine slice in (12) even before prescribing any inertia. In particular an ordinary unit that is locally trivial cannot by itself be used to remove the local equation.
