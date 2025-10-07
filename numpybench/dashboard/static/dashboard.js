
async function fetchHistoryAndPlot() {
  const res = await fetch('/api/history');
  const data = await res.json();

  const labels = data.map(d => d.device_type + ' @' + d.timestamp.split('T')[0]);
  const times = data.map(d => parseFloat(d.train_time_sec || 0));
  const accs = data.map(d => parseFloat(d.accuracy || 0));

  const ctx = document.getElementById('benchmarkChart').getContext('2d');
  new Chart(ctx, {
    type: 'line',
    data: {
      labels,
      datasets: [
        {
          label: 'Training Time (s)',
          data: times,
          borderColor: 'red',
          fill: false
        },
        {
          label: 'Accuracy (%)',
          data: accs,
          borderColor: 'blue',
          fill: false
        }
      ]
    },
    options: {
      responsive: true,
      scales: {
        y: { beginAtZero: true }
      }
    }
  });

  const table = document.getElementById('history');
  const keys = Object.keys(data[0] || {});
  table.innerHTML = '<tr>' + keys.map(k => '<th>' + k + '</th>').join('') + '</tr>' +
                    data.map(row => '<tr>' + keys.map(k => '<td>' + row[k] + '</td>').join('') + '</tr>').join('');
}

fetchHistoryAndPlot();
