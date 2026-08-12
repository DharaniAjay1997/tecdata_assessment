import { useState } from "react";
import EmployeeForm from "./EmployeeForm";
import EmployeeTable from "./EmployeeTable";

function Dashboard() {
  const [employees, setEmployees] = useState([]);

  const addEmployee = (employee) => {
    setEmployees((current) => [
      ...current,
      {
        ...employee,
        id: Date.now(),
      },
    ]);
  };

  const updateEmployee = (updatedEmployee) => {
    setEmployees((current) =>
      current.map((employee) =>
        employee.id === updatedEmployee.id
          ? updatedEmployee
          : employee
      )
    );
  };

  const deleteEmployee = (id) => {
    setEmployees((current) =>
      current.filter((employee) => employee.id !== id)
    );
  };

  const handleLogout = () => {
    localStorage.removeItem("isAuthenticated");
    window.location.href = "/";
  };

  return (
    <div className="dashboard">

      <header className="dashboard-header">
        <div>
          <h1>Employee Dashboard</h1>
          <p>Manage employee records</p>
        </div>

        <button
          type="button"
          className="logout-button"
          data-testid="logout-button"
          onClick={handleLogout}
        >
          Logout
        </button>
      </header>

      <main className="dashboard-content">

        <section className="dashboard-card">
          <h2>Add Employee</h2>

          <EmployeeForm
            onSubmit={addEmployee}
          />
        </section>

        <section className="dashboard-card">
          <h2>
            Employees ({employees.length})
          </h2>

          <EmployeeTable
            employees={employees}
            onUpdate={updateEmployee}
            onDelete={deleteEmployee}
          />
        </section>

      </main>

    </div>
  );
}

export default Dashboard;