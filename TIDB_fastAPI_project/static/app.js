async function loadEmployees() {

    let response =
        await fetch("/employees");

    let data =
        await response.json();

    let html = "";

    data.forEach(emp => {

        html += `
        <div class="employee">

            <div>
                <b>${emp.name}</b>
                <br>
                ${emp.department}
            </div>

            <button onclick="deleteEmployee(${emp.id})">
                Delete
            </button>

        </div>
        `;
    });

    document.getElementById(
        "employeeList"
    ).innerHTML = html;
}

async function addEmployee() {

    let name =
        document.getElementById("name").value;

    let department =
        document.getElementById("department").value;

    await fetch("/employees", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            name,
            department
        })
    });

    document.getElementById("name").value = "";
    document.getElementById("department").value = "";

    loadEmployees();
}

async function deleteEmployee(id) {

    await fetch(
        `/employees/${id}`,
        {
            method: "DELETE"
        }
    );

    loadEmployees();
}

loadEmployees();