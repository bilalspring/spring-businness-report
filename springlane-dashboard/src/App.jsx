import { useState } from "react";
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, LineChart, Line, PieChart, Pie, Cell, ResponsiveContainer } from "recharts";


// SIMULATED DATA (same as the Python script)


const products = [
  { id: "P001", name: "T-Shirt Basique", category: "Tops", price: 19.99, stock: 45 },
  { id: "P002", name: "Jean Slim", category: "Bottoms", price: 49.99, stock: 30 },
  { id: "P003", name: "Veste en Jean", category: "Outerwear", price: 79.99, stock: 15 },
  { id: "P004", name: "Robe d'Ete", category: "Dresses", price: 39.99, stock: 25 },
  { id: "P005", name: "Pull en Laine", category: "Tops", price: 59.99, stock: 20 },
  { id: "P006", name: "Short Chino", category: "Bottoms", price: 29.99, stock: 35 },
  { id: "P007", name: "Chemise Lin", category: "Tops", price: 44.99, stock: 18 },
  { id: "P008", name: "Jupe Plissee", category: "Dresses", price: 34.99, stock: 22 },
];

const transactions = [
  { date: "2026-02-01", customer_id: "C001", name: "Alice", gender: "F", age: 23, product_id: "P003", quantity: 2, total: 159.98 },
  { date: "2026-02-02", customer_id: "C004", name: "David", gender: "M", age: 41, product_id: "P002", quantity: 1, total: 49.99 },
  { date: "2026-02-03", customer_id: "C003", name: "Chloe", gender: "F", age: 28, product_id: "P001", quantity: 3, total: 59.97 },
  { date: "2026-02-04", customer_id: "C002", name: "Bruno", gender: "M", age: 34, product_id: "P005", quantity: 1, total: 59.99 },
  { date: "2026-02-05", customer_id: "C005", name: "Emma", gender: "F", age: 19, product_id: "P004", quantity: 2, total: 79.98 },
  { date: "2026-02-06", customer_id: "C006", name: "Farid", gender: "M", age: 36, product_id: "P007", quantity: 1, total: 44.99 },
  { date: "2026-02-07", customer_id: "C007", name: "Gina", gender: "F", age: 45, product_id: "P008", quantity: 2, total: 69.98 },
  { date: "2026-02-08", customer_id: "C008", name: "Hugo", gender: "M", age: 27, product_id: "P006", quantity: 3, total: 89.97 },
  { date: "2026-02-09", customer_id: "C009", name: "Ines", gender: "F", age: 31, product_id: "P001", quantity: 2, total: 39.98 },
  { date: "2026-02-10", customer_id: "C010", name: "Jules", gender: "M", age: 22, product_id: "P003", quantity: 1, total: 79.99 },
  { date: "2026-02-11", customer_id: "C001", name: "Alice", gender: "F", age: 23, product_id: "P002", quantity: 2, total: 99.98 },
  { date: "2026-02-12", customer_id: "C003", name: "Chloe", gender: "F", age: 28, product_id: "P005", quantity: 1, total: 59.99 },
  { date: "2026-02-13", customer_id: "C004", name: "David", gender: "M", age: 41, product_id: "P004", quantity: 1, total: 39.99 },
  { date: "2026-02-14", customer_id: "C002", name: "Bruno", gender: "M", age: 34, product_id: "P001", quantity: 2, total: 39.98 },
  { date: "2026-02-15", customer_id: "C005", name: "Emma", gender: "F", age: 19, product_id: "P007", quantity: 2, total: 89.98 },
  { date: "2026-02-16", customer_id: "C006", name: "Farid", gender: "M", age: 36, product_id: "P006", quantity: 1, total: 29.99 },
  { date: "2026-02-17", customer_id: "C008", name: "Hugo", gender: "M", age: 27, product_id: "P002", quantity: 1, total: 49.99 },
  { date: "2026-02-18", customer_id: "C007", name: "Gina", gender: "F", age: 45, product_id: "P003", quantity: 1, total: 79.99 },
  { date: "2026-02-19", customer_id: "C009", name: "Ines", gender: "F", age: 31, product_id: "P008", quantity: 3, total: 104.97 },
  { date: "2026-02-20", customer_id: "C010", name: "Jules", gender: "M", age: 22, product_id: "P005", quantity: 2, total: 119.98 },
  { date: "2026-02-21", customer_id: "C001", name: "Alice", gender: "F", age: 23, product_id: "P006", quantity: 1, total: 29.99 },
  { date: "2026-02-22", customer_id: "C003", name: "Chloe", gender: "F", age: 28, product_id: "P004", quantity: 2, total: 79.98 },
  { date: "2026-02-23", customer_id: "C004", name: "David", gender: "M", age: 41, product_id: "P001", quantity: 1, total: 19.99 },
  { date: "2026-02-24", customer_id: "C002", name: "Bruno", gender: "M", age: 34, product_id: "P008", quantity: 1, total: 34.99 },
  { date: "2026-02-25", customer_id: "C005", name: "Emma", gender: "F", age: 19, product_id: "P003", quantity: 1, total: 79.99 },
];

// ANALYSIS FUNCTIONS


function computeProductStats() {
  const stats = {};
  transactions.forEach((t) => {
    if (!stats[t.product_id]) {
      const p = products.find((x) => x.id === t.product_id);
      stats[t.product_id] = { name: p.name, category: p.category, stock: p.stock, unitsSold: 0, revenue: 0 };
    }
    stats[t.product_id].unitsSold += t.quantity;
    stats[t.product_id].revenue += t.total;
  });
  return Object.entries(stats)
    .map(([id, s]) => ({
      id,
      ...s,
      revenue: Math.round(s.revenue * 100) / 100,
      sellThrough: Math.round((s.unitsSold / s.stock) * 1000) / 10,
    }))
    .sort((a, b) => b.revenue - a.revenue);
}

function computeDailySales() {
  const daily = {};
  transactions.forEach((t) => {
    if (!daily[t.date]) daily[t.date] = { date: t.date, revenue: 0, count: 0 };
    daily[t.date].revenue += t.total;
    daily[t.date].count += 1;
  });
  return Object.values(daily)
    .map((d) => ({ ...d, revenue: Math.round(d.revenue * 100) / 100, label: d.date.slice(5) }))
    .sort((a, b) => a.date.localeCompare(b.date));
}

function computeDemographics() {
  const seen = {};
  const customers = [];
  transactions.forEach((t) => {
    if (!seen[t.customer_id]) {
      seen[t.customer_id] = true;
      customers.push({ gender: t.gender, age: t.age });
    }
  });
  const genderCount = { F: 0, M: 0 };
  const ageGroups = { "18-24": 0, "25-34": 0, "35-44": 0, "45+": 0 };
  customers.forEach((c) => {
    genderCount[c.gender]++;
    if (c.age <= 24) ageGroups["18-24"]++;
    else if (c.age <= 34) ageGroups["25-34"]++;
    else if (c.age <= 44) ageGroups["35-44"]++;
    else ageGroups["45+"]++;
  });
  return { total: customers.length, genderCount, ageGroups };
}

function computeRestock(productStats) {
  return productStats.map((p) => {
    const remaining = Math.max(0, p.stock - p.unitsSold);
    let status, reorder;
    if (p.sellThrough > 80) { status = "URGENT"; reorder = Math.round(p.stock * 1.5); }
    else if (p.sellThrough > 50) { status = "RECOMMANDE"; reorder = Math.round(p.stock * 0.75); }
    else { status = "OK"; reorder = 0; }
    return { ...p, remaining, status, reorder };
  });
}

// ============================================================
// PRECOMPUTE
// ============================================================

const productStats = computeProductStats();
const dailySales = computeDailySales();
const demographics = computeDemographics();
const restockData = computeRestock(productStats);

const totalRevenue = transactions.reduce((s, t) => s + t.total, 0);
const avgBasket = totalRevenue / transactions.length;
const urgentCount = restockData.filter((r) => r.status === "URGENT").length;

const BLUE = "#4A90D9";
const ORANGE = "#E07B39";
const DARK = "#1A1A2E";
const COLORS = [BLUE, ORANGE, "#50C878", "#9B59B6", "#E74C3C", "#F1C40F", "#1ABC9C", "#8E44AD"];

const genderPieData = [
  { name: "Femmes", value: demographics.genderCount.F },
  { name: "Hommes", value: demographics.genderCount.M },
];

const ageBarData = Object.entries(demographics.ageGroups).map(([k, v]) => ({ group: k, count: v }));
const categoryData = {};
transactions.forEach((t) => {
  const p = products.find((x) => x.id === t.product_id);
  if (!categoryData[p.category]) categoryData[p.category] = 0;
  categoryData[p.category] += t.total;
});
const categoryChartData = Object.entries(categoryData)
  .map(([cat, rev]) => ({ category: cat, revenue: Math.round(rev * 100) / 100 }))
  .sort((a, b) => b.revenue - a.revenue);

// ============================================================
// UI COMPONENTS
// ============================================================

const tabs = [
  { id: "overview", label: "Vue d'ensemble" },
  { id: "products", label: "Produits" },
  { id: "trends", label: "Tendances" },
  { id: "restock", label: "Reassort" },
];

function KpiCard({ label, value, sub, color }) {
  return (
    <div style={{ background: "white", borderRadius: 12, padding: "20px 24px", flex: 1, minWidth: 180, boxShadow: "0 1px 3px rgba(0,0,0,0.08)", borderTop: `3px solid ${color}` }}>
      <div style={{ fontSize: 13, color: "#888", marginBottom: 4 }}>{label}</div>
      <div style={{ fontSize: 28, fontWeight: 700, color: DARK }}>{value}</div>
      {sub && <div style={{ fontSize: 12, color: "#aaa", marginTop: 4 }}>{sub}</div>}
    </div>
  );
}

function StatusBadge({ status }) {
  const styles = {
    URGENT: { bg: "#FDECEA", color: "#D32F2F", text: "Urgent" },
    RECOMMANDE: { bg: "#FFF3E0", color: "#E65100", text: "Recommande" },
    OK: { bg: "#E8F5E9", color: "#2E7D32", text: "OK" },
  };
  const s = styles[status] || styles.OK;
  return (
    <span style={{ background: s.bg, color: s.color, padding: "3px 10px", borderRadius: 20, fontSize: 12, fontWeight: 600 }}>
      {s.text}
    </span>
  );
}


// MAIN DASHBOARD


export default function SpringLaneDashboard() {
  const [activeTab, setActiveTab] = useState("overview");

  return (
    <div style={{ fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif", background: "#F4F5F7", minHeight: "100vh", padding: 0 }}>
      {/* Header */}
      <div style={{ background: `linear-gradient(135deg, ${DARK} 0%, #2D2D5E 100%)`, padding: "28px 32px 20px", color: "white" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 12, marginBottom: 4 }}>
          <div style={{ width: 36, height: 36, borderRadius: 8, background: ORANGE, display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 800, fontSize: 16 }}>SL</div>
          <div>
            <div style={{ fontSize: 22, fontWeight: 700 }}>SpringLane Analytics</div>
            <div style={{ fontSize: 13, opacity: 0.7 }}>Dashboard interactif — Fevrier 2026</div>
          </div>
        </div>
        {/* Tabs */}
        <div style={{ display: "flex", gap: 4, marginTop: 18 }}>
          {tabs.map((tab) => (
            <button key={tab.id} onClick={() => setActiveTab(tab.id)}
              style={{ padding: "8px 18px", borderRadius: "8px 8px 0 0", border: "none", cursor: "pointer", fontSize: 13, fontWeight: 600,
                background: activeTab === tab.id ? "white" : "rgba(255,255,255,0.1)",
                color: activeTab === tab.id ? DARK : "rgba(255,255,255,0.7)",
              }}>
              {tab.label}
            </button>
          ))}
        </div>
      </div>

      {/* Content */}
      <div style={{ padding: "24px 32px", maxWidth: 1100, margin: "0 auto" }}>

        {/* ---- OVERVIEW TAB ---- */}
        {activeTab === "overview" && (
          <div>
            <div style={{ display: "flex", gap: 16, flexWrap: "wrap", marginBottom: 28 }}>
              <KpiCard label="Chiffre d'affaires" value={`${Math.round(totalRevenue).toLocaleString()} EUR`} sub="Ce mois" color={BLUE} />
              <KpiCard label="Transactions" value={transactions.length} sub={`Panier moyen: ${avgBasket.toFixed(2)} EUR`} color={ORANGE} />
              <KpiCard label="Clients uniques" value={demographics.total} sub={`${demographics.genderCount.F}F / ${demographics.genderCount.M}M`} color="#50C878" />
              <KpiCard label="Alertes reassort" value={urgentCount} sub="Produits urgents" color="#E74C3C" />
            </div>

            <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 20 }}>
              {/* Gender pie */}
              <div style={{ background: "white", borderRadius: 12, padding: 20, boxShadow: "0 1px 3px rgba(0,0,0,0.08)" }}>
                <div style={{ fontSize: 14, fontWeight: 600, color: DARK, marginBottom: 12 }}>Repartition par genre</div>
                <ResponsiveContainer width="100%" height={220}>
                  <PieChart>
                    <Pie data={genderPieData} cx="50%" cy="50%" outerRadius={80} dataKey="value" label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}>
                      {genderPieData.map((_, i) => <Cell key={i} fill={[ORANGE, BLUE][i]} />)}
                    </Pie>
                    <Tooltip />
                  </PieChart>
                </ResponsiveContainer>
              </div>

              {/* Age distribution */}
              <div style={{ background: "white", borderRadius: 12, padding: 20, boxShadow: "0 1px 3px rgba(0,0,0,0.08)" }}>
                <div style={{ fontSize: 14, fontWeight: 600, color: DARK, marginBottom: 12 }}>Distribution par age</div>
                <ResponsiveContainer width="100%" height={220}>
                  <BarChart data={ageBarData}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="group" />
                    <YAxis allowDecimals={false} />
                    <Tooltip />
                    <Bar dataKey="count" fill={BLUE} radius={[6, 6, 0, 0]} />
                  </BarChart>
                </ResponsiveContainer>
              </div>

              {/* Revenue by category */}
              <div style={{ background: "white", borderRadius: 12, padding: 20, boxShadow: "0 1px 3px rgba(0,0,0,0.08)", gridColumn: "1 / -1" }}>
                <div style={{ fontSize: 14, fontWeight: 600, color: DARK, marginBottom: 12 }}>CA par categorie</div>
                <ResponsiveContainer width="100%" height={220}>
                  <BarChart data={categoryChartData} layout="vertical">
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis type="number" />
                    <YAxis type="category" dataKey="category" width={90} />
                    <Tooltip formatter={(v) => `${v} EUR`} />
                    <Bar dataKey="revenue" fill={ORANGE} radius={[0, 6, 6, 0]} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>
          </div>
        )}

        {/* ---- PRODUCTS TAB ---- */}
        {activeTab === "products" && (
          <div>
            <div style={{ background: "white", borderRadius: 12, padding: 20, boxShadow: "0 1px 3px rgba(0,0,0,0.08)", marginBottom: 24 }}>
              <div style={{ fontSize: 14, fontWeight: 600, color: DARK, marginBottom: 16 }}>Classement par revenus</div>
              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={productStats}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="name" angle={-25} textAnchor="end" height={80} tick={{ fontSize: 11 }} />
                  <YAxis />
                  <Tooltip formatter={(v) => `${v} EUR`} />
                  <Bar dataKey="revenue" fill={BLUE} radius={[6, 6, 0, 0]}>
                    {productStats.map((_, i) => <Cell key={i} fill={COLORS[i % COLORS.length]} />)}
                  </Bar>
                </BarChart>
              </ResponsiveContainer>
            </div>

            <div style={{ background: "white", borderRadius: 12, overflow: "hidden", boxShadow: "0 1px 3px rgba(0,0,0,0.08)" }}>
              <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 13 }}>
                <thead>
                  <tr style={{ background: BLUE, color: "white" }}>
                    {["Produit", "Categorie", "Vendus", "Stock", "CA (EUR)", "Ecoulement %"].map((h) => (
                      <th key={h} style={{ padding: "10px 14px", textAlign: "left", fontWeight: 600 }}>{h}</th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {productStats.map((p, i) => (
                    <tr key={p.id} style={{ background: i % 2 ? "#F9F9FB" : "white" }}>
                      <td style={{ padding: "10px 14px", fontWeight: 500 }}>{p.name}</td>
                      <td style={{ padding: "10px 14px" }}>{p.category}</td>
                      <td style={{ padding: "10px 14px" }}>{p.unitsSold}</td>
                      <td style={{ padding: "10px 14px" }}>{p.stock}</td>
                      <td style={{ padding: "10px 14px", fontWeight: 600 }}>{p.revenue.toFixed(2)}</td>
                      <td style={{ padding: "10px 14px" }}>
                        <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
                          <div style={{ width: 60, height: 6, background: "#eee", borderRadius: 3 }}>
                            <div style={{ width: `${Math.min(p.sellThrough, 100)}%`, height: "100%", background: p.sellThrough > 80 ? "#E74C3C" : p.sellThrough > 50 ? ORANGE : "#50C878", borderRadius: 3 }} />
                          </div>
                          <span>{p.sellThrough}%</span>
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* ---- TRENDS TAB ---- */}
        {activeTab === "trends" && (
          <div>
            <div style={{ background: "white", borderRadius: 12, padding: 20, boxShadow: "0 1px 3px rgba(0,0,0,0.08)", marginBottom: 24 }}>
              <div style={{ fontSize: 14, fontWeight: 600, color: DARK, marginBottom: 16 }}>Revenus quotidiens (Fevrier 2026)</div>
              <ResponsiveContainer width="100%" height={300}>
                <LineChart data={dailySales}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="label" />
                  <YAxis />
                  <Tooltip formatter={(v) => `${v} EUR`} />
                  <Line type="monotone" dataKey="revenue" stroke={ORANGE} strokeWidth={2} dot={{ r: 4, fill: ORANGE }} activeDot={{ r: 6 }} />
                </LineChart>
              </ResponsiveContainer>
            </div>

            <div style={{ background: "white", borderRadius: 12, padding: 20, boxShadow: "0 1px 3px rgba(0,0,0,0.08)" }}>
              <div style={{ fontSize: 14, fontWeight: 600, color: DARK, marginBottom: 16 }}>Transactions par jour</div>
              <ResponsiveContainer width="100%" height={250}>
                <BarChart data={dailySales}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="label" />
                  <YAxis allowDecimals={false} />
                  <Tooltip />
                  <Bar dataKey="count" fill={BLUE} radius={[6, 6, 0, 0]} />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>
        )}

        {/* ---- RESTOCK TAB ---- */}
        {activeTab === "restock" && (
          <div>
            <div style={{ display: "flex", gap: 16, marginBottom: 24, flexWrap: "wrap" }}>
              <KpiCard label="Reassort urgent" value={restockData.filter((r) => r.status === "URGENT").length} color="#E74C3C" />
              <KpiCard label="Reassort recommande" value={restockData.filter((r) => r.status === "RECOMMANDE").length} color={ORANGE} />
              <KpiCard label="Stock OK" value={restockData.filter((r) => r.status === "OK").length} color="#50C878" />
            </div>

            <div style={{ background: "white", borderRadius: 12, overflow: "hidden", boxShadow: "0 1px 3px rgba(0,0,0,0.08)" }}>
              <table style={{ width: "100%", borderCollapse: "collapse", fontSize: 13 }}>
                <thead>
                  <tr style={{ background: ORANGE, color: "white" }}>
                    {["Produit", "Vendus", "Stock restant", "Ecoulement %", "Statut", "Qte a commander"].map((h) => (
                      <th key={h} style={{ padding: "10px 14px", textAlign: "left", fontWeight: 600 }}>{h}</th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {restockData.map((r, i) => (
                    <tr key={r.id} style={{ background: i % 2 ? "#F9F9FB" : "white" }}>
                      <td style={{ padding: "10px 14px", fontWeight: 500 }}>{r.name}</td>
                      <td style={{ padding: "10px 14px" }}>{r.unitsSold}</td>
                      <td style={{ padding: "10px 14px" }}>{r.remaining}</td>
                      <td style={{ padding: "10px 14px" }}>{r.sellThrough}%</td>
                      <td style={{ padding: "10px 14px" }}><StatusBadge status={r.status} /></td>
                      <td style={{ padding: "10px 14px", fontWeight: 600 }}>{r.reorder > 0 ? r.reorder : "-"}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}
      </div>

      {/* Footer */}
      <div style={{ textAlign: "center", padding: "20px 0", fontSize: 12, color: "#aaa" }}>
        SpringLane Analytics — Rapport genere automatiquement
      </div>
    </div>
  );
}
