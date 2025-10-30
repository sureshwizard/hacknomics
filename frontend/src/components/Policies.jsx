import React, { useEffect, useState } from 'react'
import { getPolicies } from '../api'


export default function Policies(){
const [data,setData] = useState(null)
useEffect(()=>{getPolicies().then(setData).catch(()=>{})},[])
return (
<div>
<h2>Policy Recommendations</h2>
<div className="card">
{data? (
<div>
<h4>{data.summary || 'Policy insights'}</h4>
<div style={{marginTop:8}}>
<strong>Recommended Programs:</strong>
<ul>
{(data.recommended_policies || []).map((p,idx)=> (
<li key={idx} style={{marginTop:6}}>
<strong>{p.program}</strong> — {p.agency}
<div><small>{p.description}</small></div>
<a href={p.apply_link} target="_blank">Apply / More</a>
</li>
))}
</ul>
</div>
</div>
) : 'Loading...'}
</div>
</div>
)
}