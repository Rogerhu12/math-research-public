// Exact two-variable coefficient certificate. Run with node, with no dependencies.
function gcd(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b) [a, b] = [b, a % b];
  return a;
}
function rat(a, b = 1n) {
  a = BigInt(a);
  b = BigInt(b);
  if (!b) throw Error("zero denominator");
  if (b < 0n) [a, b] = [-a, -b];
  const d = gcd(a, b);
  return [a / d, b / d];
}
const add = ([a,b], [c,d]) => rat(a*d + b*c,b*d);
const mul = ([a,b], [c,d]) => rat(a*c,b*d);
const neg = ([a,b]) => [-a,b];
const div = (a,[c,d]) => mul(a,rat(d,c));
const sum = a => a.reduce(add,rat(0));
function check(a,b) {
  if (a[0] !== b[0] || a[1] !== b[1]) throw Error("mismatch " + a + " vs " + b);
}

const top = 10;
function times(a,b) {
  return Array.from({length:top+1},(_,n) => sum(Array.from({length:n+1},(_,i) =>
    mul(a[i] || rat(0),b[n-i] || rat(0)))));
}
function power(a,n) {
  let out = [rat(1)];
  for (let j=0;j<n;j++) out = times(out,a);
  return out;
}
const xx = [rat(1),rat(-1,7)], logsig = [rat(0)];
for (let n=2;n<=top;n++) {
  const conv = sum(Array.from({length:n-1},(_,i) => mul(xx[i+1],xx[n-1-i])));
  xx.push(mul(rat(6,(6*n-2)*(6*n-3)-12),conv));
}
for (let n=1;n<=top;n++) logsig.push(mul(rat(-1,6*n*(6*n-1)),xx[n]));
function sigmaPower(m) {
  const f = [rat(1)];
  for (let n=1;n<=top;n++) {
    f.push(sum(Array.from({length:n},(_,i) => mul(rat(m*(i+1),n),
      mul(logsig[i+1],f[n-i-1])))));
  }
  return f;
}
const H = times(sigmaPower(2),xx);
const basis = Array.from({length:6},(_,j) => {
  const t = times(sigmaPower(34),power(xx,2+3*j));
  return Array.from({length:6},(_,n) =>
    n < 5-j ? rat(0) : mul(rat(1,4**j),t[n-5+j]));
});
function bin(n,k) {
  if (k<0 || k>n) return 0n;
  let c=1n;
  for (let i=0;i<k;i++) c=c*BigInt(n-i)/BigInt(i+1);
  return c;
}
function mixed(a,b) {
  const terms=[];
  for (let i=0;i<=a+b;i++) {
    const j=a+b-i;
    let c=0n;
    for (let k=Math.max(0,6*a-6*j);k<=Math.min(6*a,6*i);k++) {
      const l=6*a-k, sign=l%2 ? -1n : 1n;
      c+=sign*bin(6*i,k)*bin(6*j,l)*4n**BigInt(6*i-k+l);
    }
    terms.push(mul(rat(c),mul(H[i],H[j])));
  }
  return sum(terms);
}
function coordinates(jets) {
  const coeffs=Array(6);
  for (let n=0;n<6;n++) {
    const j=5-n;
    let value=jets[n];
    for (let k=j+1;k<6;k++) value=add(value,neg(mul(coeffs[k],basis[k][n])));
    coeffs[j]=div(value,basis[j][n]);
  }
  return coeffs;
}
const s=[-2,-5,-3,-53,28,0],
      u=[1024,-27136,-238592,-17408,69632,1024],
      v=[-2048,48128,130048,25600,-53248,1024];
const half=Array.from({length:6},(_,b) =>
  coordinates(Array.from({length:6},(_,a) => mixed(a,b))));
for (let i=0;i<6;i++) {
  const row=coordinates(half.map(col=>col[i]));
  for (let j=0;j<6;j++)
    check(row[j],rat(BigInt(v[i])*BigInt(v[j])-3072n*(
      BigInt(s[i])*BigInt(u[j])+BigInt(u[i])*BigInt(s[j]))));
}
const A=[[-14805,-2304,432,-720,495,41310],[-84672,-24417,5796,-4050,-9252,479043],[10296,-137538,46782,-5085,-23517,1114299],[-285642,-161334,46710,-1071,40698,3550365],[275265,-50634,-2817,8775,-18999,1398420],[-450,378,-90,72,162,12510]];
const B=[[-13165,1840,-514,250,275,-91970],[-149792,35315,-6608,2300,424,77843],[-321646,81046,-20680,10435,9737,1752343],[349454,-57650,23714,-3377,23234,2345473],[139873,-23554,6469,1157,2107,-718828],[-3370,262,2,40,-118,-200]];
function testEigen(x,real,imag) {
  for (const [mat,eig] of [[A,real],[B,imag]]) {
    for (let i=0;i<6;i++) {
      const ax=mat[i].reduce((acc,y,j)=>acc+BigInt(y)*BigInt(x[j]),0n);
      check(rat(ax,13122),mul(eig,rat(x[i])));
    }
  }
}
testEigen(s,rat(-7,2),rat(-1,2));
testEigen(u,rat(5,2),rat(-3,2));
testEigen(v,rat(1),rat(2));
console.log("All 36 separate-unit-character tensor coefficients and three CM13 eigenvectors verified.");
