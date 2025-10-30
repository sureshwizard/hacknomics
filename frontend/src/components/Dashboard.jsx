import React, { useEffect, useState, useRef } from "react"
import { getSummary, getSnapshot } from "../api"
import { BarChart, Bar, XAxis, YAxis, Tooltip, ResponsiveContainer, Legend, CartesianGrid } from "recharts"
import html2canvas from "html2canvas"
import jsPDF from "jspdf"

export default function Dashboard() {
  const [summary, setSummary] = useState(null)
  const [snapshot, setSnapshot] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const reportRef = useRef()

  useEffect(() => {
    async function loadAll() {
      try {
        const [sum, snap] = await Promise.all([getSummary(), getSnapshot()])
        setSummary(sum)
        setSnapshot(snap)
      } catch (err) {
        console.error("Dashboard error:", err)
        setError("Failed to fetch dashboard data. Make sure backend is running and CSV uploaded.")
      } finally {
        setLoading(false)
      }
    }
    loadAll()
  }, [])

  const downloadPDF = async () => {
    const input = reportRef.current
    const canvas = await html2canvas(input, { scale: 2, useCORS: true })
    const imgData = canvas.toDataURL("image/png")
    const pdf = new jsPDF("p", "mm", "a4")
    const width = pdf.internal.pageSize.getWidth()
    const height = (canvas.height * width) / canvas.width
    pdf.addImage(imgData, "PNG", 0, 0, width, height)
    pdf.save(`Monexa_Report_${snapshot?.report_date || "latest"}.pdf`)
  }

  if (loading) return <p>Loading dashboard...</p>
  if (error) return <p style={{ color: "crimson" }}>{error}</p>
  if (!summary || !snapshot) return <p>No data found. Please upload a CSV first.</p>

  return (
    <div className="dashboard-container">
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <h2>📊 Overview — {summary.month}</h2>
        <button onClick={downloadPDF} className="btn-download">⬇️ Download Report (PDF)</button>
      </div>

      <div ref={reportRef}>
        <div className="dashboard-grid">
          <div className="card"><h3>Total Expense</h3><p>₹{summary.total_expense.toLocaleString()}</p></div>
          <div className="card"><h3>Avg Daily</h3><p>₹{summary.avg_daily_spend.toLocaleString()}</p></div>
          <div className="card"><h3>Top Category</h3><p>{summary.highest_category}</p></div>
        </div>

        <div className="card">
          <h3>💼 Snapshot</h3>
          <p><b>Total Income:</b> ₹{snapshot.overview.total_income.toLocaleString()}</p>
          <p><b>Total Expense:</b> ₹{snapshot.overview.total_expense.toLocaleString()}</p>
          <p><b>Net Balance:</b> ₹{snapshot.overview.net_balance.toLocaleString()}</p>
          <p><b>Saving Rate:</b> {snapshot.overview.saving_rate}</p>
          <p><b>Trend:</b> {snapshot.overview.trend}</p>
        </div>

        <div className="card">
          <h3>📈 Category Breakdown</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={snapshot.categories}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip />
              <Legend />
              <Bar dataKey="total" fill="#0070d2" name="Expense (₹)" />
              <Bar dataKey="change_vs_last_month" fill="#00c49f" name="Change vs Last Month (%)" />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="card">
          <h3>💰 Cashflow Summary</h3>
          <ul>
            <li><b>Starting Balance:</b> ₹{snapshot.cashflow_summary.starting_balance}</li>
            <li><b>Total Inflows:</b> ₹{snapshot.cashflow_summary.total_inflows}</li>
            <li><b>Total Outflows:</b> ₹{snapshot.cashflow_summary.total_outflows}</li>
            <li><b>Ending Balance:</b> ₹{snapshot.cashflow_summary.ending_balance}</li>
            <li><b>Projected Next Month:</b> ₹{snapshot.cashflow_summary.projected_next_month_balance}</li>
            <li><b>Note:</b> {snapshot.cashflow_summary.note}</li>
          </ul>
        </div>

        <div className="card" style={{ background: "#f1f9ff" }}>
          <h3>🇺🇸 U.S. Policy Context</h3>
          <p><b>{snapshot.us_policy_context.title}</b></p>
          <p>{snapshot.us_policy_context.description}</p>
          <p><i>{snapshot.us_policy_context.impact}</i></p>
          <a href={snapshot.us_policy_context.source} target="_blank" rel="noopener noreferrer">🔗 View Source</a>
        </div>

        <div className="card">
          <h3>🧠 Key Insights</h3>
          <ul>
            {Object.values(snapshot.insights).map((ins, i) => (
              <li key={i}>• {ins}</li>
            ))}
          </ul>
        </div>

        <div className="card">
          <h3>⚠️ Alerts</h3>
          <ul>
            {snapshot.alerts.map((a, i) => (
              <li key={i} style={{
                color: a.type === 'warning' ? '#b86e00' :
                       a.type === 'success' ? 'green' :
                       a.type === 'info' ? '#0057b8' : 'black'
              }}>
                {a.message}
              </li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  )
}
