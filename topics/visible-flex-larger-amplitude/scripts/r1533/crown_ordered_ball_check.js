function dyadic(x){const d=new DataView(new ArrayBuffer(8));d.setFloat64(0,x,false);const n=d.getBigUint64(0,false),e=Number((n>>52n)&2047n);if(e===0||e===2047)throw Error('normal word required');const m=(((n>>63n)===0n)?1n:-1n)*((1n<<52n)+(n&((1n<<52n)-1n)));return [m,e-1075]}
function down(x){const [m,e]=dyadic(x);return e>=0?((1000n*m)<<BigInt(e)):((1000n*m)>>BigInt(-e))}
function up(x){return -down(-x)}
function check(h){const [a,R,H,d,beta,b]=h.o;const t=(down(R)+down(b))/5n;const margin=[2n*t-up(R)+down(a),25n*(down(H)-2n*t)-27n*up(b),down(R)**2n-(up(Math.abs(d))+t)**2n-up(a)**2n];return {tMilli:String(t),gapMilli:String(margin[0]),heightOver25000:String(margin[1]),centerOverMillion:String(margin[2]),all:margin.every(v=>v>0n)}}
module.exports={check};