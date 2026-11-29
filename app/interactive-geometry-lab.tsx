"use client";

import {useId,useState} from "react";
import {add,distance,middle,point,pythagorasModel,scale,subtract,talesModel,triangleFromAngles,type Point} from "./interactive-geometry";
import {mathHtml} from "./math-format";
import {localize,useCurrentScript} from "./i18n";

const WIDTH=460,HEIGHT=320;
const fmt=(n:number)=>n.toLocaleString("sr-Latn-RS",{maximumFractionDigits:2});
const list=(points:readonly Point[])=>points.map(p=>p.join(",")).join(" ");
function fit(points:readonly Point[]){
  const xs=points.map(p=>p[0]),ys=points.map(p=>p[1]);
  const x=(Math.max(...xs)+Math.min(...xs))/2,y=(Math.max(...ys)+Math.min(...ys))/2;
  const k=Math.min((WIDTH-82)/Math.max(0.01,Math.max(...xs)-Math.min(...xs)),(HEIGHT-74)/Math.max(0.01,Math.max(...ys)-Math.min(...ys)));
  return (p:Point)=>point(WIDTH/2+(p[0]-x)*k,HEIGHT/2+(p[1]-y)*k);
}
function SvgLabel({at,children}:{at:Point;children:React.ReactNode}){
  return <text x={at[0]} y={at[1]} textAnchor="middle" dominantBaseline="central">{children}</text>;
}
function Slider({label,min,max,value,set,suffix=""}:{label:string;min:number;max:number;value:number;set:(value:number)=>void;suffix?:string}){
  const id=useId(),script=useCurrentScript();
  return <div className="geometry-control">
    <label htmlFor={id}>{label}</label><output htmlFor={id} aria-hidden="true">{value}{suffix}</output>
    <input id={id} type="range" min={min} max={max} value={value} aria-label={localize(label,script)} onChange={e=>set(Number(e.target.value))}/>
  </div>;
}
function AngleTrace({at,left,right}:{at:Point;left:Point;right:Point}){
  const u=subtract(left,at),v=subtract(right,at);
  const r=Math.min(23,distance(at,left)*0.27,distance(at,right)*0.27);
  const a=add(at,scale(u,r/Math.hypot(...u))),b=add(at,scale(v,r/Math.hypot(...v)));
  const orientation=u[0]*v[1]-u[1]*v[0];
  return <path className="geometry-angle" d={`M${a.join(" ")} A${r} ${r} 0 0 ${orientation>0?1:0} ${b.join(" ")}`}/>;
}
function AngleLab(){
  const [alpha,setAlpha]=useState(50),[beta,setBeta]=useState(60);
  const {vertices,angles}=triangleFromAngles(alpha,beta);
  const draw=fit(vertices),pts=vertices.map(draw);
  const center=scale(pts.reduce(add),1/3);
  const script=useCurrentScript();
  return <article className="geometry-lab" data-geometry="triangles">
    <h3>Zbir uglova na promenljivom trouglu</h3>
    <div className="geometry-controls"><Slider label="Ugao kod temena A" min={10} max={170-beta} value={alpha} set={setAlpha} suffix="°"/><Slider label="Ugao kod temena B" min={10} max={170-alpha} value={beta} set={setBeta} suffix="°"/></div>
    <svg data-no-transliterate viewBox={`0 0 ${WIDTH} ${HEIGHT}`} role="img" aria-label={localize(`Trougao sa uglovima ${angles.join(", ")} stepeni`,script)}>
      <polygon data-geometry-triangle points={list(pts)} className="geometry-triangle"/>
      {pts.map((p,i)=>{
        const outward=subtract(p,center),outside=add(p,scale(outward,24/Math.hypot(...outward)));
        return <g key={i}><AngleTrace at={p} left={pts[(i+1)%3]} right={pts[(i+2)%3]}/><circle cx={p[0]} cy={p[1]} r="4"/><SvgLabel at={outside}>{["A","B","C"][i]}</SvgLabel></g>;
      })}
    </svg>
    <p className="geometry-equation" data-no-transliterate>∠A = {alpha}° · ∠B = {beta}° · ∠C = {angles[2]}°</p>
    <p><strong data-no-transliterate>{alpha}° + {beta}° + {angles[2]}° = 180°.</strong> Menja se oblik trougla, ali ne i zbir uglova.</p>
    <button type="button" onClick={()=>{setAlpha(50);setBeta(60)}}>Vrati početne uglove</button>
  </article>;
}
function PythagorasLab(){
  const [a,setA]=useState(3),[b,setB]=useState(4),[step,setStep]=useState(0);
  const {vertices,squares,total}=pythagorasModel(a,b);
  const draw=fit(squares.flatMap(s=>s.corners)),r=draw(vertices[0]),c=Math.sqrt(total);
  const script=useCurrentScript();
  const steps=["a² + b² = c²",`${a}² + ${b}² = c²`,`${a*a} + ${b*b} = c²`,
    `c² = ${total}`, `c = [[sqrt:${total}]] ${Number.isInteger(c)?"= ":"≈ "}${fmt(c)} cm`];
  return <article className="geometry-lab" data-geometry="pythagoras">
    <h3>Kvadrati nad stranicama pravouglog trougla</h3>
    <div className="geometry-controls"><Slider label="Kateta a (cm)" min={2} max={12} value={a} set={v=>{setA(v);setStep(0)}}/><Slider label="Kateta b (cm)" min={2} max={12} value={b} set={v=>{setB(v);setStep(0)}}/></div>
    <svg data-no-transliterate viewBox={`0 0 ${WIDTH} ${HEIGHT}`} role="img" aria-label={localize(`Pravougli trougao i tri kvadrata nad stranicama. Površine kvadrata su ${a*a}, ${b*b} i ${total} kvadratnih centimetara.`,script)}>
      {squares.map((s,i)=><g key={i}><polygon data-square={["a","b","c"][i]} points={list(s.corners.map(draw))} className={`geometry-square square-${i}`}/><SvgLabel at={draw(s.center)}>{["a²","b²","c²"][i]}</SvgLabel></g>)}
      <polygon points={list(vertices.map(draw))} className="geometry-triangle"/>
      <path className="geometry-angle" d={`M${r[0]+10} ${r[1]}v-10h-10`}/>
    </svg>
    <p>Kvadrati nad katetama imaju površine <strong>{a*a} cm²</strong> i <strong>{b*b} cm²</strong>. Zajedno imaju istu površinu kao kvadrat nad hipotenuzom.</p>
    <ol className="geometry-steps" aria-live="polite">{steps.slice(0,step+1).map(line=><li key={line}><span className="math" dangerouslySetInnerHTML={{__html:mathHtml(line)}}/></li>)}</ol>
    {step===4&&<p>Biramo pozitivan koren: hipotenuza je dužina.</p>}
    <div className="geometry-buttons"><button type="button" disabled={step===0} onClick={()=>setStep(v=>v-1)}>Prethodni korak</button><button type="button" disabled={step===4} onClick={()=>setStep(v=>v+1)}>Sledeći korak</button><button type="button" onClick={()=>{setA(3);setB(4);setStep(0)}}>Vrati primer 3 i 4</button></div>
  </article>;
}
function TalesLab(){
  const [percent,setPercent]=useState(60);
  const m=talesModel(percent/10);
  const draw=fit([m.A,m.B,m.C]),[a,b,c,insideM,insideN]=[m.A,m.B,m.C,m.M,m.N].map(draw);
  const script=useCurrentScript();
  const labelM=add(insideM,point(0,21)),labelN=add(insideN,point(-15,-15));
  const labels:[Point,string,Point][]=[[a,"A",add(a,point(-16,18))],[b,"B",add(b,point(18,17))],[c,"C",add(c,point(0,-17))],[insideM,"M",labelM],[insideN,"N",labelN]];
  return <article className="geometry-lab" data-geometry="tales">
    <h3>Paralelni presek u Talesovoj teoremi</h3>
    <Slider label="Položaj preseka od A prema osnovici" min={10} max={90} value={percent} set={setPercent} suffix="%"/>
    <svg data-no-transliterate viewBox={`0 0 ${WIDTH} ${HEIGHT}`} role="img" aria-label={localize(`M je između A i B, N je između A i C. Duž MN je paralelna sa BC. Obe razmere su ${percent} posto.`,script)}>
      <polygon points={list([a,b,c])} className="geometry-triangle"/>
      <polygon points={list([a,insideM,insideN])} className="geometry-inner"/>
      <line data-segment="BC" className="geometry-parallel" x1={b[0]} y1={b[1]} x2={c[0]} y2={c[1]}/>
      <line data-segment="MN" className="geometry-parallel" x1={insideM[0]} y1={insideM[1]} x2={insideN[0]} y2={insideN[1]}/>
      {labels.map(([p,name,label])=><g key={name}><circle cx={p[0]} cy={p[1]} r="4"/><SvgLabel at={label}>{name}</SvgLabel></g>)}
      {[middle(insideM,insideN),middle(b,c)].map((p,i)=><circle className="geometry-parallel-mark" key={i} cx={p[0]} cy={p[1]} r="5"/>)}
    </svg>
    <p data-no-transliterate className="geometry-equation">MN ∥ BC · AB = 15 cm · AC = 10 cm</p>
    <p data-no-transliterate className="geometry-equation">AM = {fmt(distance(m.A,m.M))} cm · AN = {fmt(distance(m.A,m.N))} cm</p>
    <p><span className="math" dangerouslySetInnerHTML={{__html:mathHtml(`[[frac:AM|AB]] = [[frac:AN|AC]] = [[frac:MN|BC]] = ${fmt(m.ratio)}`)}}/>. Pomeri presek: sva tri količnika menjaju se zajedno.</p>
    <div className="geometry-buttons"><button type="button" onClick={()=>setPercent(50)}>Na polovinu</button><button type="button" onClick={()=>setPercent(60)}>Vrati početni presek</button></div>
  </article>;
}

export default function GeometryLab({type}:{type:"triangle-angles"|"pythagoras"|"tales"}){
  if(type==="triangle-angles")return <AngleLab/>;
  if(type==="pythagoras")return <PythagorasLab/>;
  return <TalesLab/>;
}
