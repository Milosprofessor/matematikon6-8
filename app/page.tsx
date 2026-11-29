"use client";

import { Component, lazy, Suspense, useEffect, useRef, useState, useSyncExternalStore, type ReactNode } from "react";
import { ChevronRight, Menu, X } from "lucide-react";
import { gradeSummaries } from "./content/grade-summaries";
import type { GradeId } from "./content/types";
import { ScriptProvider, useLocalizedDom, useScriptPreference, type ScriptChoice } from "./i18n";
import { parseRoute, routeHash, type Route } from "./navigation";
import { subscribeStorage, storagePending, storageWarning } from "./storage";

const CoursePage=lazy(()=>import("./course"));

class CourseLoadBoundary extends Component<{children:ReactNode},{failed:boolean}>{
  state={failed:false};
  static getDerivedStateFromError(){return {failed:true};}
  render(){
    return this.state.failed
      ?<main className="shell page"><h1>Gradivo nije učitano</h1><p>Osveži stranicu da pokušaš ponovo.</p><button className="back-link" onClick={()=>window.location.reload()}>Osveži stranicu</button></main>
      :this.props.children;
  }
}

function StorageNotice(){
 const message=useSyncExternalStore(subscribeStorage,storageWarning,()=>"");
 const writing=useSyncExternalStore(subscribeStorage,storagePending,()=>0);
 if(writing)return <p role="status" className="content-card storage-pending">Čuvanje napretka…</p>;
 return message?<p role="alert" className="content-card">{message}</p>:null;
}
function Logo({go}:{go:(r:Route)=>void}){return <button data-no-transliterate className="brand" onClick={()=>go({kind:"home"})}><span>∑</span><b>Matematik<span>ON</span></b><small>6–8</small></button>}

function Header({route,go,script,setScript}:{route:Route;go:(r:Route)=>void;script:ScriptChoice;setScript:(s:ScriptChoice)=>void}){
  const [open,setOpen]=useState(false);
  const item=(label:string,r:Route,active:boolean)=><button key={label} className={active?"active":""} onClick={()=>{go(r);setOpen(false)}}>{label}</button>;
  return <><StorageNotice/><header className="site-header"><div className="nav-wrap"><Logo go={go}/><nav className={open?"open":""} aria-label="Glavna navigacija">
    {item("Početna",{kind:"home"},route.kind==="home")}
    {[6,7,8].map(id=>item(`${id}. razred`,{kind:"grade",gradeId:id as GradeId},"gradeId" in route&&route.gradeId===id))}
  </nav><button className="menu-toggle" aria-label={open?"Zatvori meni":"Otvori meni"} onClick={()=>setOpen(v=>!v)}>{open?<X/>:<Menu/>}</button><div data-no-transliterate className="script-switch" aria-label="Избор писма"><button className={script==="cyrl"?"active":""} onClick={()=>setScript("cyrl")} aria-pressed={script==="cyrl"}>Ћир</button><span>|</span><button className={script==="latn"?"active":""} onClick={()=>setScript("latn")} aria-pressed={script==="latn"}>Lat</button></div></div></header></>
}

function HomePage({go}:{go:(r:Route)=>void}){return <main>
  <section className="home-hero"><div className="shell hero-grid"><div><p className="eyebrow">MATEMATIKA ZA STARIJE RAZREDE</p><h1>Izaberi razred.<br/><em>Uči korak po korak.</em></h1><p>Jasne lekcije, pravilna matematika i vežbanje koje pamti tvoj napredak.</p></div><div className="symbol-board" aria-hidden="true"><span>√</span><span className="board-frac"><i>3</i><i>5</i></span><span>∠</span><b>6–8</b></div></div></section>
  <section className="shell grade-choice"><div className="section-heading"><div><p className="eyebrow">ŠKOLSKA 2026/27.</p><h2>Koji razred biraš?</h2></div><p>Odaberi razred i odmah nastavi na dostupno gradivo.</p></div><div className="grade-grid">{gradeSummaries.map((g,i)=><button key={g.id} className={`grade-card g${g.id}`} onClick={()=>go({kind:"grade",gradeId:g.id})}><span className="grade-number">0{i+1}</span><div><strong>{g.id}.</strong><h3>RAZRED</h3><p>{g.description}</p></div><ChevronRight/></button>)}</div></section>
  </main>}

export default function HomePageRoot(){
  const [route,setRoute]=useState<Route>({kind:"home"});
  const rootRef=useRef<HTMLDivElement>(null);const {script,setScript}=useScriptPreference();useLocalizedDom(rootRef,script);
  useEffect(()=>{const sync=()=>setRoute(parseRoute());sync();window.addEventListener("hashchange",sync);return()=>window.removeEventListener("hashchange",sync)},[]);
  const go=(r:Route)=>{window.location.hash=routeHash(r);setRoute(r);window.scrollTo({top:0,behavior:"smooth"})};
  return <ScriptProvider script={script}><div ref={rootRef}>
    <Header route={route} go={go} script={script} setScript={setScript}/>
    {route.kind==="home"?<HomePage go={go}/>
      :<CourseLoadBoundary><Suspense fallback={<main className="shell page"><p role="status">Učitavanje gradiva…</p></main>}>
        <CoursePage route={route} go={go}/>
      </Suspense></CourseLoadBoundary>}
    <footer className="shell"><Logo go={go}/><p>Znanje raste svakim rešenim zadatkom.</p></footer>
  </div></ScriptProvider>;
}
