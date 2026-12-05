async function findScholarships() {

    const studentName =
        document.getElementById("studentName").value.trim();

    const education =
        document.getElementById("education").value;

    const state =
        document.getElementById("state").value;

    const category =
        document.getElementById("category").value;

    const income =
        document.getElementById("income").value;

    const results =
        document.getElementById("scholarshipResults");

    const count =
        document.getElementById("resultCount");

    if (!education || !state || !category || income === "") {
        alert("Please fill in all scholarship search details.");
        return;
    }

    if (Number(income) < 0) {
        alert("Please enter a valid family income.");
        return;
    }

    results.innerHTML = "<p>Searching scholarships...</p>";

    try {

        const response = await fetch("/find-scholarships", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                name: studentName,
                education: education,
                state: state,
                category: category,
                income: Number(income)
            })
        });

        const data = await response.json();

        results.innerHTML = "";

        if (!response.ok) {
            throw new Error(data.error || "Search failed");
        }

        count.innerText =
            data.length + " matching scholarships found";

        if (data.length === 0) {
            results.innerHTML = `
                <h3>No matching scholarships found.</h3>
                <p>Try checking other eligibility options.</p>
            `;
            return;
        }

        data.forEach(scholarship => {

            const card = document.createElement("div");

            card.className = "card";

            const title = document.createElement("h3");
            title.textContent = "🎓 " + scholarship.name;

            const description = document.createElement("p");
            description.textContent = scholarship.description;

            const amount = document.createElement("p");
            amount.textContent =
                "💰 Benefit: " + scholarship.benefit;

            const level = document.createElement("p");
            level.textContent =
                "📚 Education: " + scholarship.education;

            const category = document.createElement("p");
            category.textContent =
                "📋 Category: " + scholarship.category;

            const link = document.createElement("a");
            link.textContent = "View Details";
            link.href = scholarship.link;
            link.target = "_blank";
            link.rel = "noopener noreferrer";

            card.append(
                title,
                description,
                amount,
                level,
                category,
                link
            );

            results.appendChild(card);

        });

    } catch (error) {

        results.innerHTML = "";
        count.innerText = "Unable to search scholarships.";
        alert(error.message);

    }
}