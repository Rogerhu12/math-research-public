# R2446 — Joint fractional moments of opposite tame central values and logarithmic decay of the true toric mean

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-joint-fractional-moments-of-opposite-tame-central-values-and-logarithmic-decay-of-the-true-toric-mean.md)。以下保留全部证明正文。

# Joint fractional moments of opposite tame central values and logarithmic decay of the true toric mean

Use the good split auxiliary primes $q\asymp X$, $r=P^+(q-1)>X^\beta$, $2/3<\beta<0.6759$, retained in [the power-saving angular moment estimate](../notes/2026-12-12-power-saving-fourier-moments-of-the-actual-central-values-on-large-prime-order-angular-orbits.md). Use that note's $L_\chi=L(\psi\chi,1)$ for $E:y^2=x^3+225$ and the probability average over the $r-1$ nontrivial characters of the order-$r$ quotient. Write $L^+=L_\chi$, $L^-=L_{\chi^{-1}}$. Both are nonnegative.

**Theorem.** Uniformly for $u,v\ge0$, $u+v\le1$,
$$
        \mathbf E (L^+)^u(L^-)^v
                \ll_\beta (\log X)^{-(u+v-u^2-v^2)/2}.           \tag{1}
$$
Zero exponents mean factors one. Moreover
$$
             \left(\prod_{\chi\ne1} L_\chi\right)^{1/(r-1)}
                           \ll_\beta(\log X)^{-1/2}.              \tag{2}
$$
For the actual integer quaternionic sum evaluated at $\chi$, denoted by $A(\chi)$,
$$
     \mathbf E |A(\chi)/\sqrt q|^k
                 \ll_\beta (\log X)^{-k(2-k)/4}\quad(0\le k\le1).
                                                                    \tag{3}
$$
In particular the absolute first moment decays after normalization by $\sqrt q$, including at the endpoint where the separate first moments of $L^+$ and $L^-$ stay bounded below.

## Three Fourier functionals

At split rational primes $l\nmid30$ use $z_l=\chi((\pi_l))$ and $a_l=\psi((\pi_l))/l$, with $|a_l|=l^{-1/2}$. For either sign write $a_l^+=a_l,\ a_l^-=\bar a_l$. In this proof $\nu_0$ denotes product Haar and $\nu_\pm$ the product circle measures with independent densities
$$
                    (1-|a_l|^2)/|1-a_l^\pm z_l|^2 .
$$
Let $c_0=2L^{(30)}(1,\varepsilon_K)>0$. The angular moment estimate says for any Laurent polynomial $F$ with every monomial $\prod z_l^{d_l}$ satisfying $\prod l^{|d_l|/2}\le X^\delta$,
$$
 \mathbf E L^\pm F=c_0\int F\,d\nu_\pm+O_\beta(X^{-\delta}\|F\|_1),
 \qquad
 \mathbf E F=\int F\,d\nu_0+O_\beta(r^{-1}\|F\|_1),              \tag{4}
$$
where the norm is the sum of absolute coefficients. The second weighted sign follows by inversion of the character.

Take $Y=X^\eta$ for a small constant $\eta>0$ to be fixed. In the block
$$
        I_j=(Y^{2^{-j-1}},Y^{2^{-j}}]\qquad(j=0,1,\ldots)
$$
retain only split primes away from $30$. Omit empty blocks. Write
$$
       U_j^\pm=-2\Re\sum_{l\in I_j}a_l^\pm z_l,\quad
       V_j=uU_j^++vU_j^-,\quad L_j^*=|U_j^+|+|U_j^-|.
$$
In each of the three product measures, the means of $U_j^\pm$ and the sums of the squared ranges of the individual independent terms are absolutely bounded, by the uniform bound for $\sum_{l\in I_j}1/l$. Hence for each fixed $C$,
$$
                      \int e^{C L_j^*}\,d\nu_\star\ll_C 1          \tag{5}
$$
uniformly in the blocks and signs, by the exponential inequality for independent bounded variables.

## Positive truncations whose product majorizes one

On this block use the three real linear forms
$$
                B_+=U_j^+-V_j,\quad B_-=U_j^--V_j,\quad B_0=-V_j .
$$
Their weighted sum with weights $u,v,1-u-v$ is zero. Put $n_j=n_0(j+1)^2$ for a sufficiently large fixed integer $n_0$. Write $n=n_j$ and choose a small absolute constant $\epsilon$, say $1/100$. For each of the three forms take the polynomial
$$
       F_{\star,j}=\sum_{i=0}^{2n}\frac{B_\star^i}{i!}
              +\left(\frac{(U_j^+)^2+(U_j^-)^2}{\epsilon^2n^2}\right)^n .
$$
The even Taylor polynomial of $e^x$ is positive for every real $x$ by the integral remainder for negative $x$. If $H=((U_j^+)^2+(U_j^-)^2)^{1/2}\ge\epsilon n$, all three polynomials are at least one. Otherwise they each dominate $e^{B_\star}$: $|B_\star|\le3H$, and
$$
             e^{3H}(3H)^{2n+1}/(2n+1)!
                       \le (H/(\epsilon n))^{2n}
$$
by the factorial lower bound and the indicated choice of $\epsilon$. Thus for $F_\star=\prod_j F_{\star,j}$,
$$
                         F_+^uF_-^vF_0^{1-u-v}\ge1.              \tag{6}
$$
Also the integrals of $F_{\star,j}$ in the three measures differ from those of $e^{B_\star}$ by $O(2^{-n})$. Indeed the tail of the absolute exponential series is bounded by $2^{-2n}e^{2|B_\star|}$, and the correction term has the same type of bound using $x^{2n}\le(2n)!e^{C x}/C^{2n}$ for a sufficiently large fixed $C$ and (5). Jensen and (5) bound the exponential integrals below by an absolute positive constant. The product of these relative losses is bounded since $\sum_j2^{-n_j}<\infty$.

All three products satisfy (4) with coefficient norms at most $X^{\delta/2}$ if $\eta$ is sufficiently small. To check this, each block has degree at most $2n_j$ and its linear forms have coefficient norms $O(1+Y^{2^{-j}})$. Thus the logarithm of the maximal monomial size and that of the coefficient norm are bounded by
$$
            C\sum_{j:\ I_j\ne\varnothing} n_j(1+2^{-j}\log Y)
                       \ll_{n_0}\log Y+O_{n_0}((1+\log\log Y)^3).
$$
The polynomial costs can therefore be absorbed with $\eta$ fixed independently of $X,u,v$.

## Product integrals and the geometric mean

For one circle with Poisson parameter $a$ and $|b|\ll l^{-1/2}$ the logarithm of the integral of $\exp(-2\Re(bz))$ is
$$
                    |b|^2-2\Re(b\bar a)+O(l^{-3/2}).
$$
This follows by Taylor expansion and $\mathbf E z=\bar a$, $\mathbf E z^2=\bar a^2$. It holds for Haar by taking $a=0$. Put $c_l=u a_l+v\bar a_l$. For $\nu_\pm$ use $b=a_l^\pm-c_l$ and for $\nu_0$ use $b=-c_l$. The logarithms are respectively $-|a_l|^2+|c_l|^2+O(l^{-3/2})$ and $|c_l|^2+O(l^{-3/2})$. Furthermore
$$
             \sum_{l\le Y\ {\rm retained}}|a_l|^2
                      =\tfrac12\log\log Y+O(1),\qquad
             \sum_{l\le Y\ {\rm retained}}\Re(a_l^2)=O(1).
$$
The second bound follows by partial summation from the prime ideal theorem with the classical zero-free region for the fixed nontrivial angular Hecke character $\psi^2/\mathrm N$; the two split places contribute conjugate terms and higher-degree prime ideals have summable reciprocal norms. The first is Mertens in the two reduced classes modulo three. Thus $\sum|c_l|^2=(u^2+v^2)\tfrac12\log\log Y+O(1)$.

Use (6) and Hölder with the three weights on $L^+F_+, L^-F_-, F_0$. By (4), the block bounds and these product integrals we get (1), since $Y$ is a fixed power of $X$. In (4) the absolute errors are power-saving and all main terms are bounded below by a fixed negative logarithmic power. Formula (3) follows from $|A(\chi)|^2=\text{constant}\cdot q L^+L^-$ by [the toric cardinality formula](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md).

To prove (2) take $u=v=0$ in the construction of $F_+$, so $B_+=U_j^+$. Each block satisfies
$$
                  \log F_{+,j}\ge U_j^+-(U_j^+)^2/(4n_j).
$$
For negative arguments this follows from domination of the exponential by the even Taylor polynomial. For positive $x$ its logarithmic derivative is at least $1-x/(2n_j)$ by retaining the penultimate term in the denominator. By the unweighted assertion in (4), $\sum_j\mathbf E U_j^+=O(1)$ and $\mathbf E(U_j^+)^2\ll1$ uniformly. The first bound uses $\sum_{l\le Y}|a_l|/r\ll\sqrt Y/r$ and the second follows from Haar orthogonality and the coefficient bounds. Consequently $\mathbf E\log F_+\ge-O(1)$. The preceding product integral gives $\mathbf E L^+ F_+\ll(\log X)^{-1/2}$. Now arithmetic-geometric mean applied to $L^+F_+$ proves (2), also when any factor is zero. This last step avoids taking a fractional power estimate with an uncontrolled constant to the limit at exponent zero.
