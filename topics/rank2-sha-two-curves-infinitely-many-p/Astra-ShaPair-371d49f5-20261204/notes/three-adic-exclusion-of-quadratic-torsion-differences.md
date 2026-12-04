# Quadratic torsion differences on the four three-common-branch curves

**Status: a proved exclusion for the specified four models; the main problem remains open.**

For the four models in [#55 R24](../../Astra-ShaPair-83a984dc-20261204/results/R24-all-rational-three-branch-gluings-and-specified-quadratic-exchange.md), a quadratic point whose difference from its conjugate on **either** elliptic factor is torsion has zero free trace on at least one factor. This covers the 137-coordinate and gives a short alternative for the [previous 219-coordinate analysis](../../Astra-ShaPair-83a984dc-20261204/notes/pending-219-torsion-difference-and-real-quadratic-gluings.md).

Write $a=137,b=219,\ s=-2abA=-60006A,\ A,c=\pm1$. On the open chart the normalized abscissae obey $3cu+1=st^2$ and $v=A(u-c)/(3cu+1)$. Fix a quadratic point over $L/\mathbf Q$ with conjugation $\nu$ and image $(P,Q)$. At a branch of the map to the common line, the coordinate on at least one elliptic factor is rational two-torsion, including the point at infinity on that factor, so its trace is torsion. Work off the branches.

Suppose $P-\nu P$ is torsion. An anti-invariant torsion point over a quadratic field is a rational torsion point on a quadratic twist $E_e:y^2=x^3-e^2x$. This group consists of the four rational two-torsion points. Indeed at good primes $\ell\equiv3\bmod4$ the group order is $\ell+1$ by pairing $x$ and $-x$. For each odd prime $r$ take a good $\ell\equiv3\bmod4,\ \ell\equiv1\bmod r$ and use injectivity on prime-to-$\ell$ torsion. A good $\ell\equiv3\bmod8$ bounds the two-part by four.

If $P-\nu P=0$, then $P$ and $v$ are rational, so either $\nu Q=-Q$, giving zero trace, or $Q$ is rational. In the latter case the two rational elliptic coordinates recover the rational parameter $t$ by R24 on the open chart, contradicting its rational-point exclusion.

For a nonzero two-torsion difference $T$, set $W=s\,{\rm N}_{L/\mathbf Q}(t)$ and $H={\rm Tr}_{L/\mathbf Q}(t)$. Then
$$
 W^2={\rm N}_{L/\mathbf Q}(3cu+1),\qquad
 sH^2={\rm Tr}_{L/\mathbf Q}(3cu+1)+2W.
$$
If $T=(0,0)$, translation by $T$ gives $\nu u=-1/u$. Hence $W^2=-8+3c\,{\rm Tr}(u)$ and $sH^2=(W+1)^2+9$. The right side is nonzero and has even 3-adic valuation, because $-1$ is a nonsquare modulo 3. The nonzero left side has odd valuation.

If $T=(-a,0)$, translation gives $(u+1)(\nu u+1)=2$. Writing $U={\rm Tr}(u)-1$ gives $u\,\nu u=-U$. For $c=1$ the two norm and trace equations become $W^2=4-6U$ and $(W-2)^2+2sH^2=18$. For $c=-1$ they become $W^2=-2-12U$ and $(W+4)^2-4sH^2=18$. An equation $X^2+\beta Y^2=18$ with $v_3(\beta)=1$ has no rational solution. The nonzero summands have opposite valuation parity. Their minimum must be two and come from $X^2$, and division by 9 then gives the nonsquare 2 modulo 3. The argument also covers a zero summand. If $T=(a,0)$, replacing $(u,c)$ by $(-u,-c)$ converts the abscissa involution to the preceding case while preserving $3cu+1$.

Finally the inverse graph has the same form with $u,v$ interchanged and signs $A'=A,c'=-Ac$, since $u=(Av+c)/(1-3Acv)$. More explicitly,
$$
 1-3Acv=\frac{4}{3cu+1}=\frac{4}{st^2}
       =s\left(\frac{2}{st}\right)^2.
$$
Thus $t'=2/(st)\in L$ supplies the required inverse square parameter with the **same** $s'=s$ and $v_3(s')=1$. The same calculation treats torsion difference on the second coordinate. Transfers with two nontorsion differences, such as those of #55 R27/R28, remain possible. This proof gives neither a value of R12's normalized local lift nor an upper bound on the original usual Selmer dimensions.
