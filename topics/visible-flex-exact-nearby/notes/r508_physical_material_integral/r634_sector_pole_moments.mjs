// Exact endpoint checks in millionths, using the four measured physical marks.
const Q=1000000n;
function q(s) {
  const neg=s.startsWith('-');if(neg)s=s.slice(1);
  const [a,b='']=s.split('.');
  if(b.length>6)throw Error(s);
  const x=BigInt(a||0)*Q+BigInt((b+'000000').slice(0,6));return neg?-x:x;
}
function check(x,s){if(!x)throw Error(s);}
for (const [side,raw] of [
 ['S',['1.49','1.81','1.02758','1.09602','.81178','1.07443','.23909','-.07325','1.277','.930','-.08227','.16813','.273']],
 ['N',['1.71','2.74','1.58728','1.66593','1.43543','1.67978','-.30980','-.42600','.727','.635','-.10922','.10801','.102']]
]) {
 const [a,b,i0,s0,i1,s1,c0,c1,k0,k1,lo,hi,g]=raw.map(q);
 for(const [i,s,c,k] of [[i0,s0,c0,k0],[i1,s1,c1,k1]]) {
  check(i>0n&&s<a&&b*(c>0n?c:0n)<Q*i,'arc interior');
  check(k*k*(Q-c)>Q*Q*(Q+c),'chord slope');
 }
 for(const l of [a,b]) {
  const f=k1*(l-i1)+Q*(g-lo),h=k0*(l-i0)+Q*(g+hi);
  check(f<0n||Q*Q*(l*l-s0*s0)>f*f,'first margin');
  check(h<0n||Q*Q*(l*l-s1*s1)>h*h,'second margin');
 }
 console.log(side,'both margins exceed',raw.at(-1));
}
// The first four positive terms in arcsin(x)/x, x^2=7/16.
const b=7n,d=16n;
check(1000n*(1680n*d**3n+280n*b*d**2n+126n*b*b*d+75n*b**3n)>1090n*1680n*d**3n,'north cap');
check(999n*1090n>1087n*1001n&&q('1.087')*q('1.58644')>q('1.71')*Q,'north length');
