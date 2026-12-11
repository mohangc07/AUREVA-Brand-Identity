const V = {"#24282A":"VariableID:1:7","#2F4B43":"VariableID:1:9","#D6DFD6":"VariableID:1:11","#F3F1EB":"VariableID:1:13","#A4543A":"VariableID:1:15","#666B64":"VariableID:1:17","#FFFFFF":"VariableID:1:19"};
const vars = {}; for (const k in V) vars[k] = await figma.variables.getVariableByIdAsync(V[k]);
const hx = c => "#" + [c.r,c.g,c.b].map(v => Math.round(v*255).toString(16).padStart(2,"0")).join("").toUpperCase();
const bindP = p => { if (p.type!=="SOLID") return p; const v = vars[hx(p.color)]; return v ? figma.variables.setBoundVariableForPaint(p,"color",v) : p; };
const sets = {"Primary Wordmark":"1:46","Horizontal":"1:70","Stacked":"1:94"};
const TS = {}; for (const s of await figma.getLocalTextStylesAsync()) TS[s.name] = s;
await figma.loadFontAsync({family:"Instrument Sans",style:"SemiBold"}); await figma.loadFontAsync({family:"Instrument Sans",style:"Regular"});
const out = [];
for (const it of ITEMS) {
  const f = figma.createNodeFromSvg(it.svg); f.name = it.label || it.n; f.x = it.x; f.y = it.y;
  for (const t of f.findAllWithCriteria({types:["TEXT"]})) {
    const fn = t.fontName;
    if (fn !== figma.mixed) {
      await figma.loadFontAsync(fn);
      if (fn.family==="Instrument Sans" && fn.style==="Bold") { t.fontName = {family:"Instrument Sans",style:"SemiBold"}; }
      if (fn.family==="Instrument Sans" && fn.style==="Bold Italic") { t.fontName = {family:"Instrument Sans",style:"SemiBold Italic"}; }
    }
    t.fills = t.fills.map(bindP);
  }
  for (const n of f.findAll(n => n.type!=="TEXT" && "fills" in n && Array.isArray(n.fills) && n.fills.length)) n.fills = n.fills.map(bindP);
  for (const n of f.findAll(n => "strokes" in n && n.strokes.length)) n.strokes = n.strokes.map(bindP);
  if (Array.isArray(f.fills)) f.fills = f.fills.map(bindP);
  for (const w of (it.wm||[])) {
    const set = await figma.getNodeByIdAsync(sets[w.kind]);
    const way = w.fill==="#24282A" ? "Black" : (w.fill==="#2F4B43" ? "Mono meniscus" : "White");
    const inst = set.children.find(c => c.name==="Colourway="+way).createInstance();
    f.appendChild(inst); const k = it.k || 10;
    const natW = {"Primary Wordmark":726.5,"Horizontal":884.1,"Stacked":726.5}[w.kind];
    inst.rescale((natW*w.s*k)/inst.width); inst.x = w.x*k; inst.y = w.y*k; inst.name = "Logo (instance)";
    if (w.fill==="#F3F1EB") for (const v of inst.findAllWithCriteria({types:["VECTOR"]})) v.fills=[figma.variables.setBoundVariableForPaint({type:"SOLID",color:{r:0,g:0,b:0}},"color",vars["#F3F1EB"])];
  }
  if (it.caption) { const c = figma.createText(); c.textStyleId = TS["AUREVA/Caption"].id; c.characters = it.caption; c.x = it.x; c.y = it.y - 36; c.name = "Caption · " + (it.label||it.n); out.push(c.id); }
  out.push(f.id);
}
return { created: out };
