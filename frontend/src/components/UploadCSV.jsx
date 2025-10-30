import React, { useState } from 'react'
import { uploadCsv } from '../api'


export default function UploadCSV(){
const [file,setFile] = useState(null)
const [resp,setResp] = useState(null)
const [loading,setLoading] = useState(false)


const onSubmit = async (e) =>{
e.preventDefault()
if(!file) return alert('Choose a CSV file')
setLoading(true)
try{
const r = await uploadCsv(file)
setResp(r)
}catch(err){
setResp({error:err.message})
}finally{setLoading(false)}
}


return (
<div>
<h2>Upload CSV</h2>
<div className="card">
<form onSubmit={onSubmit}>
<input className="input" type="file" accept=".csv" onChange={e=>setFile(e.target.files[0])} />
<div style={{marginTop:12}}>
<button className="btn" type="submit" disabled={loading}>{loading? 'Uploading...':'Upload'}</button>
</div>
</form>
</div>
{resp && (
<div className="card">
<h4>Response</h4>
<pre style={{whiteSpace:'pre-wrap'}}>{JSON.stringify(resp, null, 2)}</pre>
</div>
)}
</div>
)
}