# Two simultaneous fixed mod-p comparisons, at levels 384 and 768, for an original rational half

Let $p>37$ be an original exceptional prime with signed field $\mathbf Q(\sqrt{-3})$ in the negative-square branch. Put $P=p^h,\ h\ge1$, $u=a^{2P},v=b^{2P}$, and assume a rational half of $P_-$. Use the ordered factors $b=XY$, $X,Y>1$, and let $e=(j-1)/4\in\{0,1\}$. All of $a,X,Y$ are positive, pairwise coprime and prime to six. Every prime $q\mid aXY$ satisfies $q\equiv(-3/q)\pmod p$; in particular $q\ge2p-1$. The same results apply after interchanging endpoints for a half of $P_+$. The representation assertions below are at the actual residual prime $p$; the equations and local contact depths use the indicated endpoint exponent $P$.

Write $s=\operatorname{sgn}(L)$, $t=L/B=s\,3^e a^P/Y^{2P}$, and $V(t)=6t^2-8t+3$. The [ordered forms and old mod-p comparison](R2119-a-second-fixed-frey-curve-at-every-prime-of-the-opposite-endpoint-of-an-original-half.md) and the [squarefree endpoint identity](R2117-the-two-squarefree-pole-factors-and-the-fixed-five-isogeny.md) give

$$
 V(t)=(3^e(X/Y)^P)^4,\qquad
 w=4s a^P-3^{1-e}Y^{2P},\qquad w^2+2a^{2P}=3^{1+2e}X^{4P}.        \tag{1}

$$
Indeed $L=c^2-3d^2,\ B=c^2-2cd-5d^2,\ A=c^2+2cd+3d^2$, with $A/B=3^{2e}(X/Y)^{2P}$. The identities $V(L/B)=A^2/B^2,\ (4L-3B)^2=3A^2-2L^2$ give (1). Write $[B,C]$ for the curve $y^2=x^3+Bx^2+Cx$. In this notation the comparison already proved, with its original sign, is

$$
           [12t-8,6V(t)][p]\simeq E_*[p],\qquad E_*=[4,6].          \tag{2}

$$

**Theorem.** The same input has a second actual isomorphism of $\mathbf F_p[G_{\mathbf Q}]$-modules

$$
       F_3[p]\simeq E_e[p],\qquad F_3=[2w,-2a^{2P}],\quad
       E_0=[2,-2],\quad E_1=[-10,-2].                              \tag{3}

$$
The fixed newform is respectively 384.2.a.b or 384.2.a.a. All good-prime and multiplicative-prime conditions from (2) and (3) hold simultaneously with the same ordered $a,X,Y,e,s$.

## Exact level and the sign at three

In Bennett–Skinner's $A'x^p+B'y^p=C'z^2$ take $A'=3^{1+2e},B'=-2,C'=1,\ x=X^{4P/p}, y=a^{2P/p},z=w$. Equation (1) gives the equation and primitivity. A prime factor of $a$ or $X$ cannot divide $w$ by (1), and $w$ is odd and a unit at three by (1). Here $xy\ne1$ since $X>1$. Their case (ii) and equation $(E_1)$ give exactly $F_3$, including the chosen sign of $w$. By Lemma 2.1 its conductor is $384\operatorname{rad}(aX)$; its discriminant is $2^8\,3^{1+2e}(aX)^{4P}$. The factor 2 in the product of the primes of $A'B'xy$ is included, in addition to the $2^6$ of case (ii). Corollary 3.1 and Lemmas 3.2–3.3 give absolute irreducibility and a weight-two trivial-character newform of exact level $384$. In particular this is an isomorphism on actual $p$-torsion once the rational newform is identified. [Bennett–Skinner, *Ternary Diophantine Equations via Galois Representations and Modular Forms*, §§2–3](https://doi.org/10.4153/CJM-2004-002-2)

In both branches $w\equiv1\bmod3$. When $e=0$, $V(t)\equiv t\equiv1\bmod3$, so $w/Y^{2P}=4t-3\equiv1$. When $e=1$, write $t=3v$ with $v$ a 3-adic unit. Then $V(t)/3=18v^2-8v+1\equiv0\bmod3$, whence $v\equiv-1$ and $w/Y^{2P}=4v-1\equiv1\bmod3$. The reduced equation of $F_3$ is $y^2=x(x+w)^2$, with tangent-square class $-w$ at the node; thus it is nonsplit. Its multiplicative discriminant valuation $1+2e$ is prime to $p$. The residual representation is ramified with its order-$p$ unipotent inertia, and the unramified character on the Tate quotient has Frobenius value $-1$. A level-384 newform has Steinberg local type at three; the modulo-$p$ Frobenius trace on semisimplification is $4a_3(f)$, with $a_3(f)=\pm1$. It follows that $a_3(f)=-1$.

## Selecting the unique newform using the same parameter

After the rational scaling $x=Y^{2P}x',y=Y^{3P}y'$, the curve $F_3$ is the twist by $3^{-e}$ of

$$
                  C_t=[8t-6,-2t^2].

$$
Hence at every prime $\ell\nmid 6aXYp$ its trace is $(3/\ell)^e a_\ell(C_t)$. At $\ell=5,7,13$ there is good reduction and two congruent traces modulo $p$ are equal as integers by $4\sqrt{\ell}<p$. The same applies to (2). The true residue of $t$ belongs to the following list. A pair in the right column is $(t,a_\ell(C_t))$.

$$
\begin{array}{c|r|l}
 \ell&a_\ell(E_*)&(t,a_\ell(C_t))\\ \hline
 5&-2&(1,0),(2,4)\\
 7&-2&(1,-2),(4,-2)\\
 13&-4&(1,-6),(9,2),(10,2).
\end{array}

$$
For direct reproduction take each $1\le t<\ell$, retain only nonzero fourth powers $V(t)$, and evaluate

$$
             A_\ell(b,c)=-\sum_{u\bmod\ell}\left(\frac{u(u^2+bu+c)}{\ell}\right).

$$
Retain $A_\ell(12t-8,6V(t))=A_\ell(4,6)$ and compute $A_\ell(8t-6,-2t^2)$. The retained curves have good reduction because $tV(t)\ne0$ at these primes.

The exact newspace has dimension eight, all constituents rational of degree one. Of the eight, four have $a_3=+1$. The others have

$$
\begin{array}{c|rrr}
384.2.a.&a_5&a_7&a_{13}\\\hline
 \mathrm a&-4& 2& 2\\
 \mathrm b& 0&-2&-6\\
 \mathrm c& 0& 2& 6\\
 \mathrm d& 4&-2&-2
\end{array}

$$
See the [exact newspace](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/384/2/a/), including [orbit c](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/384/2/a/c/) and [orbit d](https://www.lmfdb.org/ModularForm/GL2/Q/holomorphic/384/2/a/d/). The entire table can independently be computed by the dimensions and Fourier coefficients of the modular-symbols eigenspaces. For example in PARI/GP, run $\texttt{M=mfinit([384,2],0);}$ and $\texttt{apply(f->vector(4,i,mfcoef(f,[3,5,7,13][i])),mfeigenbasis(M))}$.

For $e=0$ the seven-column at $\ell=7$ leaves b and d, and $-2$ is absent from the allowed 13-traces. For $e=1$ the twist at 7 is negative and at 13 positive, leaving a and c at seven and removing c at thirteen. The curves $E_0,E_1$ have conductor 384 by Bennett–Skinner Lemma 2.1 applied to $x=y=1,\ w=1,-5,\ A'=3,27$ respectively; this conductor calculation does not use Corollary 3.1. Their 3,5,7 traces are $(-1,0,-2)$ and $(-1,-4,2)$. By modularity the indicated curves realize the two selected forms. This proves (3).

In particular a small, signed restriction on the original endpoint ratio follows: $t\equiv1\bmod 5$ and $t\equiv1\bmod13$ if $e=0$, while $t\equiv2\bmod5$ and $t\bmod13\in\{9,10\}$ if $e=1$.

## Every prime of all three factors

Let $E^\dagger=[8,-2]$. Write $\chi_q(x)=(x/q)$ when $x$ is a $q$-unit. Equation (3) gives

$$
\begin{array}{c|l}
 \text{all primes }q\mid & a_q(E_e)\pmod p\\\hline
 a& \chi_q(-2\cdot3^{1-e})(q+1)\\
 X& \chi_q(-w)(q+1)\\
 Y& \chi_q(sa)\,a_q(E^\dagger).
\end{array}                                                       \tag{4}

$$
Indeed at $q\mid a$ the reduced equation $y^2=x^2(x+2w)$ has the asserted tangent character. At $q\mid X$ it is $y^2=x(x+w)^2$. At both kinds of prime the model is multiplicative and its discriminant valuation is a multiple of $p$; the semisimplified trace on the Tate module gives the two entries of (4). At $q\mid Y$ the given coefficients of $F_3$ agree modulo $q^{2P v_qY}$ with those of the globally specified quadratic twist $(E^\dagger)^{(sa^P)}=[8s a^P,-2a^{2P}]$. Both models have good reduction there. Since $P$ is odd, the quadratic character is $\chi_q(sa)$. This proves (4), including the signed row at every prime of the nonempty actual factor $Y$. In particular

$$
           p\mid \gcd_{q\mid Y}\{a_q(E_e)-\chi_q(sa)a_q(E^\dagger)\}.

$$
All these integers may vanish. The first two rows combine with $q\equiv(-3/q)\bmod p$ and hence have trace zero modulo $p$ at inert primes and trace $\pm2\bmod p$ at split primes.

The three *fixed* systems $E_*,E^\dagger,E_e$ have mutually independent determinant-one images for each $p>37$. Here is also a check that the opposite comparisons have genuinely different projective representations. Each curve has multiplicative reduction at three with minimal discriminant valuation $2,2,1+2e$, respectively (for $E^\dagger$ the discriminant has $v_3=2$). Therefore inertia gives a transvection. The curves are non-CM since their $j$-invariants are nonintegral. Mazur's rational-isogeny theorem excludes a rational $p$-isogeny; irreducibility and a transvection give $\mathrm{SL}_2(\mathbf F_p)$ by the subgroup classification, and the determinant is surjective. Their squared traces, given here together for both possible final systems, are

$$
\begin{array}{c|rrrr}
 & E_*&E^\dagger&E_0&E_1\\ \hline
 q=5&4&0&0&16\\
 q=7&4&16&4&4 .
\end{array}

$$
They distinguish each pair over $\mathbf F_p$. To see the independence, the closed commutator image in any pair projects onto both copies of $\mathrm{SL}_2(\mathbf F_p)$. A proper subdirect product would, after division by the centers, induce the graph of an automorphism of $\mathrm{PSL}_2(\mathbf F_p)$; every such automorphism is inner in $\mathrm{PGL}_2(\mathbf F_p)$. The graph is normalized by the full image. Triviality of the centralizer of $\mathrm{PSL}_2$ in $\mathrm{PGL}_2$ would give equality of the projective traces $\mathrm{tr}^2/\det$ at every simultaneous good prime. The table rules this out in every pair. The same conclusion in a product of three (indeed all four) follows by Goursat induction: the only nonabelian simple quotient of each perfect factor is $\mathrm{PSL}_2$; a homomorphism from a product onto this simple group factors through one coordinate. The commutator thus fills the product of the special linear groups. Equation (4) concerns the actual primes of the original input and the signed trace tests do not by themselves bound those primes or $p$.
