// Second certificate, independent grid. Pure BigInt bounds, Node >= 18.
import assert from "node:assert/strict";
const N=200n, S=10n**10n;
function up(a,b) { assert(a>=0n && b>0n); return (a+b-1n)/b; }
// Evaluate the cumulative mass as one rational polynomial.
// A(t) = t^3*(14-3t^2-t^4)/(12*(1+6t^2+t^4)).
function cdf(i) {
  const num=i**3n*(14n*N**4n-3n*i*i*N*N-i**4n);
  const den=12n*N**3n*(N**4n+6n*i*i*N*N+i**4n);
  return [num,den];
}
const mass=[];
for(let i=0n;i<N;i++) {
  const [a,b]=cdf(i), [c,d]=cdf(i+1n);
  mass.push(up(S*(c*b-a*d),b*d));
}
const [a,b]=cdf(N);
assert.equal(48n*a,5n*b);
let worst=0n, box=[];
for(let p=30n;p<160n;p++) {
  const b=[], atten=[];
  // All denominators scaled by 10000*N^4.
  for(let dist=0n;dist<2n*N;dist++) {
    const den=289n*N**4n+10000n*p*p*dist*dist;
    b.push(up(S*(p+1n)*5000n*N**3n,den));
  }
  for(let i=0n;i<N;i++) {
    // exp(-x) <= 6 / (6 + 6x + 3x^2 + x^3), x=2*p*i/N^2.
    const u=2n*p*i,v=N*N;
    atten.push(up(6n*S*v**3n,6n*v**3n+6n*u*v*v+3n*u*u*v+u**3n));
  }
  const pos=mass.map(x=>x*S),neg=mass.map((x,i)=>x*atten[i]);
  for(let j=0;j<Number(N);j++) {
    let val=0n;
    for(let i=0;i<Number(N);i++) {
      let d=0;
      if(j>i+1)d=j-i-1;
      if(i>j+1)d=i-j-1;
      val+=pos[i]*b[d]+neg[i]*b[i+j];
    }
    if(val>worst){worst=val;box=[Number(p),j];}
  }
}
console.log("N=200 scale=10^10 cubic Taylor denominator, worst box",box);
console.log("max",worst.toString(),"/",(S**3n).toString());
assert(worst<S**3n);
console.log("PASS. sigma < 17/100");
