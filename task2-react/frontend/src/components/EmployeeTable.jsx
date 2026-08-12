import { useState } from "react";

function EmployeeTable({
  employees,
  onUpdate,
  onDelete,
}) {
  const [editingId, setEditingId] = useState(null);
  const [editForm, setEditForm] = useState({});

  const startEdit = (employee) => {
    setEditingId(employee.id);
    setEditForm(employee);
  };

  const handleEditChange = (event) => {
    const { name, value } = event.target;

    setEditForm((current) => ({
      ...current,
      [name]: value,
    }));
  };

  const saveEdit = () => {
    onUpdate(editForm);
    setEditingId(null);
  };

  if (employees.length === 0) {
    return (
      <div
        className="empty-state"
        data-testid="employee-empty"
      >
        No employees found.
      </div>
    );
  }

  return (
    <div className="table-container">

      <table data-testid="employee-table">

        <thead>
          <tr>
            <th>Name</th>
            <th>Email</th>
            <th>Phone</th>
            <th>Department</th>
            <th>Actions</th>
          </tr>
        </thead>

        <tbody>

          {employees.map((employee) => (

            <tr
              key={employee.id}
              data-testid={`employee-row-${employee.id}`}
            >

              {editingId === employee.id ? (
                <>
                  <td>
                    <input
                      name="name"
                      value={editForm.name}
                      onChange={handleEditChange}
                      data-testid="edit-name"
                    />
                  </td>

                  <td>
                    <input
                      name="email"
                      value={editForm.email}
                      onChange={handleEditChange}
                      data-testid="edit-email"
                    />
                  </td>

                  <td>
                    <input
                      name="phone"
                      value={editForm.phone}
                      onChange={handleEditChange}
                      data-testid="edit-phone"
                    />
                  </td>

                  <td>
                    <select
                      name="department"
                      value={editForm.department}
                      onChange={handleEditChange}
                      data-testid="edit-department"
                    >
                      <option value="Engineering">
                        Engineering
                      </option>

                      <option value="HR">
                        HR
                      </option>

                      <option value="Finance">
                        Finance
                      </option>

                      <option value="Sales">
                        Sales
                      </option>

                      <option value="Operations">
                        Operations
                      </option>
                    </select>
                  </td>

                  <td>
                    <button
                      type="button"
                      className="action-button"
                      data-testid="save-edit"
                      onClick={saveEdit}
                    >
                      Save
                    </button>
                  </td>
                </>
              ) : (
                <>
                  <td>{employee.name}</td>
                  <td>{employee.email}</td>
                  <td>{employee.phone}</td>
                  <td>{employee.department}</td>

                  <td className="actions">

                    <button
                      type="button"
                      className="action-button"
                      data-testid={`edit-${employee.id}`}
                      onClick={() => startEdit(employee)}
                    >
                      Edit
                    </button>

                    <button
                      type="button"
                      className="delete-button"
                      data-testid={`delete-${employee.id}`}
                      onClick={() => onDelete(employee.id)}
                    >
                      Delete
                    </button>

                  </td>
                </>
              )}

            </tr>

          ))}

        </tbody>

      </table>

    </div>
  );
}

export default EmployeeTable;