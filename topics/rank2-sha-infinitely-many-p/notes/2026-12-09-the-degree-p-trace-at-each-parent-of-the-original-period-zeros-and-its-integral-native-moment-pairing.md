# The degree-p trace at each parent of the original period zeros and its integral native moment pairing

Let $p$ be a sufficiently large inert prime for $K=\mathbf Q(\sqrt{-3})$, and put $r=p+1$, $h=r/3$ and $M=ph$. Use $E_t:y^2=x^3+tx+1$, $\omega=dx/(2y)$, $v=-4t^3/27$, the periods $A,K_0=tB$ with $A(0)=B(0)=1$, and $Z=K_0/A$. Write $Y=A F_2$ for the actual weight-one joint Hermite germ of the degree-90 section of $E_{225}$. Both uses of the symbol $K$ are separated here by the subscript on the period. For $6\mid a$, $a\ge6$, write $y_a=[Z^a]Y$ in the branch based at the canonical center. We identify the field tower on the first period zeros and compute the trace in its wild degree-$p$ step at every physical heat order. In particular the matrix (6) below has size $h$ with no change of the old character.

## The two levels of the axis fibers

On a fixed prime-to-$p$ full marking, the supersingular deformation disk of $E_0$ is the deformation disk of its connected height-two $p$-divisible group. The crystalline period map sends its Hodge line, in the horizontal basis transported from the center, to $[A:K_0]$ up to a fixed diagonal change of basis. Indeed the coefficient of the flat conjugate differential in the de Rham expansion of $\omega_t$ is a fixed nonzero multiple of $K_0$, and the coefficient of $\omega_0$ is $A$. These assertions follow from the two horizontal period equations and initial conditions in [the joint Hermite calculation, (5) and its following differential comparison](2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md). The horizontal CM basis identifies with the crystalline basis reducing to the two CM eigenspaces; equivalently use the comparison of the elliptic universal vector extension with the height-two deformation in [the Gross–Hopkins calculation](2026-12-09-two-characteristic-zero-horizontal-coefficients-for-the-first-quadratic-robert-residue.md). Both period maps are sections of the same de Rham isocrystal with Gauss–Manin connection and the specified initial basis. Their convergent power series on the disk are identified by uniqueness of the horizontal comparison. The $t$-coordinate is a versal integral deformation parameter, since the Kodaira–Spencer multiplier at zero is a unit outside the fixed exceptions.

For a cyclic subgroup $C\subset E_0[p^2]$ of order $p^2$, put $D=pC$. The level-two deformation has target $E_0/C$, and its special-fiber quotient is relative $p^2$-Frobenius, namely $[-p]$ after identifying the target on the given model. The first-level target $E_0/D$ has relative $p$-Frobenius, interchanging the CM eigenspaces. By the isogeny characterization of the crystalline period map, all the level-two targets have $K_0=0$ in the indicated framing, and the level-one targets have $A=0$. Concretely a lift of a quasi-isogeny whose map of the framed special isocrystal is scalar preserves the projective Hodge coordinate, and relative $p$-Frobenius exchanges the two coordinates at this CM center. For the precise fiber statement and the elementary divisor parity see [Yu, Sections 4, 6 and 11, pp. 296–297, 301–302 and 312–313](https://www.numdam.org/article/CM_1995__96_3_293_0.pdf). In the unramified quadratic case the deformation modulus of a cyclic level $s$ quotient has valuation $1/(p^{s-1}(p+1))$ (Gross, Proposition 5.3, or Yu's Theorem 2'). The same holds in $t$ since this is an integral parameter through the same center. Thus the $p(p+1)$ cyclic level-two points and the $p+1$ cyclic level-one points, with the framing, are exactly the first zeros in the $t$ disk on their respective axes. The counts and their simplicity agree with [the two first period edges](2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md).

In the coarse coordinate $v$, the three rotations of $t$ are combined. Equivalently $j(E_t)=1728v/(v-1)$ and the quotient of the cyclic subgroups is by $\mu_6/\{\pm1\}$. This group acts freely at either level since $p$ is inert. Distinct orbits give distinct coarse targets. For example, in the complex CM lattice description the target lattices $L_C$ between $\mathcal O_K$ and $p^{-s}\mathcal O_K$ for a cyclic group of order $p^s$ satisfy $\mathcal O_K L_C=p^{-s}\mathcal O_K$. Two homothetic target lattices of this kind must differ by a unit of $\mathcal O_K$. The map $C\mapsto pC$ descends to these orbits over $\mathbf Q$, and each coarse parent has $p$ children. In particular, writing $b=v(E_0/C)$, $b_1=v(E_0/D)$, one has
$$
 L_1=\mathbf Q_p(b_1)\subset L_2=\mathbf Q_p(b),\qquad
 [L_1:\mathbf Q_p]=h,\qquad [L_2:L_1]=p.                   \tag{1}
$$
The field inclusion follows directly by equivariance: a Galois element fixing the coarse child fixes its unique parent. The valuations $1/h,1/M$ and the conjugate counts prove the local degrees and total ramification; both displayed elements are uniformizers. One may recover the same parent algebraically as the unique ascending neighbor of the child among the degree-$p$ isogenous curves of the center, using their coarse $j$-coordinates.

## The original marked trace on a whole isogeny branch

Continue each cyclic subgroup and quotient in a sufficiently small characteristic-zero analytic neighborhood of the source center. Prime-to-$p$ level structures extend uniquely from the marked special fiber. Write $t_C(t)$ for the deformed target in the level-two framing, and $\lambda_C(t)$ for the differential multiplier of the quotient $\phi_C$. The relative comparison of the two horizontal bases is scalar $-p$: the induced isocrystal map at the common framed special fiber is $[-p]$, and the comparison commutes with the connection. Thus as actual local analytic germs,
$$
 Z(t_C(t))=Z(t),\qquad
 A(t_C(t))=-\lambda_C(t)A(t)/p.                              \tag{2}
$$
One can first verify the horizontal comparison at $t=0$ by crystalline functoriality for the lift of relative $p^2$-Frobenius and then use horizontality on the characteristic-zero branch. Evaluation of the Hodge vector, not just its projective line, fixes the second scalar. The Wronskian gives $dZ/dt=W/A^2$, $W=(1-v)^{-1}$, so $Z$ is a local parameter at every indicated point. Let $Y_C(Z)$ denote the $Y$ germ there, using this local parameter. Its coefficients need not equal the Taylor coefficients at the center.

The required finite trace can be proved directly from the actual marked functions. In each of the six terms of [the oriented joint section, (2)–(5)](2026-12-09-the-six-marked-eisenstein-terms-of-the-joint-hermite-section-for-the-curve-with-coefficient-225.md), the original weight-one coefficient is the sum of $J=(d\log\Psi_{91})/\omega$ at the transported 648 prime-to-$p$ points in $\mathcal A$. The function $\Psi_{91}$ has divisor $[91]^*[O]-91^2[O]$. Pushing that divisor forward along any of the good cyclic quotients gives the same division divisor on the target. The scalar ambiguity in the norm disappears from the relative logarithmic differential. Thus for a subgroup $D$ of order $p$ the value at the image of $P\in\mathcal A$, multiplied by the differential multiplier of the quotient, is $\sum_{U\in D}J(P+U)$. The same norm for the full multiplication map gives $\sum_{U\in E[p]}J(P+U)=pJ([p]P)$. Summing over all lines counts each nonzero point of $E[p]$ once and counts zero $p+1$ times. The degree-$p$ trace, including all lines, is therefore zero. Indeed $[p]\mathcal A=-\mathcal A$ at a good inert prime, by the original finite character on rational integers (the arithmetic Hecke character on $(p)$ is $-p$), and $J$ is odd. These are permutation relations on the actual transported labels, so the identity holds on the deforming curve, including after taking any first quotient.

Now fix the line $D$ and apply this zero trace to $E/D$ with its image marking. One of its $p+1$ lines gives the dual back edge, and the other $p$ are the quotients $C/D$. The back edge has composite multiplier $p$ and sends $\mathcal A$ to $[p]\mathcal A=-\mathcal A$; hence it contributes $-p$ times the starting weight-one function. The other $p$ terms contribute $+p$ times that function. The same identity holds for $F_2$: the rotations, the cyclic three-isogeny, and the fixed rescaling of differentials in its six terms commute with each good isogeny. In the three-isogeny square this follows by quotienting by the two coprime kernels in either order; the composite differential multipliers agree and the old $270$-lifts give the same target $90$-labels. For the level-two targets the native center marking is the quotient marking transported by $[-p]^{-1}$; this permutes $\mathcal A$ since $[-p]\mathcal A=\mathcal A$. It also preserves the order-three kernel and the specified image labels in the six-term construction. Consequently
$$
 \sum_{C:\,pC=D}\lambda_C(t)F_2(t_C(t))=p F_2(t),
 \qquad
 \sum_{C:\,pC=D}Y_C(Z)=-Y(Z).                                \tag{3}
$$
The second equality uses (2) and is an identity of whole germs at $Z=0$, including derivatives of the multipliers.

Let $s_a(b)$ be the residue of $Y\,dZ/Z^{a+1}$ at the indicated child, for $6\mid a$. It belongs to $L_2$: the coefficients of $A,B,f_2$ are rational and the three choices of $t_C$ have the same residue since $Z(\zeta t)=\zeta Z(t)$ and $Y(\zeta t)=Y(t)$ for $\zeta^3=1$. The $p$ children of a fixed line give exactly the relative embeddings after the coarse quotient; no two children of that line become identified since the rotations move the line itself. Taking coefficients in (3) proves
$$
                   \operatorname{Tr}_{L_2/L_1}s_a=-y_a .
 \tag{4}
$$
On summing over all $p+1$ framed lines and adjoining the residue at the center, the exterior residue in the $t$-disk is $-p\,y_a$. Equivalently, for $i=a/3-2$, the exterior Laurent coefficient at $i$ of $G U^a$, $G=f_2W/B,\ U=A/B$, is $-p$ times its center Taylor coefficient there. Indeed the change of residue from $Z$ to $t$ gives the common factor $x^i$ ($x=-4/27$) at both circles. The degree-three quotient counts each nonzero coarse root three times in $t$; the center is also ramified of degree three under $t\mapsto v$, giving the same coefficient ratio. This calculation uses the full heat weight $Z^{-a-1}$. An arbitrary polynomial in the child coordinate cannot be pulled outside the relative trace in (4).

## The integral pairing and the first correction to the Frobenius coordinate

Let $D_1$ be the monic minimal polynomial of $b_1$. At $a=r$ the joint formula gives the exact relation
$$
 \frac{y_r}{p}=C_*^{-1}(-540)^{-r}\,\frac{r!}{p}\,N_p(1)^2,
 \qquad C_*=35^2\,6!(-540)^{-6}.
 \tag{5}
$$
In this normalization $N_p(1)=[z^r]S$ for the true spherical degree-90 section. The endpoint series gives $N_p(1)\equiv N_p(0)\bmod p$, so the scalar in (5) is a unit times a square, and $N_p(0)=0$ implies $y_r/p\in p^2\mathbf Z_p$. This uses a congruence between the two specializations and claims no equality of them in characteristic zero.

In the power basis $1,b_1,\ldots,b_1^{h-1}$ form the $h$ by $h$ matrix
$$
 \mathcal M_{ij}=\operatorname{Tr}_{L_2/\mathbf Q_p}
       \left(\frac{b_1^{i+j}s_r(b)}{pD_1'(b_1)}\right)
 =-\frac{y_r}{p}\operatorname{Tr}_{L_1/\mathbf Q_p}
       \left(\frac{b_1^{i+j}}{D_1'(b_1)}\right),
       \qquad 0\le i,j<h .                                     \tag{6}
$$
The second trace extracts the $b_1^{h-1}$ coefficient of the remainder modulo $D_1$ by Lagrange interpolation. Since $D_1$ is Eisenstein, its matrix is the reverse identity modulo $p$. It is a unimodular integral trace pairing; the normalization pays exactly the tame different $v_{L_1}(D_1')=h-1$. Therefore (6) has residual rank $h$ when $N_p(0)$ is a unit, and rank zero when $N_p(0)$ reduces to zero. In the latter case the integral matrix is divisible by $p^2$. This pairing is obtained on actual marked isogenies before applying the trace to $\mathbf Q_p$.

The parent coordinate in the child field has a precise first departure from Frobenius. Let $P_p(V)\in\mathbf Z_p[V]$ of degree $<M$ be its unique power-basis representative, $P_p(b)=b_1$. Such a representative is integral because $b$ is a uniformizer in the totally ramified field. With $D_2$ the monic polynomial of $b$, [the actual period-zero different, (2)](2026-12-09-the-complete-trace-at-the-first-wild-period-zeros-reads-the-physical-inert-coefficient.md) gives $v_{L_2}(D_2')=2M-h-1$. Transitivity gives
$$
 d_{L_2/L_1}=2M-h-1-p(h-1)=M+2h-2 .
$$
The exact sequence of integral Kähler differentials identifies the relative different exponent with $\min(v_{L_2}(P_p'(b)),v_{L_2}(D_2'(b)))$: in $\Omega_{\mathcal O_{L_2}/\mathbf Z_p}$ the generator $db$ has relation $D_2'(b)\,db=0$, and one further kills $db_1=P_p'(b)\,db$. Since the relative exponent is strictly smaller than the absolute one, $v_{L_2}(P_p'(b))=M+2h-2$. Distinct monomials of degree $<M$ have distinct valuations modulo $M$ after multiplication by nonzero $\mathbf Z_p$ coefficients. It follows that
$$
 P_p(V)=F_p(V^p)+p V^{2h-1}E_p(V)\pmod {p^2},\qquad
 F'_p(0),E_p(0)\in\mathbf Z_p^\times .                          \tag{7}
$$
To see this, include all powers divisible by $p$ in $F_p(V^p)$. Reduction of $P'_p$ modulo $p$ vanishes, so all other coefficients are divisible by $p$. The terms of $P'_p$ from positive powers divisible by $p$ have valuation at least $M+p-1$. Since $2h-1<p$, the first non-Frobenius coefficient of valuation one is at degree $2h-1$; all lower ones are divisible by $p^2$. Finally $v_{L_2}(b_1)=p$ forces the coefficient at $V^p$ to be a unit. In particular the image of $\mathcal O_{L_1}/p$ in $\mathbf F_p[V]/V^M$ is precisely $\mathbf F_p[V^p]$ in this quotient. Formula (7) gives the cost of keeping the next digit. The rank in (6) is on the varying parent lattice; replacing its weights with fixed-index Taylor moments of $\mathfrak P$ would require a further comparison. It does not follow from the equality of the two residual subalgebras alone.
