# R2119 — Nonzero contact Brauer classes on four genuine level-six families

We use the four fixed maximal-order references \(A=A_d/\mathbf Q\), \(d=19,43,67,163\), with \(\Delta_A=-d^3\) in the fixed global model and \(k=\mathbf Q(\sqrt{-d})\). Write \(a=c_4(A)\), \(b=c_6(A)\). For any short model \(F\) below with \(\Delta_F/\Delta_A\) a rational square, take \(w\) to be its positive rational square root and let \(D=[w]\in\mathbf Q^\times/\mathbf Q^{\times2}\). The two contacts are \(C_\epsilon=c_6(F)-\epsilon wb\), and the class used here is
\[
       \mathcal H=(C_+,D)+(C_-,-D)\in\operatorname{Br}(k)[2].
\]
We use additive notation for quaternion classes. Rational changes of variables within an isomorphism class multiply the two contact values by a sixth power and \(w\) by a sixth power.

## 1. Arithmetic progressions in the genuine family

Write \(M:y^2=x^3+27d^3\), \(G=(-dt_0/4,|b|/8)\), with \(t_0=\sqrt[3]{j(A)}<0\). Put \(x(nG)=X_n/B_n^2,\ y(nG)=Y_n/B_n^3\) in reduced form, \(B_n>0\). For every positive \(n\) prime to six the rank-one six-level construction supplies a rational elliptic curve \(F_n\) with
\[
  j(F_n)=(-4x(nG)/d)^3,\qquad F_n[6]\simeq_{\mathrm{symp}} A[6].
\]
For each row below, take **any** such curve, or any rational curve of the same \(j\) whose mod-three module is isomorphic to \(A[3]\). Allow \(n\) with \((n,6)=1\) and \(n\equiv n_0\) or \(-n_0\pmod{2T}\). In the last column \(\delta\) is chosen to satisfy \(n_0\equiv\delta\pmod T\); for the negative class replace it by \(-\delta\).

| \(d\) | \(-t_0\) | \(n_0\) | \(s\) | \(T=\mathrm{ord}(G\bmod s)\) | allowed \(n\bmod 2T\) | \(\delta\) for \(n_0\) |
|---|---:|---:|---:|---:|---|---:|
| 19 | 96 | 23 | 1657 | 24 | 23, 25 mod 48 | −1 |
| 43 | 960 | 7 | 98377 | 8 | 7, 9 mod 16 | −1 |
| 67 | 5280 | 23 | 601 | 24 | 23, 25 mod 48 | −1 |
| 163 | 640320 | 17 | 139729 | 16 | 17, 15 mod 32 | +1 |

1. At the displayed split ordinary prime \(s\), \(F_n\) and \(A\) have the same reduced \(j\) and **opposite, nonzero** Frobenius traces. Every non-CM curve \(F_n\) on this progression fails \(F_n[p]\simeq A[p]\) for every prime \(p>37\). Each row contains infinitely many prime indices. The reference and the actual marked curve are fixed when testing this equality.
2. For \(n\ne\pm1\), let \(\delta_n\) be \(+1\) or \(-1\) with \(n\equiv\delta_n\pmod T\). At both primes of \(k\) over \(s\) the invariant of \(\mathcal H\) equals \(1/2\) exactly when \(v_s(n-\delta_n)\) is even. In particular the displayed \(n_0\) has nonzero class, as does every positive \(n\equiv n_0\pmod{s\operatorname{lcm}(6,2T)}\). In either allowed class and under \((n,6)=1\), precisely the fraction \(s/(s+1)\) in natural density has the nonzero local class. All the other allowed indices still have the opposite trace in assertion 1.
3. The four **fixed** elliptic divisibility sequences have only finitely many nontrivial perfect powers \(B_r>1\) at prime indices \(r\) in their respective progressions. This finiteness need not give a practical upper bound for the finite list. The opposite trace at each \(s\) is completely explicit.

These are true six-marked points. The assertions concern comparison with the specified \(A_d\). An exceptional residual representation with a different reference is a different question. The proof uses no scan through candidate original primes.

## 2. Actual curves and all twist choices

[R1335 §§1–2](../results/R1335-original-four-Mordell-rank-one-and-prime-index-perfect-power-descent.md) proves the rank-one description, including the selected coset of the rational two-torsion. [R1337 §§1–2](../results/R1337-original-CM-generators-of-four-Mordell-sequences.md) identifies the indicated \(G=\pm P_A\) as a primitive generator. [R1336 §1](../results/R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md) constructs a morphism \(f:X_A(6)\to M\) with base value \(P_A\) and a rational isogeny \(\Psi:M\to X_A(6)\) satisfying \(f\Psi=[6]+P_A\). Choose the sign of \(nG\) so that \(\pm nG-P_A\in6M(\mathbf Q)\) and apply \(\Psi\) to its sixth preimage. The resulting point is a genuine rational noncuspidal marked elliptic curve. The signed choice has no effect on its \(j\). No nonzero multiple here has \(j=0,1728\): those cases would give \(x=0\) or \(y=0\), hence torsion. For the indices in our progressions \(j(F_n)\ne j(A)\), since the rational cube map is injective, \(G\) is nontorsion, and the only rational points with the same \(x\) are its two signs. Only finitely many indices have any CM \(j\), by the finiteness of the rational CM \(j\)-invariants.

For comparison use the auxiliary short model \(F^\#\) with \(c_4=4X_n,\ c_6=8Y_n\), i.e. coefficients \(-4X_n/48,-8Y_n/864\). Its discriminant is \(-d^3 B_n^6\); thus locally on this model \(w=B_n^3,\ D=[B_n]\). Its \(j\) equals \(j(F_n)\). Every rational \(F\) with this \(j\) is a quadratic twist of \(F^\#\), of class \(\lambda\). At a prime \(q\nmid6dB_n\) the displayed model has good reduction and a ramified quadratic twist gives scalar inertia \(-1\) on its mod-three module, whereas \(A[3]\) is unramified. For \(q\mid B_n,\ q\nmid6d\), this model has a unit \(c_4\) and positive discriminant valuation, hence multiplicative reduction. Over an unramified extension its mod-three inertia has both diagonal characters trivial, and a ramified twist gives both characters equal to a nontrivial quadratic character, again excluded. Thus a squarefree representative for \(\lambda\) is supported on \(2,3,d\) and its sign. This holds for every allowed \(n\), including composite indices.

The prime \(s\) in each row is \(1\bmod24\) and splits in \(k\). All of \(-1,2,3,d\) are squares in \(\mathbf Q_s^\times\), so every allowed \(F\) is isomorphic over \(\mathbf Q_s\) to \(F^\#\). In the positive-root normalization a short twisting model has \(w=|\lambda|^3 B_n^3\) and \(c_6(F)=\lambda^3 8Y_n\); an additional rational change of variables contributes the common sixth power. The two \(C\)'s may swap if \(\lambda<0\). Their product and the local Hilbert computation below are independent of that interchange because \(-1\) is a square at \(s\).

## 3. Exact computation and finite-field period

The complete modular certificates are as follows. In the first table \(P=\psi_{n_0}(G)\bmod s,\ Z=y(n_0G)\bmod s^2,\ Y=y(G)\bmod s^2,\ u=(Z^2-Y^2)/s\bmod s\). Each \(P\) is a quadratic nonresidue. The last pair is the unique nonnegative solution of \(4s=a_s^2+d v^2\); both coordinates are positive.

| \(d\) | \(P\) | \(Z\) | \(Y\) | \(u\) | \(\#M(\mathbf F_s)\) | \((|a_s|,v)\) |
|---:|---:|---:|---:|---:|---:|---|
| 19 | 848 | 1614113 | 9747 | 1090 | 1728 | (42,16) |
| 43 | 26388 | 6698326940 | 1048383 | 54784 | 98112 | (246,88) |
| 67 | 254 | 312431 | 294579 | 520 | 576 | (27,5) |
| 163 | 57065 | 18612290295 | 16141602117 | 10421 | 139008 | (546,40) |

For every \(q\nmid6d\), the integral point \(G\) on the good model is finite in reduction. If its reduction is killed by \(n\), then \(\psi_{n-1}(G)\) and \(\psi_{n+1}(G)\) are units since \([n\pm1]\bar G=\pm\bar G\ne O\). The recurrence \(\phi_n=x\psi_n^2-\psi_{n-1}\psi_{n+1}\) proves the numerator in \(x(nG)=\phi_n(G)/\psi_n(G)^2\) is then a unit. Otherwise \(\psi_n(G)\) is a unit. This uses the divisor of \(\psi_n\), or its reduction on the smooth elliptic curve, and applies also when \(q\mid n\). Hence \(v_q(B_n)=v_q(\psi_n(G))\) outside \(6d\). Their quotient up to sign is an \(S\)-unit supported on \(6d\). In particular whenever \(s\nmid \psi_n(G)\),
\[
                  (B_n/s)=(\psi_n(G)/s).
\]

For a finite-field point of order \(T\ge3\), Silverman's finite-field formula writes \(\psi_{n+jT}(G)/\psi_n(G)=\alpha^{jn}\beta^{j^2}\) with \(\alpha,\beta\in\mathbf F_s^\times\) at nonzero values. Our odd-index \(\psi_n\) has the same sign convention as his normalized polynomial, and even-index differences of convention have no effect here. For even \(j\) this ratio is a square. The result also transports to negative indices by \(\psi_{-n}=-\psi_n\) and \((-1/s)=1\) (equivalently apply the formula after the elementary Ward recurrence at negative indices). Thus \((B_n/s)=-1\) throughout both classes specified in §1. For precision one can verify the second positive representative \(2T-n_0\) directly modulo \(s\) with the recurrences below when it is positive; the four values are all nonresidues. The normalized points then satisfy \(nG=\delta_nG\) in \(M(\mathbf F_s)\). See [J. Silverman, *p-adic properties of division polynomials and elliptic divisibility sequences*, §3, Theorem 8(a)](https://arxiv.org/pdf/math/0404412).

The integral model for \(F^\#\) at \(s\) has reduced \(c_4=4x(G)B_n^2=a B_n^2\), since \(x(nG)\equiv x(G)\) and \(a=-dt_0\). Its reduced \(c_6\) equals \(\pm b B_n^3\), with both values nonzero. It is a quadratic twist of the reduction of \(A\) by \(B_n\) or \(-B_n\). Both are nonsquares. Here \(s\) splits in the maximal CM order of \(A\), so its reduction is ordinary, Frobenius lies in that order with norm \(s\), and its trace has the indicated nonzero absolute value by the exhaustive norm equation. Thus the traces are opposite. If \(p\ne s\), equality \(F[p]\simeq A[p]\) implies \(p\mid 2a_s\). The only prime above 37 in these four differences is 41 for \(d=43\); it splits in \(\mathbf Q(\sqrt{-43})\) since \((-43/41)=(-2/41)=1\). A non-CM \(F\) cannot have residual image in its split Cartan normalizer, by the split Cartan theorem used in [R1](../results/R1-exact-remaining-image.md). The same theorem excludes \(p=s\) since \(s\) splits in \(k\); alternatively ordinary good reduction gives distinct unramified quotient characters on \(F[s]\), \(A[s]\), with values \(a_s(F)\), \(a_s(A)\bmod s\). The quotient is unique because the other inertia character is cyclotomic and nontrivial.

## 4. All congruence depths at the contact

Here \(s\nmid6dx(G)y(G)T\). The recorded nonzero \(u\) gives \(v_s(y(n_0G)^2-y(G)^2)=1\). On the residue disk at \(\delta G\), the function \(y^2-y(G)^2\) has a simple zero at \(\delta G\): its derivative with respect to the invariant differential \(dx/(2y)\) is \(6x^2y\), an \(s\)-unit there. Translation to the identity gives a power series in an integral formal parameter with zero constant and unit linear coefficient. Thus the last valuation is the depth of \((n_0-\delta)G\) in the formal group. Write \(Q=TG\). For \(s\ge5\) the formal logarithm identifies its depth filtration on \(M_1(\mathbf Q_s)\) with \(s\mathbf Z_s\) preserving every valuation; directly this follows from the logarithm's linear term and the integral formal differential, whose \(z^j\)-coefficient after integration loses at most \(v_s(j)\). Since \((n_0-\delta)/T\) is an \(s\)-unit, \(Q\) has depth one. Consequently all allowed indices satisfy the exact formula
\[
              v_s\big(y(nG)^2-y(G)^2\big)=1+v_s(n-\delta_n).
\]
The product \(U=C_+C_-\) for \(F^\#\) equals \(64B_n^6\big(y(nG)^2-y(G)^2\big)\). The other models multiply it by a rational sixth power locally (in particular by a square); their exponent parity is identical. On \(\mathbf Q_s=k_{\mathfrak s}\) the two Hilbert summands combine to \((U,D)\), since \(-1\) is a square. The unit \(D\) is nonsquare. The unramified quadratic norm criterion gives local invariant \(1/2\) exactly at odd \(v_s(U)\). If the local Weierstrass scale is nonunit, take the same squareclass using the local unit model. This proves assertion 2, including the local density \((1-1/s)\sum_{j\ge0}s^{-2j}=s/(s+1)\). Dirichlet's theorem gives infinitely many prime indices in each allowed invertible class; it also applies after fixing a unit residue modulo \(s\) distinct from \(\delta_n\), so infinitely many of the prime indices have \(\mathcal H\ne0\). No prime-density assertion is needed for the valuation formula.

Finally, R1336, opening statement and §5, shows that \(B_r=Z^p>1\) for sufficiently large primes \(p,r\) forces a non-CM rational curve of precisely this \(j\) with both \(F_r[6]\simeq A[6]\) and \(F_r[p]\simeq A[p]\). The twist-support argument applies to every such curve. Thus \(p\) is bounded for prime indices in the listed progressions (finitely many small \(r\) also have bounded exponents for \(B_r>1\)). For each of those finitely many exponents the [Everest–Reynolds–Stevens fixed-exponent theorem, author version Theorem 0.1](https://arxiv.org/pdf/math/0606003#page=2) on the fixed sequences gives finiteness. The old \(d=163\) condition \(r=\pm1\bmod9\) in R1337 §3 and this modulus 32 have coprime moduli; infinitely many indices satisfy both it and the present wrong-trace class. These calculations are at four fixed auxiliary primes and apply across the genuine six-marked families.

## 5. Integer verification

The following plain JavaScript (BigInt throughout the arithmetic) reconstructs all four tables, including the exact order, primality, the sign of the division value, the unique norm representation, the simple contact, and the two signs of the progression. The fast bound for the division-polynomial array uses \(\gcd(\#M(\mathbf F_s),n_0^6-1)\); the verification then independently finds the first zero and checks \(n_0=\pm1\bmod T\).

```javascript
function gcd(a,b){while(b!==0n)[a,b]=[b,a%b];return a}
function mod(a,m){return (a%m+m)%m}
function pow(a,n,m){let b=1n;for(a=mod(a,m);n>0n;n>>=1n,a=a*a%m)if(n&1n)b=b*a%m;return b}
function sqrt(a){if(a<2n)return a;let x=1n<<BigInt(Math.ceil(a.toString(2).length/2));for(;;){let y=(x+a/x)/2n;if(y>=x)return x;x=y}}
function inv(a,m){let r=m,u=mod(a,m),v=0n,w=1n;while(u){const q=r/u;[r,u]=[u,r-q*u];[v,w]=[w,v-q*w]}if(r!==1n)throw Error("inverse");return mod(v,m)}
function check(ok){if(!ok)throw Error("certificate")}
function row(d,h,n,s){
  for(let i=2n;i*i<=s;i++)check(s%i!==0n)
  const x=d*h/4n, b=(3n*d)**3n, y=sqrt(x**3n+b), m=s*s
  check(y*y===x**3n+b && s%24n===1n && gcd(6n*d*x*y,s)===1n)
  check(pow(-d,(s-1n)/2n,s)===1n)
  let H=s+1n
  const Q=new Set()
  for(let j=1n;2n*j<s;j++)Q.add(j*j%s)
  for(let j=0n;j<s;j++){const t=(j*j%s*j+b)%s;H+=t===0n?0n:Q.has(t)?1n:-1n}
  const L=gcd(H,n**6n-1n)
  const P=[0n,1n,mod(2n*y,m),mod(3n*x**4n+12n*b*x,m),mod(4n*y*(x**6n+20n*b*x**3n-8n*b*b),m)]
  for(let i=5;i<=Number(L)+2;i++){
    const j=i>>1
    P[i]=mod(i%2 ? P[j+2]*P[j]**3n-P[j-1]*P[j+1]**3n :
      P[j]*inv(2n*y,m)*(P[j+2]*P[j-1]**2n-P[j-2]*P[j+1]**2n),m)
  }
  const j=Number(n)
  check(pow(P[j],(s-1n)/2n,s)===s-1n)
  const Y=mod((P[j+2]*P[j-1]**2n-P[j-2]*P[j+1]**2n)*inv(4n*y*P[j]**3n,m),m)
  const W=mod(Y*Y-y*y,m)
  check(W!==0n && W%s===0n)
  const norms=[]
  for(let v=0n;d*v*v<=4n*s;v++){const a=sqrt(4n*s-d*v*v);if(a*a+d*v*v===4n*s)norms.push([a,v])}
  check(norms.length===1 && norms[0][0]>0n && norms[0][1]>0n)
  const T=BigInt(P.findIndex((v,i)=>i>1 && v%s===0n));
  check(T>2n && H%T===0n && (n%T===1n || n%T===T-1n))
  const opposite=2n*T-n
  check(opposite>0n && pow(P[Number(opposite)],(s-1n)/2n,s)===s-1n)
  const delta=n%T===1n?1n:-1n
  check((n-delta)%s!==0n && gcd(s,T)===1n)
  const E=6n/gcd(6n,2n*T)*(2n*T)
  check(E%6n===0n && gcd(E*s,n)===1n)
  return [d,h,n,s,P[j]%s,Y,y%m,W/s,norms[0],H,T,delta,E,E*s]
}
const rows=[ [19,96,23,1657], [43,960,7,98377], [67,5280,23,601], [163,640320,17,139729] ]
for(const t of rows) console.log(row(...t.map(BigInt)).toString())
```


## Root review and scope of the calibration

The frozen complete source is blob `b330d2f52e6edec64976b70c9458ebdd4e81674d`, 15,288 characters. Root and height_recover independently read the proof, and each executed the complete BigInt certificate. Root directly read Silverman's Theorem 8(a), including its normalization and period formula, and the original Everest–Reynolds–Stevens Theorem 0.1, whose fixed-exponent assertion allows the base of the power to be any integer. It is this fixed-exponent theorem, after bounding the exponent by the wrong-trace test, that is used here.

Root additionally reconstructed nG by exact rational addition and doubling, independently of the division-polynomial recurrence, and only then reduced the coordinates modulo s squared. The four resulting y coordinates are 1614113, 6698326940, 312431, and 18612290295. The contact quotients are respectively 1090, 54784, 520, and 10421, as in the table. The denominator square root in each exact rational point is a nonsquare modulo s. A separate finite-field addition computation gives orders 24, 8, 24, and 16; the exact rational coordinates of TG have denominator valuation two, confirming formal depth one independently. These computations establish the displayed starting certificates, and the proof then handles every permitted index by the period and formal-group laws.

The added information in this calibration is that the quaternion contact class is actually nonzero on genuine six-marked curves, together with the exact formula at every congruence depth and its density. The opposite-trace obstruction also bounds perfect powers on the specified progressions in these fixed sequences. Other necessary local conditions on the same original curve may exclude some or all of these progressions as well; they are not separate curves or independent choices of the index. No conclusion about a different CM reference, all prime-index terms, or the absolute original exceptional-prime bound is made.
