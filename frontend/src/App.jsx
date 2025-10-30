import React, { useState } from 'react'
import Sidebar from './components/Sidebar'
import Dashboard from './components/Dashboard'
import UploadCSV from './components/UploadCSV'
import AIQuery from './components/AIQuery'
import Policies from './components/Policies'
import Graphs from './components/Graphs'


export default function App(){
const [route, setRoute] = useState('dashboard')


const renderMain = () => {
switch(route){
case 'dashboard': return <Dashboard />
case 'upload': return <UploadCSV />
case 'ai': return <AIQuery />
case 'policies': return <Policies />
case 'graphs': return <Graphs />
default: return <Dashboard />
}
}


return (
<div className="app-root">
<Sidebar onNavigate={setRoute} />
<main className="content-area">
{renderMain()}
</main>
</div>
)
}