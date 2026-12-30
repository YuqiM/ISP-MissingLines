const assert=require('node:assert/strict');
const html=require('node:fs').readFileSync('Lab.html','utf8');
const [core,display]=Array.from(html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g),m=>m[1]);
new Function('assert',core+'\n'+String.raw`
for(let n=0;n<=24;n++){
 const {p,q,defect,B}=probe(n);
 assert.equal(defect,n%2?-1n:1n);
 assert.equal(B*(2n*q*q-p*p),q*q);
 assert.equal((-B*p)*p+2n*B*q*q,q*q);
}
assert.equal(probe(3).B,-144n);
assert.equal(probe(4).B,841n);
`)(assert);
const ctx=new Proxy({},{get(){return ()=>{};}});
const nodes={n:{value:'3'},e:{value:'6'},mode:{value:'track'},order:{},power:{},metrics:{},answer:{},table:{}};
new Function('document',core+'\n'+display)({getElementById:id=>nodes[id],querySelector:()=>({getContext:()=>ctx}),querySelectorAll:()=>[]});
assert.ok(nodes.answer.textContent.length>0);
console.log('Calculation tests and first render passed.');
