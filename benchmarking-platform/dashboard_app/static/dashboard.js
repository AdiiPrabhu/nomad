fetch('/api/latest')
  .then(res => res.json())
  .then(data => document.getElementById('latest').innerText = JSON.stringify(data, null, 2));

fetch('/api/history')
  .then(res => res.json())
  .then(rows => {
    const table = document.getElementById('history');
    if (rows.length === 0) return;
    let headers = Object.keys(rows[0]);
    let thead = `<tr>${headers.map(h => `<th>${h}</th>`).join('')}</tr>`;
    let body = rows.map(r => `<tr>${headers.map(h => `<td>${r[h]}</td>`).join('')}</tr>`).join('');
    table.innerHTML = thead + body;
  });
