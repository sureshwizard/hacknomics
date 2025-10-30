import React, { useEffect, useState } from 'react'
import { getChart } from '../api'
import { LineChart, Line, XAxis, YAxis, Tooltip, Legend, ResponsiveContainer } from 'recharts'


export default function Graphs(){
const [chart, setChart] = useState(null)
useEffect(()=>{getChart().then(setChart).catch(()=>{})},[])


// transform to recharts data
const data = chart? (chart.months || []).map((m,i)=> ({month:m, expenses: chart.expenses[i]||0, income: chart.income[i]||0})) : []


return (
<div>
<h2>Graphs</h2>
<div className="card">
{data.length>0? (
<ResponsiveContainer width="100%" height={300}>
<LineChart data={data}>
<XAxis dataKey="month" />
<YAxis />
<Tooltip />
<Legend />
<Line type="monotone" dataKey="expenses" stroke="#ff4d4f" />
<Line type="monotone" dataKey="income" stroke="#0e5fb8" />
</LineChart>
</ResponsiveContainer>
) : 'No chart data available.'}
</div>
</div>
)
}