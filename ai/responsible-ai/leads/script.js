const tableBody = document.getElementById("tableBody");
const searchInput = document.getElementById("searchInput");
const pageInfo = document.getElementById("pageInfo");
const prevBtn = document.getElementById("prevBtn");
const nextBtn = document.getElementById("nextBtn");

const pageSize = 5;
let currentPage = 0;
let lastVisible = null;
let firstVisible = null;
let isSearching = false;
let currentData = [];

async function fetchData(direction = 0) {
    tableBody.innerHTML = "";
    currentData = [];

    const searchText = searchInput.value.trim().toLowerCase();
    const sortDirection = document.getElementById("sortSelect").value || "asc";
    const startDate = document.getElementById("startDate").value;
    const endDate = document.getElementById("endDate").value;

    let query = db.collection("nasscom-form");

    if (searchText) {
        // Search mode - only on accessor_name field and must orderBy accessor_name
        isSearching = true;
        currentPage = 0;
        prevBtn.disabled = true;
        nextBtn.disabled = true;

        // Firestore text search with startAt/endAt only works if you orderBy the same field
        query = query
            .orderBy("accessor_name")
            .startAt(searchText)
            .endAt(searchText + "\uf8ff")
            .limit(pageSize);

    } else {
        // Non-search mode - filter by date and sort by timestamp

        isSearching = false;

        query = query.orderBy("timestamp", sortDirection);

        // Apply date filters if provided
        if (startDate) {
            const start = new Date(startDate);
            // Firestore requires range filters on the same field as orderBy, so this is OK
            query = query.where("timestamp", ">=", start);
        }

        if (endDate) {
            const end = new Date(endDate);
            end.setHours(23, 59, 59, 999);
            query = query.where("timestamp", "<=", end);
        }

        // Pagination using cursors
        if (direction === 1 && lastVisible) {
            query = query.startAfter(lastVisible).limit(pageSize);
            currentPage++;
        } else if (direction === -1 && firstVisible) {
            query = query.endBefore(firstVisible).limitToLast(pageSize);
            if (currentPage > 0) currentPage--;
        } else {
            // Initial load or reset pagination
            query = query.limit(pageSize);
            currentPage = 0;
        }

        prevBtn.disabled = currentPage === 0;
    }

    try {
        const snapshot = await query.get();

        if (!snapshot.empty) {
            firstVisible = snapshot.docs[0];
            lastVisible = snapshot.docs[snapshot.docs.length - 1];

            snapshot.forEach(doc => {
                const data = doc.data();
                console.log(doc.id, "doc.id")
                const timestamp = data.timestamp?.toDate ? data.timestamp.toDate() : new Date(data.timestamp);
                const formattedDate = timestamp ? timestamp.toLocaleString() : "";

                currentData.push({
                    accessor_name: data.accessor_name || "",
                    company_revenue: data.company_revenue || "",
                    email: data.email || "",
                    designation: data.designation || "",
                    employee_headcount: data.employee_headcount || "",
                    industry: data.industry || "",
                    org_name: data.org_name || "",
                    pracScore: data.pracScore || "",
                    orgScore: data.orgScore || "",
                    maturityLevel: data.maturityLevel || "",
                    timestamp: formattedDate,
                    id: doc.id
                });

                const totalScore = Number(data.pracScore || 0) + Number(data.orgScore || 0)

                const row = `
                    <tr>
                      <td>${data.accessor_name || ""}</td>
                      <td>${data.company_revenue || ""}</td>
                      <td>${data.email || ""}</td>
                      <td>${data.designation || ""}</td>
                      <td>${data.employee_headcount || ""}</td>
                      <td>${data.industry || ""}</td>
                      <td>${data.org_name || ""}</td>
                      <td>${data.orgScore || "N/A"}</td>
                      <td>${data.pracScore || "N/A"}</td>
                      <td>${totalScore === 0 ? "N/A" : totalScore}</td>
                      <td>${data.maturityLevel || "N/A"}</td>
                      <td>${formattedDate}</td>
                      <td><a href=data/index.html?document=${doc.id} target="_blank" rel="noopener noreferrer">Visit</a></td>
                    </tr>`;
                tableBody.insertAdjacentHTML('beforeend', row);
            });

            nextBtn.disabled = snapshot.size < pageSize;

        } else {
            tableBody.innerHTML = `<tr><td colspan="12" class="text-center">No records found.</td></tr>`;
            prevBtn.disabled = true;
            nextBtn.disabled = true;
        }

        pageInfo.textContent = isSearching
            ? `Search results for "${searchText}"`
            : `Page ${currentPage + 1}`;

    } catch (error) {
        console.error("Error fetching data: ", error);
        tableBody.innerHTML = `<tr><td colspan="12" class="text-center text-danger">Error loading data.</td></tr>`;
        prevBtn.disabled = true;
        nextBtn.disabled = true;
    }
}

function onSearchInput() {
    currentPage = 0;
    fetchData();
}

function nextPage() {
    if (!isSearching) fetchData(1);
}

function prevPage() {
    if (!isSearching && currentPage > 0) fetchData(-1);
}

function exportTableToCSV() {
    if (currentData.length === 0) {
        alert("No data to export.");
        return;
    }

    // Match columns shown in the table
    const headers = [
        "Name",
        "Company Revenue",
        "Email",
        "Designation",
        "Employee Headcount",
        "Industry",
        "Organization",
        "Org Score",
        "Prac Score",
        "Total Score",
        "Maturity Level",
        "Timestamp"
    ];
    let csvContent = headers.join(",") + "\n";

    currentData.forEach(row => {
        const totalScore = Number(row.pracScore || 0) + Number(row.orgScore || 0);
        const rowData = [
            `"${(row.accessor_name || "").toString().replace(/"/g, '""')}"`,
            `"${(row.company_revenue || "").toString().replace(/"/g, '""')}"`,
            `"${(row.email || "").toString().replace(/"/g, '""')}"`,
            `"${(row.designation || "").toString().replace(/"/g, '""')}"`,
            `"${(row.employee_headcount || "").toString().replace(/"/g, '""')}"`,
            `"${(row.industry || "").toString().replace(/"/g, '""')}"`,
            `"${(row.org_name || "").toString().replace(/"/g, '""')}"`,
            `"${(row.orgScore || "").toString().replace(/"/g, '""')}"`,
            `"${(row.pracScore || "").toString().replace(/"/g, '""')}"`,
            `"${totalScore}"`,
            `"${(row.maturityLevel || "").toString().replace(/"/g, '""')}"`,
            `"${(row.timestamp || "").toString().replace(/"/g, '""')}"`
        ];
        csvContent += rowData.join(",") + "\n";
    });


    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    const fileName = isSearching ? `search_results.csv` : `page_${currentPage + 1}_data.csv`;
    a.download = fileName;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

// Attach events (you should do this in your HTML or initialization)
searchInput.addEventListener("input", onSearchInput);
prevBtn.addEventListener("click", prevPage);
nextBtn.addEventListener("click", nextPage);

// Initial fetch
fetchData();
