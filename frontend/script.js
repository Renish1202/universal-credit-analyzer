document.getElementById("analyzeBtn").addEventListener("click", async () => {
    const loader = document.getElementById("loader");
    const output = document.getElementById("output");

    loader.classList.remove("hidden");
    output.classList.add("hidden");

    try {
        let res = await fetch("http://127.0.0.1:8000/analyze");
        let data = await res.json();

        loader.classList.add("hidden");
        output.classList.remove("hidden");

        // Summary
        document.getElementById("summary").textContent = data.summary;

        // Extracted Sections
        let secDiv = document.getElementById("sections");
        secDiv.innerHTML = "";
        for (let key in data.extracted_sections) {
            secDiv.innerHTML += `
                <div class="section-block">
                    <h3>${key}</h3>
                    <pre>${data.extracted_sections[key]}</pre>
                </div>
            `;
        }

        // Rule checks
        let ruleDiv = document.getElementById("rules");
        ruleDiv.innerHTML = "";
        data.rule_checks.forEach(r => {
            let cls = r.status === "pass" ? "rule-pass" : "rule-fail";
            ruleDiv.innerHTML += `
                <p class="${cls}">
                    <strong>${r.rule}</strong> → ${r.status.toUpperCase()}  
                    <br>
                    <small>Confidence: ${r.confidence}%</small>
                    <br>
                    <small>Evidence: ${r.evidence}</small>
                    <hr>
                </p>
            `;
        });

    } catch (err) {
        loader.classList.add("hidden");
        alert("Error connecting to backend!");
        console.error(err);
    }
});
document.getElementById("uploadBtn").addEventListener("click", async () => {
    let fileInput = document.getElementById("pdfInput");
    if (!fileInput.files.length) {
        alert("Please select a PDF file.");
        return;
    }

    let formData = new FormData();
    formData.append("file", fileInput.files[0]);

    document.getElementById("loader").classList.remove("hidden");

    try {
        let res = await fetch("http://127.0.0.1:8000/upload_pdf", {
            method: "POST",
            body: formData
        });

        let data = await res.json();
        let finalData = JSON.parse(data.result);

        document.getElementById("loader").classList.add("hidden");
        document.getElementById("output").classList.remove("hidden");

        // Fill UI with final summary, rule checks, etc.
        document.getElementById("summary").textContent = finalData.summary;

        let secDiv = document.getElementById("sections");
        secDiv.innerHTML = "";
        for (let key in finalData.extracted_sections) {
            secDiv.innerHTML += `<div class="section-block">
                <h3>${key}</h3>
                <pre>${finalData.extracted_sections[key]}</pre>
            </div>`;
        }

        let ruleDiv = document.getElementById("rules");
        ruleDiv.innerHTML = "";
        finalData.rule_checks.forEach(r => {
            ruleDiv.innerHTML += `<p><strong>${r.rule}</strong> - ${r.status}</p>`;
        });

    } catch (e) {
        alert("Error processing PDF!");
    }
});
