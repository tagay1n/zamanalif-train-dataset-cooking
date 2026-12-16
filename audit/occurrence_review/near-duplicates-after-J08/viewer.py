"""Create an offline, read-only browser for the near-duplicate audit."""
import json
from groups import GROUPS, run
from snapshot import OUT


PAGE = """<!doctype html>
<html lang="en"><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Zamanalif · Near-duplicate review</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f4f4ef;color:#162d30;font:16px/1.5 system-ui,sans-serif}
main{width:min(1200px,96%);margin:auto;padding:2rem .4rem}small,footer{font-size:.88rem;color:#486165}
h1{font-size:clamp(1.6rem,4vw,2.4rem);line-height:1.2;margin:.4rem 0}header small{font-weight:bold;letter-spacing:.11em}
nav,.controls{display:flex;flex-wrap:wrap;gap:.7rem;align-items:center;margin-top:1.3rem}
button,input,select{font:inherit;padding:.45rem .7rem;border:1px solid #728589;background:white;color:inherit;border-radius:6px;max-width:100%}
input{flex:1;min-width:12rem}button{cursor:pointer;background:#155a53;color:white}button:disabled{opacity:.42;cursor:default}
#count{min-width:8rem;font-variant-numeric:tabular-nums;text-align:center}
#label{margin-left:auto;font-weight:600}article{margin:1rem 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1px;background:#d6ded9;border:1px solid #d6ded9;border-radius:12px;overflow:hidden}
section{padding:1rem 1.3rem;background:white}h2{font-size:1.05rem;margin:.2rem 0 .8rem}h2 small{font-weight:400;padding-left:.6rem}
p{white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.6;margin:.4rem 0 1.2rem}
p:last-child{margin-bottom:0}mark{background:#ffdfaa;color:#4a2900;font-weight:600;border-radius:3px}
section+section mark{background:#c9ece0;color:#063e39}footer{margin-top:1rem}#note{margin-top:.7rem}
@media(max-width:750px){article{grid-template-columns:1fr}#label{margin:0;width:100%}}
</style>
<main><header><small>CYRILLIC / ZAMANALIF · AFTER J08</small>
<h1>Near-duplicate review</h1>
<div>1,239 comparisons across 1,889 sentence IDs. Text reflects approved SQLite readings.
Row numbers refer to the unchanged training export.</div></header>
<div class="controls"><select id="group" aria-label="Review group"></select>
<input type="search" id="search" placeholder="Search text, row or sentence ID" aria-label="Find a pair"></div>
<nav><button id="prev">← Previous</button><span id="count" aria-live="polite"></span><button id="next">Next →</button><span id="label"></span></nav>
<div id="note"></div>
<article id="pair"></article>
<footer>Highlighted text shows literal differences. A middle dot shows a changed space, ↵ a line break,
∅ an empty span and SHY a soft hyphen. Distance counts edits to casefolded source letters and digits.
Use the arrow keys to browse. This view makes no changes.</footer></main>
<script id="data" type="application/json">DATASET_HERE</script>
<script>
const $=id=>document.getElementById(id);
const {groups,rows}=JSON.parse($("data").textContent);
const notes={
D1:"The Latin sentences match exactly. Check whether each Cyrillic form supplies useful training variation.",
D2:"Only whitespace differs. Check word boundaries before treating the versions as interchangeable.",
D3:"Letters and digits match after case folding. Check punctuation, hyphenation and capitalization.",
D4:"The difference is limited to ж / җ and the corresponding j / c. Both spellings can reflect their source.",
D5:"One normalized source edit. Check the word and its role in the sentence.",
D6:"Two to six normalized source edits. Check names, places, endings and omitted words.",
D7:"Digit runs differ. Review dates, quantities and article numbers before considering any merge."};
let position=0, results=[];
for(const [g,name] of Object.entries(groups)){
 if(g==="D0")continue;
 $("group").add(new Option(g+" · "+name+" ("+rows.filter(r=>r[0]===g).length+")",g));
}
$("group").add(new Option("All groups ("+rows.length+")","all"));
function paragraph(text,diffs,side){
 const p=document.createElement("p");const chars=Array.from(text);let start=0;
 for(const span of diffs){
  const [a,b]=span.slice(2*side,2*side+2);
  p.append(chars.slice(start,a).join(""));
  const mark=document.createElement("mark");
  mark.textContent=chars.slice(a,b).join("").replaceAll(" ","·").replaceAll("\\n","↵").replaceAll("\\u00ad","[SHY]")||"∅";
  p.append(mark);start=b;
 }
 p.append(chars.slice(start).join(""));return p;
}
function show(){
 const item=results[position];$("pair").replaceChildren();
 $("count").textContent=results.length?(position+1)+" of "+results.length:"No matches";
 $("prev").disabled=position===0;$("next").disabled=position+1>=results.length;
 $("label").textContent=item?item[0]+" · Source distance "+item[5]:"";
 $("note").textContent=item?notes[item[0]]:"Try another group or search term.";
 if(!item)return;
 for(const side of [0,1]){
  const section=document.createElement("section");const h=document.createElement("h2");
  const sub=document.createElement("small");sub.textContent=item[2+2*side];
  h.append("Row "+item[1+2*side].toLocaleString("en-US"),sub);section.append(h);
  for(const k of [0,1]){
   const tag=document.createElement("small");tag.textContent=k?"ZAMANALIF":"CYRILLIC";
   section.append(tag,paragraph(item[6+side+k*2],item[10+k],side));
  }
  $("pair").append(section);
 }
}
function select(){
 const q=$("search").value.toLowerCase().trim(),group=$("group").value;
 results=rows.filter(r=>(group==="all"||r[0]===group)&&(!q||r[2]===q||r[4]===q||
 (/^[0-9,]+$/.test(q)?[r[1],r[3]].includes(Number(q.replaceAll(",",""))):r.slice(6,10).some(s=>s.toLowerCase().includes(q)))));
 position=0;show();
}
$("group").onchange=select;$("search").oninput=select;
$("prev").onclick=()=>{if(position>0){position--;show()}};
$("next").onclick=()=>{if(position+1<results.length){position++;show()}};
document.onkeydown=e=>{
 if(["INPUT","SELECT"].includes(document.activeElement.tagName))return;
 if(e.key==="ArrowLeft")$("prev").click();if(e.key==="ArrowRight")$("next").click();
};
select();
</script></html>"""


if __name__=="__main__":
    data = json.dumps(dict(groups=GROUPS,rows=run()),ensure_ascii=False,separators=(",",":"))
    (OUT/"review.html").write_text(PAGE.replace("DATASET_HERE",data.replace("<",r"\u003c")))
