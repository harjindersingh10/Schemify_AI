// Generate floating background particles
(function spawnParticles() {
    const container = document.getElementById("particles");
    if (!container) return;
    for (let i = 0; i < 18; i++) {
        const p = document.createElement("div");
        p.className = "particle";
        const size = Math.random() * 300 + 100;
        p.style.cssText = `
            width:${size}px; height:${size}px;
            left:${Math.random() * 100}%;
            animation-duration:${Math.random() * 20 + 15}s;
            animation-delay:${Math.random() * 15}s;
        `;
        container.appendChild(p);
    }
})();

const STEPS = ["step1","step2","step3","step4"];
const PROGRESS = [20, 45, 70, 100];

function setStep(index) {
    STEPS.forEach((id, i) => {
        const el = document.getElementById(id);
        if (!el) return;
        el.className = "step" + (i < index ? " done" : i === index ? " active" : "");
    });
    const fill = document.getElementById("progress-fill");
    if (fill) fill.style.width = PROGRESS[index] + "%";
}

async function findSchemes() {
    const fields = { name:"name", age:"age", gender:"gender", state:"state",
                     occupation:"occupation", income:"income", education:"education",
                     category:"category", disability:"disability", marital:"marital",
                     dependents:"dependents", interest:"interest" };

    const data = {};
    for (const [key, id] of Object.entries(fields)) {
        data[key] = document.getElementById(id)?.value || "";
    }

    if (!data.age || !data.state || !data.occupation || !data.income) {
        showError("Please fill in Age, State, Occupation and Income at minimum.");
        return;
    }

    hideError();
    showProgress();
    setStep(0);

    try {
        const payload = {
            age: Number(data.age),
            state: data.state,
            occupation: data.occupation,
            income: Number(data.income),
            gender: data.gender,
            education: data.education,
            category: data.category,
            disability: data.disability,
            marital_status: data.marital,
            dependents: Number(data.dependents) || 0,
            scheme_interest: data.interest,
            name: data.name
        };

        setTimeout(() => setStep(1), 2000);
        setTimeout(() => setStep(2), 5000);
        setTimeout(() => setStep(3), 8000);

        const response = await fetch("http://127.0.0.1:8000/analyze", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        if (!response.ok) throw new Error("Server error: " + response.status);

        const result = await response.json();
        hideProgress();
        openResultTab(result, data);

    } catch (err) {
        hideProgress();
        showError("❌ " + err.message);
    }
}

function openResultTab(data, profile) {
    localStorage.setItem("schemeResult", JSON.stringify({ data, profile }));
    window.location.href = "result.html";
}


function showProgress() {
    document.getElementById("progress-bar").style.display = "block";
    document.getElementById("error-box").style.display = "none";
}
function hideProgress() {
    document.getElementById("progress-bar").style.display = "none";
}
function showError(msg) {
    const el = document.getElementById("error-box");
    el.style.display = "block";
    el.innerHTML = msg;
}
function hideError() {
    document.getElementById("error-box").style.display = "none";
}
