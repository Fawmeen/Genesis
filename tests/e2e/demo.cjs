// Exercise the offline lesson with a tiny DOM double. No external packages.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
class Element {
 constructor(){this.children=[]}
 replaceChildren(...children){this.children=children;this.html=''}
 append(child){this.children.push(child)}
 set innerHTML(value){this.html=value;this.children=[]}
 get innerHTML(){return this.html}
 focus(){}
}
const nodes={},getElementById=id=>nodes[id]??=new Element();
const html=fs.readFileSync(__dirname+'/../../demo/index.html','utf8');
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document:{createElement:()=>new Element(),getElementById}});
for(const first of [0,1])for(const second of [0,1]){
 nodes.reset.onclick();nodes.choices.children[first].onclick();
 assert.equal(nodes.feedback.innerHTML.includes('Target 8'),first===0);
 nodes.feedback.children[0].onclick();
 assert(nodes.scene.innerHTML.includes('Target 4'));
 nodes.choices.children[second].onclick();
 assert(nodes.feedback.innerHTML.includes((1-second)+' / 1'));
}
console.log('Four lesson paths passed using a DOM double.');
