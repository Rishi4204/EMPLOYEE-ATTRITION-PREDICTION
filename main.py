<!doctype html>
<html lang="en"><head><meta charset="utf-8"/>
<title>Employee Attrition Prediction Report</title>
<style>
  :root { color-scheme: dark; }
  body { font-family: 'Inter', system-ui, sans-serif; background:#0b1220; color:#e2e8f0; margin:0; padding:0; }
  header { padding: 3rem 2rem 2rem; background: linear-gradient(135deg,#0f172a,#312e81); border-bottom: 1px solid #1e293b; }
  header h1 { margin:0; font-size:2.2rem; letter-spacing:-0.02em; }
  header p { color:#94a3b8; margin:.4rem 0 0; }
  main { max-width: 1100px; margin: 0 auto; padding: 2rem; }
  section { background: rgba(15,23,42,.6); backdrop-filter: blur(8px); border:1px solid #1e293b; border-radius: 14px; padding:1.5rem 1.75rem; margin-bottom:1.5rem; }
  h2 { margin-top:0; color:#e0e7ff; font-weight:600; }
  table { width:100%; border-collapse: collapse; font-size:.92rem; }
  th, td { padding: .6rem .8rem; border-bottom:1px solid #1e293b; text-align:left; }
  th { color:#a5b4fc; font-weight:600; }
  .best { background: rgba(244,63,94,.12); }
  .kpi-grid { display:grid; grid-template-columns: repeat(auto-fit,minmax(160px,1fr)); gap:1rem; }
  .kpi { background:#111827; padding:1rem 1.2rem; border-radius:10px; border:1px solid #1f2937; }
  .kpi .v { font-size:1.7rem; font-weight:700; color:#f43f5e; }
  .kpi .l { color:#94a3b8; font-size:.8rem; text-transform:uppercase; letter-spacing:.05em; }
  .figs { display:grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap:1rem; }
  .figs img { width:100%; border-radius:10px; border:1px solid #1e293b; }
  footer { text-align:center; padding:2rem; color:#64748b; font-size:.85rem; }
  code { background:#1e293b; padding:2px 6px; border-radius:4px; }
</style></head>
<body>
<header>
  <h1>Employee Attrition Prediction</h1>
  <p>End-to-end ML pipeline &middot; Generated 2026-07-13 10:45</p>
  <p><strong>Author:</strong> Rishikant Yadav &nbsp; | &nbsp; <strong>Intern ID:</strong> CITS3101</p>
</header>
<main>
  <section>
    <h2>Dataset Overview</h2>
    <div class="kpi-grid">
      <div class="kpi"><div class="v">1,470</div><div class="l">Employees</div></div>
      <div class="kpi"><div class="v">35</div><div class="l">Features</div></div>
      <div class="kpi"><div class="v">12.6%</div><div class="l">Attrition Rate</div></div>
      <div class="kpi"><div class="v">3</div><div class="l">Departments</div></div>
    </div>
  </section>

  <section>
    <h2>Model Leaderboard</h2>
    <table>
      <thead><tr><th>Model</th><th>Accuracy</th><th>Precision</th><th>Recall</th><th>F1</th><th>ROC-AUC</th><th>CV ROC-AUC</th></tr></thead>
      <tbody><tr class='best'><td>Logistic Regression</td><td>77.50%</td><td>36.00%</td><td>81.82%</td><td>50.00%</td><td>83.93%</td><td>0.692 &plusmn; 0.089</td></tr><tr><td>Random Forest</td><td>87.50%</td><td>100.00%</td><td>9.09%</td><td>16.67%</td><td>74.64%</td><td>0.614 &plusmn; 0.084</td></tr><tr><td>Gradient Boosting</td><td>87.50%</td><td>60.00%</td><td>27.27%</td><td>37.50%</td><td>79.97%</td><td>0.564 &plusmn; 0.041</td></tr></tbody>
    </table>
    <p style="color:#94a3b8;margin-top:1rem">Best model: <strong style="color:#f43f5e">Logistic Regression</strong></p>
  </section>

  <section>
    <h2>Top Predictive Features</h2>
    <table><thead><tr><th>#</th><th>Feature</th><th>Importance</th></tr></thead>
    <tbody><tr><td>1</td><td>cat__EducationField_Marketing</td><td>1.1656</td></tr><tr><td>2</td><td>num__TotalWorkingYears</td><td>1.0065</td></tr><tr><td>3</td><td>cat__JobRole_Research Director</td><td>0.9535</td></tr><tr><td>4</td><td>cat__JobRole_Human Resources</td><td>0.8483</td></tr><tr><td>5</td><td>cat__EducationField_Technical Degree</td><td>0.8117</td></tr><tr><td>6</td><td>cat__JobRole_Sales Representative</td><td>0.7519</td></tr><tr><td>7</td><td>cat__JobRole_Manager</td><td>0.7250</td></tr><tr><td>8</td><td>cat__MaritalStatus_Divorced</td><td>0.7017</td></tr><tr><td>9</td><td>cat__JobRole_Research Scientist</td><td>0.6681</td></tr><tr><td>10</td><td>cat__JobRole_Healthcare Representative</td><td>0.6373</td></tr><tr><td>11</td><td>num__YearsInCurrentRole</td><td>0.6023</td></tr><tr><td>12</td><td>cat__JobRole_Sales Executive</td><td>0.6016</td></tr><tr><td>13</td><td>cat__BusinessTravel_Travel_Frequently</td><td>0.5885</td></tr><tr><td>14</td><td>cat__MaritalStatus_Single</td><td>0.5854</td></tr><tr><td>15</td><td>num__PercentSalaryHike</td><td>0.5644</td></tr></tbody></table>
  </section>

  <section>
    <h2>Exploratory Insights</h2>
    <div class="figs"><figure><img src="figures/attr_dept.png" alt="dept"/></figure><figure><img src="figures/attr_overtime.png" alt="overtime"/></figure><figure><img src="figures/attr_jobrole.png" alt="jobrole"/></figure><figure><img src="figures/income_dist.png" alt="income"/></figure><figure><img src="figures/age_years.png" alt="age_years"/></figure></div>
  </section>

  <section>
    <h2>Key Findings</h2>
    <ul>
      <li>Employees working <strong>overtime</strong> exhibit substantially higher attrition risk.</li>
      <li>Attrition is concentrated in <strong>young, single employees</strong> with limited tenure.</li>
      <li>Low <strong>JobSatisfaction</strong> combined with poor <strong>WorkLifeBalance</strong> is a strong churn signal.</li>
      <li>Frequent business travel &amp; long commute distance amplify attrition probability.</li>
      <li>Higher <strong>MonthlyIncome</strong> and <strong>StockOptionLevel</strong> correlate with retention.</li>
    </ul>
  </section>
</main>
<footer>Employee Attrition Prediction &copy; 2026 &middot; Built by Rishikant Yadav (CITS3101)</footer>
</body></html>
