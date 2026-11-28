

function editExpense(button) {

    const id = button.dataset.id;
    const title = button.dataset.title;
    const amount = button.dataset.amount;
    const category = button.dataset.category;
    const date = button.dataset.date;
    const description = button.dataset.description;

    document.getElementById("editModal").style.display = "flex";

    document.getElementById("editForm").action = "/edit/" + id;

    document.getElementById("editTitle").value = title;
    document.getElementById("editAmount").value = amount;
    document.getElementById("editCategory").value = category;
    document.getElementById("editDate").value = date;
    document.getElementById("editDescription").value = description || "";
}


function closeModal() {

    document.getElementById("editModal").style.display = "none";

}



fetch("/chart-data")

    .then(response => response.json())

    .then(data => {

        const categories = data.map(item => item.category);

        const amounts = data.map(item => item.total);


        

        const ctx = document.getElementById("expenseChart");

        new Chart(ctx, {

            type: "pie",

            data: {

                labels: categories,

                datasets: [{

                    label: "Expenses",

                    data: amounts,

                    backgroundColor: [
                        "#9575cd",
                        "#f48fb1",
                        "#81c784",
                        "#64b5f6",
                        "#ffb74d",
                        "#ba68c8",
                        "#90a4ae"
                    ]

                }]

            },

            options: {

                responsive: true,

                plugins: {

                    legend: {
                        position: "bottom"
                    }

                }

            }

        });

    })

    .catch(error => console.error("Chart error:", error));