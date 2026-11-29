"use client";

export type Line=[number,number,number];
export const format=(n:number)=>n.toLocaleString("sr-Latn-RS",{maximumFractionDigits:2});
export function Slider({name,value,set,min,max,step=1}:{name:string;value:number;set:(n:number)=>void;min:number;max:number;step?:number}){
  return <label className="e8-slider"><span>{name} <b>{format(value)}</b></span><input aria-label={name} type="range" min={min} max={max} step={step} value={value} onChange={e=>set(Number(e.target.value))}/></label>;
}
const side=272,mid=136,scale=14;
const pos=(x:number,y:number)=>[mid+x*scale,mid-y*scale];
export function Graph({lines,points=[]}:{lines:Line[];points?:number[][]}){
  const colors=["#3157a6","#b33f22"];
  return <svg viewBox={`0 0 ${side} ${side}`} role="img" aria-label="Koordinatna mreža, jedan kvadratić predstavlja jednu jedinicu">
    <rect width={side} height={side} fill="#fff"/>
    {Array.from({length:19},(_,i)=>i-9).map(t=>{
      const [x,y]=pos(t,t);
      return <g key={t} stroke={t?"#dbe1e9":"#27374f"} strokeWidth={t?0.8:2}><path d={`M${x} 0v272 M0 ${y}h272`}/></g>;
    })}
    {lines.map(([a,b,c],i)=>{
      if(!a&&!b)return null;
      const ends=b?[pos(-12,(c+12*a)/b),pos(12,(c-12*a)/b)]:[pos(c/a,-12),pos(c/a,12)];
      return <path key={i} d={"M"+ends[0].join(" ")+"L"+ends[1].join(" ")} fill="none" stroke={colors[i]} strokeWidth="3" strokeDasharray={i?"7 3":undefined}/>;
    })}
    {points.filter(([x,y])=>Math.abs(x)<=9&&Math.abs(y)<=9).map(([x,y],i)=><circle key={i} cx={pos(x,y)[0]} cy={pos(x,y)[1]} r="4.5" fill="#25334a" stroke="white"/>)}
    <g fill="#27374f" fontSize="12"><text x="249" y="126">x</text><text x="143" y="26">y</text><text x="124" y="151">0</text><text x="204" y="151">5</text><text x="143" y="68">5</text></g>
  </svg>;
}
