async function sendRequest() {
    const text = document.getElementById("inputText").value;

    if (!text.trim()) {
        alert("Please enter a transaction!");
        return;
    }

    const btn = document.getElementById("analyzeBtn");
    btn.innerText = "Processing...";
    btn.disabled = true;

    const response = await fetch("http://127.0.0.1:8000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text })
    });

    const data = await response.json();
    const ex = data.extracted;

    const resultDiv = document.getElementById("result");
    resultDiv.classList.remove("hidden");

    resultDiv.innerHTML = `
        <h3 style="text-shadow:0 0 10px #0ff;">Result</h3>

        <p><b>Clean Text:</b> ${data.clean_text}</p>
        <p><b>Vendor:</b> ${data.vendor}</p>
        <p><b>Category:</b> ${data.category}</p>

        <br>

        <h3 style="text-shadow:0 0 10px #0ff;">Extracted Fields</h3>
        <p><b>City:</b> ${ex.city}</p>
        <p><b>Branch:</b> ${ex.branch}</p>
        <p><b>Payment Method:</b> ${ex.payment_method}</p>
        <p><b>Amount:</b> ${ex.amount}</p>
        <p><b>Date:</b> ${ex.date}</p>
        <p><b>Account From:</b> ${ex.account_from}</p>
        <p><b>Account To:</b> ${ex.account_to}</p>
    `;

    btn.innerText = "Analyze";
    btn.disabled = false;
}
