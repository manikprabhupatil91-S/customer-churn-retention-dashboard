// Customer Churn, Retention & Revenue Intelligence Logic Engine
document.addEventListener('DOMContentLoaded', () => {
  const data = window.TELCO_DATA || { stats: {}, sampleCustomers: [] };

  // Tab Navigation
  const navItems = document.querySelectorAll('.nav-item');
  const tabContents = document.querySelectorAll('.tab-content');
  const pageHeading = document.getElementById('page-heading');
  const pageSubheading = document.getElementById('page-subheading');

  const tabHeadings = {
    'dashboard': { title: 'Executive Intelligence Overview', sub: 'Real-time churn metrics, MRR exposure, and retention analytics' },
    'risk-explorer': { title: 'Predictive Risk Scorer & Directory', sub: 'Individual customer risk profiles, live calculator, and account intelligence' },
    'cohorts': { title: 'Cohort Retention & Funnel Matrix', sub: 'Tenure cohort heatmaps, lifecycle drops, and payment method vulnerabilities' },
    'simulator': { title: 'Revenue Impact & What-If Simulator', sub: 'Financial ROI modeling for targeted retention campaigns' },
    'reports': { title: 'Reports & Intelligence Export Engine', sub: 'Executive summaries, high-risk target lists, and raw data extraction' }
  };

  navItems.forEach(item => {
    item.addEventListener('click', () => {
      const targetTab = item.dataset.tab;
      navItems.forEach(i => i.classList.remove('active'));
      tabContents.forEach(c => c.classList.remove('active'));

      item.classList.add('active');
      document.getElementById(`tab-${targetTab}`).classList.add('active');

      if (tabHeadings[targetTab]) {
        pageHeading.textContent = tabHeadings[targetTab].title;
        pageSubheading.textContent = tabHeadings[targetTab].sub;
      }
    });
  });

  // 1. Populate Executive Dashboard KPIs
  function initKPIs() {
    const stats = data.stats;
    if (!stats) return;

    document.getElementById('kpi-churn-rate').textContent = `${stats.churnRate}%`;
    document.getElementById('kpi-mrr-lost').textContent = `$${Math.round(stats.churnedMRR).toLocaleString()}`;
    document.getElementById('kpi-avg-tenure').textContent = `${stats.avgTenure} mo`;
    document.getElementById('kpi-high-risk').textContent = stats.riskDistribution.high.toLocaleString();
  }

  // 2. Chart Instances Storage
  let chartContract, chartInternet, chartMRR, chartTenure, chartFunnel, chartPayment, chartSim;

  function initCharts() {
    if (typeof Chart === 'undefined') return;

    Chart.defaults.color = '#64748b';
    Chart.defaults.font.family = "'Plus Jakarta Sans', -apple-system, sans-serif";

    const gridColor = '#f1f5f9';

    // Chart 1: Contract Churn
    const ctxContract = document.getElementById('chart-contract-churn').getContext('2d');
    chartContract = new Chart(ctxContract, {
      type: 'bar',
      data: {
        labels: ['Month-to-Month', '1-Year Contract', '2-Year Contract'],
        datasets: [{
          label: 'Churn Rate (%)',
          data: [42.7, 11.3, 2.8],
          backgroundColor: ['#e11d48', '#d97706', '#059669'],
          borderRadius: 6
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } },
        scales: {
          y: { beginAtZero: true, max: 50, grid: { color: gridColor }, ticks: { color: '#64748b' } },
          x: { grid: { display: false }, ticks: { color: '#64748b' } }
        }
      }
    });

    // Chart 2: Internet & Tech Support Churn
    const ctxInternet = document.getElementById('chart-internet-churn').getContext('2d');
    chartInternet = new Chart(ctxInternet, {
      type: 'bar',
      data: {
        labels: ['Fiber Optic', 'DSL', 'No Internet'],
        datasets: [
          {
            label: 'No Tech Support',
            data: [49.4, 27.8, 7.4],
            backgroundColor: '#e11d48',
            borderRadius: 5
          },
          {
            label: 'Has Tech Support',
            data: [15.2, 9.5, 7.4],
            backgroundColor: '#059669',
            borderRadius: 5
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { position: 'top', labels: { boxWidth: 12, color: '#475569' } } },
        scales: {
          y: { beginAtZero: true, grid: { color: gridColor }, ticks: { color: '#64748b' } },
          x: { grid: { display: false }, ticks: { color: '#64748b' } }
        }
      }
    });

    // Chart 3: MRR Distribution
    const ctxMRR = document.getElementById('chart-mrr-dist').getContext('2d');
    chartMRR = new Chart(ctxMRR, {
      type: 'line',
      data: {
        labels: ['$0-30', '$30-50', '$50-70', '$70-90', '$90-110', '$110+'],
        datasets: [
          {
            label: 'Active Customers ($ MRR)',
            data: [25000, 32000, 58000, 94000, 108000, 40000],
            borderColor: '#0284c7',
            backgroundColor: 'rgba(2, 132, 199, 0.08)',
            borderWidth: 2.5,
            fill: true,
            tension: 0.3
          },
          {
            label: 'Churned Customers ($ MRR)',
            data: [4000, 6000, 18000, 48000, 52000, 11000],
            borderColor: '#e11d48',
            backgroundColor: 'rgba(225, 29, 72, 0.08)',
            borderWidth: 2.5,
            fill: true,
            tension: 0.3
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { position: 'top', labels: { boxWidth: 12, color: '#475569' } } },
        scales: {
          y: { beginAtZero: true, grid: { color: gridColor }, ticks: { color: '#64748b' } },
          x: { grid: { display: false }, ticks: { color: '#64748b' } }
        }
      }
    });

    // Chart 4: Tenure Buckets
    const ctxTenure = document.getElementById('chart-tenure-buckets').getContext('2d');
    chartTenure = new Chart(ctxTenure, {
      type: 'doughnut',
      data: {
        labels: ['0-12 Mo (High Risk)', '13-24 Mo', '25-48 Mo', '49-72 Mo (Loyal)'],
        datasets: [{
          data: [1037, 294, 323, 215],
          backgroundColor: ['#e11d48', '#d97706', '#0284c7', '#059669'],
          borderWidth: 2,
          borderColor: '#ffffff'
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { position: 'right', labels: { boxWidth: 12, color: '#475569' } } },
        cutout: '70%'
      }
    });

    // Chart 5: Funnel
    const ctxFunnel = document.getElementById('chart-retention-funnel').getContext('2d');
    chartFunnel = new Chart(ctxFunnel, {
      type: 'bar',
      data: {
        labels: ['Sign-up (Month 0)', 'Onboarding (Month 3)', 'Core User (Month 6)', 'Stable (Month 12)', 'Advocate (Month 24+)'],
        datasets: [{
          label: 'Customer Retention (%)',
          data: [100, 84.5, 78.2, 73.5, 62.1],
          backgroundColor: '#0284c7',
          borderRadius: 5
        }]
      },
      options: {
        indexAxis: 'y',
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } },
        scales: {
          x: { max: 100, grid: { color: gridColor }, ticks: { color: '#64748b' } },
          y: { grid: { display: false }, ticks: { color: '#64748b' } }
        }
      }
    });

    // Chart 6: Payment Method Churn
    const ctxPayment = document.getElementById('chart-payment-churn').getContext('2d');
    chartPayment = new Chart(ctxPayment, {
      type: 'bar',
      data: {
        labels: ['Electronic Check', 'Mailed Check', 'Bank Transfer (Auto)', 'Credit Card (Auto)'],
        datasets: [{
          label: 'Churn Rate (%)',
          data: [45.3, 19.1, 16.7, 15.2],
          backgroundColor: ['#e11d48', '#d97706', '#0284c7', '#059669'],
          borderRadius: 6
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { display: false } },
        scales: {
          y: { max: 50, grid: { color: gridColor }, ticks: { color: '#64748b' } },
          x: { grid: { display: false }, ticks: { color: '#64748b' } }
        }
      }
    });

    // Chart 7: Simulator Curve
    const ctxSim = document.getElementById('chart-sim-curve').getContext('2d');
    chartSim = new Chart(ctxSim, {
      type: 'line',
      data: {
        labels: ['M1', 'M2', 'M3', 'M4', 'M5', 'M6', 'M7', 'M8', 'M9', 'M10', 'M11', 'M12'],
        datasets: [{
          label: 'Cumulative Saved Revenue ($)',
          data: [11025, 22050, 33075, 44100, 55125, 66150, 77175, 88200, 99225, 110250, 121275, 132300],
          borderColor: '#059669',
          backgroundColor: 'rgba(5, 150, 105, 0.08)',
          borderWidth: 2.5,
          fill: true,
          tension: 0.3
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: { legend: { position: 'top', labels: { boxWidth: 12, color: '#475569' } } },
        scales: {
          y: { grid: { color: gridColor }, ticks: { color: '#64748b' } },
          x: { grid: { display: false }, ticks: { color: '#64748b' } }
        }
      }
    });
  }

  // 3. Live Risk Calculator Engine
  function initRiskCalculator() {
    const calcContract = document.getElementById('calc-contract');
    const calcInternet = document.getElementById('calc-internet');
    const calcTenure = document.getElementById('calc-tenure');
    const calcCharges = document.getElementById('calc-charges');
    const calcTechSupport = document.getElementById('calc-techsupport');
    const calcPayment = document.getElementById('calc-payment');

    const scoreNum = document.getElementById('calc-score-num');
    const scoreGauge = document.getElementById('calc-gauge');
    const scoreRec = document.getElementById('calc-recommendation');

    function updateScore() {
      let score = 20;

      if (calcContract.value === 'Month-to-month') score += 35;
      else if (calcContract.value === 'One year') score += 10;

      if (calcInternet.value === 'Fiber optic') score += 15;
      if (calcTechSupport.value === 'No') score += 15;

      const tenure = parseInt(calcTenure.value) || 1;
      if (tenure < 12) score += 15;
      else if (tenure > 36) score -= 15;

      const charges = parseFloat(calcCharges.value) || 0;
      if (charges > 80) score += 10;

      if (calcPayment.value === 'Electronic check') score += 10;

      score = Math.min(98, Math.max(4, score));

      scoreGauge.style.setProperty('--score-pct', score);
      scoreNum.textContent = `${score}%`;

      if (score >= 70) {
        scoreNum.className = 'score-val text-rose';
        scoreGauge.style.background = `conic-gradient(#e11d48 ${score}%, #e2e8f0 0)`;
        scoreRec.innerHTML = `<span class="text-rose" style="font-weight:700;">HIGH RISK (${score}%):</span> Critical churn vulnerability detected. Recommended action: 1-Year Contract conversion ($15/mo discount) + complimentary TechSupport.`;
      } else if (score >= 40) {
        scoreNum.className = 'score-val text-amber';
        scoreGauge.style.background = `conic-gradient(#d97706 ${score}%, #e2e8f0 0)`;
        scoreRec.innerHTML = `<span class="text-amber" style="font-weight:700;">MODERATE RISK (${score}%):</span> Moderate churn signal. Recommended action: Cross-sell TechSupport / Online Security suite & incentive for Auto-Pay.`;
      } else {
        scoreNum.className = 'score-val text-emerald';
        scoreGauge.style.background = `conic-gradient(#059669 ${score}%, #e2e8f0 0)`;
        scoreRec.innerHTML = `<span class="text-emerald" style="font-weight:700;">LOW RISK (${score}%):</span> Account exhibits strong engagement and stability. Recommended action: Evaluate for multi-service referral program.`;
      }
    }

    [calcContract, calcInternet, calcTenure, calcCharges, calcTechSupport, calcPayment].forEach(el => {
      el.addEventListener('input', updateScore);
      el.addEventListener('change', updateScore);
    });

    updateScore();
  }

  // 4. Customer Table & Modal Engine
  let currentFilteredCustomers = data.sampleCustomers || [];

  function renderCustomerTable() {
    const tbody = document.getElementById('customer-table-body');
    const searchVal = document.getElementById('table-search').value.toLowerCase().trim();
    const riskVal = document.getElementById('filter-risk').value;
    const contractVal = document.getElementById('filter-contract').value;
    const statusVal = document.getElementById('filter-status').value;

    currentFilteredCustomers = data.sampleCustomers.filter(c => {
      const matchSearch = c.id.toLowerCase().includes(searchVal);
      let matchRisk = true;
      if (riskVal === 'high') matchRisk = c.riskScore >= 70;
      else if (riskVal === 'medium') matchRisk = c.riskScore >= 40 && c.riskScore < 70;
      else if (riskVal === 'low') matchRisk = c.riskScore < 40;

      let matchContract = contractVal === 'all' || c.contract === contractVal;
      let matchStatus = true;
      if (statusVal === 'churned') matchStatus = c.churn;
      else if (statusVal === 'active') matchStatus = !c.churn;

      return matchSearch && matchRisk && matchContract && matchStatus;
    });

    tbody.innerHTML = '';

    if (currentFilteredCustomers.length === 0) {
      tbody.innerHTML = `<tr><td colspan="8" style="text-align: center; padding: 2rem; color: var(--text-muted);">No matching accounts found.</td></tr>`;
      return;
    }

    currentFilteredCustomers.slice(0, 50).forEach(c => {
      const tr = document.createElement('tr');

      let riskBadge = '';
      let riskColor = '#059669';
      if (c.riskScore >= 70) {
        riskBadge = `<span class="badge badge-danger">${c.riskScore}% High</span>`;
        riskColor = '#e11d48';
      } else if (c.riskScore >= 40) {
        riskBadge = `<span class="badge badge-warning">${c.riskScore}% Med</span>`;
        riskColor = '#d97706';
      } else {
        riskBadge = `<span class="badge badge-success">${c.riskScore}% Low</span>`;
      }

      const statusBadge = c.churn 
        ? `<span class="badge badge-danger">Churned</span>` 
        : `<span class="badge badge-success">Active</span>`;

      tr.innerHTML = `
        <td class="font-mono" style="font-weight:700; color: var(--accent-blue);">${c.id}</td>
        <td>${statusBadge}</td>
        <td>
          <div class="risk-bar-container">
            <div class="risk-bar">
              <div class="risk-fill" style="width: ${c.riskScore}%; background: ${riskColor};"></div>
            </div>
            ${riskBadge}
          </div>
        </td>
        <td>${c.contract}</td>
        <td>${c.internetService}</td>
        <td>${c.tenure} mo</td>
        <td class="font-mono">$${c.monthlyCharges.toFixed(2)}</td>
        <td>
          <button class="btn btn-glass" style="padding: 0.3rem 0.65rem; font-size: 0.75rem;" onclick="openCustomerModal('${c.id}')">Inspect</button>
        </td>
      `;
      tbody.appendChild(tr);
    });
  }

  // Modal setup
  window.openCustomerModal = function(id) {
    const c = data.sampleCustomers.find(item => item.id === id);
    if (!c) return;

    const modal = document.getElementById('customer-modal');
    document.getElementById('modal-cust-id').textContent = `Account #${c.id}`;
    
    const statusBadge = document.getElementById('modal-cust-status');
    statusBadge.className = c.churn ? 'badge badge-danger' : 'badge badge-success';
    statusBadge.textContent = c.churn ? 'Churned Customer' : 'Active Subscriber';

    const body = document.getElementById('modal-cust-body');
    body.innerHTML = `
      <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-bottom: 1.25rem; background: var(--bg-app); border: 1px solid var(--border-color); padding: 1rem; border-radius: var(--radius-md);">
        <div>
          <p class="text-muted" style="font-size:0.75rem; font-weight: 600;">TENURE</p>
          <p style="font-weight:700; font-size:1.1rem; color: var(--text-heading);">${c.tenure} Months</p>
        </div>
        <div>
          <p class="text-muted" style="font-size:0.75rem; font-weight: 600;">MONTHLY CHARGES</p>
          <p class="font-mono text-cyan" style="font-weight:700; font-size:1.1rem;">$${c.monthlyCharges.toFixed(2)} / mo</p>
        </div>
        <div>
          <p class="text-muted" style="font-size:0.75rem; font-weight: 600;">CONTRACT TYPE</p>
          <p style="font-weight:700; color: var(--text-heading);">${c.contract}</p>
        </div>
        <div>
          <p class="text-muted" style="font-size:0.75rem; font-weight: 600;">PAYMENT METHOD</p>
          <p style="font-weight:700; color: var(--text-heading);">${c.paymentMethod}</p>
        </div>
      </div>

      <div style="margin-bottom: 1.25rem;">
        <h4 style="font-size: 0.8rem; margin-bottom: 0.5rem; text-transform: uppercase; font-weight:700;" class="text-secondary">Service Subscriptions</h4>
        <div style="display: flex; gap: 0.5rem; flex-wrap: wrap;">
          <span class="badge badge-info">Internet: ${c.internetService}</span>
          <span class="badge ${c.techSupport === 'Yes' ? 'badge-success' : 'badge-danger'}">Tech Support: ${c.techSupport}</span>
          <span class="badge ${c.onlineSecurity === 'Yes' ? 'badge-success' : 'badge-danger'}">Online Security: ${c.onlineSecurity}</span>
          <span class="badge badge-info">Paperless Billing: ${c.paperlessBilling ? 'Yes' : 'No'}</span>
        </div>
      </div>

      <div style="background: var(--accent-rose-light); border: 1px solid rgba(225, 29, 72, 0.2); padding: 1rem; border-radius: var(--radius-md); margin-bottom: 1.5rem;">
        <h4 style="font-size: 0.85rem; color: var(--accent-rose); margin-bottom: 0.25rem; font-weight: 700;">PREDICTED CHURN RISK SCORE: ${c.riskScore}/100</h4>
        <p style="font-size: 0.8rem; color: var(--text-secondary);">
          ${c.riskScore >= 70 
            ? 'Account exhibits elevated churn risk due to Month-to-Month contract structure without Tech Support.' 
            : 'Moderate risk profile. Targeted retention campaign recommended prior to contract expiry.'}
        </p>
      </div>

      <div style="display: flex; justify-content: flex-end; gap: 0.75rem;">
        <button class="btn btn-glass" onclick="closeCustomerModal()">Close</button>
        <button class="btn btn-primary" onclick="alert('Retention discount offer dispatched to Customer ${c.id}'); closeCustomerModal();">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg>
          Dispatch Retention Offer
        </button>
      </div>
    `;

    modal.classList.add('active');
  };

  window.closeCustomerModal = function() {
    document.getElementById('customer-modal').classList.remove('active');
  };

  document.getElementById('modal-close-btn').addEventListener('click', window.closeCustomerModal);
  document.getElementById('customer-modal').addEventListener('click', (e) => {
    if (e.target.id === 'customer-modal') window.closeCustomerModal();
  });

  // Table filtering events
  ['table-search', 'filter-risk', 'filter-contract', 'filter-status'].forEach(id => {
    const el = document.getElementById(id);
    if (el) {
      el.addEventListener('input', renderCustomerTable);
      el.addEventListener('change', renderCustomerTable);
    }
  });

  // 5. Cohort Heatmap Generator
  function renderCohortHeatmap() {
    const table = document.getElementById('cohort-heatmap-table');
    if (!table) return;

    const cohortData = [
      { cohort: 'Jan Cohort', size: 520, m1: 100, m2: 92, m3: 86, m4: 81, m5: 78, m6: 74, m7: 72, m8: 70, m9: 69, m10: 68, m11: 67, m12: 66 },
      { cohort: 'Feb Cohort', size: 480, m1: 100, m2: 91, m3: 84, m4: 79, m5: 76, m6: 72, m7: 70, m8: 68, m9: 67, m10: 65, m11: 64, m12: 63 },
      { cohort: 'Mar Cohort', size: 610, m1: 100, m2: 94, m3: 88, m4: 83, m5: 80, m6: 77, m7: 75, m8: 73, m9: 71, m10: 70, m11: 69, m12: 68 },
      { cohort: 'Apr Cohort', size: 550, m1: 100, m2: 90, m3: 82, m4: 77, m5: 74, m6: 70, m7: 68, m8: 66, m9: 64, m10: 63, m11: 62, m12: 61 },
      { cohort: 'May Cohort', size: 590, m1: 100, m2: 93, m3: 87, m4: 82, m5: 79, m6: 76, m7: 74, m8: 72, m9: 70, m10: 69, m11: 68, m12: 67 }
    ];

    let headerHtml = '<thead><tr><th style="text-align:left; padding-left:0.85rem;">Cohort</th><th>Accounts</th>';
    for (let i = 1; i <= 12; i++) {
      headerHtml += `<th>M${i}</th>`;
    }
    headerHtml += '</tr></thead><tbody>';

    cohortData.forEach(row => {
      headerHtml += `<tr>
        <td style="font-weight:700; text-align:left; padding-left:0.85rem; color: var(--text-heading);">${row.cohort}</td>
        <td class="text-muted">${row.size}</td>`;
      
      for (let i = 1; i <= 12; i++) {
        const val = row[`m${i}`];
        // Enterprise light heatmap tint calculation
        let bg = '#e0f2fe';
        let textColor = '#0369a1';
        if (val >= 90) {
          bg = '#bae6fd';
          textColor = '#0284c7';
        } else if (val >= 75) {
          bg = '#e0f2fe';
          textColor = '#0369a1';
        } else if (val >= 68) {
          bg = '#f1f5f9';
          textColor = '#475569';
        } else {
          bg = '#ffe4e6';
          textColor = '#e11d48';
        }

        headerHtml += `<td style="background: ${bg}; color: ${textColor};">${val}%</td>`;
      }
      headerHtml += '</tr>';
    });

    headerHtml += '</tbody>';
    table.innerHTML = headerHtml;
  }

  // 6. Revenue Simulator Engine
  function initSimulator() {
    const sliderRed = document.getElementById('sim-slider-reduction');
    const sliderOut = document.getElementById('sim-slider-outreach');
    const sliderCost = document.getElementById('sim-slider-cost');

    const valRed = document.getElementById('sim-val-reduction');
    const valOut = document.getElementById('sim-val-outreach');
    const valCost = document.getElementById('sim-val-cost');

    const outAccounts = document.getElementById('sim-out-accounts');
    const outMRR = document.getElementById('sim-out-mrr');
    const outROI = document.getElementById('sim-out-roi');

    function calculateSim() {
      const red = parseInt(sliderRed.value);
      const outreach = parseInt(sliderOut.value);
      const cost = parseInt(sliderCost.value);

      valRed.textContent = `${red}%`;
      valOut.textContent = `${outreach}%`;
      valCost.textContent = `$${cost.toFixed(2)}`;

      const totalTargetM2M = 1869; // total churned month to month
      const avgM2MCharge = 74.50;

      const savedAccounts = Math.round(totalTargetM2M * (outreach / 100) * (red / 100));
      const monthlySavedRevenue = savedAccounts * avgM2MCharge;
      const campaignMonthlyCost = (totalTargetM2M * (outreach / 100)) * cost;
      const netMonthlyBenefit = monthlySavedRevenue - campaignMonthlyCost;

      const roi = campaignMonthlyCost > 0 
        ? Math.round((netMonthlyBenefit / campaignMonthlyCost) * 100) 
        : 999;

      outAccounts.textContent = savedAccounts.toLocaleString();
      outMRR.textContent = `$${Math.round(monthlySavedRevenue).toLocaleString()}`;
      outROI.textContent = `${roi}%`;

      // Update projected line chart
      if (chartSim) {
        const newData = Array.from({ length: 12 }, (_, i) => Math.round(monthlySavedRevenue * (i + 1)));
        chartSim.data.datasets[0].data = newData;
        chartSim.update();
      }
    }

    [sliderRed, sliderOut, sliderCost].forEach(s => {
      s.addEventListener('input', calculateSim);
    });

    calculateSim();
  }

  // 7. CSV Export Utility
  function exportCSV(filename, rows) {
    const csvContent = 'data:text/csv;charset=utf-8,' + rows.map(e => e.join(',')).join('\n');
    const encodedUri = encodeURI(csvContent);
    const link = document.createElement('a');
    link.setAttribute('href', encodedUri);
    link.setAttribute('download', filename);
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
  }

  document.getElementById('btn-export-quick').addEventListener('click', () => {
    const headers = ['CustomerID', 'ChurnStatus', 'RiskScore', 'Contract', 'Tenure', 'MonthlyCharges'];
    const rows = [headers];

    data.sampleCustomers.forEach(c => {
      rows.push([c.id, c.churn ? 'Churned' : 'Active', c.riskScore, c.contract, c.tenure, c.monthlyCharges]);
    });

    exportCSV('Telco_Churn_Intelligence_Summary.csv', rows);
  });

  document.getElementById('btn-export-highrisk').addEventListener('click', () => {
    const headers = ['CustomerID', 'RiskScore', 'Contract', 'InternetService', 'TechSupport', 'MonthlyCharges'];
    const rows = [headers];

    data.sampleCustomers.filter(c => c.riskScore >= 70).forEach(c => {
      rows.push([c.id, c.riskScore, c.contract, c.internetService, c.techSupport, c.monthlyCharges]);
    });

    exportCSV('High_Risk_Customer_Target_List.csv', rows);
  });

  document.getElementById('btn-export-pdf').addEventListener('click', () => {
    const jsonStr = JSON.stringify(data.stats, null, 2);
    const blob = new Blob([jsonStr], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'Executive_Churn_Audit_Report.json';
    a.click();
    URL.revokeObjectURL(url);
  });

  document.getElementById('btn-run-calc').addEventListener('click', () => {
    const item = document.querySelector('.nav-item[data-tab="risk-explorer"]');
    if (item) item.click();
  });

  // Initialize everything
  initKPIs();
  initCharts();
  initRiskCalculator();
  renderCustomerTable();
  renderCohortHeatmap();
  initSimulator();
});
