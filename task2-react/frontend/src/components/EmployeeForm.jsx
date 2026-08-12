import { useState } from "react";

const initialForm = {
  name: "",
  email: "",
  phone: "",
  department: "",
};

function EmployeeForm({ onSubmit }) {
  const [form, setForm] = useState(initialForm);
  const [error, setError] = useState("");

  const handleChange = (event) => {
    const { name, value } = event.target;

    setForm((current) => ({
      ...current,
      [name]: value,
    }));
  };

  const handleSubmit = (event) => {
    event.preventDefault();

    setError("");

    if (
      !form.name ||
      !form.email ||
      !form.phone ||
      !form.department
    ) {
      setError("Please fill in all fields.");
      return;
    }

    onSubmit(form);

    setForm(initialForm);
  };

  return (
    <form onSubmit={handleSubmit}>

      <div className="form-group">
        <label htmlFor="employee-name">
          Name
        </label>

        <input
          id="employee-name"
          name="name"
          data-testid="employee-name"
          type="text"
          placeholder="Enter employee name"
          value={form.name}
          onChange={handleChange}
        />
      </div>

      <div className="form-group">
        <label htmlFor="employee-email">
          Email
        </label>

        <input
          id="employee-email"
          name="email"
          data-testid="employee-email"
          type="email"
          placeholder="Enter employee email"
          value={form.email}
          onChange={handleChange}
        />
      </div>

      <div className="form-group">
        <label htmlFor="employee-phone">
          Phone
        </label>

        <input
          id="employee-phone"
          name="phone"
          data-testid="employee-phone"
          type="tel"
          placeholder="Enter phone number"
          value={form.phone}
          onChange={handleChange}
        />
      </div>

      <div className="form-group">
        <label htmlFor="employee-department">
          Department
        </label>

        <select
          id="employee-department"
          name="department"
          data-testid="employee-department"
          value={form.department}
          onChange={handleChange}
        >
          <option value="">
            Select department
          </option>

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
      </div>

      {error && (
        <div
          className="error-message"
          data-testid="employee-error"
        >
          {error}
        </div>
      )}

      <button
        type="submit"
        className="login-button"
        data-testid="employee-submit"
      >
        Add Employee
      </button>

    </form>
  );
}

export default EmployeeForm;