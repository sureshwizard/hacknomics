import React, { useState } from 'react'


export default function Sidebar({ onNavigate }){
const [collapsed,setCollapsed] = useState(false)
const items = [
{key:'dashboard',icon:'fa-home',label:'Dashboard'},
{key:'upload',icon:'fa-file-upload',label:'Upload CSV'},
{key:'ai',icon:'fa-comments',label:'Ask (AI)'} ,
{key:'policies',icon:'fa-landmark',label:'Policies'},
{key:'graphs',icon:'fa-chart-line',label:'Graphs'},
{key:'settings',icon:'fa-cog',label:'Settings'}
]
return (
<aside className={`sidebar ${collapsed? 'collapsed':''}`} id="sidebar">
<div className="toggle" onClick={()=>setCollapsed(!collapsed)}>
<i className="fas fa-bars"></i>
</div>
<ul>
{items.map(it=> (
<li key={it.key} onClick={()=>onNavigate(it.key)}>
<i className={`fas ${it.icon} icon`}></i>
<span className="text">{it.label}</span>
</li>
))}
</ul>
</aside>
)
}