
async function loadRepositories() {
    const container = document.getElementById("repositories");
    const searchInput = document.getElementById("searchInput");

    try {
        const dataUrl =
            window.location.hostname === "localhost" ||
            window.location.hostname === "127.0.0.1"
                ? "../data/repositories.json"
                : "./data/repositories.json";

            const response = await fetch(dataUrl);

        if (!response.ok) {
            throw new Error("Could not load repositories.");
        }

        const repositories = await response.json();

        displayRepositories(repositories);

        searchInput.addEventListener("input", () => {
            const searchTerm = searchInput.value.toLowerCase();

            const filteredRepositories = repositories.filter(repo =>
                repo.name.toLowerCase().includes(searchTerm) ||
                (repo.description ?? "").toLowerCase().includes(searchTerm)
            );

            displayRepositories(filteredRepositories);
        });

    } catch (error) {
        container.textContent = error.message;
        console.error(error);
    }
}


function displayRepositories(repositories) {
    const container = document.getElementById("repositories");

    container.innerHTML = "";

    if (repositories.length === 0) {
        container.textContent = "No repositories found.";
        return;
    }

    repositories.forEach(repo => {
        const card = document.createElement("article");
        card.className = "repository-card";

        const title = document.createElement("h2");

        const link = document.createElement("a");
        link.textContent = repo.name;
        link.href = repo.url;
        link.target = "_blank";
        link.rel = "noopener noreferrer";

        title.appendChild(link);

        const description = document.createElement("p");
        description.textContent =
            repo.description ?? "No description available";

        const details = document.createElement("p");
        details.textContent =
            `⭐ ${repo.stars} | 🍴 ${repo.forks} | ${repo.language ?? "Not specified"}`;

        card.append(title, description, details);
        container.appendChild(card);
    });
}


loadRepositories();
