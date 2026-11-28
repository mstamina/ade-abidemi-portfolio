 
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>My Expense Tracker</title>
<style>
* { box-sizing: border-box; }
body {
  margin: 0;
  padding: 20px;
  font-family: Arial, sans-serif;
  background: #f1f4f9;
  color: #182235;
}
.container { max-width: 850px; margin: auto; }
h1 { margin-bottom: 5px; }
.subtitle { color: #697586; margin-top: 0; }
.cards {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
  margin: 25px 0;
}
.card {
  background: white;
  padding: 18px;
  border-radius: 12px;
  box-shadow: 0 2px 8px #0000000d;
}
.card p { color: #697586; margin: 0 0 10px; }
.card h2 { margin: 0; font-size: 20px; overflow-wrap: anywhere; }
.income { color: #159957; }
.expenses { color: #dc4444; }
.balance { color: #315bea; }
.panel {
  background: white;
  padding: 20px;
  border-radius: 12px;
  margin-bottom: 20px;
}
input, select, button {
  width: 100%;
  padding: 13px;
  margin: 7px 0;
  border: 1px solid #d5dce6;
  border-radius: 7px;
  font-size: 15px;
}
button {
  background: #315bea;
  color: white;
  border: none;
  font-weight: bold;
  cursor: pointer;
}
button:hover { opacity: .9; }
.transaction {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  padding: 13px 0;
  border-bottom: 1px solid #eee;
}
.transaction small { color: #697586; }
.transaction button {
  width: auto;
  padding: 8px 10px;
  background: #dc4444;
  font-size: 12px;
}
.amount { font-weight: bold; white-space: nowrap; }
.empty { color: #697586; text-align: center; padding: 20px; }
@media(max-width: 550px) {
  body { padding: 13px; }
  .cards { gap: 7px; }
  .card { padding: 12px 8px; }
  .card h2 { font-size: 15px; }
  .card p { font-size: 12px; }
}
</style>
</head>
<body>
<div class="container">
  <h1>My Expense Tracker</h1>
  <p class="subtitle">Manage your money. Track your spending.</p>

  <div class="cards">
    <div class="card">
      <p>Total Income</p>
      <h2 class="income" id="income">₦0</h2>
    </div>
    <div class="card">
      <p>Total Expenses</p>
      <h2 class="expenses" id="expenses">₦0</h2>
    </div>
    <div class="card">
      <p>Balance</p>
      <h2 class="balance" id="balance">₦0</h2>
    </div>
  </div>

  <div class="panel">
    <h2>Add Transaction</h2>
    <form id="transactionForm">
      <input id="description" type="text" placeholder="Description" required>
      <input id="amount" type="number" placeholder="Amount in Naira" min="1" step="0.01" required>

      <select id="type">
        <option value="income">Income</option>
        <option value="expense">Expense</option>
      </select>

      <select id="category">
        <option>Salary</option>
        <option>Business</option>
        <option>Food</option>
        <option>Transport</option>
        <option>Shopping</option>
        <option>Bills</option>
        <option>Other</option>
      </select>

      <input id="date" type="date" required>
      <button type="submit">Add Transaction</button>
    </form>
  </div>

  <div class="panel">
    <h2>Transaction History</h2>
    <div id="history">
      <p class="empty">No transactions yet.</p>
    </div>
  </div>
</div>

<script>
const money = amount => new Intl.NumberFormat("en-NG", {
  style: "currency",
  currency: "NGN",
  maximumFractionDigits: 2
}).format(amount);

let transactions = JSON.parse(
  localStorage.getItem("expenseTrackerData") || "[]"
);

document.getElementById("date").value =
  new Date().toISOString().slice(0, 10);

function saveData() {
  localStorage.setItem(
    "expenseTrackerData",
    JSON.stringify(transactions)
  );
}

function render() {
  const income = transactions
    .filter(item => item.type === "income")
    .reduce((sum, item) => sum + item.amount, 0);

  const expenses = transactions
    .filter(item => item.type === "expense")
    .reduce((sum, item) => sum + item.amount, 0);

  document.getElementById("income").textContent = money(income);
  document.getElementById("expenses").textContent = money(expenses);
  document.getElementById("balance").textContent = money(income - expenses);

  const history = document.getElementById("history");
  history.innerHTML = "";

  if (transactions.length === 0) {
    history.innerHTML = '<p class="empty">No transactions yet.</p>';
    return;
  }

  [...transactions].reverse().forEach(item => {
    const row = document.createElement("div");
    row.className = "transaction";

    const details = document.createElement("div");
    const title = document.createElement("strong");
    title.textContent = item.description;

    const info = document.createElement("small");
    info.textContent = item.category + " | " + item.date;

    details.append(title, document.createElement("br"), info);

    const amount = document.createElement("span");
    amount.className = "amount " + item.type;
    amount.textContent =
      (item.type === "income" ? "+" : "-") + money(item.amount);

    const remove = document.createElement("button");
    remove.textContent = "Delete";
    remove.type = "button";
    remove.addEventListener("click", () => {
      transactions = transactions.filter(t => t.id !== item.id);
      saveData();
      render();
    });

    row.append(details, amount, remove);
    history.appendChild(row);
  });
}

document.getElementById("transactionForm")
  .addEventListener("submit", function(event) {
    event.preventDefault();

    const description = document.getElementById("description").value.trim();
    const amount = Number(document.getElementById("amount").value);

    if (!description || !Number.isFinite(amount) || amount <= 0) {
      alert("Enter a valid description and amount.");
      return;
    }

    transactions.push({
      id: Date.now(),
      description,
      amount,
      type: document.getElementById("type").value,
      category: document.getElementById("category").value,
      date: document.getElementById("date").value
    });

    saveData();
    render();
    this.reset();
    document.getElementById("date").value =
      new Date().toISOString().slice(0, 10);
  });

render();
</script>
</body>
</html>

## Project 2: Personal Expense Tracker

A responsive personal finance application built with HTML, CSS and JavaScript.

### Features
- Track monthly income.
- Record daily expenses.
- Categorise transactions.
- Calculate available balance automatically.
- View transaction history.
- Delete transactions.
- Save records in browser storage.

### Live Application
https://mstamina.github.io/ade-abidemi-portfolio/expense-tracker.html

### Technologies
HTML5, CSS3, JavaScript, Browser Local Storage.
