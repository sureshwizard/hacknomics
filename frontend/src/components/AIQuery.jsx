import React, { useState } from 'react'
import { aiQuery } from '../api'


export default function AIQuery(){
const [q, setQ] = useState('How much did I spend on coffee this month?')
const [resp, setResp] = useState(null)
const [loading,setLoading] = useState(false)


const submit = async ()=>{
setLoading(true)
const r = await aiQuery(q)
setResp(r)
setLoading(false)
}


return (
<div>
<h2>Ask Monexa (AI)</h2>
<div className="card">
<textarea className="input" rows={3} value={q} onChange={e=>setQ(e.target.value)} />
<div style={{marginTop:8}}>
<button className="btn" onClick={submit} disabled={loading}>{loading? 'Thinking...':'Ask'}</button>
</div>
</div>


{resp && (
<div className="card">
<h4>AI Response</h4>
<pre style={{whiteSpace:'pre-wrap'}}>{JSON.stringify(resp, null, 2)}</pre>
</div>
)}
</div>
)
}