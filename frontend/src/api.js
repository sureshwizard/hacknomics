const API_BASE = import.meta.env.VITE_API_BASE || '' // proxied by vite dev server


export async function uploadCsv(file){
const fd = new FormData()
fd.append('file', file)
const res = await fetch(`${API_BASE}/api/upload_csv`, { method: 'POST', body: fd })
return res.json()
}


export async function aiQuery(query){
const res = await fetch(`${API_BASE}/api/ai_query`, {
method: 'POST', headers: { 'Content-Type': 'application/json' },
body: JSON.stringify({ query })
})
return res.json()
}


export async function getSummary(){
const res = await fetch(`${API_BASE}/api/summary`)
return res.json()
}


export async function getSnapshot() {
  const API_BASE = import.meta.env.VITE_API_BASE || ''
  const res = await fetch(`${API_BASE}/api/snapshot`)
  if (!res.ok) throw new Error('Failed to fetch snapshot')
  return res.json()
}

export async function getPolicies(){
const res = await fetch(`${API_BASE}/api/policy_insight`)
return res.json()
}


export async function getChart(){
const res = await fetch(`${API_BASE}/api/chart`)
return res.json()
}