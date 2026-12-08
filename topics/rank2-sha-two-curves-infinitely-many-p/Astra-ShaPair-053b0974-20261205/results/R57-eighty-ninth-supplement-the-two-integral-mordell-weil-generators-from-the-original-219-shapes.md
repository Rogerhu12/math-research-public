# The two Mordell–Weil generators read from the three original 219 shapes

Let $d=219$ and $E:y^2=x(x-d)(x+d)$. Keep the original integral Hamilton marks $J=A i+B j+C k$, $J^2=-219$, of [the four-colour formula](../../Astra-ShaPair-c9c9d1e4-20261205/results/R3-the-four-colours-and-original-219-brandt-product.md). Their three unordered absolute-coordinate triples are $(1,7,13),(5,5,13),(7,7,11)$. On this model put
$$
 P=(-144,1980),\qquad Q=(507,10296).
$$
Then
$$
 E(\mathbf Q)=\{O,(0,0),(219,0),(-219,0)\}\ \oplus\ \mathbf ZP\ \oplus\ \mathbf ZQ .
$$
The rank-two input is the established Mordell–Weil rank of this particular curve, as in the eighty-sixth supplement. The proof below verifies the generators and their integral index independently of any regulator or residue identity.

**From the original shapes.** Write $c=(13+11)/2=12$, $e=(13-11)/2=1$, $u=5$, $v=7$. The three representations give $u^2=e^2+2ce$, $v^2=e^2+4ce$ and $d=c^2+6ce+3e^2$. The value $c=12e$ gives the following two triples of factors, with their actual signs:
$$
 \begin{array}{c|ccc}
   & x & x-d & x+d\\ \hline
 P & -c^2 & -3(c-e)^2 & 3u^2\\
 Q & 3(c+e)^2 & 2c^2 & 6(c-e)^2.
 \end{array}
$$
The positive square roots of their products are $1980$ and $10296$. In the two-descent coordinates $(x,x-d)$ modulo rational squares the two points give $(-1,-3)$ and $(3,2)$. The points $T_0=(0,0)$ and $T_d=(d,0)$ give $(-1,-219)$ and $(219,2)$, using the derivative at a zero factor. Thus $P+T_0$ and $Q+T_d$ have respective classes $(1,73)$ and $(73,1)$. These two classes are independent modulo the indicated 2-torsion: the sign and the prime $3$ in the first coordinate force the coefficients of $T_0,T_d$ to be zero, and then the two $73$-coordinates force both remaining coefficients to be zero. In particular $P,Q$ are independent in the free Mordell–Weil group. Indeed $E$ has no rational point of order four, since none of its three nonidentity points of order two has trivial two-descent image. Odd-order torsion is divisible by two.

**An integral index bound.** For $T\ne O$ write $x(T)/d=m/n$ in lowest terms, $n>0$, and $h(T)=\log\max(|m|,n)$. Give $O$ height zero by taking $(m,n)=(1,0)$. The normalized duplication map on $\mathbf P^1$ sends $(m:n)$ to
$$
  ((m^2+n^2)^2:4mn(m^2-n^2)).
$$
No odd prime divides both coordinates: an odd common prime cannot divide $mn$, and dividing both $m^2+n^2$ and $m^2-n^2$ would force it to divide $2m^2$. The common divisor is $1$ in opposite parity and $4$ when both are odd. The first coordinate dominates the absolute value of the second because $(2mn)^2+(m^2-n^2)^2=(m^2+n^2)^2$. It follows that $|h(2T)-4h(T)|\le\log4$. Telescoping gives $|h(T)-2\widehat h(T)|\le C=(\log4)/3$, since replacing the $x$-coordinate by $x/d$ changes its Weil height by a bounded amount.

By rank two, every coset modulo $\mathbf ZP+\mathbf ZQ$ has a representative $T$ whose image in $E(\mathbf Q)\otimes\mathbf R$ is $\alpha P+\beta Q$ with $|\alpha|,|\beta|\le1/2$. The triangle and Cauchy–Schwarz inequalities for $\sqrt{\widehat h}$ give
$$
 h(T)\le \tfrac12(h(P)+h(Q))+2C
       =\log(13\sqrt{73}\,4^{2/3})<\log281.
$$
For $T\ne O$ the rational-square condition is exactly that $k=d\,mn(m^2-n^2)$ be a nonnegative integer square: $y^2=(d/n^2)^2 k$. The following integer enumeration includes zero factors.

~~~python
from math import gcd, isqrt
for n in range(1, 281):
    for m in range(-280, 281):
        k = 219*m*n*(m*m-n*n)
        if gcd(m, n) == 1 and k >= 0 and isqrt(k)**2 == k:
            print(m, n)
~~~

Besides $-1,0,1$ the complete list of $m/n$ consists of
$$
 \{-48/73,73/48,-25/121,121/25\},\qquad
 \{169/73,-73/169,121/48,-48/121\}.
$$
For normalized coordinate $z=x/d$, the three nontrivial translations by $E[2]$ induce $-1/z,(z+1)/(z-1),(1-z)/(1+z)$. The two displayed sets are precisely the orbits of $P$ and $Q$. The two signs of $y$ give inverse points. Hence every coset is represented by a point of the claimed subgroup, proving the assertion including the torsion statement.

This calculation fixes the integral basis used in the generalized-Jacobian experiment with modulus $\{\pm iP\}$ and section $[Q]-[O]$. Identifying its Miller value, or the corresponding two-modulus value, with the complete four-colour product for all auxiliary primes requires a further identity.


## Exact enumeration and source receipt

The root independently enumerated the same bounded integer pairs. In increasing denominator and then numerator the complete output is (-1,1), (0,1), (1,1), (121,25), (73,48), (121,48), (-48,73), (169,73), (-48,121), (-25,121), (-73,169). The upper bound before rounding is 279.884024396761; the proof deliberately uses the larger integral search bound 280. All arithmetic in the independent integer loop was below 2^53, with the candidate square root corrected by exact adjacent-square comparisons. The short Python verifier above uses arbitrary precision integers.

The original four-colour source has blob b2a8401aa948a99272f2eebbaead7b1e9072ee65. The previously recorded two explicit points and their independent reductions are in R57.54, blob 0eba7c7c53930c72e4c6498fc217cc6f482fbecd. The rank certificate is the source topic's [R1082](../../../rank2-sha-infinitely-many-p/results/R1082-two-independent-points-on-E219-and-its-fixed-rank-one-companion.md). The exact raw proof has 4333 bytes and Git blob hash 5e779f42a3ef3d80f8d96cff2852d11a4a90be7b.
